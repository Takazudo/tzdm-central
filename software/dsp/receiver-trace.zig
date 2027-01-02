// Test fixture only. Runs the shipped kernels for receiver-test.mjs.
const d = @import("voice.zig");

const State = struct { osc: d.Osc2 = .{}, ar: d.Ar2 = .{}, filter: d.Vcf = .{}, mix: d.Mix4 = .{} };
var state: State = .{};
var buffer: [4096][7]f64 = undefined;

// SIN, TRI, SAW, PUL, ENV, LP, MIX4 OUT. CV feeds 1V/OCT, FREQ CV and CV 1.
export fn trace(rate: u32, start: u32, count: u32, hz: f64, cv: f64) ?[*][7]f64 {
    if (count > buffer.len) return null;
    if (start == 0) state = .{};
    const time = d.Timing.init(@floatFromInt(rate));
    const jack = d.Input{ .connected = true, .volts = cv };
    for (buffer[0..count], start..) |*row, frame| {
        const w = state.osc.process(time, hz, jack);
        const tri = d.Input{ .connected = true, .volts = w[1] };
        const sig = d.Input{ .connected = true, .volts = if (frame < rate / 4) 5 else 0 };
        const env = state.ar.process(time, 0.04, 0.1, sig);
        const lp = state.filter.process(time, .{}, tri, jack);
        const out = state.mix.process(time, .{ .level1 = 0.5, .depth = 0.1 }, tri, jack);
        row.* = .{ w[0], w[1], w[2], w[3], env, lp, out };
    }
    return &buffer;
}
