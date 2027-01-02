// Test fixture only. Runs the shipped kernels for receiver-test.mjs.
const d = @import("voice");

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

// The receiver revisions through the engine's own entry points. A row holds
// twelve controls, twelve jack voltages, a mask of plugged jacks, then the
// eight outputs.
const engine = @import("engine");
var rows: [2048][33]f64 = undefined;
var storage: [96]u8 align(8) = undefined;

export fn receiver_rows() [*][33]f64 {
    return &rows;
}

export fn receiver_trace(model: u32, rate: f64, fresh: u32, count: u32) u32 {
    if (count > rows.len) return 1;
    if (fresh != 0) engine.receiver_init(@ptrCast(&storage), model);
    for (rows[0..count]) |*row| {
        const plugged: u32 = @intFromFloat(row[24]);
        var flags: [12]u32 = undefined;
        for (&flags, 0..) |*flag, i| flag.* = (plugged >> @intCast(i)) & 1;
        const p: [12]f64 = row[0..12].*;
        const v: [12]f64 = row[12..24].*;
        var out: [8]f64 = @splat(0);
        engine.receiver_step(@ptrCast(&storage), model, rate, &p, &flags, &v, &out);
        row[25..33].* = out;
    }
    return 0;
}
