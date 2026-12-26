// Test fixture only. Each wire reads its source from the preceding sample.
const d = @import("voice.zig");
extern fn fold(rate: u32, frame: u32, input: f64, waves: *const [4]f64) f64;

fn jack(v: f64) d.Input {
    return .{ .connected = true, .volts = v };
}

const Voice = struct {
    osc: d.Osc2 = .{},
    pitched: d.Osc2 = .{},
    ar: d.Ar2 = .{},
    filter: d.Vcf = .{},
    mix: d.Mix4 = .{},
    tri: f64 = 0,
    env: f64 = 0,
    split: [6]f64 = @splat(0),
    tone: f64 = 0,
    lp: f64 = 0,
};

var state: Voice = .{};
var buffer: [4099][8]f64 = undefined;

export fn trace(rate: u32, start: u32, count: u32, fall: f64) ?[*][8]f64 {
    if (count > buffer.len) return null;
    if (count == 0) return &buffer;
    if (start == 0) state = .{};
    const time = d.Timing.init(@floatFromInt(rate));
    for (buffer[0..count], start..) |*row, frame| {
        const gate = frame > rate * 120 / 1000 and frame <= rate / 4;
        const waves = state.osc.process(time, 220, jack(0));
        const env = state.ar.process(time, 0.04, fall, jack(if (gate) 5 else 0));
        const split = d.bMult(jack(state.env), .{});
        const tone = fold(rate, @intCast(frame), state.tri, &waves);
        const lp = state.filter.process(time, .{}, jack(state.tone), jack(state.split[0]));
        const raw = state.mix.process(time, .{}, jack(state.lp), jack(state.split[1]));
        // Independent phase-continuity probe, outside the lesson signal path.
        const pitches = [_]f64{ -1, 0, 1, 7.0 / 12.0, 12, -12 };
        const probe = state.pitched.process(time, 220, jack(pitches[(frame / 127) % pitches.len]));
        row.* = .{ waves[1], env, split[1], tone, lp, raw, @min(0.25, @max(-0.25, 0.04 * raw)), probe[1] };
        state.tri = waves[1];
        state.env = env;
        state.split = split;
        state.tone = tone;
        state.lp = lp;
    }
    return &buffer;
}
