const std = @import("std");
const d = @import("voice.zig");
const check = std.testing.expect;
const near = std.testing.expectApproxEqAbs;
const t = d.Timing.init(48000);

fn jack(v: f64) d.Input {
    return .{ .connected = true, .volts = v };
}

test "three independent copies per bank, J5 breaks and restores J1 normal" {
    for ([_]f64{ -11, -10, -0.25, 0, 8, 10, 12 }) |v| {
        const a = std.math.clamp(v, -10, 10);
        var copies = d.bMult(jack(v), jack(0));
        try check(std.meta.eql(copies, [6]f64{ a, a, a, 0, 0, 0 }));
        copies[0] = 23;
        try check(copies[1] == a);
        for (d.bMult(jack(v), .{ .volts = 6 })) |out| try check(out == a);
        try check(std.meta.eql(d.bMult(.{}, jack(v)), [6]f64{ 0, 0, 0, a, a, a }));
    }
}

test "pitch law, phase continuity, smoothed TUNE and rate change" {
    for (0..289) |i| {
        const pitch = @as(f64, @floatFromInt(i)) / 12 - 12;
        var osc = d.Osc2{};
        _ = osc.process(t, 220, jack(pitch));
        const expected = @min(220 * @exp2(pitch), 21600);
        try check(@abs(1200 * @log2(osc.phase * t.rate / expected)) < 1);
    }
    var osc = d.Osc2{};
    _ = osc.process(t, 220, .{ .volts = 8 });
    const p = 220 / t.rate;
    const next = osc.process(d.Timing.init(96000), 440, jack(1));
    try near(-5 + 20 * p, next[1], 1e-12);
    try near(p + 2 * (220 + 220.0 / 385.0) / 96000.0, osc.phase, 1e-15);
}

test "ASR chatter, early fall, retrigger, held sustain and unplug" {
    var ar = d.Ar2{};
    const stimuli = [_]f64{ 1.99, 2, 1.21, 1.99, 1.2, 1.9, 2, 5 };
    const steps = [_]f64{ 0, 0, 1, 2, 3, 2, 1, 2 };
    for (stimuli, steps) |v, n| try near(n / 60, ar.process(t, 0.01, 0.01, jack(v)), 1e-12);
    for (0..480000) |_| _ = ar.process(t, 0.01, 0.01, jack(1.5));
    try check(ar.process(d.Timing.init(24000), 0.01, 0.01, .{}) == 8);
    try near(8 - 8.0 / 240.0, ar.env, 1e-12);
    for (0..239) |_| _ = ar.process(d.Timing.init(24000), 0.01, 0.01, .{});
    try check(ar.env == 0);
}

test "settled MIX4 signed sweep both ways at 1 V DC, including external scaling" {
    for ([_]f64{ 0, 0.25, 0.5, 0.65, 0.8, 0.8125, 1 }) |w| {
        var mix = d.Mix4{};
        var external = d.Mix4{};
        const depth = 2 * w - 1;
        var maximum: f64 = 0;
        var first: ?f64 = null;
        for (0..48002) |i| {
            const cv = (@as(f64, @floatFromInt(if (i <= 24000) i else 48001 - i)) - 12000) / 1000;
            const gain = mix.process(t, .{ .depth = depth }, jack(1), jack(cv));
            try near(std.math.clamp(depth * cv / 5, 0, 1), gain, 1e-12);
            maximum = @max(maximum, gain);
            if (depth == 0.625) try near(gain, external.process(t, .{ .depth = 1 }, jack(1), jack(cv * 0.625)), 1e-12);
        }
        for (0..12001) |i| {
            const v = @as(f64, @floatFromInt(i)) / 1000;
            const gain = mix.process(t, .{ .depth = depth }, jack(1), jack(if (depth < 0) -v else v));
            if (gain > 0.97 * maximum) {
                first = v;
                break;
            }
        }
        if (w == 1) try check(first.? >= 4.5 and first.? <= 5.5);
        if (w == 0.8125) try check(first.? >= 7.3 and first.? <= 8.1);
        std.debug.print("travel {d} slope {d} max {d} first |CV| >97% {?d}\n", .{ w, depth / 5, maximum, first });
    }
    var mix = d.Mix4{};
    try check(mix.process(t, .{ .level1 = 0.5, .master = 0.5 }, jack(-4), .{}) == -1);
    try check(mix.process(t, .{}, jack(-4), .{}) < 0);
    for (0..8000) |_| _ = mix.process(t, .{}, jack(-4), jack(8));
    try check(mix.process(t, .{}, jack(-4), .{}) == 0);
}

test "LP logarithmic cutoff, signed depth and same-input 1 kHz opening" {
    var filter = d.Vcf{};
    _ = filter.process(t, .{ .freq = 0.5, .depth = -1 }, .{}, .{});
    try near(300, filter.cutoff(t, jack(1)), 1e-6);
    try near(1200, filter.cutoff(t, jack(-1)), 1e-6);
    try check(filter.cutoff(t, jack(12)) == 20);
    try check(filter.cutoff(d.Timing.init(8000), jack(-12)) == 3600);
    try check(filter.cutoff(t, jack(-12)) == 18000);
    filter = .{};
    _ = filter.process(t, .{ .depth = 0 }, .{}, .{});
    try check(filter.cutoff(t, jack(12)) == filter.cutoff(t, jack(-12)));
    var peaks = [_]f64{ 0, 0, 0 };
    for (&peaks, 0..) |*peak, i| {
        filter = .{};
        for (0..4800) |n| {
            const in = @sin(2 * std.math.pi * @as(f64, @floatFromInt(n)) / 48);
            const lp = filter.process(t, .{}, jack(in), jack(@floatFromInt(i * 4)));
            if (n >= 2400) peak.* = @max(peak.*, @abs(lp));
        }
    }
    try check(peaks[0] > 0.001 and peaks[0] < peaks[1] and peaks[1] < peaks[2] and peaks[2] >= 3 * peaks[0]);
    std.debug.print("LP peaks {any}\n", .{peaks});
}

test "bounds under extreme modulation, feedback, nonfinite values and rate changes" {
    const bad = [_]f64{ std.math.nan(f64), std.math.inf(f64), -std.math.inf(f64), 1e300, -1e300, 8000, 384000 };
    var osc = d.Osc2{};
    var ar = d.Ar2{};
    var filter = d.Vcf{};
    var mix = d.Mix4{};
    var feedback: f64 = 0;
    for (0..100000) |i| {
        const v = bad[i % bad.len];
        const time = d.Timing.init(v);
        const j = jack(v);
        if (!std.math.isFinite(v)) try check(j.read() == 0 and time.rate == 48000 and d.bMult(jack(5), j)[3] == 0);
        for (osc.process(time, v, j)) |x| try check(@abs(x) <= 5.000001);
        const env = ar.process(time, v, -v, j);
        try check(env >= 0 and env <= 8);
        const lp = filter.process(time, .{ .freq = v, .res = 1, .depth = -v }, jack(feedback + v), j);
        feedback = mix.process(time, .{ .level1 = v, .master = v, .depth = v }, jack(lp), j);
        try check(@abs(lp) <= 12 and @abs(feedback) <= 12 and @abs(filter.band) <= 48 and @abs(filter.low) <= 48);
    }
}

test "high resonance feedback decays after input removal, rate changes keep history" {
    var filter = d.Vcf{};
    var lp: f64 = 0;
    const controls = d.Vcf.Controls{ .freq = 0.6, .res = 1, .depth = 1 };
    for (0..20000) |n| {
        const time = d.Timing.init(if (n < 10000) 44100 else 96000);
        const signal = if (n < 12000) jack(lp + 2) else d.Input{};
        const cv = if (n < 12000) jack(if (n % 2 == 0) 12 else -12) else d.Input{};
        lp = filter.process(time, controls, signal, cv);
        try check(@abs(lp) <= 12);
        if (n == 10000) try check(@abs(lp) > 0.01);
    }
    try check(@abs(lp) < 1e-9);
}
