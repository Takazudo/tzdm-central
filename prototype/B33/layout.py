"""Hand layout of the parts that decide when P161 to P165 react and what they send."""
import json
from importlib import import_module

T = import_module("prototype.board-tools.tiles")
X, Y, SWITCH = T.X, T.Y, T.SWITCH
TITLE = "PCB tiles, P161 to P165"
INTRO = ("Five timing quantizers. The rule itself is firmware, so the tiles show what stands around it: how an edge comes in, "
         "how a hand is read, and how a gate or a pitch leaves the module.")
NO_OWN = {}
# events to draw, gates to draw, hands to read, note of the input tile, note of the own tile of Core
STUDIES = {
    "P161": (["GATE", "CLK"], ["OUT", "WAIT"], ["PULL", "DIV"],
             "Both rows have the same delay and the same limit, so the wait that the module measures is the wait of the player.",
             "PULL is read all the time. Its lamp current returns through 2.2 kΩ and not through the divider that reads the fader."),
    "P162": (["HIT", "CLK"], ["OUT", "GRID"], ["SWING", "DIV", "WIDTH"],
             "A hit on the line and the clock of that line often come together. Two equal rows keep their order.",
             "SWING, DIV and WIDTH use one row each. The 10 nF stands at the end that the converter reads."),
    "P163": (["HIT", "CLEAR"], ["PLAY", "DOWN"], ["TIGHT", "BARS"],
             "CLEAR deletes the loop, so its row has the same hysteresis as HIT. A slow edge gives one event and not two.",
             "TIGHT decides how far every recorded hit moves. BARS is read once per pass."),
    "P164": (["CLK"], ["BEAT", "TRUE"], ["RATE", "CATCH"],
             "Only the period of the clock counts here. The threshold is made from the reference and does not follow the supply.",
             "RAMP starts as a fast pulse train. Two RC steps smooth it before the amplifier drives the cable."),
    "P165": (["GATE", "CLK"], ["OUT", "EXTRA"], ["ROUND", "MIN", "MAX"],
             "The length of a note is the time between two edges of GATE. Rise and fall pass the same parts.",
             "ROUND, MIN and MAX decide together where a note ends, so their three rows are drawn as one group."),
}


def flat(n):
    return n.replace("-", "")


def section(pop, signal):
    """Package and output/minus/plus pins of an amplifier, comparator or switch section, from the channel table."""
    for row in pop.values():
        if row["channels"] and row["instance"].rstrip("12") in ("frontQuad", "engineQuad", "events"):
            for used in json.loads(row["channels"])["used"]:
                words = used["function"].split(": ")[-1].split()
                if words[0] == signal:
                    return (row["instance"], *map(int, used["slot"].split("/")))
    raise ValueError(signal)


def plug(pop, signal, block):
    """The board plug that carries this signal on the board of this block."""
    return next(i for i, r in pop.items() if i.startswith("mate") and r["block"] == block and signal in r["terminals"].split(" / "))


def edge_row(t, pop, n, y):
    """Jack, load, series resistor, hysteresis and pull-up of one event input. 26 x 8 mm."""
    amp, out, _, plus = section(pop, n + "Q")
    for name, end in ((n, n), (n + "_P", n + "plus"), (n + "_Q", n + "Q")):
        t.net(name, end)
    jack = t.point(n + ".T", 2, y + 2, n, "tip" + n, "T")
    load = t.part(n + "load", 6, y + 5, 90)
    series = t.part(n + "sense", 10, y + 2)
    hyst = t.part(n + "hyst", 15, y + 2, 180)
    pull = t.part(n + "pull", 20, y + 2, 180)
    clamp = t.point(n + ".clamp3", 9.5, y + 5, n + "_P", n + "clamp", 3)
    t.track(jack, series.a)
    t.track((6, y + 2), load.a, net=n)
    t.track(series.b, hyst.b)
    t.track((12.5, y + 2), t.point(n + ".plus", 12.5, y + 5, n + "_P", amp, plus), clamp)
    t.track(hyst.a, pull.b)
    t.track((17.5, y + 2), t.point(n + ".out", 17.5, y + 5, n + "_Q", amp, out))
    t.track(pull.a, X(24.5))
    t.track(t.point(n + ".S", 2, y + 6, "GND", "tip" + n, "S"), load.b)
    t.track((4, y + 6), SWITCH, net="GND")
    return T.Pad(24.5, y + 2, "3V2"), T.Pad(4, y + 6, "GND")


def edges(pop, events, note):
    """One threshold for all event inputs, then one row for each drawn input."""
    t = T.Tile("in", " and ".join(events) + " inputs with one threshold", 26.5, 9 + 8 * len(events), pop, note)
    t.net("GND", "GND")
    t.net("VREF", "+REF")
    t.net("V3", "3V2")
    t.net("EDGE", "EDGE")
    top, foot, hold = t.part("edgeTop", 7, 2), t.part("edgeFoot", 11, 5, 90), t.part("edgeHold", 14.5, 5, 90)
    t.track(t.point("REF", 2, 2, "VREF", plug(pop, "+REF", "hands"), "+REF"), top.a)
    t.track(top.b, X(23), (23, 5), t.point("EDGE.B", 23, 5, "EDGE", "events1", 6))
    for part in (foot, hold):
        t.track((part.a.x, 2), part.a, net="EDGE")
    t.track((18.5, 2), t.point("EDGE.A", 18.5, 5, "EDGE", "events1", 2))
    t.track(hold.b, foot.b, X(4), SWITCH)
    ends = [edge_row(t, pop, n, 8 + 8 * i) for i, n in enumerate(events)]
    t.track((4, 6), Y(ends[-1][1].y), layer="B.Cu", net="GND")
    first, last = ends[0][0], ends[-1][0]
    supply = t.point("3V2", 24.5, last.y + 4, "V3", plug(pop, "3V2", "hands"), "3V2")
    t.track((first.x, first.y), supply)
    return t


def gate_row(t, pop, n, y, idle=True):
    """Command, gain of 1.55, 1.5 kΩ limit and jack of one gate output. 29 x 11 mm."""
    amp, out, minus, plus = section(pop, n + "drive")
    for name, end in ((n + "_D", n + "drive"), (n + "_M", n + "neg"), (n + "_T", n + "tip")):
        t.net(name, end)
    drive = t.point(n + ".drv", 13, y + 2, n + "_D", amp, out)
    limit = t.part(n + "limit", 19, y + 2)
    t.track(drive, limit.a)
    t.track(limit.b, t.point(n + ".T", 26, y + 2, n + "_T", "parto" + n, "T"))
    gain, lead = t.part(n + "gain", 15.5, y + 5.5), t.part(n + "lead", 15.5, y + 8.5)
    t.track(drive, Y(y + 8.5), lead.a)
    t.track((13, y + 5.5), gain.a, net=n + "_D")
    foot = t.part(n + "foot", 21.5, y + 8.5)
    t.track(gain.b, X(18.5), Y(y + 8.5), net=n + "_M")
    t.track(lead.b, foot.a)
    t.track((18.5, y + 5.5), t.point(n + ".minus", 21.5, y + 5.5, n + "_M", amp, minus))
    ground = t.point(n + ".S", 26, y + 8.5, "GND", "parto" + n, "S")
    t.track(foot.b, ground)
    if idle:
        t.net(n + "_C", n + "cmd")
        command = t.point(n + ".cmd", 2, y + 2, n + "_C", plug(pop, n + "cmd", "send"), n + "cmd")
        rest = t.part(n + "idle", 5.5, y + 5, 90)
        t.track(command, t.point(n + ".plus", 9, y + 2, n + "_C", amp, plus))
        t.track((5.5, y + 2), rest.a, net=n + "_C")
        t.track(rest.b, Y(y + 10.5), X(26), ground)
    return ground


def gates(pop, sends, note, ident="out", title=None):
    t = T.Tile(ident, title or " and ".join(sends) + " gate outputs", 29.2, .5 + 11 * len(sends), pop, note)
    t.net("GND", "GND")
    grounds = [gate_row(t, pop, n, 11 * i) for i, n in enumerate(sends)]
    if len(grounds) > 1:
        t.track(grounds[0], X(28.2), Y(grounds[1].y), grounds[1])
    return t


def scan_row(t, pop, n, y):
    """One hand on its way to the converter: half of the voltage, 10 nF and the clamp. 23 x 8 mm."""
    amp, out, *_ = section(pop, n)
    t.net(flat(n), n)
    t.net(flat(n) + "_A", n + "adc")
    feed, half, hold = t.part(n + "feed", 6.5, y + 2), t.part(n + "half", 11, y + 5, 90), t.part(n + "hold", 14.5, y + 5, 90)
    t.track(t.point(n + ".amp", 2, y + 2, flat(n), amp, out), feed.a)
    t.track(feed.b, t.point(n + ".catch3", 18.5, y + 2, flat(n) + "_A", n + "catch", 3))
    for part in (half, hold):
        t.track((part.a.x, y + 2), part.a, net=flat(n) + "_A")
    t.track(half.b, hold.b, t.point(n + ".catch1", 18.5, y + 6, "GND", n + "catch", 1), X(22))
    return y + 6


def lamp_row(t, pop, n, y):
    """The fader lamp and the resistor that sets its current. 23 x 4 mm."""
    amp, _, minus, _ = section(pop, n + "anode")
    t.net(n + "_L", n + "lamp")
    shine = t.part(n + "shine", 12, y + 2)
    t.track(t.point(n + ".sense", 2, y + 2, n + "_L", amp, minus), t.point(n + ".leverE", 7, y + 2, n + "_L", "parts" + n, "E"), shine.a)
    t.track(shine.b, X(22))
    return y + 2


def hands(pop, names, note, ident="own", title=None, lamp=True):
    t = T.Tile(ident, title or f"Converter inputs ({' '.join(names)})", 23.2, 8 * len(names) + 4 * lamp, pop, note)
    t.net("GND", "GND")
    stops = [lamp_row(t, pop, names[0], 0)] if lamp else []
    stops += [scan_row(t, pop, n, 8 * i + 4 * lamp) for i, n in enumerate(names)]
    if len(stops) > 1:
        t.track((22, stops[0]), Y(stops[-1]), net="GND")
    return t


def ramp(pop, note):
    """Two RC steps from the pulse train to the amplifier, then the same send as the gates."""
    t = T.Tile("own", "RAMP filter and output", 29.2, 19.5, pop, note)
    amp, _, _, plus = section(pop, "RAMPdrive")
    t.net("GND", "GND")
    for name, end in (("PWM", "RAMPpwm"), ("MID", "RAMPmid"), ("DC", "RAMPdc")):
        t.net(name, end)
    one, two = t.part("RAMPone", 7, 2), t.part("RAMPtwo", 14, 2)
    near, far = t.part("RAMPoneC", 10.5, 5, 90), t.part("RAMPtwoC", 17.5, 5, 90)
    t.track(t.point("cpu.pwm", 2, 2, "PWM", "cpu.processor", "RAMPpwm"), one.a)
    t.track(one.b, two.a)
    t.track((10.5, 2), near.a, net="MID")
    t.track(two.b, t.point("RAMP.plug", 21, 2, "DC", plug(pop, "RAMPdc", "path"), "RAMPdc"),
            t.point("RAMP.plus", 26, 2, "DC", amp, plus))
    t.track((17.5, 2), far.a, net="DC")
    ground = gate_row(t, pop, "RAMP", 8, idle=False)
    t.track(near.b, far.b, X(28.2), Y(ground.y), ground)
    return t


def switch(t, pop, n, y):
    """Toggle, pull-up and series resistor. 23 x 5 mm."""
    call = "sw" + n
    t.net("V3", "3V2")
    t.net("SENSE", call + "/sense")
    t.net(n, call + "/GPIO", n, because=f"The far end of the series resistor is the wire that the board plug calls {n}.")
    pull, series = t.part(call + ".pull", 7, y + 2), t.part(call + ".series", 16, y + 2)
    t.track(t.point("3V2", 2, y + 2, "V3", plug(pop, "3V2", "hands"), "3V2"), pull.a)
    t.track(pull.b, t.point(n + ".pin2", 11.5, y + 2, "SENSE", call + ".panel", 2), series.a)
    t.track(series.b, t.point(n + ".plug", 21, y + 2, n, plug(pop, n, "hands"), n))


def toggle(pop, n, note):
    t = T.Tile("own", n + " switch", 23, 4, pop, note)
    switch(t, pop, n, 0)
    return t


def bipolar(pop, n, note):
    """Protected input, follower, then a divider with the 5 V reference that moves ±5 V into 0.2…2.6 V."""
    t = T.Tile("own", n + " input and its shift", 26, 15, pop, note)
    amp, out, minus, plus = section(pop, n)
    name = flat(n)
    t.net("GND", "GND")
    t.net("VREF", "+REF")
    for net, end in ((name + "_T", n + "tip"), (name + "_S", n + "sense"), (name, n), (name + "_A", n + "adc")):
        t.net(net, end)
    load, limit = t.part(n + "load", 5.5, 5, 90), t.part(n + "limit", 9, 2)
    t.track(t.point(n + ".T", 2, 2, name + "_T", "tip" + n, "T"), limit.a)
    t.track((5.5, 2), load.a, net=name + "_T")
    t.track(limit.b, t.point(n + ".plus", 16, 2, name + "_S", amp, plus))
    t.track((12.5, 2), t.point(n + ".clamp3", 12.5, 4.5, name + "_S", n + "clamp", 3))
    feed = t.part(n + "feed", 23.5, 6, 90)
    t.track(t.point(n + ".out", 20, 2, name, amp, out), X(23.5), feed.a)
    t.track((20, 2), t.point(n + ".minus", 20, 4.5, name, amp, minus))
    bias, guard = t.part(n + "bias", 10, 8, 90), t.part(n + "guard", 14, 8, 90)
    t.track(bias.a, guard.a, t.point("REF", 18, 7, "VREF", plug(pop, "+REF", "hands"), "+REF"))
    half, hold = t.part(n + "half", 8, 12, 90), t.part(n + "hold", 12, 12, 90)
    t.track(feed.b, Y(9.5), X(8), half.a)
    for part in (bias, guard):
        t.track(part.b, Y(9.5))
    t.track((12, 9.5), hold.a, net=name + "_A")
    t.track((18, 9.5), t.point(n + ".catch3", 18, 12, name + "_A", n + "catch", 3))
    t.track(load.b, X(3), Y(13), half.b, hold.b)
    t.track((3, 9), t.point(n + ".S", 3, 10, "GND", "tip" + n, "S"))
    return t


def pitch_send(t, pop, n, y, source):
    """Pitch output: 1.5 kΩ inside the loop, one resistor from the jack and 1 nF from the amplifier. 20 x 9.5 mm.

    With a second resistor to ground the stage doubles its input.
    """
    amp, out, minus, plus = section(pop, n + "drive")
    for name, end in ((n + "_D", n + "drive"), (n + "_M", n + "neg"), (n + "_T", n + "tip")):
        t.net(name, end)
    drive = t.point(n + ".drv", 2, y + 2, n + "_D", amp, out)
    limit, fast, remote = t.part(n + "limit", 9, y + 2), t.part(n + "fast", 6, y + 5), t.part(n + "remote", 13, y + 5, 180)
    tip = t.point(n + ".T", 18, y + 2, n + "_T", "parto" + n, "T")
    t.track(drive, limit.a)
    t.track((4, y + 2), Y(y + 5), fast.a, net=n + "_D")
    t.track(limit.b, tip)
    t.track((15, y + 2), Y(y + 5), remote.a, net=n + "_T")
    t.track(fast.b, remote.b)
    t.track((9.5, y + 5), t.point(n + ".minus", 9.5, y + 8, n + "_M", amp, minus))
    if n + "foot" in pop:
        t.net("GND", "GND")
        foot = t.part(n + "foot", 7, y + 8, 180)
        t.track((9.5, y + 8), foot.a, net=n + "_M")
        t.track(foot.b, t.point(n + ".S", 4.5, y + 8, "GND", "parto" + n, "S"))
    t.net(source, source)
    t.track(t.point(source + ".plug", 2, y + 8, source, plug(pop, source, "send"), source), Y(y + 10.5), X(14),
            t.point(source + ".plus", 14, y + 8, source, amp, plus))


def held(pop):
    """P161-B: what goes into the converter, the 4 V it measures against, and what comes out of the DAC."""
    out = T.Tile("out", "HELD pitch output", 20, 11.5, pop,
                 "The loop closes at the jack, so the 1.5 kΩ that protects the output does not change the note.")
    pitch_send(out, pop, "HELD", 0, "HELD")

    code = T.Tile("own", "One fourth of a pitch for the converter", 28, 17, pop,
                  "Four equal resistors make a quarter of the pitch plus a quarter of the reference. PITCH and HELD take the same way, "
                  "so an error of these parts is in both readings and leaves the comparison.")
    for name, end in (("GND", "GND"), ("VREF", "+REF"), ("PICK", "PICK"), ("PICK_B", "pickBuf"), ("FOURTH", "fourth"),
                      ("CODE_B", "codeBuf"), ("CODE", "code")):
        code.net(name, end)
    pick, pick_out, _, pick_plus = section(pop, "pickBuf")
    _, code_out, _, code_plus = section(pop, "codeBuf")
    idle = code.part("pickIdle", 6, 5, 90)
    source = code.point("select.D1", 2, 2, "PICK", "select", 2)
    code.track(source, code.point("PICK.plus", 10, 2, "PICK", pick, pick_plus))
    code.track((6, 2), idle.a, net="PICK")
    arm, ref = code.part("armIn", 18, 2), code.part("armRef", 18, 5)
    code.track(code.point("PICK.out", 14, 2, "PICK_B", pick, pick_out), arm.a)
    code.track(code.point("REF", 14, 5, "VREF", "standard", 6), ref.a)
    feet = [code.part("armA", 21, 8.5, 90), code.part("armB", 24.5, 8.5, 90)]
    code.track(arm.b, X(21), Y(5), feet[0].a)
    code.track(ref.b, X(24.5), feet[1].a)
    code.track((24.5, 5), X(26.5), Y(12.5), X(17), code.point("CODE.plus", 17, 12.5, "FOURTH", pick, code_plus), net="FOURTH")
    damp, tank = code.part("codeDamp", 8, 12.5, 180), code.part("codeHold", 4.5, 9.5, 270)
    code.track(code.point("CODE.out", 12.5, 12.5, "CODE_B", pick, code_out), damp.a)
    code.track(damp.b, X(4.5), tank.a)
    code.track((4.5, 12.5), code.point("sar.AIN", 2, 12.5, "CODE", "sar", 3), net="CODE")
    code.track(feet[1].b, feet[0].b, X(9), Y(6), idle.b)
    code.track((9, 8.5), X(4.5), tank.b, net="GND")
    code.track((4.5, 8.5), code.point("sar.AINM", 2, 8.5, "GND", "sar", 4), net="GND")

    four = T.Tile("owna", "4 V for the converter", 29, 13, pop,
                  "Five equal resistors turn 5 V into 4 V. The 44 µF stand at the converter pin and the 33 Ω separate them from the amplifier.")
    for name, end in (("GND", "GND"), ("VREF", "+REF"), ("FOUR", "four"), ("FOUR_B", "fourBuf"), ("REF4", "REF4"),
                      ("TAP_A", "fourA"), ("TAP_B", "fourB"), ("TAP_C", "fourC")):
        four.net(name, end)
    amp, drive, _, plus = section(pop, "fourBuf")
    chain = [four.part(i, 6 + 4.6 * k, 2) for k, i in enumerate(("refTop", "refLeg1", "refLeg2", "refLeg3", "refLeg4"))]
    four.track(four.point("REF", 2, 2, "VREF", "standard", 6), chain[0].a)
    for a, b in zip(chain, chain[1:]):
        four.track(a.b, b.a)
    four.track((chain[0].b.x + .8, 2), Y(6), four.point("FOUR.plus", 7.8, 6, "FOUR", amp, plus), net="FOUR")
    damp = four.part("refDamp", 8, 10)
    four.track(four.point("FOUR.out", 3.5, 10, "FOUR_B", amp, drive), damp.a)
    tanks = [four.part("refTank1", 13, 8, 270), four.part("refTank2", 17, 8, 270)]
    four.track(damp.b, X(21), four.point("sar.REF", 21, 10, "REF4", "sar", 1))
    for tank in tanks:
        four.track(tank.a, Y(10))
    four.track(tanks[0].b, tanks[1].b, X(26.5), Y(2), chain[-1].b)
    four.track((26.5, 7), four.point("sar.GND", 26.5, 10, "GND", "sar", 5), net="GND")

    back = T.Tile("ownb", "From the DAC to HELD", 29, 19, pop,
                  "Every resistor of the gain is one 51 kΩ part or two in a row. HELD moves 1 V for 1 V while all of them warm up together. "
                  "The SUM track is long in this drawing. On a real board it has to be the shortest one.")
    for name, end in (("GND", "GND"), ("VREF", "+REF"), ("RAW", "raw"), ("RAWDC", "rawdc"), ("SUM", "sum"), ("HELD", "HELD"),
                      ("LEG", "legMid"), ("DOWN", "downMid")):
        back.net(name, end)
    amp, drive, minus, plus = section(pop, "HELD")
    slow, tank = back.part("rawR", 7, 2), back.part("rawC", 10.5, 5, 90)
    back.track(back.point("pair.OUTA", 2, 2, "RAW", "pair", 2), slow.a)
    back.track(slow.b, back.point("HELD.plus", 15, 2, "RAWDC", amp, plus))
    back.track((10.5, 2), tank.a, net="RAWDC")
    loop, lead = back.part("back", 23, 5), back.part("backC", 23, 2)
    out_pad = back.point("HELD.out", 19, 5, "HELD", amp, drive)
    back.track(out_pad, loop.a)
    back.track((20.5, 5), Y(2), lead.a, net="HELD")
    back.track(lead.b, X(26.5), Y(9), net="SUM")
    back.track(loop.b, X(26.5))
    legs = [back.part("legA", 14, 11.5, 90), back.part("legB", 18, 11.5, 90), back.part("legC", 22, 11.5, 90)]
    back.track((26.5, 9), X(10), back.point("HELD.minus", 10, 9, "SUM", amp, minus), net="SUM")
    for leg in legs:
        back.track(leg.a, Y(9))
    last = back.part("legD", 19, 15, 180)
    back.track(legs[2].b, Y(15), last.a)
    back.track(legs[1].b, legs[0].b)
    back.track((16, 12.5), Y(15), net="GND")
    back.track(last.b, X(16))
    back.track((16, 15), Y(17.5), X(6.5), net="GND")
    a, b = back.part("downA", 3, 11.5, 90), back.part("downB", 6.5, 9)
    back.track(back.point("REF", 3, 6.5, "VREF", "standard", 6), a.a)
    back.track(a.b, Y(14), X(5.5), b.a)
    back.track(b.b, X(10))
    back.track((6.5, 17.5), X(2.5), back.point("pair.GND", 2.5, 17.5, "GND", "pair", 4), net="GND")
    back.track(tank.b, Y(7.3), SWITCH, Y(17.5), SWITCH, net="GND")
    return [out, code, four, back]


def ratio(pop):
    """P164-B: the DAC that runs from the reference, its output and the TRIP switch."""
    t = T.Tile("own", "RATIO converter", 27, 13, pop,
               "The converter is fed from the 5 V reference through 33 Ω and not from the logic supply. It gives half of RATIO, 0…2.5 V, because its own reference must stay under the limit of that supply.")
    for name, end in (("GND", "GND"), ("VREF", "+REF"), ("VDD", "VDD"), ("VREFIO", "VREFIO"), ("RAW", "raw"), ("HALF", "HALF"),
                      ("V3", "3V2"), ("SYNC", "SYNC")):
        t.net(name, end)
    damp, near, ref = t.part("dacDamp", 6, 1.5), t.part("pairVDD", 9.5, 5, 90), t.part("pairVREFIO", 13, 5, 90)
    t.track(t.point("REF", 2, 1.5, "VREF", "standard", 6), damp.a)
    t.track(damp.b, t.point("pair.VDD", 9.5, 1.5, "VDD", "pair", 1), near.a)
    t.track(t.point("pair.REFIO", 13, 1.5, "VREFIO", "pair", 10), ref.a)
    slow, tank = t.part("rawR", 19, 1.5), t.part("rawC", 22, 5, 90)
    t.track(t.point("pair.OUTA", 16, 1.5, "RAW", "pair", 2), slow.a)
    t.track(slow.b, X(22), tank.a)
    t.track((22, 1.5), t.point("HALF.plug", 25, 1.5, "HALF", plug(pop, "HALF", "pitch"), "HALF"), net="HALF")
    t.track(t.point("pair.GND", 5.5, 6, "GND", "pair", 4), near.b, ref.b, tank.b)
    idle = t.part("syncIdle", 9.5, 10.5)
    t.track(t.point("pair.SYNC", 4, 10.5, "SYNC", "pair", 7), idle.a)
    t.track(idle.b, t.point("3V2", 15, 10.5, "V3", plug(pop, "3V2", "clock"), "3V2"))

    send = T.Tile("owna", "RATIO output and TRIP switch", 23, 16, pop,
                  "Two 51 kΩ resistors double the voltage of the converter, and the loop closes at the jack. TRIP only pulls one logic wire to ground.")
    pitch_send(send, pop, "RATIO", 0, "HALF")
    switch(send, pop, "TRIP", 12)
    return [t, send]


def version(key, pop):
    study, v = key.split("-")
    events, sends, names, first, reading = STUDIES[study]
    tiles = [edges(pop, events, first)]
    if key == "P161-B":
        return tiles + held(pop)
    tiles.append(gates(pop, sends, {
        "P161": "OUT and WAIT are 5 V gates behind 1.5 kΩ. The 4.7 kΩ at the command keeps both low while the processor starts.",
        "P162": "OUT and GRID rise in the same instant for the same line. Equal parts keep them together at the jacks.",
        "P163": "PLAY can fire before a recorded hit was played, DOWN marks the first line. Both start low, so power-up is no hit.",
        "P164": "BEAT is a short pulse and TRUE a long level. The 22 pF are there to keep both stages calm with a long cable. This was not measured.",
        "P165": "OUT carries the new length and EXTRA the added part. The falling edge matters as much as the rising edge.",
    }[study]))
    if v == "Core":
        tiles.append(ramp(pop, reading) if study == "P164" else hands(pop, names, reading))
    elif key == "P161-A":
        tiles.append(toggle(pop, "DROP", "DROP changes the rule of the queue. It is one switch, one pull-up and 1 kΩ in front of the processor pin."))
    elif key == "P162-A":
        tiles.append(bipolar(pop, "S-CV", "±5 V at S-CV add ±25 points to SWING. The two bias resistors make 16.7 kΩ and place 0 V near the middle of the converter."))
    elif key == "P162-B":
        tiles.append(gates(pop, ["MISS"], "MISS answers a hit that came too late. Core has no such output.", "own", "MISS gate output"))
        t = toggle(pop, "LATE", "LATE sends a late hit to the next line or drops it. The switch is read before the next hit.")
        t.id = "owna"
        tiles.append(t)
    elif key == "P163-A":
        tiles.append(toggle(pop, "OVER", "OVER decides whether HIT writes into the running loop. A broken wire reads ADD, so look at the solder joints of this switch first when a loop collects hits by itself."))
    elif key == "P163-B":
        tiles.append(hands(pop, ["THIN"], "THIN is a second lit fader with its own lamp current and its own converter pin.", title="THIN fader"))
        tiles.append(gates(pop, ["LOST"], "LOST repeats every hit that THIN takes away.", "owna", "LOST gate output"))
    elif key == "P164-A":
        tiles.append(bipolar(pop, "R-CV", "1 V at R-CV is one octave of speed. An error here only moves the search. The ratio stays exact after the catch."))
    elif key == "P164-B":
        tiles += ratio(pop)
    elif key == "P165-A":
        tiles.append(toggle(pop, "TIE", "TIE joins a new gate with added time. It is flipped while notes sound, so the thumb must reach it without the fader."))
    elif key == "P165-B":
        tiles.append(bipolar(pop, "R-CV", "R-CV moves ROUND over its full range. The clamp and 4.7 kΩ protect the follower from ±12 V at the jack."))
        tiles.append(gates(pop, ["SHORT"], "SHORT fires when MAX ends a note that is still held.", "owna", "SHORT gate output"))
    return tiles
