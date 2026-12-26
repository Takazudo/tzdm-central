// No Zig layout crosses the boundary. Each C++ node reserves 64 aligned bytes
// for one value, initialized once and copied with its surviving processor.
const d = @import("voice");
const State = union {
    osc: d.Osc2,
    ar: d.Ar2,
    vcf: d.Vcf,
    mix: d.Mix4,
};

comptime {
    if (@sizeOf(State) > 64 or @alignOf(State) > 8) @compileError("engine state storage exceeded");
}

export fn voice_init(state: *State, model: u32) void {
    switch (model) {
        4 => state.* = .{ .osc = .{} },
        5 => state.* = .{ .ar = .{} },
        6 => {}, // stateless multiple
        7 => state.* = .{ .vcf = .{} },
        8 => state.* = .{ .mix = .{} },
        else => unreachable,
    }
}

export fn voice_step(state: *State, model: u32, rate: f64, p: *const [4]f64, flags: *const [3]u32, a: f64, b: f64, out: *[8]f64) void {
    const time = d.Timing.init(rate);
    const first = d.Input{ .connected = flags[0] != 0, .volts = a };
    const second = d.Input{ .connected = flags[1] != 0, .volts = b };
    switch (model) {
        4 => out[0..4].* = state.osc.process(time, p[0], second),
        5 => out[0] = state.ar.process(time, p[0], p[1], second),
        6 => out[0..6].* = d.bMult(first, second),
        7 => out[0] = state.vcf.process(time, .{ .freq = p[0], .res = p[1], .depth = p[2] }, first, second),
        8 => out[0] = state.mix.process(time, .{ .level1 = p[0], .depth = p[1], .master = p[2] }, first, second),
        else => unreachable,
    }
}

// Read the receiver's own Schmitt state, including the hysteresis band.
export fn voice_high(state: *const State) u32 {
    return @intFromBool(state.ar.high);
}
