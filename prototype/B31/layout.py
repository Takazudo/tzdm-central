"""Hand-placed tiles for the chord quantizers P151 to P155. All positions in mm from the top left corner."""

import json
import re
from importlib import import_module

T = import_module("prototype.board-tools.tiles")
Pad, X = T.Pad, T.X

TITLE = "PCB tiles, P151 to P155"
INTRO = """A chord quantizer measures a voltage, thinks in whole notes and gives exact voltages back. The tiles follow
that way: `in` is the path from the jack to the ADC pin, `out` is the path from the DAC pin to the jack, and `own` is
what the version adds. The gain of four at each output is one resistor array. The generator has no array, so its pins
are test points and the most important ratio of the module is not visible as copper."""
NO_OWN = {}

IN = {"P151": ["IN"], "P152": ["CHORD"], "P153": ["CHORD"], "P154": ["IN"], "P155": ["LEAD", "MATE"]}
OUT = {"P151": "THREE", "P152": "OUT", "P153": "V1", "P154": "V1", "P155": "TWO"}


def stem(name):
    return name.replace("-", "")


def slot(pop, text):
    """Package and (output, minus, plus) pins of the amplifier or comparator whose job starts with `text`."""
    found = [(ref, use["slot"].split("/")) for ref, row in pop.items()
             for use in (json.loads(row["channels"] or "null") or {}).get("used", []) if use["function"].startswith(text)]
    assert len(found) == 1, (text, found)
    return found[0]


def pin(pop, ref, net):
    """Pin number of a part whose CSV terminals read '2 ONEdac, 3 THREEdac'."""
    return re.search(r"(?:^|, )(\d+) " + re.escape(net) + r"(?:,|$)", pop[ref]["terminals"])[1]


def mate(pop, name):
    """Socket on the engine board that carries the signal."""
    return next(ref for ref, row in pop.items() if ref.startswith("mate") and ref.endswith(".socket")
                and name in row["terminals"].split(" / "))


def shunts(tile, y, trunk, *parts):
    """Parts from the trunk at y + 2 down to a ground track at y + 6. Returns the ground pads."""
    pads = []
    for name, x in parts:
        two = tile.part(name, x, y + 5, 90)
        top, foot = (two.a, two.b) if two.b.net == "GND" else (two.b, two.a)
        assert foot.y > top.y, name
        tile.track((x, y + 2), top, net=trunk)
        pads.append(foot)
    for a, b in zip(pads, pads[1:]):
        tile.track(a, b)
    return pads


def adc_net(tile, pop, name):
    """Declare the net of the ADC pin that measures `name`."""
    adc = pop[name + ("stop" if name + "stop" in pop else "top")]["terminals"].split(" · ")[0].split(" to ")[1]
    tile.net(stem(name) + "_ADC", adc)
    return adc, stem(name) + "_ADC"


def adc_pin(tile, adc, net, y, start):
    """ADC pin and its clamp at the right end of the trunk."""
    tile.track(start, tile.point(adc, 20, y + 2, net, "cpu.processor", adc))
    tile.track((17, y + 2), tile.point(adc + ".clamp", 17, y + 5, net, adc + "clamp", 3))


def channel(tile, pop, name, y, signed=False):
    """Jack, load, series resistor, clamp, follower, divider, second follower, 1 kΩ and the ADC store. 22 x 25.5 mm."""
    n = stem(name)
    front, (out, _, plus) = slot(pop, f"hands/fronti{name} ")
    row = T.cv_input(tile, "fronti" + name, y, (front, plus))
    y += 8.5
    node = name + ("lift" if signed else "half")
    tile.net(n, name)
    tile.net(n + "_HALF", node)
    tile.net(n + "_BUF", name + "buf")
    path, (buffered, _, half) = slot(pop, name + "buf ")
    top = tile.part(name + "top", 7, y + 2)
    tile.track(tile.point(n + ".front", 2, y + 2, n, front, out), top.a)
    tile.track(top.b, tile.point(n + ".half", 20, y + 2, n + "_HALF", path, half))
    foot = shunts(tile, y, n + "_HALF", (name + "foot", 12), *([(name + "trim", 15)] if signed else []))
    if signed:
        up = tile.part(name + "up", 7, y + 4.5)
        tile.track(tile.point("REF.6", 2, y + 4.5, "VREF", "reference.ic", 6), up.a)
        tile.track(up.b, top.b)
    tile.track(foot[0], X(4))
    low = Pad(4, y + 6, "GND")
    y += 8.5
    adc, net = adc_net(tile, pop, name)
    stop = tile.part(name + "stop", 7, y + 2)
    tile.track(tile.point(n + ".buf", 2, y + 2, n + "_BUF", path, buffered), stop.a)
    adc_pin(tile, adc, net, y, stop.b)
    store = shunts(tile, y, net, (adc + "store", 12))
    tile.track(store[0], X(4))
    return [row["ground"], low, Pad(4, y + 6, "GND")]


def signed_channel(tile, pop, name, y=0):
    tile.net("GND", "GND")
    tile.net("VREF", "+REF")
    T.bus(tile, *channel(tile, pop, name, y, signed=True))
    tile.track(tile.point("REF.mate", 2, y + 16, "VREF", mate(pop, "+REF"), "+REF"), (2, y + 13), net="VREF")


def voice(tile, pop, name, y=0):
    """DAC pin, filter, gain of four and the jack with remote sense. 19 x 30 mm."""
    n = stem(name)
    tile.net("GND", "GND")
    for net, end in ((n, name), (n + "_DAC", name + "dac"), (n + "_REF", name + "ref"), (n + "_SUM", name + "sum")):
        tile.net(net, end)
    path, (out, minus, plus) = slot(pop, f"{name} from")
    smooth = tile.part(name + "smooth", 7.5, y + 2)
    tile.track(tile.point(n + ".dac", 2, y + 2, n + "_DAC", "dac", pin(pop, "dac", name + "dac")), smooth.a)
    tile.track(smooth.b, tile.point(n + ".plus", 17, y + 2, n + "_REF", path, plus))
    zero = shunts(tile, y, n + "_DAC", (name + "zero", 4.5))
    hush = shunts(tile, y, n + "_REF", (name + "hush", 12))
    tile.track(zero[0], hush[0])
    y += 8
    calm = tile.part(name + "calm", 7, y + 2)
    tile.track(tile.point(n + ".out", 3, y + 2, n, path, out), calm.a)
    tile.track(calm.b, tile.point(n + ".minus", 11, y + 2, n + "_SUM", path, minus))
    tile.track((3, y + 2), tile.point("gain.4", 3, y + 5, n, name + "gain", 4),
               tile.point(n + ".mate", 3, y + 8, n, mate(pop, name), name))
    tile.track((11, y + 2), tile.point("gain.8", 11, y + 5, n + "_SUM", name + "gain", 8))
    tile.track((7, y - 2), tile.point("gain.1", 7, y + 5, "GND", name + "gain", 1))
    sender(tile, pop, name, y + 9.5)


def sender(tile, pop, name, y):
    front, (drive, minus, _) = slot(pop, f"send/fronto{name} ")
    T.cv_output(tile, "fronto" + name, y, (front, drive), (front, minus))


def flag(tile, pop, name):
    """3.3 V processor pin to a 5 V pulse at the jack. 19 x 29 mm."""
    gpio = pop[name + "idle"]["terminals"].split(" to ")[0]
    tile.net("GND", "GND")
    for net, end in ((name, name), (name + "_IO", gpio), (name + "_SUM", name + "sum")):
        tile.net(net, end)
    path, (out, minus, plus) = slot(pop, f"{name} from")
    tile.track(tile.point(gpio, 2, 2, name + "_IO", "cpu.processor", gpio),
               tile.point(name + ".plus", 17, 2, name + "_IO", path, plus))
    idle = shunts(tile, 0, name + "_IO", (name + "idle", 14))
    rise = tile.part(name + "rise", 7, 10)
    tile.track(tile.point(name + ".out", 3, 10, name, path, out), rise.a)
    tile.track((3, 10), tile.point(name + ".mate", 3, 13, name, mate(pop, name), name))
    tile.track(rise.b, tile.point(name + ".minus", 10.5, 10, name + "_SUM", path, minus), X(14))
    foot = shunts(tile, 8, name + "_SUM", (name + "foot", 14))
    T.bus(tile, idle[0], foot[0])
    sender(tile, pop, name, 17)


def gate(tile, pop, name, y=0):
    """Jack, hysteresis, 5 V pull-up, connector and the divider in front of a 3.3 V pin. 27 x 17 mm."""
    tile.net("GND", "GND")
    tile.net("V5", "5V")
    front, (collector, _, plus) = slot(pop, f"hands/fronti{name} ")
    row = T.gate_input(tile, "fronti" + name, y, (front, plus), (front, collector))
    tile.track(row["rail"], tile.point("V5.ic", 25.5, y + 2, "V5", "logic.ic", 1))
    y += 8.5
    gpio = pop[name + "drop"]["terminals"].split(" · ")[0].split(" to ")[1]
    tile.net(name, name)
    tile.net(name + "_IO", gpio)
    drop = tile.part(name + "drop", 7, y + 2)
    tile.track(tile.point(name + ".mate", 2, y + 2, name, mate(pop, name), name), drop.a)
    tile.track(drop.b, tile.point(gpio, 20, y + 2, name + "_IO", "cpu.processor", gpio))
    foot = shunts(tile, y, name + "_IO", (name + "foot", 12))
    tile.track(foot[0], X(4))
    return [row["ground"], Pad(4, y + 6, "GND")]


def dial(tile, pop, name, y, source):
    """Buffered track or sense line, halved by two 20 kΩ in front of the ADC pin. 22 x 8.5 mm."""
    n = stem(name)
    tile.net(n, name)
    adc, net = adc_net(tile, pop, name)
    top = tile.part(name + "top", 7, y + 2)
    tile.track(tile.point(n + ".buf", 2, y + 2, n, *source), top.a)
    adc_pin(tile, adc, net, y, top.b)
    pads = shunts(tile, y, net, (name + "foot", 11), (adc + "store", 14))
    tile.track(pads[0], X(4))
    return Pad(4, y + 6, "GND")


def hands(pop, name):
    ref, (out, _, _) = slot(pop, name + " from")
    return ref, out


def plug(tile, pop, y):
    """The switch contact of the TRIG jack tells the processor if a cable is in."""
    tile.net("V33", "3V2")
    tile.net("PLUG_TN", "PLUGtn")
    ref, (_, _, plus) = slot(pop, "PLUG from")
    pull = tile.part("PLUGpull", 7, y + 2)
    tile.track(tile.point("V33.ldo", 2, y + 2, "V33", "cpu.ldo", 5), pull.a)
    tile.track(pull.b, tile.point("TRIG.TN", 12, y + 2, "PLUG_TN", "frontiTRIG.panel", "TN"),
               tile.point("PLUG.plus", 20, y + 2, "PLUG_TN", ref, plus))
    return dial(tile, pop, "PLUG", y + 5, hands(pop, "PLUG"))


def lever(tile, pop, name):
    sense = f"frontt{name}/sense"
    tile.net("V33", "3V2")
    tile.net("SENSE", sense)
    tile.net("GPIO", f"frontt{name}/GPIO")
    pull = tile.part(f"frontt{name}.pull", 7, 2)
    series = tile.part(f"frontt{name}.series", 14, 2)
    tile.track(tile.point("V33.ldo", 2, 2, "V33", "cpu.ldo", 5), pull.a)
    tile.track(pull.b, series.a)
    tile.track((10.5, 2), tile.point(name + ".2", 10.5, 5, "SENSE", f"frontt{name}.panel", 2))
    tile.track(series.b, tile.point("GPIO", 19, 2, "GPIO", "cpu.processor", "GPIO"))


def entrance(study, pop):
    names = IN[study]
    note = {
        "P151": "A wrong semitone starts here: half a cent of error is 0.4 mV at the jack. Two equal 0.1% resistors halve IN.",
        "P152": "CHORD must read as exactly as NOTE, because the weight of a note depends on both. NOTE has the same path.",
        "P153": "Only the chord root is measured. The three voices never feed back into this path.",
        "P154": "One input drives four voices, so an error here moves the whole chord and stays inaudible inside it.",
        "P155": "Two melodies through two equal paths. Their difference decides, so equal errors cancel.",
    }[study]
    tile = T.Tile("in", " and ".join(names) + " to the ADC", 22, 25.5 * len(names), pop, note)
    tile.net("GND", "GND")
    T.bus(tile, *[pad for i, name in enumerate(names) for pad in channel(tile, pop, name, 25.5 * i)])
    return tile


def departure(study, pop):
    name = OUT[study]
    note = {
        "P151": "THREE is the first voice that jumps when SPREAD rises. The step is an exact octave, 1.0000 V, or it beats.",
        "P152": "OUT changes note at any time, so the 10 nF filter and the 22 pF set how clean the step sounds.",
        "P153": "V1 moves by REACH semitones at most, so its steps are small and offset is easier to hear than settling.",
        "P154": "V1 to V3 leave on one LDAC edge in Core and A, on one register write in B. This is one of the equal rows.",
        "P155": "TWO is the corrected melody. It meets ONE at the ear, so both outputs need the same gain.",
    }[study]
    tile = T.Tile("out", name + " from the DAC to the jack", 19, 29.5, pop, note)
    voice(tile, pop, name)
    return tile


def version(key, pop):
    study, v = key.split("-")
    tiles = [entrance(study, pop), departure(study, pop)]

    def own(title, width, height, note, ident="own"):
        tiles.append(T.Tile(ident, title, width, height, pop, note))
        return tiles[-1]

    if key == "P151-Core":
        tile = own("TRIG and its plug sense", 27, 31,
                   "With no cable the jack grounds a 1 MΩ line and the chord follows IN freely. With a cable it waits for TRIG.")
        T.bus(tile, *gate(tile, pop, "TRIG"), plug(tile, pop, 17))
    if key == "P151-A":
        voice(own("SEVEN as fourth voice", 19, 29.5,
                  "The seventh has its own gain array and its own jack. DAC channel 3 was free in Core."), pop, "SEVEN")
    if key == "P151-B":
        signed_channel(own("S-CV input for SPREAD", 22, 25.5,
                           "The 5 V reference lifts −5…+5 V above zero. The 100 kΩ resistor sets the end of the range."), pop, "S-CV")
    if key == "P152-Core":
        flag(own("MOVE pulse", 19, 29, "5 ms whenever OUT has changed to another note. A melody note that lands on the old pitch stays silent here."), pop, "MOVE")
    if key == "P152-A":
        tile = own("LAND gate", 27, 17, "LAND brings the 5 V logic supply into this study. High means that only chord notes may win.")
        T.bus(tile, *gate(tile, pop, "LAND"))
    if key == "P152-B":
        voice(own("THIRD output", 19, 29.5, "The note between BASS and the fifth. It says if the chord is major or minor."), pop, "THIRD")
    if key == "P153-Core":
        flag(own("MOVED pulse", 19, 29, "5 ms when at least one voice has changed. A trigger that repeats the chord gives no pulse."), pop, "MOVED")
    if key == "P153-A":
        tile = own("RESET gate", 27, 17, "RESET uses the second half of the comparator that TRIG already needs.")
        T.bus(tile, *gate(tile, pop, "RESET"))
    if key == "P153-B":
        tile = own("CENTER dial to the ADC", 22, 8.5,
                   "The dial gets a buffer and a divider. The whole turn moves the register through four octaves, 1…5 V.")
        tile.net("GND", "GND")
        front, (out, _, _) = slot(pop, "hands/frontkCENTER ")
        ground = dial(tile, pop, "CENTER", 0, (front, out))
        tile.track(ground, tile.point("CENTER.1", 2, 6, "GND", "frontkCENTER.panel", 1))
    if key == "P154-Core":
        tile = own("Three ADD faders to the ADC", 22, 25.5,
                   "Three equal rows for three fingers. Each zone is 0.5 V wide at the fader and half of that at the pin.")
        tile.net("GND", "GND")
        T.bus(tile, *[dial(tile, pop, f"ADD{i + 1}", 8.5 * i, hands(pop, f"ADD{i + 1}")) for i in range(3)])
    if key == "P154-A":
        tile = own("LATCH gate", 27, 17, "While LATCH is high the outputs keep their voltage and the faders are free to move.")
        T.bus(tile, *gate(tile, pop, "LATCH"))
    if key == "P154-B":
        signed_channel(own("SHIFT input", 22, 25.5,
                           "SHIFT counts scale steps, seven per volt, so one step is 143 mV at the jack and 41 mV at the pin."), pop, "SHIFT")
        voice(own("TOP output", 19, 29.5,
                  "The fifth output is why this version has an eight-channel DAC. TOP always repeats the highest voice.", "own2"), pop, "TOP")
    if key == "P155-Core":
        flag(own("CLASH pulse", 19, 29, "High while TWO is more than a semitone away from MATE. 12.1 kΩ and 22 kΩ make 5.1 V from the 3.3 V pin."), pop, "CLASH")
    if key == "P155-A":
        lever(own("BELOW switch", 21, 7,
                  "The whole version is a switch, two resistors and one processor pin. The rest is a rule in the program."), pop, "BELOW")
    if key == "P155-B":
        signed_channel(own("S-CV input for SWEET", 22, 25.5,
                           "The sum of S-CV and SWEET is made in the program, so the two never load each other."), pop, "S-CV")
    return tiles
