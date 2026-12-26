// Direct kernel reference for the two-channel 4ms headless simulator.
#include "../../dsp/processors.hpp"
#include <cstdio>
#include <cstdlib>

int main(int argc, char** argv) {
    if (argc != 2) return 1;
    const int cv = std::atoi(argv[1]);
    tzdm::dsp::Fold kernel;
    // 4ms balance_modules.hh runs each new instance 512 + 32 times before playback.
    for (int i = 0; i < 544; ++i) kernel.process({0.75, -0.5, 0.25, 0.875}, {});
    float pair[2];
    while (std::fread(pair, sizeof pair, 1, stdin)) {
        const float sample = kernel.process({0.75, -0.5, 0.25, 0.875},
            {{true, pair[0]}, {cv == 1, pair[1]}, {cv == 2, pair[1]}}).out;
        if (!std::fwrite(&sample, sizeof sample, 1, stdout)) return 2;
    }
}
