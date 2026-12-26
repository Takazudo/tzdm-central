// Use the simulator's real registry, module wrapper and state loader.
#include "CoreModules/moduleFactory.hh"
#include "load_internal_plugins.hh"
#include "plugin/Plugin.hpp"
#include "ext_plugin_builtin.hh"
#include <cstdio>
#include <list>
#include <string_view>

extern "C" int __real_main(int, char**);

extern "C" int __wrap_main(int argc, char** argv) {
    if (argc != 2 || std::string_view(argv[1]) != "--tzdm-reset-test")
        return __real_main(argc, argv);

    using namespace MetaModule;
    std::list<rack::plugin::Plugin> plugins;
    load_internal_plugins(plugins);
    load_ext_builtin_plugins(plugins);
    auto used = ModuleFactory::create("tzdm:tzdm-fold");
    auto fresh = ModuleFactory::create("tzdm:tzdm-fold");
    if (!used || !fresh) return 1;
    for (auto* module : {used.get(), fresh.get()}) {
        module->set_samplerate(48000);
        module->mark_output_patched(0);
        module->set_param(0, .75f);
        module->set_param(1, .25f);
        module->set_param(2, .625f);
        module->set_param(3, .875f);
    }
    used->mark_input_patched(0);
    used->set_input(0, 1.f);
    for (int i = 0; i < 1024; ++i) used->update();
    used->mark_all_inputs_unpatched();
    used->update();
    const float tail = used->get_output(0);
    if (!(tail < -.01f)) return 2;
    used->load_state("");
    for (int i = 0; i < 4096; ++i) {
        for (auto* module : {used.get(), fresh.get()}) {
            if (i == 32) module->mark_input_patched(0);
            if (i >= 32) module->set_input(0, ((i * 17) % 257 - 128) / 16.f);
            module->update();
        }
        const float actual = used->get_output(0);
        if (i == 0) std::printf("Disconnected before %g V, after empty state %g V\n", tail, actual);
        if (actual != fresh->get_output(0) || (i < 32 && actual != 0.f)) return 3;
        if (i == 32 && actual == 0.f) return 4;
    }
    std::puts("Empty state: 32 silent and 4064 reconnected samples match a fresh instance");
    return 0;
}
