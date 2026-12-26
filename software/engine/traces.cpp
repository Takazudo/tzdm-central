// Native test driver. Cross-check every frame against a direct, fixed test
// circuit built from the kernels, independent of the graph and its event queue.
#include "engine.h"
#include "../dsp/processors.hpp"
#include <cstdio>
#include <cstdlib>

using namespace tzdm::dsp;

#define CHECK(condition) do { if (!(condition)) { \
    std::fprintf(stderr, "Failed at traces.cpp:%d, frame %d\n", __LINE__, n); return 1; \
} } while (false)

int main(int argc, char** argv) {
    int n = 0;
    CHECK(argc == 5);
    const int rate = std::atoi(argv[1]), block = std::atoi(argv[2]);
    const int wave = std::atoi(argv[3]), route = std::atoi(argv[4]);
    const bool events = route == 3;
    const int frames = events ? 4099 : rate;
    CHECK(rate > 0 && block > 0 && block <= TZDM_FRAMES && wave >= 0 && wave < 4);
    tzdm_engine* e = tzdm_create(rate);
    CHECK(e);
    tzdm_plan plan{1, 1, 3, 9, {
        {"source", TZDM_OSC, {}, {110}},
        {"motion", TZDM_AR, {}, {0.18, 0.76}},
        {"tone", TZDM_FOLD, {}, {0.28, 0.38, 0, 0.68}}
    }};
    CHECK(tzdm_connect(&plan, 0, wave, 2, 0) == TZDM_OK);
    if (route & 1) CHECK(tzdm_connect(&plan, 1, 0, 2, 1) == TZDM_OK);
    if (route & 2) CHECK(tzdm_connect(&plan, 1, 0, 2, 2) == TZDM_OK);
    CHECK(tzdm_stage(e, &plan) == TZDM_OK);
    if (events) {
        CHECK(tzdm_set(e, 1, 2048, 2, 1, -0.5) == TZDM_OK);
        CHECK(tzdm_set(e, 1, 257, 2, 2, 0.5) == TZDM_OK);
        CHECK(tzdm_set(e, 1, 127, 1, 0, 0.01) == TZDM_OK);
        CHECK(tzdm_set(e, 1, 128, 0, 0, 200) == TZDM_OK);
        CHECK(tzdm_set(e, 1, 0, 0, 0, 220) == TZDM_OK);
        CHECK(tzdm_release(e, 1, 4097) == TZDM_OK);
    }
    Osc osc(rate);
    Ar ar(rate);
    Fold fold(rate);
    double previousAudio = 0, previousEnv = 0;
    while (n < frames) {
        const int length = frames - n < block ? frames - n : block;
        CHECK(tzdm_render(e, length) == TZDM_OK);
        double pairs[TZDM_FRAMES][2];
        for (int i = 0; i < length; ++i, ++n) {
            const auto out = osc.process({events ? (n < 128 ? 220. : 200.) : 110.});
            const double env = ar.process({events && n >= 127 ? 0.01 : 0.18, 0.76}).env;
            const double expected = fold.process(
                {0.28, events && n >= 2048 ? -0.5 : 0.38, events && n >= 257 ? 0.5 : 0., 0.68},
                {{true, previousAudio}, {bool(route & 1), previousEnv}, {bool(route & 2), previousEnv}}).out;
            const double outputs[] = {out.sin, out.tri, out.saw, out.pul};
            previousAudio = outputs[wave];
            previousEnv = env;
            CHECK(tzdm_volts(e)[i] == expected);
            CHECK(tzdm_monitor(e)[i] == (events && n >= 4097 ? 0.f : float(expected * 0.04)));
            if (events && n == 4096) CHECK(tzdm_monitor(e)[i] != 0);
            pairs[i][0] = tzdm_volts(e)[i];
            pairs[i][1] = tzdm_monitor(e)[i];
        }
        CHECK(std::fwrite(pairs, sizeof(pairs[0]), length, stdout) == size_t(length));
    }
    tzdm_destroy(e);
}
