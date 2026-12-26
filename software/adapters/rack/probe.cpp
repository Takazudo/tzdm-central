// Standalone test host linked to the pinned SDK. These host-side context and
// scene constructors are internal to Rack. The plugin uses only rack.hpp.
#include <app/Scene.hpp>
#include <app/SvgKnob.hpp>
#include <app/SvgSlider.hpp>
#include <app/SvgPort.hpp>
#include <app/SvgPanel.hpp>
#include <app/ModuleWidget.hpp>
#include <engine/Engine.hpp>
#include <plugin/Plugin.hpp>
#include <context.hpp>
#include <asset.hpp>
#include <dlfcn.h>
#include <fstream>
#include <iostream>
#include <memory>
#include "../../dsp/processors.hpp"

using namespace rack;
using engine::Module;
using Kernel = tzdm::dsp::Fold;

struct Trace {
    std::unique_ptr<Module> module;
    Kernel reference;
    float rate = 0;
    int64_t frame = 0;

    explicit Trace(plugin::Model* model) : module(model->createModule()) {
        assert(module->params.size() == 4 && module->inputs.size() == 3 && module->outputs.size() == 1);
    }

    void block(float hz, int scenario, bool testZero = false) {
        if (rate != hz) {
            rate = hz;
            module->onSampleRateChange({rate, 1 / rate});
            reference.setSampleRate(rate);
        }
        float controls[] = {float(scenario & 1), float(scenario % 3 - 1),
                            float((scenario / 3) % 3 - 1), float((scenario / 2) & 1)};
        for (int i = 0; i < 4; ++i) module->params[i].setValue(controls[i]);
        for (int n = 0; n < 1024; ++n, ++frame) {
            if (scenario % 5 == 0 && n == 511) {
                module->onReset({});
                reference.reset();
                for (int i = 0; i < 4; ++i) {
                    controls[i] = module->paramQuantities[i]->defaultValue;
                    assert(module->params[i].getValue() == controls[i]);
                }
            }
            const float phase = float(frame % 401) / 401;
            const float volts[] = {5 * (1 - 4 * std::abs(phase - 0.5f)),
                                   8 * (float(frame % 1513) / 1513),
                                   n % 137 == 0 ? 0.f : n % 509 < 255 ? -3.5f : 2.25f};
            tzdm::dsp::Input inputs[3];
            for (int i = 0; i < 3; ++i) {
                const bool connected = ((scenario + n / 128) & (1 << i)) != 0;
                // Emulate Rack's cable state. Leave a stale voltage when unplugged.
                module->inputs[i].channels = connected ? 2 : 0;
                const float voltage = testZero && n % 127 == 0 ? 0.f : volts[i];
                module->inputs[i].setVoltage(voltage);
                module->inputs[i].setVoltage(-8.f, 1);
                inputs[i] = {connected, voltage};
            }
            auto& out = module->outputs[0];
            out.channels = 2;
            module->process({rate, 1 / rate, frame});
            const double expected = reference.process(
                {controls[0], controls[1], controls[2], controls[3]},
                {inputs[0], inputs[1], inputs[2]}).out;
            assert(out.getChannels() == 1 && std::isfinite(out.getVoltage()));
            assert(out.getVoltage() == static_cast<float>(expected));
        }
    }
};

void trace(plugin::Model* model) {
    Trace a(model);
    int64_t frames;
    {
        Trace b(model);
        for (float rate : {24000, 36000, 44100, 48000, 96000}) {
            for (int i = 0; i < 36; ++i) {
                a.block(rate, i);
                b.block(rate * 2, 35 - i);
            }
        }
        frames = b.frame;
    }
    a.block(44100, 35);
    std::cout << frames + a.frame << " frames exactly equal at float output precision\n";
}

// Exercise the SDK's parameter codec separately from a full patch load.
void stateAndBypass(plugin::Model* model) {
    Trace a(model);
    a.block(48000, 7, true);
    const float values[] = {0.125f, -0.25f, 0.375f, 0.875f};
    for (int i = 0; i < 4; ++i) a.module->params[i].setValue(values[i]);
    auto* params = a.module->paramsToJson();
    assert(json_array_size(params) == 4 && !a.module->dataToJson());
    std::unique_ptr<Module> restored(model->createModule());
    restored->paramsFromJson(params);
    json_decref(params);
    for (int i = 0; i < 4; ++i) assert(restored->params[i].getValue() == values[i]);
    for (auto& input : restored->inputs) assert(!input.isConnected());

    auto* m = a.module.get();
    auto& out = m->outputs[0];
    assert(m->bypassRoutes.empty());
    APP->engine->addModule(m);
    m->inputs[0].channels = 1;
    m->inputs[0].setVoltage(4.f);
    out.channels = 1;
    out.setVoltage(3.f);
    APP->engine->bypassModule(m, true);
    assert(m->isBypassed());
    m->processBypass({48000, 1.f / 48000, a.frame});
    assert(out.getVoltage() == 0.f);
    APP->engine->bypassModule(m, false);
    assert(!m->isBypassed());
    APP->engine->removeModule(m);
    a.rate = 0; // Reissue rate after SDK insertion. Reference history stayed frozen.
    a.block(48000, 3, true);
    std::cout << "Parameter restore and silent bypass with exact resume verified\n";
}

// Record the real widget tree after Rack applies each control change. Confirm
// the exact SVG cache entries so the proof cannot silently use other artwork.
void inspect(plugin::Model* model, std::ostream& log) {
    const auto assetFor = [model](std::string name) {
        auto svg = window::Svg::load(asset::plugin(model->plugin, "res/" + name + ".svg"));
        assert(svg && svg->getNumPaths() > 0);
        return svg;
    };
    const auto box = [&log](math::Rect b) {
        log << '\t' << b.pos.x << '\t' << b.pos.y << '\t' << b.size.x << '\t' << b.size.y;
    };
    std::unique_ptr<app::ModuleWidget> preview(model->createModuleWidget(nullptr));
    auto* m = model->createModule();
    APP->engine->addModule(m);
    std::unique_ptr<app::ModuleWidget> w(model->createModuleWidget(m));
    assert(w->getParams().size() == 4 && w->getInputs().size() == 3 && w->getOutputs().size() == 1);
    auto* panel = dynamic_cast<app::SvgPanel*>(w->getPanel());
    assert(panel && panel->svg == assetFor("fold"));
    assert(w->box.size.x == 90 && w->box.size.y == 380);
    assert(preview->box.size.equals(w->box.size));
    log.precision(9);
    log << "panel";
    box(panel->sw->box);
    log << '\n';
    // Read the shapes after Rack's SVG parser has resolved group transforms.
    for (auto* s = panel->svg->handle->shapes; s; s = s->next) {
        if (!s->id[0]) continue;
        assert(s->fill.type == NSVG_PAINT_COLOR && s->opacity == 1);
        log << "ink\t" << s->id << '\t' << s->fill.color;
        for (float edge : s->bounds) log << '\t' << edge;
        log << '\n';
    }
    for (int i = 0; i < 4; ++i) {
        auto* q = m->paramQuantities[i];
        auto* param = w->getParam(i);
        assert(param && param->module == m && !q->snapEnabled && !q->smoothEnabled);
        auto* port = dynamic_cast<app::SvgPort*>(i == 3 ? w->getOutput(0) : w->getInput(i));
        assert(port && port->module == m && port->sw->svg == assetFor(i == 3 ? "out" : "in"));
        log << "jack\t" << i;
        box(port->box);
        log << '\t' << port->getPortInfo()->name << '\n';
        log << "control\t" << i;
        box(param->box);
        log << '\t' << q->name << '\t' << q->minValue << '\t' << q->maxValue << '\t' << q->defaultValue << '\n';
        for (float value : {q->defaultValue, q->minValue, q->maxValue}) {
            m->params[i].setValue(value);
            param->onChange({});
            log << "pose\t" << i << '\t' << value;
            if (i == 0 || i == 3) {
                auto* slider = dynamic_cast<app::SvgSlider*>(param);
                assert(slider && slider->background->svg == assetFor("track"));
                assert(slider->handle->svg == assetFor("cap"));
                box(slider->handle->box);
            } else {
                auto* dial = dynamic_cast<app::SvgKnob*>(param);
                assert(dial && dial->sw->svg == assetFor(i == 1 ? "depth" : "bias"));
                for (float x : dial->tw->transform) log << '\t' << x;
            }
            log << '\n';
        }
    }
}

int main(int argc, char** argv) {
    assert(argc == 3 && APP_VERSION == "2.6.6");
    Context context;
    contextSet(&context);
    context.engine = new engine::Engine;
    context.event = new widget::EventState;
    context.scene = new app::Scene;
    plugin::Plugin p;
    p.path = argv[1];
    json_t* root = json_load_file((p.path + "/plugin.json").c_str(), 0, nullptr);
    assert(root);
    p.fromJson(root);
    void* so = dlopen((p.path + "/plugin.so").c_str(), RTLD_NOW | RTLD_LOCAL);
    if (!so) throw std::runtime_error(dlerror());
    auto init = reinterpret_cast<void (*)(plugin::Plugin*)>(dlsym(so, "init"));
    assert(init);
    init(&p);
    p.modulesFromJson(json_object_get(root, "modules"));
    json_decref(root);
    auto* model = p.getModel("tzdm-fold");
    assert(p.models.size() == 1 && model && model->getFullName() == "tzdm FOLD" && p.slug == "tzdm");
    std::cout << "SDK libRack " << APP_VERSION << " registered " << model->getFullName() << '\n';
    trace(model);
    stateAndBypass(model);
    std::ofstream log(argv[2]);
    inspect(model, log);
    log.close();
    assert(log.good());
    p.models.clear();
    delete model;
    dlclose(so);
}
