"""Hand layout of the PCB tiles of P146 to P150. Values and nets come from the C30 lists."""
import json
import re
from importlib import import_module

T = import_module("prototype.board-tools.tiles")
X, Y = T.X, T.Y
TITLE = "PCB tiles, P146 to P150"
INTRO = ("Every version shows one input, the whole pitch output from the converter to the plug, the pulse output and what makes it "
         "different. Look first at the tile Out: its four 0.1 % resistors decide how well the module is in tune. They meet at one "
         "summing point. Its copper is about 12 mm long here and should be shorter on a real board.")
NO_OWN = {}
LIFTED = "Load, protection and the four resistors that move ±5 V into the range of the processor."


def slot(pop, function, part):
    """Pins of one amplifier, comparator or switch section, read from the parts list."""
    table = pop[part]["channels"]
    table = json.loads(table) if isinstance(table, str) else table
    pins, = [u["slot"].split("/") for u in table["used"] if u["function"].startswith(function)]
    return pins


def amp(pop, out):
    """(part, [out, minus, plus]) of the section that drives `out`."""
    for part in pop:
        if re.fullmatch(r"(hands|send|path)(amp|cmp)\d", part):
            try:
                return part, slot(pop, out + " ", part)
            except ValueError:
                continue
    raise ValueError(out)


def switch(pop, line):
    """(part, [S, SEL, D]) of the switch section that `line` closes."""
    for part in ("pathmux1", "pathmux2"):
        if part in pop:
            table = pop[part]["channels"]
            table = json.loads(table) if isinstance(table, str) else table
            for u in table["used"]:
                if f"high on {line} to" in u["function"]:
                    return part, u["slot"].split("/")
    raise ValueError(line)


def name(end):
    return ("V" + end if end[0].isdigit() else end).upper().replace("+", "")


def nets(tile, *ends):
    for end in ends:
        tile.net(name(end), end)


def jack(tile, pop, n, y=0):
    """Plug, load and series resistor in front of a follower or comparator. 17 x 7 mm."""
    nets(tile, n, n + "s")
    part, pins = amp(pop, n + "b")
    tip = tile.point(n + ".T", 2, y + 2, n, "jack" + n, "T")
    load = tile.part(n + "load", 6, y + 5, 90)
    arm = tile.part(n + "arm", 10, y + 2)
    plus = tile.point(n + ".plus", 16, y + 2, name(n + "s"), part, pins[2])
    tile.track(tip, arm.a)
    tile.track((6, y + 2), load.a, net=n)
    tile.track(arm.b, plus)
    tile.track((13, y + 2), tile.point(n + ".guard", 13, y + 5, name(n + "s"), n + "guard", 3))
    tile.track(tile.point(n + ".S", 2, y + 6, "GND", "jack" + n, "S"), load.b)


def left_ground(tile, y, down, x):
    """Ground from the plug shell along the left edge to a lower row."""
    tile.track((2, y), X(.6), Y(down), X(x), net="GND")


def halved(tile, pop, n, y):
    """4.7 kΩ and 4.7 kΩ in front of the processor."""
    a = "A" + n
    nets(tile, n + "b", a)
    part, pins = amp(pop, n + "b")
    feed = tile.part(n + "feed", 7, y + 2)
    down, hold = tile.part(n + "down", 11, y + 5, 90), tile.part(n + "hold", 14.5, y + 5, 90)
    tile.track(tile.point(n + ".out", 2, y + 2, name(n + "b"), part, pins[0]), feed.a)
    tile.track(feed.b, tile.point(n + ".clamp", 18, y + 2, a, n + "clamp", 3))
    tile.track((11, y + 2), down.a, net=a)
    tile.track((14.5, y + 2), hold.a, net=a)
    tile.track(down.b, hold.b, tile.point(n + ".clampG", 18, y + 6, "GND", n + "clamp", 1))


def lifted(tile, pop, n, y):
    """A signed input, lifted by the reference. 22 x 12 mm."""
    a, z = "A" + n, n + "z"
    nets(tile, n + "b", a, z, "+REF")
    part, pins = amp(pop, n + "b")
    feed, lift = tile.part(n + "feed", 7, y + 2), tile.part(n + "lift", 15, y + 2, 180)
    down, trim = tile.part(n + "down", 10, y + 5, 90), tile.part(n + "trim", 10, y + 9, 90)
    hold = tile.part(n + "hold", 13, y + 5, 90)
    tile.track(tile.point(n + ".out", 2, y + 2, name(n + "b"), part, pins[0]), feed.a)
    tile.track(feed.b, lift.b)
    tile.track(lift.a, tile.point("REF", 20, y + 2, "REF", "standard", 6))
    tile.track((10, y + 2), down.a, net=a)
    tile.track((13, y + 2), hold.a, X(17), tile.point(n + ".clamp", 17, y + 5, a, n + "clamp", 3))
    tile.track(down.b, trim.a)
    tile.track(hold.b, (13, y + 10), net="GND")
    tile.track(trim.b, tile.point(n + ".clampG", 17, y + 10, "GND", n + "clamp", 1))


def signed(tile, pop, n):
    nets(tile, "GND")
    jack(tile, pop, n)
    lifted(tile, pop, n, 8)
    left_ground(tile, 6, 18, 9.99)
    return tile


def fader(tile, n, y, ground=16.5):
    """Lamp current through the foot resistor is the position. 5 mm for each row."""
    nets(tile, n + "e", "A" + n)
    foot, feed = tile.part(n + "foot", 6, y + 2.2, 90), tile.part(n + "feed", 9.5, y)
    hold = tile.part(n + "hold", 13, y + 2.2, 90)
    tile.track(tile.point(n + ".E", 2, y, name(n + "e"), "parts" + n, "E"), feed.a)
    tile.track((6, y), foot.a, net=name(n + "e"))
    tile.track(feed.b, (13, y), hold.a)
    tile.track(foot.b, hold.b, X(ground))


def wiper(tile, pop, n, y, source, ground=16.5):
    """Buffered dial, or a buffered bank of dials."""
    nets(tile, source, "A" + n)
    part, pins = amp(pop, source)
    feed, hold = tile.part(n + "feed", 9.5, y), tile.part(n + "hold", 13, y + 2.2, 90)
    tile.track(tile.point(n + ".out", 2, y, name(source), part, pins[0]), feed.a)
    tile.track(feed.b, (13, y), hold.a)
    tile.track(hold.b, X(ground))


def driver(tile, pop, n, y):
    """1.5 kΩ to the plug. The sense resistor reads the voltage behind it. Returns the shell pad."""
    d, t, m = n + "d", n + "t", n + "m"
    nets(tile, d, t, m)
    part, pins = amp(pop, d)
    limit = tile.part(n + "limit", 9.5, y)
    fast, sense = tile.part(n + "fast", 6, y + 3.5), tile.part(n + "sense", 13, y + 3.5, 180)
    tile.track(tile.point(n + ".drive", 2, y, name(d), part, pins[0]), limit.a)
    tile.track((5, y), fast.a, net=name(d))
    tile.track(limit.b, tile.point(n + ".T", 18, y, name(t), "parto" + n, "T"))
    tile.track((14, y), sense.a, net=name(t))
    tile.track(fast.b, sense.b)
    tile.track((9.5, y + 3.5), tile.point(n + ".minus", 9.5, y + 6.5, name(m), part, pins[1]))
    return tile.point(n + ".S", 18, y - 4, "GND", "parto" + n, "S")


def filtered(tile, pop, dac, pin, parts, v):
    """Converter pin, 1 kΩ and 10 nF, amplifier plus input."""
    nets(tile, dac, dac + "f")
    part, pins = amp(pop, v)
    r, c = tile.part(parts[0], 7, 2), tile.part(parts[1], 10.5, 5, 90)
    tile.track(tile.point(dac, 2, 2, dac, "pair", pin), r.a)
    tile.track(r.b, tile.point(v + ".plus", 14, 2, name(dac + "f"), part, pins[2]))
    tile.track((10.5, 2), c.a, net=name(dac + "f"))
    return part, pins, c.b


def pitch(pop, heard):
    """The complete pitch output. In P147 a switch stands between the scaling and the driver."""
    tile = T.Tile("out", "Pitch output", 25, 30.5, pop,
                  "Converter, filter, scaling with 0.1 % resistors, and the driver that senses the plug."
                  + (" The switch at the left chooses this note or the untouched input." if heard else ""))
    v = "OUTr" if heard else "OUTv"
    nets(tile, "GND", "+REF", v, "OUTn", "OUTz")
    part, pins, calm = filtered(tile, pop, "DA", 2, ("noteR", "noteC"), v)
    up, lift = tile.part("noteUp", 7, 10), tile.part("noteLift", 17, 10)
    low1, low2 = tile.part("noteLow1", 10.5, 13, 90), tile.part("noteLow2", 10.5, 17, 90)
    source = tile.point(v + ".out", 2, 10, name(v), part, pins[0])
    tile.track(source, up.a)
    tile.track(up.b, lift.a)
    tile.track(lift.b, tile.point("REF", 21, 10, "REF", "standard", 6))
    tile.track((10.5, 10), low1.a, net="OUTN")
    tile.track(low1.b, low2.a)
    tile.track((14, 10), tile.point("OUTn", 14, 13, "OUTN", part, pins[1]))
    send, plus = amp(pop, "OUTd")
    if heard:
        nets(tile, "OUTv")
        mux, legs = switch(pop, "NOTEgo")
        tile.track(tile.point("OUTv.mux", 2, 14, "OUTV", mux, legs[2]), tile.point("OUTd.plus", 6, 14, "OUTV", send, plus[2]))
    else:
        tile.track(source, tile.point("OUTd.plus", 2, 14, "OUTV", send, plus[2]))
    shell = driver(tile, pop, "OUT", 22)
    tile.track(low2.b, shell, X(23.2), Y(6), calm)
    return tile


def level(pop, n, ident, title, note):
    """A slow second output: converter B, gain, driver. WARP also has an offset and a second foot."""
    signed_out = n + "lift" in pop
    wide = 26.5 if signed_out else 21.5
    tile = T.Tile(ident, title, wide, 30.5, pop, note)
    v, m = n + "v", n + "n"
    nets(tile, "GND", v, m)
    part, pins, calm = filtered(tile, pop, "DB", 9, (n + "R", n + "C"), v)
    up, low = tile.part(n + "up", 7, 10), tile.part(n + "low", 10.5, 13, 90)
    source = tile.point(v + ".out", 2, 10, name(v), part, pins[0])
    send, plus = amp(pop, n + "d")
    tile.track(source, up.a)
    tile.track(source, tile.point(n + "d.plus", 2, 14, name(v), send, plus[2]))
    tile.track((10.5, 10), low.a, net=name(m))
    shell = driver(tile, pop, n, 22)
    minus = tile.point(m, 14, 13, name(m), part, pins[1])
    edge = wide - 1.3
    if signed_out:
        nets(tile, "+REF")
        foot, lift = tile.part(n + "low2", 17.5, 13, 90), tile.part(n + "lift", 20.5, 10)
        tile.track(up.b, lift.a)
        tile.track((14, 10), minus)
        tile.track((17.5, 10), foot.a, net=name(m))
        tile.track(foot.b, (17.5, 18), net="GND")
        tile.track(lift.b, tile.point("REF", 23.8, 10, "REF", "standard", 6))
    else:
        tile.track(up.b, X(14), minus)
    tile.track(low.b, (10.5, 18), shell, net="GND")
    tile.track(shell, X(edge), Y(6), calm)
    return tile


def pulse(pop, n, ident, title, note):
    """The switch gives 5 V from the reference. The resistor at MOVEv pulls it down after the pulse."""
    tile = T.Tile(ident, title, 17, 20.5, pop, note)
    go, v, d, t = n + "go", n + "v", n + "d", n + "t"
    nets(tile, "GND", go, v, d, t)
    mux, legs = switch(pop, go)
    send, pins = amp(pop, d)
    idle, rest = tile.part(go + "idle", 6, 5, 90), tile.part(n + "rest", 6, 13, 90)
    tile.track(tile.point(n + ".sel", 2, 2, name(go), mux, legs[1]), (6, 2), idle.a)
    tile.track(tile.point(n + ".D", 2, 10, name(v), mux, legs[2]), tile.point(n + ".plus", 10, 10, name(v), send, pins[2]))
    tile.track((6, 10), rest.a, net=name(v))
    limit = tile.part(n + "limit", 9, 18)
    tile.track(tile.point(n + ".drive", 2, 18, name(d), send, pins[0]), limit.a)
    tile.track(limit.b, tile.point(n + ".T", 14.5, 18, name(t), "parto" + n, "T"))
    tile.track(rest.b, tile.point(n + ".S", 14.5, 14, "GND", "parto" + n, "S"))
    tile.track(idle.b, X(14.5), Y(14))
    return tile


def gate(pop, n, note):
    """Logic input with hysteresis, and the threshold that all such inputs share."""
    tile = T.Tile("own", "SWAP clock input" if n == "SWAP" else f"{n} gate input", 25.5, 17, pop, note)
    p, q = n + "p", n + "q"
    nets(tile, "GND", n, p, q, "3V2", "TRACK", "TRIP")
    part, pins = amp(pop, q)
    tip, load = tile.point(n + ".T", 2, 2, n, "jack" + n, "T"), tile.part(n + "load", 6, 5, 90)
    arm, hyst, up = tile.part(n + "arm", 10, 2), tile.part(n + "hyst", 16, 2, 180), tile.part(n + "up", 21.5, 2, 180)
    tile.track(tip, arm.a)
    tile.track((6, 2), load.a, net=n)
    tile.track(arm.b, hyst.b)
    tile.track((13, 2), tile.point(n + ".plus", 13, 5, name(p), part, pins[2]))
    tile.track(hyst.a, up.b)
    tile.track((19, 2), tile.point(n + ".out", 19, 5, name(q), part, pins[0]))
    tile.track(up.a, tile.point("3V2", 22.5, 6, "V3V2", "cpu.ldo", 5))
    tile.track(tile.point(n + ".S", 2, 6, "GND", "jack" + n, "S"), load.b)
    high = tile.part("tripHi", 7, 11)
    low, calm = tile.part("tripLo", 11, 14, 90), tile.part("tripCalm", 14.5, 14, 90)
    tile.track(tile.point("TRACK", 2, 11, "TRACK", "pathamp1", slot(pop, "TRACK ", "pathamp1")[0]), high.a)
    tile.track(high.b, tile.point(n + ".minus", 18, 11, "TRIP", part, pins[1]))
    tile.track((11, 11), low.a, net="TRIP")
    tile.track((14.5, 11), calm.a, net="TRIP")
    tile.track(low.b, calm.b)
    left_ground(tile, 6, 15, 11)
    return tile


def lever(tile, pop, n, plug, y=0):
    """A switch contact to ground with a pull-up and 1 kΩ on the way to the engine board."""
    c, q = n + "c", n + "q"
    nets(tile, "3V2", c, q)
    arm, up = tile.part(n + "arm", 9, y + 2), tile.part(n + "up", 5.5, y + 5, 270)
    tile.track(tile.point(n + ".common", 2, y + 2, name(c), "partt" + n, 2), arm.a)
    tile.track((5.5, y + 2), up.b, net=name(c))
    tile.track(arm.b, tile.point(n + ".out", 14, y + 2, name(q), plug, q))
    tile.track(up.a, tile.point("3V2", 10, y + 6, "V3V2", "cpu.ldo", 5))


def idles(tile, pop, lines, x, y):
    """Pull-downs keep the switches open while the processor starts."""
    pads = []
    for i, n in enumerate(lines):
        nets(tile, n)
        mux, legs = switch(pop, n)
        r = tile.part(n + "idle", x + 3.5 * i, y + 3, 90)
        tile.track(tile.point(n + ".sel", x + 3.5 * i, y, name(n), mux, legs[1]), r.a)
        pads.append(r.b)
    for a, b in zip(pads, pads[1:]):
        tile.track(a, b)
    return pads


def plain_input(pop, n, ident, title, note):
    tile = T.Tile(ident, title, 20, 15.5, pop, note)
    nets(tile, "GND")
    jack(tile, pop, n)
    halved(tile, pop, n, 8)
    left_ground(tile, 6, 14, 11)
    return tile


def exact_input(pop):
    """P149 and P150 hear the pitch with their own 16 bit converter."""
    tile = T.Tile("in", "Pitch input of the 16 bit converter", 21, 23.5, pop,
                  "0.1 % resistors move the pitch into 0 to 5 V. The last pair keeps the converter from kicking the amplifier.")
    nets(tile, "GND", "INb", "INx", "INy", "AIN", "+REF")
    jack(tile, pop, "IN")
    follower, pins = amp(pop, "INb")
    second, legs = amp(pop, "INy")
    arm, lift, down = tile.part("inArm", 7, 10, id="scale-arm"), tile.part("inLift", 15, 10, 180), tile.part("inDown", 10.5, 13, 90)
    tile.track(tile.point("INb", 2, 10, "INB", follower, pins[0]), arm.a)
    tile.track(arm.b, lift.b)
    tile.track(lift.a, tile.point("REF", 19, 10, "REF", "standard", 6))
    tile.track((10.5, 10), down.a, net="INX")
    tile.track((13, 10), Y(13), tile.point("INx", 14, 13, "INX", second, legs[2]))
    kick, pool = tile.part("inKick", 7, 18), tile.part("inPool", 10.5, 21, 90)
    tile.track(tile.point("INy", 2, 18, "INY", second, legs[0]), kick.a)
    tile.track(kick.b, tile.point("sar.AINP", 14, 18, "AIN", "sar", 3))
    tile.track((10.5, 18), pool.a, net="AIN")
    left_ground(tile, 6, 14, 10.5)
    tile.track(tile.point("sar.GND", 14, 22, "GND", "sar", 5), pool.b, X(.6), Y(14))
    return tile


def converter(pop):
    tile = T.Tile("adc", "Reference and supply of the 16 bit converter", 21.5, 16, pop,
                  "10 Ω and two 22 µF at the reference pin. Every bit decision draws its charge from there.")
    nets(tile, "GND", "+REF", "SREF", "3V2")
    feed, a, b = tile.part("sarFeed", 6.5, 2), tile.part("sarREFa", 10, 5, 90), tile.part("sarREFb", 13.5, 5, 90)
    tile.track(tile.point("REF", 2, 2, "REF", "standard", 6), feed.a)
    tile.track(feed.b, tile.point("sar.REF", 17, 2, "SREF", "sar", 1))
    tile.track((10, 2), a.a, net="SREF")
    tile.track((13.5, 2), b.a, net="SREF")
    va, vd = tile.part("sarAVDD", 6.5, 13, 90), tile.part("sarDVDD", 10, 13, 90)
    tile.track(tile.point("3V2", 2, 10, "V3V2", "cpu.ldo", 5), tile.point("sar.AVDD", 14, 10, "V3V2", "sar", 2))
    tile.track((6.5, 10), va.a, net="V3V2")
    tile.track((10, 10), vd.a, net="V3V2")
    tile.track(a.b, b.b, X(20), Y(14), tile.point("sar.GND", 15, 14, "GND", "sar", 4), vd.b, va.b)
    return tile


def own_p146(v, pop):
    if v == "A":
        return [gate(pop, "SWAP", "Each clock exchanges the two scales. 100 kΩ at the plug, about 0.3 V of hysteresis.")]
    if v == "B":
        return [pulse(pop, "DIFFER", "own", "DIFFER output",
                      "High while the two scales would give different notes. The same three resistors as MOVE, one switch further.")]
    ride = T.Tile("own2", "BLEND fader", 18, 6.5, pop, "The lamp current of the fader makes the voltage that the processor reads.")
    nets(ride, "GND")
    fader(ride, "BLEND", 1.6, 15)
    ride.track((13, 4.8), ride.point("lamp.GND", 16.5, 4.8, "GND", "partsBLEND", 1), net="GND")
    return [signed(T.Tile("own", "B-CV input", 22, 20, pop, LIFTED), pop, "BCV"), ride]


def own_p147(v, pop):
    if v == "A":
        return [gate(pop, "FREEZE", "While FREEZE is high the memory learns nothing. Same threshold as MARK and CLEAR.")]
    if v == "B":
        tile = T.Tile("own", "FADE dial", 18, 6.8, pop, "Two parts are all that FADE adds to the board. The rest is the note memory.")
        nets(tile, "GND")
        wiper(tile, pop, "FADE", 2, "FADEb", 15)
        tile.track((13, 5.2), tile.point("dial.1", 16.5, 5.2, "GND", "partkFADE", 1), net="GND")
        return [tile]
    tile = T.Tile("own", "Pass or note switch", 16.5, 16, pop,
                  "With an empty memory the input goes straight to OUT. The pull-ups and pull-downs select the note path while the processor starts.")
    nets(tile, "GND", "3V2", "OUTr", "NOTEx", "NOTEgo", "INb", "PASSx", "PASSgo")
    for y, n, source, rail in ((2, "NOTE", "OUTr", "V3V2"), (10, "PASS", "INb", "GND")):
        mux, legs = switch(pop, n + "go")
        part, pins = amp(pop, source)
        arm, idle = tile.part(n + "goarm", 8, y), tile.part(n + "goidle", 8, y + 4)
        tile.track(tile.point(source, 2, y, name(source), part, pins[0]), arm.a)
        tile.track(arm.b, tile.point(n + ".S", 14, y, name(n + "x"), mux, legs[0]))
        tile.track(tile.point(n + ".sel", 2, y + 4, name(n + "go"), mux, legs[1]), idle.a)
        end = tile.point("3V2", 14, y + 4, rail, "cpu.ldo", 5) if rail == "V3V2" else tile.point("mux.GND", 14, y + 4, rail, mux, 5)
        tile.track(idle.b, end)
    return [tile, level(pop, "COUNT", "own2", "COUNT output",
                        "The number of held notes as a voltage. Two equal 0.1 % resistors double the converter.")]


def own_p148(v, pop):
    if v == "A":
        return [signed(T.Tile("own", "A-CV input", 22, 20, pop, LIFTED), pop, "ACV")]
    if v == "B":
        tile = T.Tile("own", "SEVEN switch and two more dials", 24, 11, pop,
                      "The switch tells the processor how many notes the scale has. Two more pull-downs keep the added dials off at the start.")
        nets(tile, "GND")
        lever(tile, pop, "SEVEN", "mate11.plug")
        pads = idles(tile, pop, ("DEG6go", "DEG7go"), 18, 2)
        tile.track(pads[0], Y(9), X(2), tile.point("SEVEN.GND", 2, 9, "GND", "parttSEVEN", 1))
        return [tile]
    tile = T.Tile("own", "Reading five tuning dials", 20, 26, pop,
                  "The switches put one dial after the other on two amplifiers. AMOUNT has its own path, because the hand is on it.")
    nets(tile, "GND")
    fader(tile, "AMOUNT", 2, 18.5)
    wiper(tile, pop, "BEND1", 8, "BEND1", 18.5)
    wiper(tile, pop, "BEND2", 14, "BEND2", 18.5)
    pads = idles(tile, pop, [f"DEG{i}go" for i in range(1, 6)], 2, 20)
    tile.track(pads[-1], X(18.5), Y(5.2))
    return [tile]


def own_p149(v, pop):
    if v == "A":
        return [plain_input(pop, "PULL", "own", "PULL input", "0 to 5 V widens ONE by up to four full faders. Its neighbours give way.")]
    if v == "B":
        tile = T.Tile("own", "HYST dial", 18, 6.8, pop, "How far the pitch must pass the border before the note changes.")
        nets(tile, "GND")
        wiper(tile, pop, "HYST", 2, "HYSTb", 15)
        tile.track((13, 5.2), tile.point("dial.1", 16.5, 5.2, "GND", "partkHYST", 1), net="GND")
        return [tile, level(pop, "NEAR", "own2", "NEAR output", "How close the input is to the middle of its note, 0 to 5 V.")]
    tile = T.Tile("own", "Five weight faders", 20.5, 27, pop,
                  "Five equal rows, one for each fader. The lamp current makes the reading, so the light and the weight always agree.")
    nets(tile, "GND")
    for i, n in enumerate(("ONE", "TWO", "THREE", "FIVE", "SEVEN")):
        fader(tile, n, 2 + 5 * i)
    tile.track((16.5, 5.2), Y(25.2), tile.point("SEVEN.1", 18.5, 25.2, "GND", "partsSEVEN", 1), net="GND")
    return [tile]


def own_p150(v, pop):
    if v == "A":
        return [signed(T.Tile("own", "K-CV input", 22, 20, pop, LIFTED), pop, "KCV")]
    if v == "B":
        tile = T.Tile("own", "SLIDE switch", 16, 8, pop, "One contact, two resistors. The switch changes how the slow part moves, SLIDE (up, open) or STEP.")
        lever(tile, pop, "SLIDE", plug_of(pop, "SLIDEq"))
        return [tile]
    tile = T.Tile("own", "SPLIT and KEEP faders", 20, 12, pop, "SPLIT sets how slow counts as pitch, KEEP how much of the rest comes back.")
    nets(tile, "GND")
    fader(tile, "SPLIT", 2)
    fader(tile, "KEEP", 7)
    tile.track((16.5, 5.2), Y(10.2), tile.point("SPLIT.1", 18, 10.2, "GND", "partsSPLIT", 1), net="GND")
    return [tile, level(pop, "WARP", "own2", "WARP output",
                        "The vibrato alone, for a filter. The reference and four equal 0.1 % resistors give about ±5 V.")]


def plug_of(pop, net):
    found, = [k for k, r in pop.items() if k.endswith(".plug") and net in r["terminals"].split(" / ")]
    return found


OWN = {"P146": own_p146, "P147": own_p147, "P148": own_p148, "P149": own_p149, "P150": own_p150}


def version(key, pop):
    study, v = key.split("-")
    if study in ("P149", "P150"):
        first = [exact_input(pop)] + ([converter(pop)] if v == "Core" else [])
    elif study == "P147":
        first = [plain_input(pop, "HEAR", "in", "HEAR input", "The voice that teaches. Its own path, so that IN can play something else.")]
    else:
        first = [plain_input(pop, "IN", "in", "Pitch input", "1 MΩ load, 4.7 kΩ against wrong plugs, then half of the voltage for the processor.")]
    move = pulse(pop, "MOVE", "move", "MOVE output", "A pulse for every new note. The reference sets its height, not a logic pin.")
    return [*first, pitch(pop, study == "P147"), move, *OWN[study](v, pop)]
