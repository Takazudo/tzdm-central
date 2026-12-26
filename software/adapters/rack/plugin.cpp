#include <rack.hpp>
#include "../../dsp/processors.hpp"

namespace {
using namespace rack;
using Kernel = tzdm::dsp::Fold;
Plugin* pluginInstance;

struct Fold : Module {
    // host-map.json. Trailing nulls (4, 3, 1) stay vacant.
    enum ParamId { FOLD = 0, DEPTH = 1, BIAS = 2, LEVEL = 3 };
    enum InputId { IN = 0, FOLD_CV = 1, BIAS_CV = 2 };
    enum OutputId { OUT = 0 };

    Kernel kernel;

    Fold() {
        config(4, 3, 1);
        const auto control = [this](ParamId id, auto range, const char* label) {
            configParam(id, range.min, range.max, range.initial, label);
        };
        control(FOLD, Kernel::fold, "FOLD");
        control(DEPTH, Kernel::depth, "CV DEPTH");
        control(BIAS, Kernel::bias, "BIAS");
        control(LEVEL, Kernel::level, "LEVEL");
        configInput(IN, "IN");
        configInput(FOLD_CV, "FOLD CV");
        configInput(BIAS_CV, "BIAS CV");
        configOutput(OUT, "OUT");
    }

    void onReset(const ResetEvent& e) override {
        Module::onReset(e);
        kernel.reset();
    }

#ifdef METAMODULE
    // The 4ms empty-state loader calls this overload directly, without a ResetEvent.
    void onReset() override {
        kernel.reset();
    }
#endif

    // Rack sends this on insertion as well as on rate changes.
    void onSampleRateChange(const SampleRateChangeEvent& e) override {
        kernel.setSampleRate(e.sampleRate);
    }

    tzdm::dsp::Input read(InputId id) {
        return {inputs[id].isConnected(), inputs[id].getVoltage(0)};
    }

    void process(const ProcessArgs&) override {
        const auto sample = kernel.process(
            {params[FOLD].getValue(), params[DEPTH].getValue(),
             params[BIAS].getValue(), params[LEVEL].getValue()},
            {read(IN), read(FOLD_CV), read(BIAS_CV)});
        outputs[OUT].setChannels(1);
        outputs[OUT].setVoltage(static_cast<float>(sample.out));
    }
};

std::shared_ptr<window::Svg> art(const char* file) {
    return window::Svg::load(asset::plugin(pluginInstance, std::string("res/") + file));
}

struct Fader : app::SvgSlider {
    Fader() {
        smooth = false; // Only the kernel smooths controls.
        setBackgroundSvg(art("track.svg"));
        setHandleSvg(art("cap.svg"));
        const Vec travel = mm2px(Vec(0, 15));
        setHandlePosCentered(box.size.div(2).plus(travel), box.size.div(2).minus(travel));
    }
};

struct Dial : app::SvgKnob {
    explicit Dial(const char* file) {
        smooth = false;
        minAngle = -0.75f * M_PI;
        maxAngle = 0.75f * M_PI;
        setSvg(art(file));
        shadow->hide();
    }
};
struct Depth : Dial { Depth() : Dial("depth.svg") {} };
struct Bias : Dial { Bias() : Dial("bias.svg") {} };

struct Jack : app::SvgPort {
    explicit Jack(const char* file) {
        setSvg(art(file));
        shadow->hide();
    }
};
struct In : Jack { In() : Jack("in.svg") {} };
struct Out : Jack { Out() : Jack("out.svg") {} };

struct FoldWidget : ModuleWidget {
    explicit FoldWidget(Fold* module) {
        setModule(module);
        setPanel(art("fold.svg"));
        // Front-view centres in mm on the 30 mm drawing, centred at 6 HP.
        const auto at = [](float x, float y) { return mm2px(Vec(x + 0.24f, y)); };
        addParam(createParamCentered<Fader>(at(6.6, 32.15), module, Fold::FOLD));
        addParam(createParamCentered<Depth>(at(23.4, 64.5), module, Fold::DEPTH));
        addParam(createParamCentered<Bias>(at(23.4, 80.5), module, Fold::BIAS));
        addParam(createParamCentered<Fader>(at(23.4, 32.15), module, Fold::LEVEL));
        addInput(createInputCentered<In>(at(6.6, 96.5), module, Fold::IN));
        addInput(createInputCentered<In>(at(6.6, 64.5), module, Fold::FOLD_CV));
        addInput(createInputCentered<In>(at(6.6, 80.5), module, Fold::BIAS_CV));
        addOutput(createOutputCentered<Out>(at(23.4, 99.7), module, Fold::OUT));
    }
};
} // namespace

void init(rack::Plugin* plugin) {
    pluginInstance = plugin;
    plugin->addModel(rack::createModel<Fold, FoldWidget>("tzdm-fold"));
}
