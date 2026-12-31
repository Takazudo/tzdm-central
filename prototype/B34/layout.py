"""Hand layout of the PCB tiles for P166 to P170. Distances in mm, y down."""
from importlib import import_module

T = import_module("prototype.board-tools.tiles")
X, Y, SWITCH = T.X, T.Y, T.SWITCH
TITLE = "PCB tiles, P166 to P170"
INTRO = ("One input, the outputs and the part of the circuit that decides how each study feels: the stair level, the "
         "average in front of the note converter, the ladder, the decibel control and the filter's tuning. "
         "Chips and jacks appear as test points only.")
NO_OWN = {}

AMP, AMP2, AMP3, CMP = (f"pool.front.{x}" for x in ("amp.1", "amp.2", "amp.3", "cmp.1"))
REF, V5, CPU, DAC = ("reference.ic", 6), ("logic.ic", 1), "cpu.processor", "pair"
GROUND = ("reference.ic", 4)

INPUT = {"P166": 12, "P167": 10, "P168": 12, "P169": 3, "P170": 12}     # plus pin of IN's follower in AMP


def note(pop, model):
    t = T.Tile("in", "IN input", 19, 9, pop, "1 MΩ load and 4.7 kΩ in front of the clamp and the follower. "
               "±12 V at the tip leaves 0.8 mA for the clamp.")
    t.net("GND", "GND")
    T.cv_input(t, "frontiIN", .5, (AMP, INPUT[model]))
    return t


def outputs(pop, title, words, rows):
    """rows: (call, package, OUT pin, minus pin or None)"""
    high = sum(4 if minus is None else 12 for *_, minus in rows)
    t = T.Tile("out", title, 20, high + .5, pop, words)
    y = 0
    for call, package, out, minus in rows:
        if minus is None:
            T.audio_output(t, call, y, (package, out))
            y += 4
        else:
            T.cv_output(t, call, y, (package, out), (package, minus))
            y += 12
    return t


def gate(pop, ident, name, words):
    t = T.Tile(ident, f"{name} gate input", 28, 9, pop, words)
    t.net("GND", "GND")
    t.net("V5", "5V")
    row = T.gate_input(t, f"fronti{name}", .5, (CMP, 3), (CMP, 1))
    t.track(row["rail"], t.point("V5", 26, 2.5, "V5", *V5))
    return t


def shift(t, name, y):
    """5 V logic down to the processor: 20 kΩ over 20 kΩ and 10 kΩ. Returns the grounded pad."""
    t.net("LOGIC", name, f"fronti{name}/collector", because=f"The comparator on the front board drives {name} on the engine board.")
    t.net("GP8", "GP8")
    t.net("LOW", name + "low")
    parts = [t.part(name + "drop", 6, y), t.part(name + "foot", 11, y), t.part(name + "foot2", 16, y)]
    t.track(t.point(name + ".out", 2, y, "LOGIC", CMP, 1), parts[0].a)
    for a, b in zip(parts, parts[1:]):
        t.track(a.b, b.a)
    t.track((8.5, y), t.point("GP8", 8.5, y + 3, "GP8", CPU, "GP8"))
    return parts[2].b


def plug(pop, ident, name):
    t = T.Tile(ident, "Cable test", 23, 15.5, pop,
               f"GP14 sends a random pattern to the switched contact of {name}. If it comes back at GP8 the jack is empty.")
    t.net("GND", "GND")
    t.net("GP14", "GP14")
    t.net("PROBE", "PROBE")
    feed = t.part("probeFeed", 8, 3)
    rest = t.part("probeRest", 5, 6, 90)
    t.track(t.point("GP14", 2, 3, "GP14", CPU, "GP14"), feed.a)
    t.track((5, 3), rest.a, net="GP14")
    t.track(feed.b, t.point(name + ".TN", 16, 3, "PROBE", f"fronti{name}.panel", "TN"))
    foot = shift(t, name, 11)
    t.track(rest.b, Y(8.7), X(19), Y(11), net="GND")
    t.track(foot, t.point("GND", 21, 11, "GND", *GROUND))
    return t


def level(pop):
    t = T.Tile("own", "Stair level and its switch", 27, 29, pop,
               "Four equal arms make OUT = 4 DA − 5 V. The switch lets it pass once ARM is high. Until then 1 MΩ holds 0 V.")
    for name, end in dict(GND="GND", REF="+REF", DA="DA", PLUS="levelPlus", MINUS="levelMinus", LEVEL="LEVEL",
                          ARM="ARM", STAIR="STAIR").items():
        t.net(name, end)
    rf, cap = t.part("levelRF", 6, 3), t.part("levelRFc", 10, 6, 90)
    t.track(t.point("DAC.A", 2, 3, "DA", DAC, 2), rf.a)
    t.track(rf.b, t.point("LEVEL.plus", 15, 3, "PLUS", "pathamp1", 3))
    t.track((10, 3), cap.a, net="PLUS")
    g1, g2, ref = t.part("levelG1", 10, 11), t.part("levelG2", 10, 14), t.part("levelRef", 10, 17)
    back = t.part("levelBack", 17, 14, 180)
    t.track(g1.b, X(13.5), Y(17), ref.b)
    t.track(g2.b, back.b)
    t.track((13.5, 17), t.point("LEVEL.minus", 13.5, 20, "MINUS", "pathamp1", 2))
    t.track(back.a, t.point("LEVEL.out", 22, 14, "LEVEL", "pathamp1", 1))
    t.track(t.point("VREF", 2, 17, "REF", *REF), ref.a)
    t.track(cap.b, X(7), Y(14), g2.a)
    t.track((7, 11), g1.a, net="GND")
    t.track(t.point("GND", 3, 11, "GND", *GROUND), (7, 11))
    arm, mute = t.part("armRest", 8, 24, 180), t.part("mute", 18, 24, 180)
    t.track(t.point("ARM", 12, 24, "ARM", "pathmux1", 1), arm.a)
    t.track(mute.a, t.point("STAIR", 23, 24, "STAIR", "pathmux1", 2))
    t.track((23, 24), t.point("OUTB.plus", 23, 20, "STAIR", "pathamp1", 5))
    t.track((7, 14), Y(15), SWITCH, Y(20), SWITCH, arm.b, net="GND")
    t.track(arm.b, Y(27), X(15.5), Y(24), mute.b)
    return t


def difference(t, y, stem, plus, minus, out, package, pins, sources):
    """out = plus − minus with four equal arms. pins = OUT/−/+ of the amplifier. Returns the pads."""
    for name, end in (("SUBPLUS", plus), ("SUBMINUS", minus), ("SUBOUT", out), ("HALF", stem + "half"),
                      ("SENSE", stem + "sense")):
        t.net(name, end)
    top, ground = t.part(stem + "plus", 6, y), t.part(stem + "ground", 12, y)
    down, back = t.part(stem + "minus", 6, y + 7), t.part(stem + "feedback", 12, y + 7, 180)
    t.track(t.point(plus, 2, y, "SUBPLUS", *sources[0]), top.a)
    t.track(top.b, ground.a)
    t.track((9, y), t.point(out + ".plus", 9, y + 3, "HALF", package, pins[2]))
    t.track(t.point(minus, 2, y + 7, "SUBMINUS", *sources[1]), down.a)
    t.track(down.b, back.b)
    t.track((9, y + 7), t.point(out + ".minus", 9, y + 10, "SENSE", package, pins[1]))
    t.track(back.a, t.point(out + ".out", 17, y + 7, "SUBOUT", package, pins[0]))
    t.track(ground.b, t.point("GND", 17, y, "GND", *GROUND))
    return back.a


def rest(pop):
    t = T.Tile("own1", "IN minus OUT", 20, 15, pop, "Four equal arms subtract the stairs from the input. "
               "At opposite 0.1% limits they leave 10 mV.")
    t.net("GND", "GND")
    difference(t, 3, "RESTB", "IN", "OUTB", "RESTB", "pathamp1", (8, 9, 10), ((AMP, 14), ("pathamp1", 7)))
    s = T.Tile("own2", "REST output", 20, 12.5, pop, "Senses the tip behind its 1.5 kΩ, like OUT.")
    T.cv_output(s, "frontoREST", 0, (AMP2, 14), (AMP2, 13))
    return [t, s]


def average(pop):
    t = T.Tile("own1", "Average in front of the converter", 27, 29, pop,
               "Eight equal arms make (IN + 15 V)/8. Five equal parts make the 4 V reference from the same 5 V, "
               "so a drifting reference moves both.")
    for name, end in dict(GND="GND", REF="+REF", IN="IN", MEAN="MEAN", TAP1="refTap1", TAP2="refTap2",
                          TAP3="refTap3", TAP4="refTap4", REF4B="REF4B", SARREF="REF4").items():
        t.net(name, end)
    left = [t.part(f"average{i + 1}", 7, 3 + 3 * i) for i in range(4)]
    right = [t.part(f"average{i + 5}", 13, 3 + 3 * i, 180) for i in range(4)]
    t.track(t.point("IN", 2, 3, "IN", AMP, 8), left[0].a)
    t.track(t.point("VREF", 2, 12, "REF", *REF), left[3].a)
    t.track((4.5, 12), Y(6), left[1].a, net="REF")
    t.track((4.5, 9), left[2].a, net="REF")
    t.track((10, 3), t.point("MEAN.plus", 10, 15.5, "MEAN", "pathamp1", 5))
    for a, b in zip(left, right):
        t.track(a.b, b.b)
        t.track(b.a, X(15.5))
    t.track(right[0].a, t.point("GND", 19, 3, "GND", *GROUND))
    chain = [t.part(f"ref{i}", 4 + 4.5 * (i - 1), 22) for i in range(1, 6)]
    for a, b in zip(chain, chain[1:]):
        t.track(a.b, b.a)
    t.track((15.5, 3), Y(18.5), X(chain[0].a.x), chain[0].a, net="GND")
    t.track((4.5, 12), Y(14), SWITCH, X(chain[4].b.x), SWITCH, chain[4].b, net="REF")
    t.track((19.75, 22), t.point("REF4B.plus", 19.75, 25.5, "TAP4", "pathamp1", 3))
    feed = t.part("refFeed", 9, 26)
    t.track(t.point("REF4B.out", 4, 26, "REF4B", "pathamp1", 1), feed.a)
    t.track(feed.b, t.point("SAR.ref", 14, 26, "SARREF", "sar", 1))
    return t


def pitch(pop, ident, pins=(10, 9, 8)):
    plus, minus, out = pins
    t = T.Tile(ident, "Pitch output stage", 27, 18, pop,
               "51 kΩ and 3.01 kΩ over 51 kΩ stretch 2.5 V to 5.2 V. Two 1 MΩ lift the lowest note away from DAC code zero. "
               "The 0.1% parts here carry most of the pitch drift.")
    for name, end in dict(GND="GND", REF="+REF", DA="DA", PLUS="pitchPlus", MINUS="pitchMinus", TRIM="pitchTrim",
                          LEVEL="PITCHLEVEL", LIFT="pedestalTap").items():
        t.net(name, end)
    rf, cap = t.part("pitchRF", 6, 3), t.part("pitchRFc", 10, 6, 90)
    t.track(t.point("DAC.A", 2, 3, "DA", DAC, 2), rf.a)
    t.track(rf.b, t.point("PITCH.plus", 15, 3, "PLUS", "pathamp1", plus))
    t.track((10, 3), cap.a, net="PLUS")
    foot, add, top = t.part("pitchFoot", 7, 11, 180), t.part("pitchAdd", 14, 11, 180), t.part("pitchTop", 19, 11, 180)
    t.track(foot.a, t.point("PITCH.minus", 10.5, 11, "MINUS", "pathamp1", minus))
    t.track((10.5, 11), add.b)
    t.track(add.a, top.b)
    t.track(top.a, t.point("PITCH.out", 24, 11, "LEVEL", "pathamp1", out))
    one, two = t.part("pedestal1", 6, 15), t.part("pedestal2", 10.5, 15)
    t.track(t.point("VREF", 2, 15, "REF", *REF), one.a)
    t.track(one.b, two.a)
    t.track(two.b, X(12.5), Y(11), net="MINUS")
    t.track(t.point("GND", 2, 11, "GND", *GROUND), foot.b)
    t.track(cap.b, X(4), Y(11))
    return t


def scan(pop, words):
    t = T.Tile("own2", "F-CV on its way to the processor", 21, 12, pop, words)
    for name, end in dict(GND="GND", REF="+REF", FCV="F-CV", GP42="GP42").items():
        t.net(name, end)
    feed, bias, guard = t.part("GP42feed", 6, 3), t.part("GP42bias", 6, 6), t.part("GP42guard", 6, 9)
    load, hold = t.part("GP42load", 13, 3), t.part("GP42hold", 13, 6)
    t.track(t.point("F-CV", 2, 3, "FCV", AMP, 14), feed.a)
    t.track(t.point("VREF", 2, 7.5, "REF", *REF), X(3.6), Y(6), bias.a)
    t.track((3.6, 7.5), Y(9), guard.a, net="REF")
    t.track(feed.b, load.a)
    t.track((9.5, 3), Y(9), guard.b, net="GP42")
    t.track(bias.b, hold.a)
    t.track((9.5, 9), t.point("GP42", 13, 9, "GP42", CPU, "GP42"))
    t.track(load.b, X(16), Y(6), hold.b)
    t.track((16, 3), t.point("GND", 19, 3, "GND", *GROUND))
    return t


def fair(pop):
    t = T.Tile("own", "FAIR switch", 22, 6, pop,
               "The switch pulls the line to ground, 10 kΩ pulls it up. These two resistors are all that B adds. The rest is a rule in the processor.")
    for name, end in dict(V32="3V2", SENSE="fronttFAIR/sense", GPIO="fronttFAIR/GPIO").items():
        t.net(name, end)
    pull, series = t.part("fronttFAIR.pull", 6, 3), t.part("fronttFAIR.series", 15, 3)
    t.track(t.point("3V2", 2, 3, "V32", "cpu.ldo", 5), pull.a)
    t.track(pull.b, t.point("FAIR", 10.5, 3, "SENSE", "fronttFAIR.panel", 2))
    t.track((10.5, 3), series.a)
    t.track(series.b, t.point("GPIO", 19.5, 3, "GPIO", CPU, "GPIO"))
    return t


def ladder(pop):
    t = T.Tile("own1", "Six lines between TOP and BOTTOM", 28, 28.5, pop,
               "One chain of five equal parts, so the lines cannot change places. The 1 MΩ pads load both levers like the "
               "feedback loads the input.")
    for name, end in dict(GND="GND", TOP="TOP", TOPTAP="TOPtap", TOPB="TOPB", BOTTOM="BOTTOM", BOTTAP="BOTTOMtap",
                          BOTTOMB="BOTTOMB", LINE2="LINE2", LINE3="LINE3", LINE4="LINE4", LINE5="LINE5").items():
        t.net(name, end)
    for y, name, tap, source, plus in ((3, "TOP", "TOPTAP", 2, 5), (12, "BOTTOM", "BOTTAP", 6, 10)):
        arm, pad = t.part(name + "arm", 6, y), t.part(name + "pad", 10, y + 3, 90)
        t.track(t.point(name + ".E", 2, y, name, AMP, source), arm.a)
        t.track(arm.b, t.point(name + ".plus", 14, y, tap, "pathamp1", plus))
        t.track((10, y), pad.a, net=tap)
        t.track(pad.b, X(16.5), net="GND")
    t.track((16.5, 7), Y(16), t.point("GND", 16.5, 19, "GND", *GROUND))
    rung = {k: t.part(f"rung{k}", 21, 26 - 4 * k, 270) for k in range(1, 6)}
    t.track(rung[5].b, t.point("TOPB", 21, 2, "TOPB", "pathamp1", 7))
    t.track(rung[1].a, t.point("BOTTOMB", 21, 26.5, "BOTTOMB", "pathamp1", 8))
    for k in range(1, 5):
        t.track(rung[k].b, rung[k + 1].a)
        y = 24 - 4 * k
        t.track((21, y), t.point(f"LINE{k + 1}", 25.5, y, f"LINE{k + 1}", f"pathcmp{k + 1}", 2))
    return t


def lane(pop):
    t = T.Tile("own2", "One lane and its band", 26, 26.5, pop,
               "The first comparator switches the band onto its own input. The second reads the first, so gate and band "
               "agree. Five more lanes look the same.")
    for name, end in dict(GND="GND", REF="+REF", HYST="HYST", TAP="hystTap", SLICE="SLICE", INB="INB", P1="P1", H1="H1",
                          BAND="BAND", V5="5V", ON1="ON1").items():
        t.net(name, end)
    top, low, foot = t.part("hystTop", 6, 3), t.part("hystMin", 6, 6), t.part("hystFoot", 12, 6)
    t.track(t.point("HYST", 2, 3, "HYST", AMP, 8), top.a)
    t.track(top.b, t.point("BAND.plus", 14, 3, "TAP", "pathamp1", 12))
    t.track(low.b, foot.a)
    t.track((9, 3), Y(6), net="TAP")
    upper, lower = t.part("sliceTop", 6, 10), t.part("sliceFoot", 12, 10)
    t.track(t.point("VREF", 2, 8, "REF", *REF), X(3.6), Y(6), low.a)
    t.track((3.6, 8), Y(10), upper.a, net="REF")
    t.track(upper.b, lower.a)
    t.track((9, 10), t.point("SLICE", 9, 13, "SLICE", "pathcmp1", 6))
    t.track(foot.b, X(15.5), Y(10), lower.b)
    t.track((15.5, 8), t.point("GND", 19, 8, "GND", *GROUND))
    inp, back = t.part("lane1in", 6, 17), t.part("lane1back", 12, 17, 180)
    band, pull = t.part("lane1band", 18, 17, 180), t.part("lane1pull", 6, 24)
    t.track(t.point("INB", 2, 17, "INB", "pathamp1", 1), inp.a)
    t.track(inp.b, back.b)
    t.track((9, 17), t.point("P1", 9, 20, "P1", "pathcmp1", 3))
    t.track(back.a, band.b)
    t.track((15, 17), t.point("H1", 15, 20, "H1", "pathcmp1", 1))
    t.track(band.a, t.point("BAND.out", 23, 17, "BAND", "pathamp1", 14))
    t.track(t.point("V5", 2, 24, "V5", *V5), pull.a)
    t.track(pull.b, t.point("ON1", 11, 24, "ON1", "pathcmp1", 7))
    return t


def dot(pop):
    t = T.Tile("own", "DOT switch and direction", 25, 19, pop,
               "10 ms keep the bouncing switch quiet. DIR tells the dot rule which end of the ladder is up.")
    for name, end in dict(GND="GND", V5="5V", DOTC="DOTC", DOTIN="DOTRC", TOPB="TOPB", DIRP="DIRP", DIR="DIR").items():
        t.net(name, end)
    pull, rc, hold = t.part("dotPull", 6, 3), t.part("dotRC", 12, 3), t.part("dotHold", 16, 6, 90)
    t.track(t.point("V5", 2, 3, "V5", *V5), pull.a)
    t.track(pull.b, rc.a)
    t.track((9, 3), t.point("DOT.2", 9, 6.5, "DOTC", "parttDOT", 2))
    t.track(rc.b, t.point("NAND.in", 20, 3, "DOTIN", "timenand1", 1))
    t.track((16, 3), hold.a, net="DOTIN")
    t.track(hold.b, t.point("GND", 16, 10, "GND", *GROUND))
    inp, back, up = t.part("dirIn", 6, 14), t.part("dirBack", 12, 14, 180), t.part("DIRpull", 18, 14, 180)
    t.track(t.point("TOPB", 2, 14, "TOPB", "pathamp1", 7), inp.a)
    t.track(inp.b, back.b)
    t.track((9, 14), t.point("DIR.plus", 9, 17, "DIRP", "pathcmp7", 3))
    t.track(back.a, up.b)
    t.track((15, 14), t.point("DIR", 15, 17, "DIR", "pathcmp7", 1))
    t.track(up.a, X(23), Y(12), X(3.9), Y(3), net="V5")
    return t


def decibel(pop):
    t = T.Tile("own1", "Decibel control", 25, 18, pop,
               "VC = 3.54 V − 1.43 DA. With the converter at zero the cell is shut, whatever the processor does.")
    for name, end in dict(GND="GND", REF="+REF", BIASA="biasA", BIASB="biasB", PLUS="vcPlus", DA="DA", MINUS="vcMinus",
                          MID="vcMid", VC="VC").items():
        t.net(name, end)
    chain = [t.part(f"bias{i + 1}", 6 + 4.5 * i, 3) for i in range(3)]
    foot = t.part("biasFoot", 18, 6, 90)
    t.track(t.point("VREF", 2, 3, "REF", *REF), chain[0].a)
    t.track(chain[0].b, chain[1].a)
    t.track(chain[1].b, chain[2].a)
    t.track(chain[2].b, t.point("VC.plus", 22, 3, "PLUS", "pathamp1", 3))
    t.track((18, 3), foot.a, net="PLUS")
    t.track(foot.b, X(22), t.point("GND", 22, 7, "GND", *GROUND))
    inp, two, one = t.part("vcIn", 6, 12), t.part("vcBack2", 12, 12, 180), t.part("vcBack1", 17, 12, 180)
    slow = t.part("vcSlow", 14.5, 15.5, 180)
    t.track(t.point("DAC.A", 2, 12, "DA", DAC, 2), inp.a)
    t.track(inp.b, two.b)
    t.track((9, 12), t.point("VC.minus", 9, 8.5, "MINUS", "pathamp1", 2))
    t.track(two.a, one.b)
    t.track(one.a, t.point("VC.out", 22, 12, "VC", "pathamp1", 1))
    t.track(slow.a, X(20), Y(12), net="VC")
    t.track(slow.b, X(9), Y(12), net="MINUS")
    return t


def cell(pop):
    t = T.Tile("own2", "Gain cell and the way back to volts", 27, 24, pop,
               "The cell works on currents: 51 kΩ in, 51 kΩ back. 499 Ω and 560 pF keep its input quiet. 22 pF ends each loop.")
    for name, end in dict(GND="GND", IN="IN", CELLIN="gainI", CELLZ="gainZ", SUM="turnsum", TURN="turn", MINUS="OUTBminus",
                          OUTB="OUTB").items():
        t.net(name, end)
    feed, damp, stable = t.part("gainfeed", 6, 3), t.part("gaindamp", 9, 6, 90), t.part("gainstable", 9, 10, 90)
    t.track(t.point("IN", 2, 3, "IN", AMP, 1), feed.a)
    t.track(feed.b, t.point("CELL.in", 13, 3, "CELLIN", "cell1", 2))
    t.track((9, 3), damp.a, net="CELLIN")
    t.track(damp.b, stable.a)
    t.track(stable.b, t.point("GND", 5, 11, "GND", "cell1", 8))
    fb, pole = t.part("turnfb", 19, 8.5, 180), t.part("turnpole", 19, 5.5, 180)
    t.track(t.point("CELL.out", 14, 8.5, "SUM", "cell1", 4), fb.b)
    t.track((14, 8.5), t.point("turn.minus", 14, 12, "SUM", "pathamp1", 6))
    t.track(pole.b, X(16.5), Y(8.5), net="SUM")
    t.track(fb.a, t.point("turn.out", 24, 8.5, "TURN", "pathamp1", 7))
    t.track(pole.a, X(21.7), Y(8.5), net="TURN")
    inp, back, comp = t.part("OUTBin1", 6, 18), t.part("OUTBfb", 13, 18, 180), t.part("OUTBcomp", 13, 21.5, 180)
    t.track((24, 8.5), Y(14.5), X(3), Y(18), inp.a, net="TURN")
    t.track(inp.b, back.b)
    t.track((9, 18), t.point("OUTB.minus", 9, 21.5, "MINUS", "pathamp1", 9))
    t.track((9, 21.5), comp.b, net="MINUS")
    t.track(back.a, t.point("OUTB.out", 19, 18, "OUTB", "pathamp1", 8))
    t.track(comp.a, X(16.5), Y(18), net="OUTB")
    return t


def crossing(pop):
    t = T.Tile("own", "Where IN crosses 0 V", 26, 21, pop,
               "Both sides of the comparator sit at half of 5 V, so a single-supply part can see a crossing at 0 V. "
               "CROSS then steps down to 3 V logic.")
    for name, end in dict(GND="GND", REF="+REF", IN="IN", PLUS="zeroPlus", MINUS="zeroMinus", V5="5V", CROSS="CROSS",
                          GP9="GP9", LOW="CROSSlow").items():
        t.net(name, end)
    inp, lift = t.part("zeroIn", 6, 3), t.part("zeroLift", 6, 6)
    mid, foot = t.part("zeroMid1", 6, 9), t.part("zeroMid2", 12, 9)
    t.track(t.point("IN", 2, 3, "IN", AMP, 1), inp.a)
    t.track(inp.b, t.point("ZERO.plus", 14, 3, "PLUS", "pathcmp1", 3))
    t.track(lift.b, X(9), Y(3), net="PLUS")
    t.track(t.point("VREF", 2, 7.5, "REF", *REF), X(3.6), Y(6), lift.a)
    t.track((3.6, 7.5), Y(9), mid.a, net="REF")
    t.track(mid.b, foot.a)
    t.track((9, 9), t.point("ZERO.minus", 9, 12, "MINUS", "pathcmp1", 2))
    t.track(foot.b, t.point("GND", 18, 9, "GND", *GROUND))
    pull, drop = t.part("CROSSpull", 6, 16), t.part("CROSSdrop", 12, 16)
    upper, lower = t.part("CROSSfoot", 17, 16), t.part("CROSSfoot2", 22, 16)
    t.track(t.point("V5", 2, 16, "V5", *V5), pull.a)
    t.track(pull.b, drop.a)
    t.track((9, 16), t.point("CROSS", 9, 19, "CROSS", "pathcmp1", 1))
    t.track(drop.b, upper.a)
    t.track((14.5, 16), t.point("GP9", 14.5, 19, "GP9", CPU, "GP9"))
    t.track(upper.b, lower.a)
    t.track(lower.b, Y(9), X(18), net="GND")
    return t


def law(pop):
    t = T.Tile("own1", "Tuning law of the filter", 28, 18, pop,
               "The 1 kΩ PTC in the feedback follows the temperature law of the gain cells. It must lie beside them. "
               "On this drawing it only shows its place in the loop.")
    for name, end in dict(DB="DB", TAP="tuneTap", MINUS="tuneMinus", MID="tuneMid", LAW="LAW", SUM="scaleMinus",
                          HALF="scaleTap", VCF="VCF").items():
        t.net(name, end)
    a, b = t.part("tuneA", 6, 3), t.part("tuneB", 10.5, 3)
    pad, ptc, pole = t.part("tunePad", 16, 3, 180), t.part("tunePTC", 20.5, 3, 180), t.part("tunePole", 18, 6.5, 180)
    t.track(t.point("DAC.B", 2, 3, "DB", DAC, 9), a.a)
    t.track(a.b, b.a)
    t.track(b.b, pad.b)
    t.track(pad.a, ptc.b)
    t.track(ptc.a, t.point("LAW.out", 25.5, 3, "LAW", "pathamp1", 7))
    t.track((13.3, 3), Y(6.5), t.point("LAW.minus", 10, 6.5, "MINUS", "pathamp1", 6))
    t.track(pole.b, X(13.3), net="MINUS")
    t.track(pole.a, X(23.5), Y(3), net="LAW")
    inp, low, high = t.part("scaleIn", 6, 12), t.part("scaleB", 12, 12, 180), t.part("scaleA", 17, 12, 180)
    slow = t.part("scalePole", 14.5, 15.5, 180)
    t.track((23.5, 6.5), Y(9), X(3), Y(12), inp.a, net="LAW")
    t.track(inp.b, low.b)
    t.track((9, 12), t.point("VCF.minus", 9, 15.5, "SUM", "pathamp1", 9))
    t.track(low.a, high.b)
    t.track(high.a, t.point("VCF.out", 23, 12, "VCF", "pathamp1", 8))
    t.track(slow.a, X(20), Y(12), net="VCF")
    t.track(slow.b, (9, 15.5), net="SUM")
    return t


def loss(pop):
    t = T.Tile("own2", "What makes the ring die away", 28, 27, pop,
               "IN minus BP is the only thing that feeds the loop. Three 1 MΩ keep a rest of it that RING cannot turn off, "
               "so the filter never runs away.")
    for name, end in dict(GND="GND", FLOORA="floorA", FLOORB="floorB", HPSUM="HPsum", LP="LP", HP="HP").items():
        t.net(name, end)
    out = difference(t, 3, "LOSS", "IN", "BP", "LOSS", "pathamp2", (1, 2, 3), ((AMP, 14), ("pathamp2", 8)))
    floors = [t.part(f"floor{i + 1}", 6 + 4.5 * i, 17.5) for i in range(3)]
    t.track((15, out.y), Y(15), X(4), Y(17.5), floors[0].a, net="SUBOUT")
    t.track(floors[0].b, floors[1].a)
    t.track(floors[1].b, floors[2].a)
    loop, fb, pole = t.part("loop", 6, 22), t.part("HPfb", 21, 17.5, 180), t.part("HPpole", 21, 21, 180)
    t.track(floors[2].b, fb.b)
    t.track(t.point("LP", 2, 22, "LP", "pathamp2", 14), loop.a)
    t.track(loop.b, X(18), Y(17.5), net="HPSUM")
    t.track(pole.b, X(18), net="HPSUM")
    t.track((12, 22), t.point("HP.minus", 12, 25, "HPSUM", "pathamp2", 6))
    t.track(fb.a, t.point("HP.out", 25.5, 17.5, "HP", "pathamp2", 7))
    t.track(pole.a, X(23.5), Y(17.5), net="HP")
    return t


def strike(pop):
    t = T.Tile("own2", "HIT to the processor and back to the filter", 23, 16.5, pop,
               "PING closes a switch for half a period of the note. 100 kΩ from the reference then sets the strength.")
    for name, end in dict(GND="GND", REF="+REF", PING="PING", GP15="GP15", STRTAP="strikeTap").items():
        t.net(name, end)
    foot = shift(t, "HIT", 3)
    t.track(foot, t.point("GND", 20.5, 3, "GND", *GROUND))
    damp, down = t.part("edgePING", 6, 10, 180), t.part("pingRest", 14, 10)
    t.track(t.point("GP15", 2, 10, "GP15", CPU, "GP15"), damp.b)
    t.track(damp.a, t.point("PING", 10, 10, "PING", "pathmux1", 1))
    t.track((10, 10), down.a)
    t.track(down.b, X(17.8), Y(3), net="GND")
    hit = t.part("strike", 6, 14)
    t.track(t.point("VREF", 2, 14, "REF", *REF), hit.a)
    t.track(hit.b, t.point("STRIKE", 11, 14, "STRTAP", "pathmux1", 3))
    return t


def landing(pop):
    t = T.Tile("own", "MOVE gate", 20, 14.5, pop,
               "10 kΩ to ground keeps MOVE low until the processor drives GP12. The comparator turns 3 V logic into 5 V.")
    for name, end in dict(GND="GND", V5="5V", GP12="GP12", MOVEC="MOVE").items():
        t.net(name, end)
    T.audio_output(t, "frontoMOVE", 0, (AMP3, 1))
    pull, down = t.part("MOVEpull", 6, 7), t.part("MOVErest", 6, 11.5)
    t.track(t.point("V5", 2, 7, "V5", *V5), pull.a)
    t.track(pull.b, t.point("MOVE.out", 11, 7, "MOVEC", "braincmp1", 1))
    t.track((11, 7), t.point("send.plus", 15, 7, "MOVEC", AMP3, 3))
    t.track(t.point("GP12", 2, 11.5, "GP12", "braincmp1", 3), down.a)
    t.track(down.b, t.point("GND", 11, 11.5, "GND", *GROUND))
    return t


def version(key, pop):
    model, v = key.split("-")
    tiles = [note(pop, model)]
    if model == "P166":
        tiles.append(outputs(pop, "OUT and EDGE outputs", "OUT senses the tip behind 1.5 kΩ. EDGE does not need to.",
                             [("frontoOUT", AMP2, 7, 6), ("frontoEDGE", AMP2, 8, None)]))
        tiles += {"Core": lambda: [level(pop)], "B": lambda: rest(pop),
                  "A": lambda: [gate(pop, "own1", "CLK", "CLK rises at 1.83 V and falls at 1.33 V."), plug(pop, "own2", "CLK")]}[v]()
    elif model == "P167":
        rows = [(AMP, 14, 13), (AMP2, 1, None), (AMP2, 7, None)]
        if v == "A":
            rows = [(AMP2, 1, 2), (AMP2, 7, None), (AMP2, 8, None)]
        tiles.append(outputs(pop, "Note and winner outputs", "OUT must hold its cents into any load, so it senses the tip.",
                             [(name, *row) for name, row in zip(("frontoOUT", "frontoUPPER", "frontoLOWER"), rows)]))
        if v == "Core":
            tiles += [average(pop), pitch(pop, "own2")]
        elif v == "B":
            tiles.append(fair(pop))
        else:
            fcv = T.Tile("own1", "F-CV input", 19, 9, pop, "Same front end as IN.")
            fcv.net("GND", "GND")
            T.cv_input(fcv, "frontiF-CV", .5, (AMP, 12))
            tiles += [fcv, scan(pop, "Four arms fold ±5 V into 0.2…2.2 V. Without a cable GP42 rests in the middle.")]
    elif model == "P168":
        rows = [(f"frontoG{k}", AMP2 if k < 5 else AMP3, (1, 7, 8, 14, 1, 7)[k - 1], None) for k in range(1, 7)]
        tiles.append(outputs(pop, "Six gate outputs", "Plain 1.5 kΩ behind each follower. A gate loses 13% into 10 kΩ.", rows))
        tiles += {"Core": lambda: [ladder(pop), lane(pop)], "A": lambda: [dot(pop)],
                  "B": lambda: [gate(pop, "own", "LATCH", "High holds the six gates. The same comparator as every gate input.")]}[v]()
    elif model == "P169":
        tiles.append(outputs(pop, "OUT and MOVE outputs", "Audio needs no sense line. 1.5 kΩ limit a short to ground.",
                             [("frontoOUT", AMP2, 7, None), ("frontoMOVE", AMP2, 8, None)]))
        tiles += {"Core": lambda: [decibel(pop), cell(pop)], "A": lambda: [crossing(pop)],
                  "B": lambda: [gate(pop, "own1", "CLK", "Every rising edge lets the ladder go one rung."), plug(pop, "own2", "CLK")]}[v]()
    else:
        rows = [("frontoPITCH", AMP2, 7, 6), ("frontoOUT", AMP2, 8, None)]
        if v == "B":
            rows = [("frontoPITCH", AMP2, 8, 9), ("frontoOUT", AMP2, 14, None)]
        tiles.append(outputs(pop, "PITCH and OUT outputs", "PITCH senses its tip, because an oscillator listens to every cent.", rows))
        tiles += {"Core": lambda: [law(pop), loss(pop), pitch(pop, "own3", (3, 2, 1))], "B": lambda: [landing(pop)],
                  "A": lambda: [gate(pop, "own1", "HIT", "A strike begins when HIT passes 1.83 V."), strike(pop)]}[v]()
    return tiles
