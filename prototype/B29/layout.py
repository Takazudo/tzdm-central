"""Hand layout of the tiles of P141 to P145. Positions in mm, x to the right, y down."""
import json
from importlib import import_module

T = import_module("prototype.board-tools.tiles")
X, Y, SWITCH = T.X, T.Y, T.SWITCH
TITLE = "PCB tiles, P141 to P145"
INTRO = """
Each version shows one input from the jack to the converter or the processor, its outputs, and the part that makes it this
instrument. P142 and P145 show the control voltage input, because it moves the scale itself. The other studies show the pitch input.

Look at three things. The two lever tiles of P141 are one 10 kΩ and one 1 kΩ resistor per note and nothing else. The signed inputs
need two more resistors to +5 V to reach the range of the processor. In P145-B two small filters make a voltage from pulses.

GP40 to GP43 are the pins 49, 52, 53 and 54 of the processor. GP15 is pin 14.

The converters, the amplifiers and the matched resistor arrays decide the pitch error. The generator cannot draw them, so these
tiles say nothing about tuning.
"""
NO_OWN = {}


def tag(name):
    return name.replace("-", "")


def slots(pop):
    """Pins (OUT, −, +) of each amplifier by its output, from the fitted channel table."""
    found = {}
    for instance, row in pop.items():
        for use in (json.loads(row["channels"] or "null") or {}).get("used", []):
            if use["slot"].count("/") == 2:
                found[use["function"].split(" from ")[0]] = [(instance, pin) for pin in use["slot"].split("/")]
    return found


def mate(pop, name):
    return next((i, name) for i, r in pop.items() if i.endswith(".plug") and name in r["terminals"].split(" / "))


def plug(t, amp, name, y):
    """Jack, load, series resistor and the pin of the follower. Returns the ground pad."""
    n = tag(name)
    t.net(n + "_T", "tip" + name)
    t.net(n + "_S", "sense" + name)
    tip = t.point(name + ".T", 2, y, n + "_T", "jack" + name, "T")
    load = t.part(name + "load", 6, y + 3, 90)
    series = t.part(name + "series", 10, y)
    sense = t.point(name + ".plus", 17, y, n + "_S", *amp[name][2])
    clamp = t.point(name + ".clamp", 13.5, y + 3, n + "_S", name + "clamp", 3)
    t.track(tip, series.a)
    t.track((6, y), load.a, net=n + "_T")
    t.track(series.b, sense)
    t.track((13.5, y), clamp)
    t.track(t.point(name + ".S", 2, y + 4, "GND", "jack" + name, "S"), load.b)


def scan(t, pop, amp, name, y, signed=False):
    """Settings scan: divider, bucket and clamp in front of one converter pin of the processor."""
    n = tag(name)
    gp = pop[name + "feed"]["terminals"].split(" · ")[0].split(" to ")[1]
    t.net(n, name)
    t.net(gp, gp)
    source = ("fader" + name, "E") if "fader" + name in pop else amp[name][0]
    start = t.point(name + (".E" if source[1] == "E" else ".out"), 2, y, n, *source)
    feed = t.part(name + "feed", 7, y)
    end = t.point(gp, 18, y, gp, "cpu.processor", gp)
    foot = t.part(name + "foot", 11, y + 3, 90)
    bucket = t.part(name + "bucket", 14.5, y + 3, 90)
    clamp = t.point(name + ".lim", 18, y + 3, gp, name + "limit", 3)
    t.track(start, feed.a)
    t.track(feed.b, end)
    t.track(end, clamp)
    t.track((11, y), foot.a, net=gp)
    t.track((14.5, y), bucket.a, net=gp)
    ground = t.point(name + ".gnd", 7, y + 4, "GND", name + "limit", 1)
    t.track(ground, foot.b)
    t.track(foot.b, bucket.b)
    if name + "lamp" in pop:
        lamp = t.part(name + "lamp", 3.5, y + 3, 90)
        t.track((3.5, y), lamp.a, net=n)
        t.track(lamp.b, ground)
    if signed:
        lift = t.part(name + "lift", 11, y - 3, 90)
        guard = t.part(name + "guard", 14.5, y - 3, 90)
        ref = t.point(name + ".ref", 18, y - 4, "VREF", "mate3.plug", "+REF")
        t.track(lift.a, guard.a)
        t.track(guard.a, ref)
        t.track(lift.b, (11, y))
        t.track(guard.b, (14.5, y))


def pitch_in(pop, amp):
    t = T.Tile("in", "IN from the jack to the pitch converter", 21, 20, pop,
               "The load, the series resistor and the clamp stand in front of the follower. A matched array, which is not "
               "drawn, makes the mean of IN and the reference. The last resistor and 1 nF feed the converter.")
    t.net("GND", "GND")
    plug(t, amp, "IN", 2)
    t.net("MEAN", "mean")
    t.net("ADC_D", "adcDrive")
    t.net("ADC_IN", "adcIn")
    mean = t.point("array.8", 2, 9.5, "MEAN", "inArray", 8)
    plus = t.point("mean.plus", 10, 9.5, "MEAN", *amp["adcDrive"][2])
    pole = t.part("meanPole", 6, 12.5, 90)
    t.track(mean, plus)
    t.track((6, 9.5), pole.a, net="MEAN")
    drive = t.point("ADC.drv", 2, 16.5, "ADC_D", *amp["adcDrive"][0])
    series = t.part("adcSeries", 10, 16.5)
    pin = t.point("ADC.in", 18.5, 16.5, "ADC_IN", "adc", 3)
    bucket = t.part("adcBucket", 14.5, 13.5, 270)
    ground = t.point("ADC.gnd", 18.5, 12.5, "GND", "adc", 5)
    t.track(drive, series.a)
    t.track(series.b, pin)
    t.track(bucket.a, (14.5, 16.5))
    t.track(bucket.b, ground)
    t.track(pole.b, X(12), Y(12.5), bucket.b)
    t.track((4, 6), SWITCH, Y(13.5), SWITCH, pole.b, net="GND")
    return t


def control_in(ident, title, note, pop, amp, name):
    t = T.Tile(ident, title, 20, 20.5, pop, note)
    t.net("GND", "GND")
    t.net("VREF", "+REF")
    plug(t, amp, name, 2)
    scan(t, pop, amp, name, 15, signed=True)
    t.track((4, 6), SWITCH, Y(19), SWITCH, X(7), net="GND")
    return t


def voltage_out(t, amp, name, y):
    n = tag(name)
    for suffix, end in (("_D", "drive"), ("_T", "tip"), ("_M", "minus")):
        t.net(n + suffix, end + name)
    drive = t.point(name + ".drv", 2, y, n + "_D", *amp["drive" + name][0])
    limit = t.part(name + "limit", 9.5, y)
    tip = t.point(name + ".T", 18, y, n + "_T", "jack" + name, "T")
    fast = t.part(name + "fast", 6, y + 3.5)
    sense = t.part(name + "sense", 13, y + 3.5, 180)
    minus = t.point(name + ".minus", 9.5, y + 5.5, n + "_M", *amp["drive" + name][1])
    t.track(drive, limit.a)
    t.track((5, y), fast.a, net=n + "_D")
    t.track(limit.b, tip)
    t.track((14, y), sense.a, net=n + "_T")
    t.track(fast.b, sense.b)
    t.track((9.5, y + 3.5), minus)


def logic_out(t, amp, name, y):
    for prefix, end in (("G_", "g"), ("D_", "drive"), ("F_", "gain"), ("T_", "tip")):
        t.net(prefix + name, end + name)
    drive = t.point(name + ".drv", 2, y, "D_" + name, *amp["drive" + name][0])
    limit = t.part(name + "limit", 9.5, y)
    tip = t.point(name + ".T", 18, y, "T_" + name, "jack" + name, "T")
    top = t.part(name + "top", 6, y + 3.3)
    minus = t.point(name + ".minus", 9.5, y + 3.3, "F_" + name, *amp["drive" + name][1])
    foot = t.part(name + "foot", 13, y + 3.3)
    gate = t.point(name + ".plus", 2, y + 6.5, "G_" + name, *amp["drive" + name][2])
    off = t.part(name + "off", 9.5, y + 6.5)
    shoulder = t.point(name + ".S", 18, y + 6.5, "GND", "jack" + name, "S")
    t.track(drive, limit.a)
    t.track((5, y), top.a, net="D_" + name)
    t.track(limit.b, tip)
    t.track(top.b, minus)
    t.track(minus, foot.a)
    t.track(foot.b, Y(y + 6.5), net="GND")
    t.track(gate, off.a)
    t.track(off.b, shoulder)


def outputs(pop, amp, second=None):
    text = "OUT senses the tip behind the 1.5 kΩ limit, so the limit costs no pitch. 1 nF goes straight across the amplifier."
    if second:
        text += f" {second} gains 3.2 V up to 5 V. Its 4.7 kΩ resistor keeps the pulse low while the processor starts."
    t = T.Tile("out", f"OUT and {second}" if second else "OUT", 20, 19.5 if second else 9.5, pop, text)
    voltage_out(t, amp, "OUT", 2)
    if second:
        t.net("GND", "GND")
        logic_out(t, amp, second, 11.5)
    return t


def levers(ident, title, note, pop, names):
    t = T.Tile(ident, title, 20, 2.6 * len(names) + 4.4, pop, note)
    t.net("P3V3", "3V2")
    feet = []
    for i, name in enumerate(names):
        y = 5 + 2.6 * i
        t.net(name + "_SW", f"frontt{name}/sense")
        t.net(name, f"frontt{name}/GPIO")
        pull = t.part(f"frontt{name}.pull", 5, y)
        switch = t.point(name + ".2", 9.3, y, name + "_SW", f"frontt{name}.panel", 2)
        series = t.part(f"frontt{name}.series", 13.2, y)
        end = t.point(name, 17.8, y, name, *mate(pop, name))
        t.track(pull.b, switch)
        t.track(switch, series.a)
        t.track(series.b, end)
        feet.append(pull.a)
    supply = t.point("3V2", 4, 2, "P3V3", "cpu.ldo", 5)
    t.track(supply, feet[-1])
    return t


def gate_in(t, pop, amp, name, y):
    """Protected gate input with hysteresis. The threshold divider belongs to it. 27 x 14 mm."""
    for prefix, end in (("T_", "tip"), ("P_", "plus"), ("Q_", "")):
        t.net(prefix + name, end + name)
    t.net("P3V3", "3V2")
    t.net("VREF", "+REF")
    t.net("TRIP", "TRIP")
    tip = t.point(name + ".T", 2, y, "T_" + name, "jack" + name, "T")
    load = t.part(name + "load", 6, y + 3, 90)
    series = t.part(name + "series", 10, y)
    hyst = t.part(name + "hyst", 15.5, y, 180)
    pull = t.part(name + "pull", 21, y, 180)
    supply = t.point("3V2", 25.5, y, "P3V3", "cpu.ldo", 5)
    out, minus, plus = amp[name]
    t.track(tip, series.a)
    t.track((6, y), load.a, net="T_" + name)
    t.track(series.b, hyst.b)
    t.track(hyst.a, pull.b)
    t.track(pull.a, supply)
    t.track((11.8, y), t.point(name + ".plus", 11.8, y + 3, "P_" + name, *plus))
    t.track((14.5, y), t.point(name + ".clamp", 14.5, y + 3, "P_" + name, name + "clamp", 3))
    t.track((18.5, y), t.point(name + ".out", 18.5, y + 3, "Q_" + name, *out))
    t.track(t.point(name + ".S", 2, y + 4, "GND", "jack" + name, "S"), load.b)
    row = y + 8
    ref = t.point("REF", 2, row, "VREF", "standard", 6)
    top = t.part("tripTop", 7, row)
    foot = t.part("tripFoot", 11.5, row + 3, 90)
    store = t.part("tripStore", 15.5, row + 3, 90)
    trip = t.point("TRIP.minus", 20, row, "TRIP", *minus)
    ground = t.point("CMP.4", 20, row + 4, "GND", minus[0], 4)
    t.track(ref, top.a)
    t.track(top.b, trip)
    t.track((11.5, row), foot.a, net="TRIP")
    t.track((15.5, row), store.a, net="TRIP")
    t.track(foot.b, store.b)
    t.track(store.b, ground)
    t.track((4, y + 4), SWITCH, Y(row + 4), SWITCH, foot.b, net="GND")


def negative(t, pop, amp, dial, y):
    """−5 V reference from two equal resistors, down to the end of the signed dial."""
    t.net("NREF", "-REF")
    t.net("ZERO", "zero")
    ref = t.point("REF", 2, y, "VREF", "standard", 6)
    arm = t.part("negArm", 6, y)
    zero = t.point("zero", 9.8, y, "ZERO", *amp["-REF"][1])
    back = t.part("negBack", 13.6, y, 180)
    pole = t.part("negPole", 13.6, y + 3, 180)
    out = t.point("NREF.out", 18, y, "NREF", *amp["-REF"][0])
    end = t.point(dial + ".1", 18, y + 3, "NREF", "dial" + dial, 1)
    t.track(ref, arm.a)
    t.track(arm.b, zero)
    t.track(zero, back.b)
    t.track(back.b, pole.b)
    t.track(back.a, out)
    t.track(out, end)
    t.track(end, pole.a)


def knobs(ident, title, note, pop, amp, names):
    t = T.Tile(ident, title, 20, 8 * len(names) - .6, pop, note)
    t.net("GND", "GND")
    for i, name in enumerate(names):
        scan(t, pop, amp, name, 2 + 8 * i)
        if i:
            t.track((9, 8 * i - 2), SWITCH, Y(8 * i + 6), SWITCH, net="GND")
    return t


def signed_knob(ident, title, note, pop, amp, name):
    t = T.Tile(ident, title, 20, 18, pop, note)
    t.net("GND", "GND")
    t.net("VREF", "+REF")
    negative(t, pop, amp, name, 2)
    scan(t, pop, amp, name, 12.5, signed=True)
    t.track((3.7, 2), SWITCH, Y(6.5), X(16.2), Y(8.5), SWITCH, net="VREF")
    return t


def error_out(pop, amp):
    t = T.Tile("own", "ERROR from OUT and IN", 20, 13, pop,
               "A matched array, which is not drawn, subtracts IN from OUT. 22 pF calms the difference stage. "
               "ERROR leaves through its own protected driver.")
    t.net("DIFF", "ERROR")
    t.net("DIFF_M", "errMinus")
    out = t.point("ERROR.out", 2, 2, "DIFF", *amp["ERROR"][0])
    pole = t.part("errPole", 7, 2)
    minus = t.point("diff.minus", 12, 2, "DIFF_M", *amp["ERROR"][1])
    t.track(out, pole.a)
    t.track(pole.b, minus)
    t.track(minus, t.point("array.6", 18, 2, "DIFF_M", "errArray", 6))
    voltage_out(t, amp, "ERROR", 5.5)
    return t


def index_out(pop, amp):
    t = T.Tile("own", "INDEX voltage from pulses", 20, 21.5, pop,
               "Two filters of 4.7 kΩ and 10 nF turn the pulse width of GP15 into a voltage. The amplifier gains it by "
               "1.53 to 0.2 V per step. The lower row protects the jack.")
    for name, end in (("PWM", "PWM"), ("IDX_A", "idxA"), ("IDX_B", "idxB"), ("INDEX", "INDEX"), ("IDX_M", "idxGain"), ("GND", "GND")):
        t.net(name, end)
    pulse = t.point("PWM", 2, 2, "PWM", "cpu.processor", "PWM")
    one, two = t.part("idxOne", 6, 2), t.part("idxTwo", 12.5, 2)
    plus = t.point("INDEX.plus", 18, 2, "IDX_B", *amp["INDEX"][2])
    first, second = t.part("idxOneC", 9.2, 5, 90), t.part("idxTwoC", 15, 5, 90)
    t.track(pulse, one.a)
    t.track(one.b, two.a)
    t.track(two.b, plus)
    t.track((9.2, 2), first.a, net="IDX_A")
    t.track((15, 2), second.a, net="IDX_B")
    ground = t.point("cpu.gnd", 5, 6, "GND", "cpu.processor", 81)
    t.track(ground, first.b)
    t.track(first.b, second.b)
    out = t.point("INDEX.out", 2, 10, "INDEX", *amp["INDEX"][0])
    top = t.part("idxTop", 6.5, 10)
    minus = t.point("INDEX.fb", 10.5, 10, "IDX_M", *amp["INDEX"][1])
    foot = t.part("idxFoot", 15, 10)
    t.track(out, top.a)
    t.track(top.b, minus)
    t.track(minus, foot.a)
    t.track(foot.b, Y(6), second.b)
    voltage_out(t, amp, "INDEX", 14)
    return t


SIGNED = " Two more resistors to +REF lift ±5 V into the 0 to 3.2 V of the processor."


def version(key, pop):
    n, v, amp = int(key[1:4]), key[5:], slots(pop)
    if n == 142:
        first = control_in("in", "S-CV from the jack to the processor", "S-CV is added to SPARSE by the program." + SIGNED, pop, amp, "S-CV")
    elif n == 145:
        first = control_in("in", "D-CV from the jack to the processor", "D-CV is added to DIV by the program." + SIGNED, pop, amp, "D-CV")
    else:
        first = pitch_in(pop, amp)
    tiles = [first, outputs(pop, amp, {143: None, 144: "NEW"}.get(n, "MOVE"))]
    if key == "P141-Core":
        note = "One pull-up and one series resistor per lever. Up is the open contact and reads high, which means ON."
        tiles += [levers("ownw", "Seven levers for the white keys", note, pop, "C D E F G A B".split()),
                  levers("ownb", "Five levers for the black keys", note, pop, "CS DS FS GS AS".split())]
    elif key in ("P141-A", "P144-A"):
        name = "HOLD" if n == 141 else "NOW"
        t = T.Tile("own", f"{name} gate input", 27, 16.5, pop,
                   f"100 kΩ in series and a clamp protect the comparator. The 1 MΩ resistor separates the two switching levels of {name}. "
                   "20 kΩ and 10 kΩ set the middle at 1.67 V.")
        t.net("GND", "GND")
        gate_in(t, pop, amp, name, 2)
        tiles.append(t)
        if n == 144:
            t = T.Tile("ownwait", "WAIT output", 20, 10.5, pop, "WAIT is high while a note is waiting. It has the same driver as NEW.")
            t.net("GND", "GND")
            logic_out(t, amp, "WAIT", 2)
            tiles.append(t)
    elif key == "P141-B":
        tiles += [control_in("own", "ROOT from the jack to the processor", "ROOT moves the chosen note in whole semitones." + SIGNED, pop, amp, "ROOT"),
                  signed_knob("ownshift", "SHIFT and its negative reference",
                              "Two equal resistors make −5 V, so the centre click of SHIFT is 0 V." + SIGNED, pop, amp, "SHIFT")]
    elif key == "P142-Core":
        tiles.append(knobs("own", "SPARSE and ROOT to the processor", "SPARSE also feeds its lamp current through 2.2 kΩ, so the lamp "
                           "gets brighter with the voltage. Each input has a divider, 10 nF and a clamp.", pop, amp, ["SPARSE", "ROOT"]))
    elif key in ("P142-A", "P145-A"):
        name = "MINOR" if n == 142 else "SKIP"
        tiles.append(levers("own", f"{name} lever", f"This version adds the {name} lever and no other resistor. The rest is program.", pop, [name]))
    elif key == "P142-B":
        tiles += [error_out(pop, amp), signed_knob("ownfine", "FINE and its negative reference",
                  "Two equal resistors make −5 V, so the centre click of FINE is 0 V." + SIGNED, pop, amp, "FINE")]
    elif key == "P143-Core":
        t = T.Tile("own", "UP and DOWN outputs", 20, 20, pop, "Two equal drivers, one pulse for each direction. "
                   "A resistor keeps each pulse low while the processor starts.")
        t.net("GND", "GND")
        logic_out(t, amp, "UP", 2)
        logic_out(t, amp, "DOWN", 11.5)
        t.track((16, 8.5), SWITCH, Y(18), SWITCH, net="GND")
        tiles += [t, knobs("ownlean", "LEAN and HYST to the processor", "The two controls of the hand. LEAN moves the line, "
                           "HYST widens the band around it.", pop, amp, ["LEAN", "HYST"])]
    elif key == "P143-A":
        tiles.append(control_in("own", "L-CV from the jack to the processor", "L-CV is added to LEAN by the program." + SIGNED, pop, amp, "L-CV"))
    elif key == "P143-B":
        tiles.append(knobs("own", "GLIDE to the processor", "GLIDE is only a time for the program. The slide itself is made by the "
                           "converter, step by step.", pop, amp, ["GLIDE"]))
    elif key == "P144-Core":
        tiles.append(knobs("own", "DWELL and WIDTH to the processor", "Two equal rows for the two faders of the pair, each with "
                           "its lamp resistor.", pop, amp, ["DWELL", "WIDTH"]))
    elif key == "P144-B":
        tiles.append(control_in("own", "D-CV from the jack to the processor", "D-CV is added to DWELL by the program." + SIGNED, pop, amp, "D-CV"))
    elif key == "P145-Core":
        tiles += [knobs("own", "DIV and STRETCH to the processor", "DIV sets the number of steps, STRETCH the size of the octave. "
                        "STRETCH has its lamp resistor.", pop, amp, ["DIV", "STRETCH"]),
                  signed_knob("ownfine", "FINE and its negative reference",
                              "Two equal resistors make −5 V, so the centre click of FINE is 0 V." + SIGNED, pop, amp, "FINE")]
    else:
        tiles.append(index_out(pop, amp))
    return tiles
