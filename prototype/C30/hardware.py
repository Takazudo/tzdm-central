"""Parts and nets of the five quantizers. Every net keeps one name in the whole version."""
from collections import Counter

from prototype.C01.parts import REG, Build
from prototype.C14.magnet import CONVERTERS
from prototype.C19.parts import Instrument

OHM = {"10R": "C109318", "33R": "C138002", "100R": "C105588", "1k": "C110776", "1k0402": "C106235",
       "2k2": "C114662", "3k01": "C705772", "4k7": "C99782", "10k": "C98220", "12k1": "C123417",
       "20k": "C105575", "51k": "C861458", "100k": "C14675", "100kT": "C122538", "1M": "C105578",
       "1k5": "C4049550", "1R2": "C137771"}
FARAD = {"1n": "C163508", "10n": "C85973", "100n": "C14663", "1u": "C15849", "10u": "C13585", "22u": "C45783"}


class Quantizer(Instrument):
    """Front board for the hand, engine board for power, numbers and pitch."""

    def __init__(self, ident):
        Build.__init__(self)
        self.ident, self.ids = ident, ident["controls"]
        self.idx, self.v = int(ident["key"][1:4]), ident["key"].split("-")[1]
        self.math, self.special = [], {}
        self.sar = self.idx in (149, 150)
        self.pins, self.adc, self.selects = {}, [], []
        self.block("rack", "engine", "power", "Take ±12 V from the case and make the 5 V reference",
                   "One diode and one resettable fuse per rail", "Keyed 10-pin header, SS14, 1206L016WR, REF5050")
        self.block("hands", "front", "mixed", "Read jacks, dials, faders and switches",
                   "Input clamps, wiper followers, gate comparators and fader lamps next to the part they serve",
                   "Rear-mounted panel parts, OPA4197 followers" + (", LM393B gates" if self.gates else ""))
        self.block("send", "front", "analog", "Drive one cable per output",
                   "Pitch outputs sense the jack tip, pulse outputs do not",
                   "1.5 kΩ after the amplifier, inside the feedback for control voltages")
        self.block("brain", "engine", "logic", "Decide the note once per millisecond",
                   "RP2354B at 48 MHz with its own flash and SWD header", "12 V to 4.5 V buck, 3.2 V linear regulator")
        self.block("path", "engine", "mixed", "Bring voltages to the converters and rebuild the pitch",
                   "", "")
        self.call("power", "rack", "rack")
        self.chip("standard", "C194571", "2 VCC 4 GND 5 NR 6 +REF, 1/3/7/8 open",
                  [("1", "5 V reference")], ["VCC"], "rack")
        self.c("refIn", "10u", "VCC", "GND", 12, "rack")
        self.c("refNoise", "1u", "NR", "GND", 6, "rack")
        self.r("refESR", "1R2", "+REF", "REFres", .2, "rack")
        self.c("refStore", "10u", "REFres", "GND", 6, "rack")
        self.call("processor", "brain", "cpu")
        self.cross("rack", "hands", "supply", ["VCC", "VEE", "GND"])
        self.cross("path", "hands", "3.0 V for all tracks", ["TRACK", "GND"])
        self.edge("hands", "send", "VCC VEE GND", "supply")
        self.edge("rack", "path", "VCC VEE GND +REF", "supply")
        self.edge("rack", "brain", "VCC GND", "supply")
        self.edge("brain", "path", "3V2 GND", "supply")

    @property
    def gates(self):
        return [c for c in self.ids if c in ("iSWAP", "iMARK", "iCLEAR", "iFREEZE")]

    @property
    def toggles(self):
        return [c for c in self.ids if c[0] == "t"]

    def r(self, key, value, a, b, stress=12, block="path"):
        self.raw(key, OHM[value], a + " to " + b, stress, block)

    def c(self, key, value, a, b, stress=12, block="path"):
        self.raw(key, FARAD[value], a + " to " + b, stress, block)

    # ---- front board

    def tip(self, control, normal="0 V"):
        """Analog input. ±12 V stays harmless: 4.7 kΩ, then rail diodes, then a follower."""
        n = control[1:].replace("-", "")
        contact = "GND" if normal == "0 V" else "INb"
        self.part("jack" + n, "hands", "C56407603", "front", "input",
                  f"S GND, T {n}, TN {contact}", control=control, normal=normal)
        self.r(n + "load", "1M", n, "GND", 12, "hands")
        self.r(n + "arm", "4k7", n, n + "s", 12, "hands")
        self.part(n + "guard", "hands", "C155248", "discrete", "Input clamp", f"1 VEE 2 VCC 3 {n}s")
        self.amp(n + "b", n + "s", block="hands")
        return n + "b"

    def gate(self, control):
        n = control[1:]
        self.part("jack" + n, "hands", "C56407603", "front", "input",
                  f"S GND, T {n}, TN GND", control=control, normal="0 V")
        self.r(n + "load", "100k", n, "GND", 12, "hands")
        self.r(n + "arm", "100k", n, n + "p", 12, "hands")
        self.r(n + "hyst", "1M", n + "q", n + "p", 12, "hands")
        self.r(n + "up", "10k", "3V2", n + "q", 4, "hands")
        self.part(n + "guard", "hands", "C47546", "discrete", "Gate clamp", f"1 GND 2 VCC 3 {n}p")
        self.job("cmp", f"{n}q open collector from + {n}p and − TRIP", "hands")
        return n + "q"

    def toggle(self, control):
        n = control[1:]
        self.front(control, "C908280", f"2 {n}c, 1 GND, 3 open")
        self.r(n + "up", "10k", "3V2", n + "c", 4, "hands")
        self.r(n + "arm", "1k0402", n + "c", n + "q", 4, "hands")
        return n + "q"

    def travel(self, control):
        """A fader is read at its lamp foot, a dial behind a follower, a bend dial at the wiper."""
        kind, n = control[0], control[1:]
        if kind == "s":
            self.front(control, "C17590043", f"1 GND, 3 TRACK, 2 {n}w wiper, B {n}a, E {n}e, L open at 0°")
            self.r(n + "foot", "2k2", n + "e", "GND", 4, "hands")
            self.part(n + "back", "hands", "C2500", "discrete", "Lamp reverse path", f"1 {n}e 3 {n}a 2 open")
            self.amp(n + "a", n + "w", n + "e", "hands")
            return n + "e"
        if kind == "k":
            self.front(control, "C5830005", f"1 GND, 2 {n}w, 3 TRACK")
            self.amp(n + "b", n + "w", block="hands")
            return n + "b"
        self.front(control, "C5440403", f"1 GND, 2 {n}w, 3 TRACK")
        return n + "w"

    def plug(self, control, sense):
        """`sense` closes the loop at the tip, so the 1.5 kΩ does not divide the pitch."""
        n = control[1:]
        self.front(control, "C56407603", f"T {n}t, S GND, TN open", "send")
        self.r(n + "limit", "1k5", n + "d", n + "t", 24, "send")
        if sense:
            self.r(n + "sense", "100kT", n + "t", n + "m", 24, "send")
            self.c(n + "fast", "1n", n + "d", n + "m", 24, "send")
            self.amp(n + "d", n + "v", n + "m", "send")
        else:
            self.amp(n + "d", n + "v", block="send")

    # ---- engine board

    def read(self, net, source, kind="wiper"):
        """One processor converter pin. All arms are kept alike because the pin loads them."""
        pin = "A" + net
        self.adc.append(net)
        if kind == "wiper":
            self.r(net + "feed", "2k2", source, pin, 5)
        elif kind == "half":
            self.r(net + "feed", "4k7", source, pin)
            self.r(net + "down", "4k7", pin, "GND")
        else:
            self.r(net + "feed", "20k", source, pin)
            self.r(net + "lift", "20k", "+REF", pin)
            self.r(net + "down", "10k", pin, net + "z")
            self.r(net + "trim", "4k7", net + "z", "GND")
        self.c(net + "hold", "10n", pin, "GND", 6)
        if kind != "wiper":
            self.part(net + "clamp", "path", "C47546", "discrete", "Converter clamp", f"1 GND 2 3V2 3 {pin}")

    def select(self, source, name, dest, idle="GND"):
        self.selects.append(name)
        self.mux(source, name, dest)
        self.r(name + "idle", "4k7", name, idle, 4)

    def level(self, name):
        """0 or 5 V pulse from the reference through one switch."""
        self.select("+REF", name + "go", name + "v")
        self.r(name + "rest", "10k", name + "v", "GND", 6)

    def converter(self, name, terminals, slots, rails):
        mpn, package, rev, spec, rating, order, index, where, _, _, _ = CONVERTERS[name]
        choice = dict(manufacturer="Texas Instruments", mpn=mpn, package=package, suffix=mpn, supplier="DigiKey",
                      order_code=order, value_spec=spec, tolerance="See conditioned INL and offset limits",
                      rating=rating, assembly="unresolved",
                      rationale={"pair": "16 bit pitch with its own reference and a second voltage",
                                 "sar": "The fast part of the melody passes through this converter"}[name],
                      gaps=[dict(field="assembly", consequence="No confirmed assembly source for " + mpn,
                                 resolve="Ask JLCPCB for the exact suffix, then Global Sourcing, then consignment"),
                            dict(field="drift" if name == "pair" else "driver settling",
                                 consequence="Offset and gain drift are typical values only" if name == "pair"
                                 else "100 Ω with 1 nF is not a combination from the data sheet",
                                 resolve="Log the error at 33 codes at 20 °C and 40 °C" if name == "pair"
                                 else "Compare codes after 20 µs and 80 µs of acquisition with a 5 V step")])
        doc = {"pair": "dac80502", "sar": "ads8866"}[name]

        def source(maker):
            keys = "manufacturer mpn package " + ("suffix value_spec tolerance rating" if maker else "supplier order_code")
            return dict(id=name + ("-ti" if maker else "-order"), authority="manufacturer" if maker else "supplier",
                        url=f"https://www.ti.com/lit/ds/symlink/{doc}.pdf" if maker else
                        f"https://www.digikey.com/en/products/detail/texas-instruments/{mpn}/{index}",
                        revision=rev if maker else "Listing 2026-12-27", locator=where if maker else "Model, package and tape order code",
                        date="2026-12-31" if maker else "2026-12-27",
                        conditions=" · ".join(k + "=" + choice[k] for k in keys.split()),
                        verdict="PASS - primary-source confirmed" if maker else "CONFIRMED - distributor identity only")

        self.plan["local"].append(dict(
            id=name, reason=choice["rationale"], test="Write end codes and read them back as voltages before any melody",
            need=dict(id=name, block="path", kind="ic", role=spec, terminals=terminals),
            selection=choice, sources=[source(True), source(False)], rails=rails, programming=None,
            allocation=dict(instance=name, capacity=len(slots), unused=[], bypass=list(rails.values()),
                            used=[dict(slot=str(i + 1), function=f) for i, f in enumerate(slots)])))

    def line(self, net, gpio, idle):
        self.r(net + "damp", "33R", net + "g", net, .5)
        self.r(net + "idle", "10k", net, idle, 4)
        self.pins[net + "g"] = gpio

    def supply_tracks(self):
        self.r("trackHi", "20k", "+REF", "TRACKn", 6)
        self.r("trackMid", "20k", "TRACKn", "TRACKz", 6)
        self.r("trackLo", "10k", "TRACKz", "GND", 6)
        self.c("trackCalm", "100n", "TRACKn", "GND", 6)
        self.amp("TRACK", "TRACKn")

    def pitch_out(self, second):
        """DAC A is the note. 2.5 V full scale becomes −0.29…+6.1 V."""
        rails = {}
        for key, value in (("VDD", "100n"), ("VDDbulk", "1u")):
            self.c("dac" + key, value, "3V2", "GND", 4)
            rails[key] = "dac" + key
        self.c("dacREF", "1u", "DREF", "GND", 4)
        rails["VREFIO"] = "dacREF"
        self.converter("pair", "1 3V2, 2 DA, 3 GND, 4 GND, 5 GND, 6 DSCK, 7 DSYNC, 8 DSDI, 9 DB, 10 DREF",
                       ["OUT note", (second or "zero code, pin open")], rails)
        for net, pin, idle in (("DSYNC", 3, "3V2"), ("DSCK", 10, "GND"), ("DSDI", 11, "GND")):
            self.line(net, pin, idle)
        self.r("noteR", "1k", "DA", "DAf", 4)
        self.c("noteC", "10n", "DAf", "GND", 4)
        self.r("noteUp", "3k01", "OUTr", "OUTn")
        self.r("noteLift", "51k", "OUTn", "+REF")
        self.r("noteLow1", "1k", "OUTn", "OUTz", 5)
        self.r("noteLow2", "1k", "OUTz", "GND", 5)
        self.amp("OUTr", "DAf", "OUTn")
        if second:
            n = second
            self.r(n + "R", "1k", "DB", "DBf", 4)
            self.c(n + "C", "10n", "DBf", "GND", 4)
            self.r(n + "up", "51k", n + "v", n + "n")
            self.r(n + "low", "51k", n + "n", "GND", 6)
            if n == "WARP":
                self.r(n + "low2", "51k", n + "n", "GND", 6)
                self.r(n + "lift", "51k", n + "n", "+REF")
            self.amp(n + "v", "DBf", n + "n")

    def pitch_in(self):
        self.r("inArm", "100kT", "INb", "INx")
        self.r("inLift", "51k", "+REF", "INx")
        self.r("inDown", "51k", "INx", "GND")
        self.amp("INy", "INx")
        self.r("inKick", "100R", "INy", "AIN", 2)
        self.c("inPool", "1n", "AIN", "GND", 6)
        self.r("sarFeed", "10R", "+REF", "SREF", .2)
        rails = {}
        for key, value, net in (("REFa", "22u", "SREF"), ("REFb", "22u", "SREF"), ("AVDD", "1u", "3V2"), ("DVDD", "1u", "3V2")):
            self.c("sar" + key, value, net, "GND", 5)
            rails[key] = "sar" + key
        self.converter("sar", "1 SREF, 2 3V2, 3 AIN, 4 GND, 5 GND, 6 SCNV, 7 SDO, 8 SSCK, 9 3V2, 10 3V2",
                       ["IN × 0.203 + 1.99 V"], rails)
        for net, pin, idle in (("SCNV", 1, "GND"), ("SDO", 0, "GND"), ("SSCK", 2, "GND")):
            self.line(net, pin, idle)

    def pack(self):
        Build.pack(self)


def budget(b, pop):
    """Rail screen with the ceilings the circuit tools use: 80 % of a 120 mA fuse at 50 °C."""
    count = Counter()
    for item in pop["lines"]:
        count[item["mpn"]] += item["qty"]
    each = {"OPA4197IPWR": 6, "LM393BIPWR": 1, "TMUX6112PWR": .1}
    chips = sum(count[k] * v for k, v in each.items())
    lamps = 1.36 * count["PTL30-10R0-103B2"]
    tens = count["PTL30-10R0-103B2"] + count["PTV09A-4225F-B103"]
    tracks = .3 * tens / .8 + .1
    core = 4.51 * 58 / (.8 * 11.3)
    plus, minus = chips + lamps + tracks + core + 1.2 + 7, chips + 7
    b.number("Digital supply seen by +12 V", "4.51 V × 58 mA / (0.80 × 11.3 V)", core, "mA",
             "58 mA is a ceiling for processor, flash, converters and pull-ups. 80 % buck efficiency is an estimate")
    b.number("+12 V load", f"{chips:.1f} chips + {lamps:.2f} lamps + {tracks:.2f} tracks + {core:.2f} digital + 1.2 reference + 7 cables",
             plus, "mA", "6 mA per OPA4197 package, all faders at the top, 10 kΩ tracks 20 % low")
    b.number("−12 V load", f"{chips:.1f} chips + 7 cables", minus, "mA", "Same amplifier ceiling")
    b.number("Rail margin", f"96 − {max(plus, minus):.2f}", 96 - max(plus, minus), "mA",
             "Fuse 1206L016WR taken as 120 mA at 50 °C and used to 80 %. Start-up surge not included")
