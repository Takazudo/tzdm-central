#include "processors.hpp"
#ifndef __wasm__
#include <cstdio>
#endif

using namespace tzdm::dsp;

namespace {
#define CHECK(condition) do { if (!(condition)) return __LINE__; } while (false)
bool near(double actual, double expected, double tolerance = 1e-8) {
    return actual >= expected - tolerance && actual <= expected + tolerance;
}

constexpr int rates[] = {24000, 36000, 44100, 48000, 96000};

int oscillator() {
    for (int rate : rates) {
        Osc osc(rate);
        double previous = -5;
        int crossings = 0;
        for (int n = 0; n < rate; ++n) {
            const auto v = osc.process({220});
            const double phase = double(n * 220 % rate) / rate;
            const double tri = phase < 0.5 ? 20 * phase - 5 : 15 - 20 * phase;
            CHECK(near(v.tri, tri));
            CHECK(near(v.sin, 0, 5) && near(v.saw, 0, 5) && near(v.pul, 0, 5));
            if (previous < 0 && v.sin >= 0) ++crossings;
            previous = v.sin;
            const double step = 220.0 / rate;
            if (phase > step && phase < 1 - step) {
                CHECK(near(v.saw, 10 * phase - 5));
                if (!near(phase, 0.5, step))
                    CHECK(near(v.pul, phase < 0.5 ? 5 : -5));
            }
        }
        CHECK(crossings == 220);
    }

    Osc osc(44000);
    auto v = osc.process({220});
    CHECK(near(v.tri, -5) && near(v.sin, -5) && v.saw == 0 && v.pul == 0);
    for (int n = 1; n < 50; ++n) osc.process({220});
    osc.setSampleRate(88000);
    v = osc.process({220});
    CHECK(near(v.sin, 0) && near(v.tri, 0) && near(v.saw, -2.5) && v.pul == 5);
    for (int n = 1; n < 100; ++n) osc.process({220});
    v = osc.process({220});
    CHECK(near(v.sin, 5) && near(v.tri, 5) && near(v.saw, 0) && near(v.pul, 0));
    osc.process({440});
    CHECK(near(osc.process({440}).tri, 4.90, 0.001)); // slewed pitch, no phase jump
    return 0;
}

int envelope() {
    for (int rate : rates) {
        for (int slow = 0; slow <= 1; ++slow) {
            const int up = slow ? rate * 3 : rate / 100;
            const int down = slow ? rate / 100 : rate * 3;
            const Ar::Controls times{double(up) / rate, double(down) / rate};
            Ar ar(rate);
            for (int n = 0; n < up; ++n)
                CHECK(near(ar.process(times).env, 8.0 * n / up));
            for (int n = 0; n < down; ++n)
                CHECK(near(ar.process(times).env, 8 - 8.0 * n / down));
            CHECK(ar.process(times).env == 0);
            CHECK(ar.process(times).env > 0);
        }
    }

    Ar ar(24000);
    for (int n = 0; n < 120; ++n) ar.process({0.01, 0.02});
    ar.setSampleRate(48000);
    CHECK(near(ar.process({0.01, 0.02}).env, 4));
    for (int n = 1; n < 240; ++n) ar.process({0.01, 0.02});
    CHECK(ar.process({0.01, 0.02}).env == 8);
    const auto previous = ar.process({0.01, 3}).env;
    const double delta = previous - ar.process({0.01, 3}).env;
    CHECK(delta > 0.004 && delta < 0.008); // smoothed fall time, still descending
    return 0;
}

// At 48 kHz the first level step to unity is 1/193 and the DC state is zero.
double first(Fold::Controls knobs, Fold::Inputs inputs) {
    Fold fold(48000);
    return fold.process(knobs, inputs).out * 193 / 2.5;
}

int folder() {
    const Input one{true, 1}, half{true, 2.5}, full{true, 5}, stale{false, 9};
    CHECK(near(first({0, 1, 0, 1}, {one, full, {}}), 1));
    CHECK(near(first({0.75, -1, 0, 1}, {one, half, {}}), 0.25));
    CHECK(near(first({0.75, 0, 0, 1}, {one, {}, full}), -0.75));
    CHECK(near(first({0.75, 0, 1, 1}, {one, {}, {}}), -0.75));
    CHECK(near(first({0.25, 0, 0, 1}, {one, full, {}}), 0.25));
    CHECK(near(first({0.25, 1, 0, 1}, {one, half, half}), 0.25));
    CHECK(near(first({0.25, -1, 0, 1}, {one, {true, -2.5}, half}), 0.25));
    CHECK(near(first({0.75, -1, 0, 1}, {one, stale, half}), 0.25));
    CHECK(near(first({0.75, 1, 0, 1}, {one, stale, half}), 0.25));
    CHECK(near(first({0.75, 1, 0, 1}, {one, stale, stale}), 0.75));
    CHECK(near(first({1, 0, 0, 1}, {{true, -3}, {}, {}}), 1));
    CHECK(near(first({1, 0, 0, 1}, {{true, 3}, {}, {}}), -1));
    CHECK(first({1, 1, 1, 1}, {stale, full, half}) == 0);
    CHECK(first({1, 1, 1, 1}, {{true, 0}, full, half}) == 0);
    CHECK(first({1, 1, 1, 0}, {one, full, half}) == 0);

    Fold drive, mute, unplug, constant, slider;
    const Fold::Controls loud{1, -1, 0, 1};
    for (int n = 0; n < 4800; ++n) {
        const Fold::Inputs signal{one, {}, {}};
        drive.process(loud, signal);
        slider.process(loud, signal);
        mute.process(loud, signal);
        unplug.process(loud, signal);
        constant.process(loud, signal);
    }
    drive.setSampleRate(24000);
    CHECK(near(drive.process(loud, {one, {}, {}}).out, 0.915, 0.002));
    const double fading = mute.process({1, -1, 0, 0}, {one, {}, {}}).out;
    CHECK(fading > 0.90 && fading < 0.915);
    const Fold::Controls off{0, 0, 0, 1};
    CHECK(near(slider.process(off, {one, {}, {}}).out, 0.902, 0.002)); // drive slews
    for (int n = 0; n < 3 * 48000; ++n) {
        const Input changing{true, n % 2 ? 5.0 : -5.0};
        const double noDrive = drive.process(loud, {changing, full, changing}).out;
        const double zero = slider.process(off, {changing, {}, changing}).out;
        const double muted = mute.process({1, -1, 0, 0}, {changing, {}, {}}).out;
        const double disconnected = unplug.process(loud, {stale, {}, changing}).out;
        const double dc = constant.process(loud, {one, {}, {}}).out;
        if (n > 140000) CHECK(noDrive == 0 && zero == 0 && muted == 0 && disconnected == 0 && dc == 0);
    }
    return 0;
}

int bounds() {
    const double bad[] = {__builtin_nan(""), __builtin_inf(), -__builtin_inf(), DBL_MAX, -DBL_MAX, 0};
    for (double x : bad) {
        Osc osc(x);
        Ar ar(x);
        Fold fold(x);
        for (int n = 0; n < 4096; ++n) {
            const auto v = osc.process({x});
            const double env = ar.process({x, -x}).env;
            const double out = fold.process({1, 1, x, 1}, {{true, x}, {true, -x}, {true, x}}).out;
            CHECK(near(v.tri, 0, 5) && near(v.sin, 0, 5) && near(v.saw, 0, 5) && near(v.pul, 0, 5));
            CHECK(env >= 0 && env <= 8 && near(out, 0, 10));
        }
    }
    return 0;
}

// Independent stimuli for the six output jacks. No cables or monitor.
struct Probes {
    Osc osc;
    Ar ar;
    Fold fold;

    explicit Probes(int rate) : osc(rate), ar(rate), fold(rate) {}

    void reset() {
        osc.reset();
        ar.reset();
        fold.reset();
    }

    void sample(int n, bool second, double* out) {
        const bool changed = n >= 600;
        const auto wave = osc.process({second ? 83.0 : (changed ? 440.0 : 220.0)});
        out[0] = wave.sin;
        out[1] = wave.tri;
        out[2] = wave.saw;
        out[3] = wave.pul;
        out[4] = ar.process(second ? Ar::Controls{0.17, 0.07} : Ar::Controls{0.01, 0.024}).env;
        const Fold::Controls knobs = second ? Fold::Controls{0.8, -0.7, 0.3, 1} :
            (changed ? Fold::Controls{0.5, 1, -0.9, 0.5} : Fold::Controls{});
        out[5] = fold.process(knobs, {{true, (n % 83 - 41) / 4.0},
            {n % 7 != 0, (n % 31 - 15) / 2.0}, {true, (n % 23 - 11) / 2.0}}).out;
    }
};

constexpr int frames = 4096;
double reference[2][frames][6]; // test storage only

int compare(Probes& probes, int n, bool second) {
    double actual[6];
    probes.sample(n, second, actual);
    for (int i = 0; i < 6; ++i) CHECK(actual[i] == reference[second][n][i]);
    return 0;
}
} // namespace

extern "C" int checks() {
    if (const int line = oscillator()) return line;
    if (const int line = envelope()) return line;
    if (const int line = folder()) return line;
    return bounds();
}

extern "C" int isolation(int rate) {
    for (int i = 0; i < 2; ++i) {
        Probes solo(rate);
        for (int n = 0; n < frames; ++n) solo.sample(n, i, reference[i][n]);
    }
    Probes a(rate);
    {
        Probes b(rate);
        for (int n = 0; n < frames / 2; ++n) {
            CHECK(compare(a, n, false) == 0);
            CHECK(compare(b, n, true) == 0);
        }
    }
    for (int n = frames / 2; n < frames; ++n) CHECK(compare(a, n, false) == 0);
    a.reset();
    for (int n = 0; n < frames; ++n) CHECK(compare(a, n, false) == 0);
    return 0;
}

extern "C" double* samples() { return &reference[0][0][0]; }
extern "C" int sampleCount() { return sizeof(reference) / sizeof(double); }

#ifndef __wasm__
int main() {
    if (const int line = checks()) {
        std::fprintf(stderr, "Native check failed at test.cpp:%d\n", line);
        return 1;
    }
    for (int rate : rates) {
        if (const int line = isolation(rate)) {
            std::fprintf(stderr, "Isolation failed at test.cpp:%d (%d Hz)\n", line, rate);
            return 1;
        }
        if (std::fwrite(reference, sizeof(reference), 1, stdout) != 1) return 1;
    }
}
#endif
