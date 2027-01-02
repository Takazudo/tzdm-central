// Registry codes 4–8, then the receiver revisions 13–16 of ../engine/wide.h.
// Codes 1–3 remain in processors.hpp.
const std = @import("std");

fn limit(x: f64, lo: f64, hi: f64, fallback: f64) f64 {
    return if (std.math.isFinite(x)) std.math.clamp(x, lo, hi) else fallback;
}

pub const Input = struct {
    connected: bool = false,
    volts: f64 = 0,

    pub fn read(self: Input) f64 {
        return if (self.connected) limit(self.volts, -12, 12, 0) else 0;
    }
};

pub const Timing = struct {
    rate: f64,
    slew: f64,

    pub fn init(rate: f64) Timing {
        const hz = limit(rate, 8000, 384000, 48000);
        return .{ .rate = hz, .slew = 1 / (1 + 0.004 * hz) };
    }
};

fn smooth(current: f64, target: f64, coefficient: f64) f64 {
    const delta = target - current;
    return if (coefficient == 1 or @abs(delta) < 1e-12) target else current + coefficient * delta;
}

// Bounded octave arguments (-12..22). Exact integer octaves, polynomial
// for exp on [-ln(2)/2, ln(2)/2]. No target math library.
fn ratio(octaves: f64) f64 {
    const whole = @floor(octaves + 0.5);
    const scale: f64 = @bitCast(@as(u64, @intFromFloat(1023 + whole)) << 52);
    const x = (octaves - whole) * std.math.ln2;
    var p: f64 = 1;
    inline for (0..10) |i| p = 1 + x * p / (10 - i);
    return scale * p;
}

fn sine(x: f64) f64 {
    var p: f64 = -1.0 / 1307674368000.0;
    const u = x * x;
    p = 1.0 / 6227020800.0 + u * p;
    p = -1.0 / 39916800.0 + u * p;
    p = 1.0 / 362880.0 + u * p;
    p = -1.0 / 5040.0 + u * p;
    p = 1.0 / 120.0 + u * p;
    p = -1.0 / 6.0 + u * p;
    return x * (1 + u * p);
}

fn blep(phase: f64, step: f64) f64 {
    if (phase < step) {
        const t = 1 - phase / step;
        return -t * t;
    }
    if (phase > 1 - step) {
        const t = 1 - (1 - phase) / step;
        return t * t;
    }
    return 0;
}

pub const Osc2 = struct {
    phase: f64 = 0,
    tune: f64 = 0,

    // pitch is input slot 1. Return SIN, TRI, SAW, PUL at one phase.
    pub fn process(self: *Osc2, time: Timing, hz: f64, pitch: Input) [4]f64 {
        self.tune = smooth(self.tune, limit(hz, 55, 440, 110), if (self.tune == 0) 1 else time.slew);
        const step = @min(self.tune * ratio(pitch.read()), 0.45 * time.rate) / time.rate;
        const p = self.phase;
        self.phase += step;
        if (self.phase >= 1) self.phase -= 1;
        const tri = 1 - 4 * @abs(p - 0.5);
        const edge = blep(p, step);
        const opposite = if (p < 0.5) p + 0.5 else p - 0.5;
        const pulse = @as(f64, if (p < 0.5) 1 else -1) + edge - blep(opposite, step);
        return .{ 5 * sine(tri * (std.math.pi / 2.0)), 5 * tri, 5 * (2 * p - 1 - edge), 5 * pulse };
    }
};

pub const Ar2 = struct {
    env: f64 = 0,
    high: bool = false,
    rise: f64 = 0,
    fall: f64 = 0,

    // Fixed linear ASR. SIG occupies slot 1, parameter slot 2 is unused.
    pub fn process(self: *Ar2, time: Timing, rise: f64, fall: f64, sig: Input) f64 {
        const k = if (self.rise == 0) 1 else time.slew;
        self.rise = smooth(self.rise, limit(rise, 0.01, 3, 0.18), k);
        self.fall = smooth(self.fall, limit(fall, 0.01, 3, 0.76), k);
        const v = sig.read();
        if (v >= 2) self.high = true;
        if (v <= 1.2) self.high = false;
        const out = self.env;
        self.env += if (self.high) 8 / (self.rise * time.rate) else -8 / (self.fall * time.rate);
        if (self.env >= 8 - 1e-9) self.env = 8;
        if (self.env <= 1e-9) self.env = 0;
        return out;
    }
};

pub fn bMult(a: Input, b: Input) [6]f64 {
    const av = std.math.clamp(a.read(), -10, 10);
    const bv = if (b.connected) std.math.clamp(b.read(), -10, 10) else av;
    return .{ av, av, av, bv, bv, bv };
}

// Trapezoidal SVF with prewarped cutoff and damping 2..0.25. x is half the
// cutoff angle per sample.
fn svf(band: *f64, low: *f64, x: f64, res: f64, v: f64) f64 {
    const g = sine(x) / sine(std.math.pi / 2.0 - x);
    const damping = 2 - 1.75 * res;
    const bp = (band.* + g * (v - low.*)) / (1 + g * (g + damping));
    const lp = low.* + g * bp;
    band.* = limit(2 * bp - band.*, -48, 48, 0);
    low.* = limit(2 * lp - low.*, -48, 48, 0);
    return limit(lp, -12, 12, 0);
}

pub const Vcf = struct {
    pub const Controls = struct { freq: f64 = 0.35, res: f64 = 0.3, depth: f64 = 0.3 };
    knobs: Controls = .{},
    fresh: bool = true,
    band: f64 = 0,
    low: f64 = 0,

    pub fn cutoff(self: Vcf, time: Timing, cv: Input) f64 {
        const octaves = self.knobs.freq * @log2(900.0) + self.knobs.depth * cv.read();
        return std.math.clamp(20 * ratio(octaves), 20, @min(18000, 0.45 * time.rate));
    }

    pub fn process(self: *Vcf, time: Timing, c: Controls, in: Input, cv: Input) f64 {
        const k = if (self.fresh) 1 else time.slew;
        self.fresh = false;
        self.knobs.freq = smooth(self.knobs.freq, limit(c.freq, 0, 1, 0.35), k);
        self.knobs.res = smooth(self.knobs.res, limit(c.res, 0, 1, 0.3), k);
        self.knobs.depth = smooth(self.knobs.depth, limit(c.depth, -1, 1, 0.3), k);

        const x = std.math.pi * self.cutoff(time, cv) / time.rate;
        return svf(&self.band, &self.low, x, self.knobs.res, in.read());
    }
};

pub const Mix4 = struct {
    pub const Controls = struct { level1: f64 = 0, depth: f64 = 0.625, master: f64 = 1 };
    knobs: Controls = .{},
    fresh: bool = true,

    pub fn process(self: *Mix4, time: Timing, c: Controls, in1: Input, cv1: Input) f64 {
        const k = if (self.fresh) 1 else time.slew;
        self.fresh = false;
        self.knobs.level1 = smooth(self.knobs.level1, limit(c.level1, 0, 1, 0), k);
        self.knobs.depth = smooth(self.knobs.depth, limit(c.depth, -1, 1, 0.625), k);
        self.knobs.master = smooth(self.knobs.master, limit(c.master, 0, 1, 1), k);
        const gain = std.math.clamp(self.knobs.level1 + self.knobs.depth * cv1.read() / 5, 0, 1);
        return in1.read() * gain * self.knobs.master;
    }
};

// Receiver revisions. Laws and sources in ../contracts/receivers.md, reference
// in receivers.mjs. CV acts per sample, only the controls are smoothed.
const Gate = struct {
    high: bool = false,

    fn rises(self: *Gate, v: f64, on: f64, off: f64) bool {
        const before = self.high;
        if (v >= on) self.high = true;
        if (v <= off) self.high = false;
        return self.high and !before;
    }
};

fn amount(level: f64, depth: f64, cv: Input) f64 {
    return std.math.clamp(level + depth * cv.read() / 5, 0, 1);
}

fn stage(seconds: f64, cv: Input) f64 {
    return std.math.clamp(seconds * ratio(cv.read()), 0.001, 10);
}

pub const Osc3 = struct {
    pub const Controls = struct { hz: f64 = 110, fm: f64 = 0, pw: f64 = 0.5, pwm: f64 = 0, hard: bool = false };
    pub const Jacks = struct { pitch: Input = .{}, fm: Input = .{}, pwm: Input = .{}, sync: Input = .{} };
    knobs: Controls = .{},
    fresh: bool = true,
    phase: f64 = 0,
    gate: Gate = .{},

    pub fn process(self: *Osc3, time: Timing, c: Controls, in: Jacks) [4]f64 {
        const k = if (self.fresh) 1 else time.slew;
        self.fresh = false;
        self.knobs.hz = smooth(self.knobs.hz, limit(c.hz, 55, 440, 110), k);
        self.knobs.fm = smooth(self.knobs.fm, limit(c.fm, -1, 1, 0), k);
        self.knobs.pw = smooth(self.knobs.pw, limit(c.pw, 0.036, 0.94, 0.5), k);
        self.knobs.pwm = smooth(self.knobs.pwm, limit(c.pwm, -1, 1, 0), k);

        // Follow the jack in every mode, so choosing hard cannot invent an edge.
        if (self.gate.rises(in.sync.read(), 2, 0.5) and c.hard) self.phase = 0;
        const octaves = in.pitch.read() + 0.5 * self.knobs.fm * in.fm.read();
        const step = @min(self.knobs.hz * ratio(octaves), 0.45 * time.rate) / time.rate;
        const width = std.math.clamp(self.knobs.pw + 0.0904 * self.knobs.pwm * in.pwm.read(), 0, 1);
        const p = self.phase;
        self.phase += step;
        if (self.phase >= 1) self.phase -= 1;
        const tri = 1 - 4 * @abs(p - 0.5);
        const edge = blep(p, step);
        // blep divides by the step, so a slow edge shows the last bit. Keep the
        // order of the reference, and that of Osc2 at its fixed width.
        const since = if (p >= width) p - width else if (width == 0.5) p + 0.5 else (p - width) + 1;
        const pulse = @as(f64, if (p < width) 1 else -1) + edge - blep(since, step);
        return .{ 5 * sine(tri * (std.math.pi / 2.0)), 5 * tri, 5 * (2 * p - 1 - edge), 5 * pulse };
    }
};

pub const Ar3 = struct {
    env: f64 = 0,
    gate: Gate = .{},
    rise: f64 = 0,
    fall: f64 = 0,

    pub fn process(self: *Ar3, time: Timing, rise: f64, fall: f64, sig: Input, rise_cv: Input, fall_cv: Input) f64 {
        const k = if (self.rise == 0) 1 else time.slew;
        self.rise = smooth(self.rise, limit(rise, 0.01, 3, 0.18), k);
        self.fall = smooth(self.fall, limit(fall, 0.01, 3, 0.76), k);
        _ = self.gate.rises(sig.read(), 2, 1.2);
        const out = self.env;
        self.env += if (self.gate.high) 8 / (stage(self.rise, rise_cv) * time.rate) else -8 / (stage(self.fall, fall_cv) * time.rate);
        if (self.env >= 8 - 1e-9) self.env = 8;
        if (self.env <= 1e-9) self.env = 0;
        return out;
    }
};

pub const Vcf2 = struct {
    pub const Controls = struct { freq: f64 = 0.35, res: f64 = 0.3, depth: f64 = 0.3, res_depth: f64 = 0, gain: f64 = 0, gain_depth: f64 = 0 };
    pub const Jacks = struct { in: Input = .{}, freq: Input = .{}, res: Input = .{}, gain: Input = .{} };
    knobs: Controls = .{},
    fresh: bool = true,
    band: f64 = 0,
    low: f64 = 0,

    // LP, then the dry input through GAIN.
    pub fn process(self: *Vcf2, time: Timing, c: Controls, in: Jacks) [2]f64 {
        const k = if (self.fresh) 1 else time.slew;
        self.fresh = false;
        self.knobs.freq = smooth(self.knobs.freq, limit(c.freq, 0, 1, 0.35), k);
        self.knobs.res = smooth(self.knobs.res, limit(c.res, 0, 1, 0.3), k);
        self.knobs.depth = smooth(self.knobs.depth, limit(c.depth, -1, 1, 0.3), k);
        self.knobs.res_depth = smooth(self.knobs.res_depth, limit(c.res_depth, -1, 1, 0), k);
        self.knobs.gain = smooth(self.knobs.gain, limit(c.gain, 0, 1, 0), k);
        self.knobs.gain_depth = smooth(self.knobs.gain_depth, limit(c.gain_depth, -1, 1, 0), k);

        const octaves = self.knobs.freq * @log2(900.0) + self.knobs.depth * in.freq.read();
        const hz = std.math.clamp(20 * ratio(octaves), 20, @min(18000, 0.45 * time.rate));
        const x = std.math.pi * hz / time.rate;
        const lp = svf(&self.band, &self.low, x, amount(self.knobs.res, self.knobs.res_depth, in.res), in.in.read());
        return .{ lp, in.in.read() * amount(self.knobs.gain, self.knobs.gain_depth, in.gain) };
    }
};

pub const Mix42 = struct {
    // Channel 1 first. The fifth entries are MASTER and MASTER DEPTH.
    level: [5]f64 = @splat(0),
    depth: [5]f64 = @splat(0),
    fresh: bool = true,

    pub fn process(self: *Mix42, time: Timing, level: [5]f64, depth: [5]f64, in: [4]Input, cv: [5]Input) f64 {
        const k = if (self.fresh) 1 else time.slew;
        self.fresh = false;
        for (&self.level, level, 0..) |*now, to, i| now.* = smooth(now.*, limit(to, 0, 1, if (i == 4) 1 else 0), k);
        for (&self.depth, depth, 0..) |*now, to, i| now.* = smooth(now.*, limit(to, -1, 1, if (i == 0) 0.625 else 0), k);
        var sum: f64 = 0;
        for (in, self.level[0..4], self.depth[0..4], cv[0..4]) |jack, level_now, depth_now, jack_cv|
            sum += jack.read() * amount(level_now, depth_now, jack_cv);
        return std.math.clamp(sum, -11, 11) * amount(self.level[4], self.depth[4], cv[4]);
    }
};
