"""Hand layout of the tiles of P156 to P160. Strips are 8.5 mm high, ground runs along the foot of each."""
from importlib import import_module
import json

T = import_module("prototype.board-tools.tiles")
X, Y, SWITCH, Pad = T.X, T.Y, T.SWITCH, T.Pad
TITLE = "PCB tiles, P156 to P160"
INTRO = """Fifteen generator projects, one for each version. Every version has the input that decides when or what it plays, the pitch output with its reference, its triggers, and a tile of its own. Core's own tile shows the controls that make the study what it is. The own tile of A and B shows only what that version adds, so their other Core controls are not drawn again.

* The pitch output is the same circuit in all fifteen. Compare the `in` and `own` tiles to see the difference between studies.
* All of `ratio` appears as eight test points, because the generator has no resistor array. Pins 1-8 are the feedback element, 2-7 and 3-6 go to ground, 4-5 goes to the reference.
* Pins of the DAC, amplifiers, comparators, arrays, faders, dials and three-pin diodes are numbers from their datasheets. A test point on the processor, a board connector or the BAV199 clamp has the net name in place of a number.
* The dividers and filters of the converter are on the engine board of the module. Here they sit next to the front parts that feed them, so the path can be read in one picture. The connector between the boards is left out."""
NO_OWN = {}
STRIP = 8.5
GROUND_X = 3.7


def stem(n):
    return n.replace("-", "")


class Sheet(T.Tile):
    """A tile made of strips. It keeps the places where ground and 3V2 can change to the back."""

    def __init__(self, ident, title, strips, pop, note, width=34.9, height=None):
        super().__init__(ident, title, width, height or STRIP*strips, pop, note)
        self.grounds, self.feeds = [], []
        self.net("GND", "GND")

    def ends(self, **names):
        for name, end in names.items():
            if name not in self.nets:
                self.net(name, end)

    def section(self, output):
        """Package and out/minus/plus pins of the amplifier or comparator that makes this net."""
        for instance, row in self.pop.items():
            for used in (json.loads(row["channels"]) or {}).get("used", []):
                if used["function"].split()[0] == output:
                    return instance, *map(int, used["slot"].split("/"))
        raise KeyError(output)

    def down(self, instance, x, y):
        """An upright part under a track at y, with its lower end taken to the ground track."""
        part = self.part(instance, x, y+2.5, 90)
        self.track((x, y), part.a, net=part.a.net)
        self.track(part.b, Y(y+5))
        return part

    def foot(self, y, right, name, instance, pin):
        """Ground track of one strip, from the test point on the left."""
        self.track(self.point(name, 2, y+5, "GND", instance, pin), X(right))
        self.grounds.append((GROUND_X, y+5))

    def close(self):
        """Join the strips on the back: ground in one column, 3V2 further right."""
        for net, spots, drop in (("GND", self.grounds, 0), ("V3", self.feeds, 2.4)):
            if len(spots) < 2:
                continue
            vias = [(x, y+drop) for x, y in spots]
            for start, via in zip(spots, vias):
                self.track(start, via, SWITCH, net=net)
            for a, b in zip(vias, vias[1:]):
                self.track(a, Y(b[1]), X(b[0]), layer="B.Cu", net=net)
        return self


def cable(t, n, row):
    """Pitch or CV jack: 1 MΩ load, 4.7 kΩ into the clamp and the follower."""
    y, s = STRIP*row+2, stem(n)
    t.ends(**{s+"_T": n+"tip", s+"_S": n+"sense"})
    arm = t.part(n+"arm", 8, y)
    t.track(t.point(s+".T", 2, y, s+"_T", "jack"+n, "T"), arm.a)
    t.down(n+"load", 5, y)
    amp, _, _, plus = t.section(n+"buf")
    t.track(arm.b, t.point(s+".plus", 11.5, y, s+"_S", amp, plus),
            t.point(s+".clamp", 11.5, y+2.6, s+"_S", n+"clamp", n+"sense"))
    t.foot(y, 5, s+".S", "jack"+n, "S")


def scale(t, n, row, own_ground=False):
    """Follower to converter pin. Two arms halve a pitch, a third arm to 3V2 lifts a voltage that can be negative."""
    y, s = STRIP*row+2, stem(n)
    signed = n+"lift" in t.pop
    t.ends(**{s+"_F": n+"buf", s+"_A": n+"adc"})
    amp, out, _, _ = t.section(n+"buf")
    top = t.part(n+"top", 19, y)
    t.track(t.point(s+".buf", 15.5, y, s+"_F", amp, out), top.a)
    t.track(top.b, X(29.5 if signed else 27.5))
    t.down(n+"foot", 22, y)
    t.down(n+"store", 24.5, y)
    t.track((27.5, y), t.point(s+".adc", 27.5, y+2.6, s+"_A", n+"catch", 3), net=s+"_A")
    if signed:
        t.ends(V3="3V2")
        lift = t.part(n+"lift", 30.5, y, 180)
        t.track(lift.a, t.point(s+".3V2", 31.5, y+2.6, "V3", n+"catch", 2))
        t.feeds.append((31.5, y+2.6))
    t.track((5, y+5), X(24.5), net="GND")


def event(t, n, row, feed=None):
    """Trigger jack with hysteresis. Where the module can tell a cable, the probe feeds the jack's switch."""
    y, s = STRIP*row+2, stem(n)
    t.ends(V3="3V2", **{s+"_T": n+"tip", s+"_P": n+"plus", s+"_Q": n+"Q"})
    arm, hyst, pull = t.part(n+"arm", 8, y), t.part(n+"hyst", 14, y, 180), t.part(n+"pull", 18.5, y, 180)
    t.track(t.point(s+".T", 2, y, s+"_T", "jack"+n, "T"), arm.a)
    t.down(n+"load", 5, y)
    pair, out, _, plus = t.section(n+"Q")
    t.track(arm.b, hyst.b)
    t.track((10.5, y), t.point(s+".plus", 10.5, y+2.6, s+"_P", pair, plus), net=s+"_P")
    t.track((13, y), t.point(s+".clamp", 13, y+2.6, s+"_P", n+"clamp", 3), net=s+"_P")
    t.track(hyst.a, pull.b)
    t.track((16.8, y), t.point(s+".Q", 16.8, y+2.6, s+"_Q", pair, out), net=s+"_Q")
    t.track(pull.a, t.point("3V2", 22, y, "V3", *feed) if feed else X(22))
    t.feeds.append((22, y))
    t.foot(y, 5, s+".S", "jack"+n, "S")
    if "probe"+n in t.pop:
        probe(t, n, row)


def probe(t, n, row):
    y, s = STRIP*row+2, stem(n)
    t.ends(PROBE="PROBE", **{s+"_N": "PROBE"+n})
    series = t.part("probe"+n, 29, y)
    t.track(t.point("PROBE.pin", 25.5, y+2.6, "PROBE", "cpu.processor", "PROBE"),
            t.point("PROBE.clamp", 25.5, y, "PROBE", "probeCatch", 3), series.a)
    t.track(series.b, t.point(s+".TN", 33, y, s+"_N", "jack"+n, "TN"))


def trip(t, row, *events):
    """Half of 3V2, the switching level of the listed comparators."""
    y = STRIP*row+2
    t.ends(V3="3V2", TRIP="TRIP")
    top = t.part("tripTop", 12.5, y)
    t.track(t.point("TRIP.3V2", 9, y, "V3", "cpu.ldo", 5), top.a)
    t.feeds.append((9, y))
    t.down("tripFoot", 16, y)
    t.down("tripStore", 18.5, y)
    spots = [t.point(stem(n)+".minus", 21.5+3*i, y, "TRIP", t.section(n+"Q")[0], t.section(n+"Q")[2])
             for i, n in enumerate(events)]
    t.track(top.b, *spots)
    t.foot(y, 18.5, "pair.GND", t.section(events[0]+"Q")[0], 4)


def lamp(t, n, row):
    """The follower keeps the voltage on 2.2 kΩ equal to the wiper, so the lamp current is the wiper voltage."""
    y, s = STRIP*row+2, stem(n)
    t.ends(**{s+"_L": n+"lamp"})
    amp, _, minus, _ = t.section(n+"anode")
    t.track(t.point(s+".E", 17, y, s+"_L", "track"+n, "E"), t.point(s+".minus", 23, y, s+"_L", amp, minus))
    t.down(n+"glow", 20, y)


def wiper(t, n, row, x=0):
    """Fader, dial or reference copy to its converter pin through 1 kΩ and 10 nF."""
    y, s = STRIP*row+2, stem(n)
    source, instance, pin = n+"wip", ("track" if "track"+n in t.pop else "dial")+n, 2
    ground = instance, 1
    if n == "VREF":
        source = pin = n+"far"
        instance, ground = mate(t.pop, source), ("pitchDAC", 4)
    t.ends(**{s+"_W": source, s+"_A": n+"adc"})
    iso = t.part(n+"iso", x+5.5, y)
    t.track(t.point(s+".in", x+2, y, s+"_W", instance, pin), iso.a)
    t.track(iso.b, t.point(s+".adc", x+12, y, s+"_A", "cpu.processor", n+"adc"))
    t.down(n+"store", x+9, y)
    if x:
        t.track((9, y+5), X(x+9), net="GND")
    else:
        t.foot(y, 20 if n+"glow" in t.pop else 9, s+".GND", *ground)
    if n+"glow" in t.pop:
        lamp(t, n, row)


def mate(pop, net):
    return next(i for i, r in pop.items() if i.startswith("mate") and i.endswith(".socket")
                and net in r["terminals"].split(" / "))


def gate(t, n, row):
    """3.2 V logic, divided, then a gain of two behind 1.5 kΩ."""
    y, s = STRIP*row+2, stem(n)
    t.ends(**{s: n, s+"_D": n+"div", s+"_O": n+"drv", s+"_F": n+"fb", s+"_T": n+"tip"})
    amp, out, minus, plus = t.section(n+"drv")
    top, limit = t.part(n+"top", 5.5, y), t.part(n+"limit", 20.5, y)
    t.track(t.point(s+".logic", 2, y, s, "cpu.processor", n), top.a)
    t.track(top.b, t.point(s+".plus", 12, y, s+"_D", amp, plus))
    t.down(n+"foot", 9, y)
    drive = t.point(s+".drv", 16, y, s+"_O", amp, out)
    t.track(drive, limit.a)
    t.track(limit.b, t.point(s+".T", 25.5, y, s+"_T", "jack"+n, "T"))
    gain, base = t.part(n+"gain", 16, y+2.5, 90), t.part(n+"base", 12.5, y+5, 180)
    t.track(drive, gain.a)
    t.track(gain.b, Y(y+5))
    t.track(base.a, t.point(s+".minus", 19, y+5, s+"_F", amp, minus))
    t.foot(y, base.b.x, s+".S", "jack"+n, "S")


def lever(t, n, y=2):
    call = "lever"+n
    t.ends(V3="3V2", SENSE=call+"/sense", LOGIC=call+"/GPIO")
    pull, series = t.part(call+".pull", 5.5, y), t.part(call+".series", 12.5, y)
    t.track(t.point("3V2", 2, y, "V3", "cpu.ldo", 5), pull.a)
    t.track(pull.b, t.point(n+".common", 9, y, "SENSE", call+".panel", 2), series.a)
    t.track(series.b, t.point(n+".pin", 16.5, y, "LOGIC", "cpu.processor", "IO"))


def pitch(pop, note):
    """DAC supply and reference on top, the gain of four with its remote sense below."""
    t = Sheet("out", "Pitch output", 0, pop, note, height=21.2)
    t.ends(V3="3V2", VDAC="VDAC", VREF="VREF", SYNC="SYNC", DACA="DACA", DRIVE="OUTdrv", MINUS="MINUS", TIP="OUTtip")
    feed, hold = t.part("feedDAC", 5.5, 2), t.part("holdSYNC", 2, 5.5, 90)
    t.track(hold.a, t.point("3V2", 2, 2, "V3", "cpu.ldo", 5), feed.a)
    t.track(hold.b, t.point("DAC.SYNC", 5.2, 6.5, "SYNC", "pitchDAC", 7))
    t.track(feed.b, t.point("DAC.VDD", 14.5, 2, "VDAC", "pitchDAC", 1))
    t.down("nearDAC", 9, 2)
    t.down("bulkDAC", 11.5, 2)
    ref = [t.point("DAC.VREF", 19, 2, "VREF", "pitchDAC", 10), t.point("ratio.4", 25, 2, "VREF", "ratio", 4)]
    t.down("storeREF", 22, 2)
    t.track((9, 7), t.point("DAC.GND", 15, 7, "GND", "pitchDAC", 4), t.point("DAC.zero", 18.5, 7, "GND", "pitchDAC", 3), X(22))
    if "tapREF" in pop:
        t.ends(FAR="VREFfar")
        tap = t.part("tapREF", 28.5, 2)
        ref.append(tap.a)
        t.track(tap.b, t.point("VREF.far", 33, 2, "FAR", mate(pop, "VREFfar"), "VREFfar"))
    t.track(*ref)
    amp, out, minus, plus = t.section("OUTdrv")
    t.track(t.point("DAC.A", 2, 12, "DACA", "pitchDAC", 2), t.point("OUT.plus", 8, 12, "DACA", amp, plus))
    t.down("DACfoot", 5, 12)
    t.track((5, 17), Y(20), net="GND")
    t.track((11.5, 7), Y(20), net="GND")
    drive, limit, fast = t.point("OUT.drv", 15, 12, "DRIVE", amp, out), t.part("OUTlimit", 19.5, 12), t.part("OUTfast", 15, 14.5, 90)
    t.track(drive, limit.a)
    t.track(limit.b, t.point("OUT.T", 24.5, 12, "TIP", "jackOUT", "T"), t.point("ratio.1", 28, 12, "TIP", "ratio", 1))
    t.track(drive, fast.a)
    t.track(fast.b, Y(16.5), t.point("OUT.minus", 18.5, 16.5, "MINUS", amp, minus),
            *(t.point(f"ratio.{p}", x, 16.5, "MINUS", "ratio", p) for p, x in ((8, 22), (7, 25), (6, 28), (5, 31))))
    t.track(t.point("OUT.S", 2, 20, "GND", "jackOUT", "S"), t.point("ratio.2", 25, 20, "GND", "ratio", 2),
            t.point("ratio.3", 28, 20, "GND", "ratio", 3))
    return t


LDO = ("cpu.ldo", 5)
OUT = {
    "P156": "The fastest run has 25 ms for each note. The 1 nF from driver to minus settles with 0.1 ms, so no note slides into the next.",
    "P157": "Every note is made here from a number, up to 4.92 V. No pitch input exists, so the reference stays on this board.",
    "P158": "The stored phrase leaves here. 1 kΩ takes a copy of the reference to the converter that reads the line to stamp.",
    "P159": "Main note and neighbour alternate on this one output. The reference copy at top right serves the reading of IN.",
    "P160": "Repeats that climb with STEP reach 7 V, close to the 7.5 V at the top of the gain of four.",
}
HIT = {
    "P156": ("HIT and TURN", "Two equal drivers. HIT marks every note of the run, TURN only the first one after the run has changed direction."),
    "P157": ("HIT", "One pulse for each clock, also when the walk stays on its note."),
    "P158": ("HIT", "One pulse for each filled slot. An empty slot is a rest and leaves this output low."),
    "P159": ("HIT", "The main note and every touch of the neighbour get a pulse, so an envelope can follow a trill."),
    "P160": ("HIT", "The dry note and its echoes share this output. Only their distance in time tells them apart."),
}
# What A or B changes in the use of a tile that keeps Core's circuit.
CHANGED = {
    ("P156-B", "hit"): "Core's two drivers. HIT now stays high for the whole note, so GAP is heard as a rest.",
    ("P157-B", "hit"): "Core's driver. A clock that keeps the note still fires HIT, and SAME on the next tile marks it.",
    ("P158-A", "in"): "Core's circuit. REV also turns the order in which stamped notes are stored.",
    ("P158-B", "out"): "Core's circuit. M-CV widens the range at this jack to −1…+7.1 V.",
    ("P160-B", "hit"): "Core's driver. KILL silences the echoes here, the dry note still comes through.",
}


def follow(pop):
    t = Sheet("in", "IN through SPAN", 1, pop,
              "IN feeds the top of the SPAN fader. Three arms lift what SPAN lets through into 0…3.2 V, negative voltages too.")
    cable(t, "IN", 0)
    scale(t, "SPAN", 0)
    return t


def walk(pop):
    t = Sheet("in", "CLK and RESET", 3, pop,
              "Nothing but time comes in. Both comparators switch at half of 3V2, and 1 MΩ keeps a slow edge from chattering.")
    event(t, "CLK", 0)
    event(t, "RESET", 1)
    trip(t, 2, "CLK", "RESET")
    return t


def pitch_in(pop, title, note, extra=0):
    t = Sheet("in", title, 2+extra, pop, note)
    cable(t, "IN", 0)
    scale(t, "IN", 0)
    wiper(t, "VREF", 1)
    return t


def stamp(pop):
    return pitch_in(pop, "IN and the reference copy",
                    "The converter reads IN and a copy of the reference. The note is their ratio, so 3V2 may drift.")


def struck(pop):
    t = pitch_in(pop, "IN and TRIG", "TRIG starts the ornament on the note that IN holds. The probe on the switch contact tells "
                 "if TRIG has a cable. Without one, a new note at IN starts it.", 1)
    event(t, "TRIG", 2, LDO)
    return t


def spoken(pop):
    t = pitch_in(pop, "IN and TRIG", "TRIG samples IN once, and every echo is counted in scale steps from that sample. "
                 "The probe tells if TRIG has a cable.", 1)
    event(t, "TRIG", 2, LDO)
    return t


IN = {"P156": follow, "P157": walk, "P158": stamp, "P159": struck, "P160": spoken}


def own(key, pop):
    def sheet(title, strips, note, ident="own", **size):
        return Sheet(ident, title, strips, pop, note, **size)

    if key == "P156-Core":
        t = sheet("SPEED and ROOT and the SPAN lamp", 2, "SPEED sets how long each note lasts. The SPAN lamp works from IN itself and not "
                  "from 3V2, so it shows the climb that the run follows.")
        wiper(t, "SPEED", 0)
        wiper(t, "ROOT", 1)
        lamp(t, "SPAN", 1)
        t.track((9, 15.5), X(20), net="GND")
    elif key == "P156-A":
        t = sheet("CLK in place of SPEED time", 2, "One waiting note for each clock. With no cable, the processor sees its own probe "
                  "signal through 10 kΩ and the switch contact, and SPEED keeps the time.")
        event(t, "CLK", 0)
        trip(t, 1, "CLK")
    elif key == "P156-B":
        t = sheet("GAP and IDLE", 2, "GAP puts silence after each note and has no lamp. IDLE goes high when the run has landed and no note waits.")
        wiper(t, "GAP", 0)
        gate(t, "IDLE", 1)
    elif key == "P157-Core":
        t = sheet("LEAP and HOME", 2, "Two equal faders pull against each other: the size of the leap, and the pull back to the root. "
                  "Each lamp current follows its wiper.")
        wiper(t, "LEAP", 0)
        wiper(t, "HOME", 1)
    elif key == "P157-A":
        t = sheet("SOURCE", 2, "A voltage takes the place of chance: low steps far down, high far up. The two arms halve it. The lower strip is the probe that finds the cable.")
        cable(t, "SOURCE", 0)
        scale(t, "SOURCE", 0)
        probe(t, "SOURCE", 1)
        t.size = (34.9, 14.2)
    elif key == "P157-B":
        t = sheet("REPEAT and SAME", 2, "REPEAT sets the chance that the note stays. SAME fires together with HIT when it did.")
        wiper(t, "REPEAT", 0)
        gate(t, "SAME", 1)
    elif key == "P158-Core":
        t = sheet("WRITE and its level", 2, "WRITE high stores IN in the slot that this clock reaches. All three event inputs share the "
                  "level in the lower strip.")
        event(t, "WRITE", 0)
        trip(t, 1, "WRITE", "CLK", "RESET")
        t.close()
        play = sheet("LENGTH and MOVE", 2, "MOVE lifts the phrase by scale degrees, LENGTH sets how many slots play. Neither changes what is stored.", "own2")
        wiper(play, "MOVE", 0)
        wiper(play, "LENGTH", 1)
        return [t, play.close()]
    elif key == "P158-A":
        t = sheet("REV", 0, "The only added parts: the pull-up and series resistor of the direction lever. Down connects the "
                  "common pin to ground, up leaves it open.", width=18.5, height=4)
        del t.nets["GND"], t.names["GND"]
        lever(t, "REV")
    elif key == "P158-B":
        t = sheet("M-CV and WRAP", 2, "M-CV adds to MOVE and can be negative, so it gets the lifted divider. WRAP marks the "
                  "first slot of each pass.")
        cable(t, "M-CV", 0)
        scale(t, "M-CV", 0)
        gate(t, "WRAP", 1)
    elif key == "P159-Core":
        t = sheet("RATE and TURNS and ROOT", 2, "RATE is the speed inside the ornament, TURNS how often it touches the neighbour before the main note stays.")
        wiper(t, "RATE", 0)
        wiper(t, "TURNS", 1)
        wiper(t, "ROOT", 1, 17)
    elif key == "P159-A":
        t = sheet("R-CV", 1, "R-CV bends RATE both ways, so 0 V has to read as the middle of the converter range.")
        cable(t, "R-CV", 0)
        scale(t, "R-CV", 0)
    elif key == "P159-B":
        t = sheet("SWELL and END", 2, "SWELL makes the ornament gather speed. END fires with the last note, which no clock could predict.")
        wiper(t, "SWELL", 0)
        gate(t, "END", 1)
    elif key == "P160-Core":
        t = sheet("DELAY and REPEAT and STEP", 3, "Two faders set time and number of the repeats. STEP clicks in the middle, where they keep the pitch.")
        wiper(t, "DELAY", 0)
        wiper(t, "REPEAT", 1)
        wiper(t, "STEP", 2)
        wiper(t, "ROOT", 2, 17)
    elif key == "P160-A":
        t = sheet("CLK for the echo time", 2, "With a clock, DELAY becomes a ratio of the clock period. The probe on the switch "
                  "contact decides which meaning the fader has.")
        event(t, "CLK", 0)
        trip(t, 1, "CLK", "TRIG")
    else:
        t = sheet("KILL and LAST", 2, "KILL drops the repeats that still wait. LAST fires with the final one, and stays silent after a kill.")
        event(t, "KILL", 0, LDO)
        gate(t, "LAST", 1)
    return [t.close()]


def version(key, pop):
    study = key[:4]
    title, note = HIT[study]
    names = ["HIT", "TURN"] if study == "P156" else ["HIT"]
    hit = Sheet("hit", title, len(names), pop, note, width=26.6)
    for row, n in enumerate(names):
        gate(hit, n, row)
    shared = [IN[study](pop).close(), pitch(pop, OUT[study]), hit.close()]
    if key != study+"-Core":
        for tile in shared:
            tile.note = CHANGED.get((key, tile.id), f"Same circuit and copper as {study}-Core.")
    return shared+own(key, pop)
