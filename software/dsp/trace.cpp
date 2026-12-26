#include "processors.hpp"

using namespace tzdm::dsp;
static Fold folder;
static Osc reference;

extern "C" double fold(unsigned rate, unsigned frame, double input, const double* waves) {
    if (!frame) {
        folder = Fold(rate);
        reference = Osc(rate);
    }
    const auto expected = reference.process({220});
    if (expected.sin != waves[0] || expected.tri != waves[1] ||
        expected.saw != waves[2] || expected.pul != waves[3]) __builtin_trap();
    return folder.process({0.45}, {{true, input}, {}, {}}).out;
}

#ifndef __wasm__
#include <cstdio>
#include <cstdlib>
extern "C" double* trace(unsigned, unsigned, unsigned, double);
int main(int argc, char** argv) {
    if (argc != 3) return 1;
    const unsigned rate = std::atoi(argv[1]);
    const double fall = std::atof(argv[2]);
    constexpr unsigned blocks[] = {1, 16, 64, 128, 192, 257, 512, 2048, 4099};
    const unsigned frames = rate * 2 / 5;
    for (unsigned block : blocks) {
        for (unsigned i = 0; i < frames; i += block) {
            const unsigned n = frames - i < block ? frames - i : block;
            if (std::fwrite(trace(rate, i, n, fall), 8 * sizeof(double), n, stdout) != n) return 1;
        }
    }
}
#endif
