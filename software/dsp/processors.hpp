#pragma once

#include <float.h>

namespace tzdm::dsp {

namespace detail {
inline double magnitude(double x) noexcept { return x < 0 ? -x : x; }

struct Range {
    double min, max, initial;

    double clamp(double x) const noexcept {
        if (!(x >= -DBL_MAX && x <= DBL_MAX)) return initial;
        return x < min ? min : (x > max ? max : x);
    }
};

// Snap the last fraction to the target so a muted control reaches exact zero.
inline double approach(double value, double target, double coefficient) noexcept {
    const double delta = target - value;
    return coefficient == 1 || magnitude(delta) < 1e-12 ? target : value + coefficient * delta;
}

struct Timing {
    double rate, slew;

    explicit Timing(double sampleRate) noexcept
        : rate(Range{8000, 384000, 48000}.clamp(sampleRate)),
          slew(1 / (1 + 0.004 * rate)) {}
};
} // namespace detail

struct Input {
    bool connected = false;
    double volts = 0;

    double read() const noexcept {
        return connected ? detail::Range{-12, 12, 0}.clamp(volts) : 0;
    }
};

class Osc {
public:
    static constexpr detail::Range hz{55, 440, 110};
    struct Controls { double hz = Osc::hz.initial; };
    struct Outputs { double sin, tri, saw, pul; };

    explicit Osc(double sampleRate = 48000) noexcept : timing_(sampleRate) {}
    void setSampleRate(double rate) noexcept { timing_ = detail::Timing(rate); }
    void reset() noexcept { phase_ = pitch_ = 0; }

    Outputs process(Controls controls) noexcept {
        const double target = hz.clamp(controls.hz);
        pitch_ = pitch_ == 0 ? target : detail::approach(pitch_, target, timing_.slew);
        const double step = pitch_ / timing_.rate;
        const double p = phase_;
        phase_ += step;
        if (phase_ >= 1) phase_ -= 1;

        const double triangle = 1 - 4 * detail::magnitude(p - 0.5);
        const double edge = blep(p, step);
        const double opposite = p < 0.5 ? p + 0.5 : p - 0.5;
        const double pulse = (p < 0.5 ? 1 : -1) + edge - blep(opposite, step);
        return {5 * sine(triangle), 5 * triangle, 5 * (2 * p - 1 - edge), 5 * pulse};
    }

private:
    // Taylor expansion on [-pi/2, pi/2]. No libm import on freestanding targets.
    static double sine(double triangle) noexcept {
        const double x = triangle * 1.5707963267948966;
        const double u = x * x;
        double p = -1.0 / 1307674368000; // -1/15!
        p = 1.0 / 6227020800 + u * p;
        p = -1.0 / 39916800 + u * p;
        p = 1.0 / 362880 + u * p;
        p = -1.0 / 5040 + u * p;
        p = 1.0 / 120 + u * p;
        p = -1.0 / 6 + u * p;
        return x * (1 + u * p);
    }

    // Two-sample polynomial correction around each wrap or pulse edge.
    static double blep(double phase, double step) noexcept {
        if (phase < step) {
            const double t = 1 - phase / step;
            return -t * t;
        }
        if (phase > 1 - step) {
            const double t = 1 - (1 - phase) / step;
            return t * t;
        }
        return 0;
    }

    detail::Timing timing_;
    double phase_ = 0, pitch_ = 0;
};

class Ar {
public:
    static constexpr detail::Range rise{0.01, 3, 0.18}, fall{0.01, 3, 0.76};
    struct Controls { double rise = Ar::rise.initial, fall = Ar::fall.initial; };
    struct Outputs { double env; };

    explicit Ar(double sampleRate = 48000) noexcept : timing_(sampleRate) {}
    void setSampleRate(double rate) noexcept { timing_ = detail::Timing(rate); }
    void reset() noexcept {
        times_ = {};
        env_ = 0;
        rising_ = fresh_ = true;
    }

    Outputs process(Controls controls) noexcept {
        const double coefficient = fresh_ ? 1 : timing_.slew;
        fresh_ = false;
        times_.rise = detail::approach(times_.rise, rise.clamp(controls.rise), coefficient);
        times_.fall = detail::approach(times_.fall, fall.clamp(controls.fall), coefficient);
        const Outputs output{env_};
        const double seconds = rising_ ? times_.rise : times_.fall;
        env_ += (rising_ ? 8 : -8) / (seconds * timing_.rate);
        // A rounding residual must not add a sample to an integral-length ramp.
        if (env_ >= 8 - 1e-9) {
            env_ = 8;
            rising_ = false;
        } else if (env_ <= 1e-9) {
            env_ = 0;
            rising_ = true;
        }
        return output;
    }

private:
    detail::Timing timing_;
    Controls times_{};
    double env_ = 0;
    bool rising_ = true, fresh_ = true;
};

class Fold {
public:
    static constexpr detail::Range fold{0, 1, 0.28}, depth{-1, 1, 0.38};
    static constexpr detail::Range bias{-1, 1, 0}, level{0, 1, 0.68};
    struct Controls {
        double fold = Fold::fold.initial, depth = Fold::depth.initial;
        double bias = Fold::bias.initial, level = Fold::level.initial;
    };
    struct Inputs { Input in, foldCv, biasCv; };
    struct Outputs { double out; };

    explicit Fold(double sampleRate = 48000) noexcept : timing_(sampleRate) {}
    void setSampleRate(double rate) noexcept { timing_ = detail::Timing(rate); }
    void reset() noexcept {
        dc_ = 0;
        knobs_ = {0, 0, 0, 0};
        fresh_ = true;
    }

    Outputs process(Controls controls, Inputs inputs) noexcept {
        const double coefficient = fresh_ ? 1 : timing_.slew;
        fresh_ = false;
        knobs_.fold = detail::approach(knobs_.fold, fold.clamp(controls.fold), coefficient);
        knobs_.depth = detail::approach(knobs_.depth, depth.clamp(controls.depth), coefficient);
        knobs_.bias = detail::approach(knobs_.bias, bias.clamp(controls.bias), coefficient);
        knobs_.level = detail::approach(knobs_.level, level.clamp(controls.level), timing_.slew);

        const double drive = fold.clamp(knobs_.fold + knobs_.depth * inputs.foldCv.read() / 5);
        const double offset = bias.clamp(knobs_.bias + inputs.biasCv.read() / 5);
        const double signal = drive * inputs.in.read();
        // Subtract the operating point. BIAS CV alone cannot excite the folder.
        const double shaped = signal == 0 ? 0 : reflect(signal + offset) - offset;
        const double ac = shaped - dc_;
        constexpr double corner = 10.053096491487338; // 2*pi*1.6 Hz, audio output only
        dc_ = detail::approach(dc_, shaped, corner / (timing_.rate + corner));
        return {2.5 * knobs_.level * ac};
    }

private:
    static double reflect(double x) noexcept {
        // Fold [-13,13] into a triangle of period four. Positive dividend for truncation.
        const double shifted = x + 13;
        const double period = shifted - 4 * static_cast<int>(shifted / 4);
        return 1 - detail::magnitude(period - 2);
    }

    detail::Timing timing_;
    Controls knobs_{0, 0, 0, 0};
    double dc_ = 0;
    bool fresh_ = true;
};

} // namespace tzdm::dsp
