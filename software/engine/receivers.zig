// Root of the opt-in receiver build. The eight existing kernels stay in
// bridge.zig. State needs more than their 64 bytes, see receiverBytes in
// engine.cpp.
const d = @import("voice");

comptime {
    _ = @import("bridge.zig");
}

pub const State = union {
    osc: d.Osc3,
    ar: d.Ar3,
    vcf: d.Vcf2,
    mix: d.Mix42,
};

comptime {
    if (@sizeOf(State) > 96 or @alignOf(State) > 8) @compileError("receiver state storage exceeded");
}

pub export fn receiver_init(state: *State, model: u32) void {
    switch (model) {
        13 => state.* = .{ .osc = .{} },
        14 => state.* = .{ .ar = .{} },
        15 => state.* = .{ .vcf = .{} },
        16 => state.* = .{ .mix = .{} },
        else => unreachable,
    }
}

// Parameter and jack order are the append-only slots of contracts/receivers.mjs.
pub export fn receiver_step(state: *State, model: u32, rate: f64, p: *const [12]f64, flags: *const [12]u32, v: *const [12]f64, out: *[8]f64) void {
    const time = d.Timing.init(rate);
    var j: [12]d.Input = undefined;
    for (&j, flags, v) |*jack, flag, volts| jack.* = .{ .connected = flag != 0, .volts = volts };
    switch (model) {
        13 => out[0..4].* = state.osc.process(time, .{ .hz = p[0], .fm = p[2], .pw = p[3], .pwm = p[4], .hard = p[5] == 1 }, .{ .pitch = j[1], .fm = j[2], .pwm = j[3], .sync = j[4] }),
        14 => out[0] = state.ar.process(time, p[0], p[1], j[1], j[2], j[3]),
        15 => out[0..2].* = state.vcf.process(time, .{ .freq = p[0], .res = p[1], .depth = p[2], .res_depth = p[3], .gain = p[4], .gain_depth = p[5] }, .{ .in = j[0], .freq = j[1], .res = j[2], .gain = j[3] }),
        16 => out[0] = state.mix.process(time, .{ p[0], p[3], p[4], p[5], p[2] }, .{ p[1], p[6], p[7], p[8], p[9] }, .{ j[0], j[2], j[3], j[4] }, .{ j[1], j[5], j[6], j[7], j[8] }),
        else => unreachable,
    }
}

// The receiver's own Schmitt state of SIG or SYNC.
pub export fn receiver_high(state: *const State, model: u32) u32 {
    return @intFromBool(switch (model) {
        13 => state.osc.gate.high,
        14 => state.ar.gate.high,
        else => false,
    });
}
