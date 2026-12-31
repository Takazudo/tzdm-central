"""Shared electronics of the five chord quantizers. Net names are local to one version."""

from prototype.C01.interface import finish
from prototype.C01.parts import REG, Build
from prototype.C09.parts import Circuit
from prototype.shared.contract import ROLES

from .surface import CONTROLS, LEGENDS, RANGE

BOARDS = {"rack": "engine", "hands": "front", "send": "front", "path": "engine"}
PITCHES = {
    "P151": ["ONE", "THREE", "FIVE"],
    "P152": ["OUT", "BASS"],
    "P153": ["V1", "V2", "V3"],
    "P154": ["ROOTV", "V1", "V2", "V3"],
    "P155": ["ONE", "TWO"],
}
MORE = {"P151-A": ["SEVEN"], "P152-B": ["THIRD"], "P154-B": ["TOP"]}
FLAG = {"P152": "MOVE", "P153": "MOVED", "P155": "CLASH"}
SIGNED = {"S-CV", "SHIFT"}
GATES = {"TRIG": 16, "RESET": 17, "LAND": 17, "LATCH": 17}
LEVERS = {"MINOR": 7, "BELOW": 9}
FLAG_GPIO = 18
SERIAL = {"SCLK": (10, "SPI1 SCK"), "SDI": (11, "SPI1 TX"), "SDO": (12, "SPI1 RX"),
          "CS": (13, "SIO output"), "LDAC": (14, "SIO output")}
AMP_SLOTS = ["1/2/3", "7/6/5", "8/9/10", "14/13/12"]

TI = "https://www.ti.com/lit/ds/symlink/"
NEW = {
    "dac4": dict(
        manufacturer="Texas Instruments", mpn="DAC80504RTET", package="WQFN-16 RTE", order_code="C2862796",
        value_spec="Quad 16 bit voltage DAC with 2.5 V reference", rating="2.7…5.5 V supply",
        tolerance="INL ±1 LSB, offset ±1.5 mV, gain ±0.1% FSR", url=TI + "dac80504.pdf",
        revision="SBAS871C, August 2017, revised January 2019",
        locator="Pin functions p5, electrical characteristics pp7–9, §8.3 reference and gain, ordering addendum",
        rationale="Four outputs that change together on one LDAC edge"),
    "dac8": dict(
        manufacturer="Texas Instruments", mpn="DAC80508ZRTER", package="WQFN-16 RTE", order_code="C2679499",
        value_spec="Octal 16 bit voltage DAC with 2.5 V reference, zero-scale reset", rating="2.7…5.5 V supply",
        tolerance="INL ±1 LSB, offset ±1.5 mV, gain ±0.1% FSR", url=TI + "dac80508.pdf",
        revision="SLASEL1D, June 2017, revised August 2018",
        locator="RTE pin functions, electrical characteristics, GAIN, SYNC and TRIGGER registers, ordering addendum",
        rationale="Five outputs on one reference. It has no LDAC pin, so a register write updates all outputs"),
    "quad10k": dict(
        manufacturer="Vishay", mpn="ACASA1002U1002P1AT", package="0612 array", order_code="C1731082",
        value_spec="4 × 10 kΩ", rating="100 V, 0.1 W per element",
        tolerance="±0.1% absolute, ±0.05% relative, ±5 ppm/K relative", url="https://www.vishay.com/docs/28770/acasat.pdf",
        revision="28770, 15 June 2026", locator="Technical specifications, TCR and tolerance grade U, element diagram, part number table",
        rationale="Gain of four from one film, so the four elements drift together"),
}


def choose(code):
    item = dict(NEW[code])
    url, revision, locator = (item.pop(k) for k in ("url", "revision", "locator"))
    item.update(suffix=item["mpn"], supplier="JLCPCB", assembly="unresolved")
    item["gaps"] = [dict(field="assembly", consequence="No process, stock or price commitment",
                         resolve="Confirm the full order code " + item["order_code"] + " with the assembler")]
    if code == "quad10k":
        item["gaps"].append(dict(field="load life", consequence="Ratio can move 0.05% in 1000 h at rated power, 4.8 cents at 8 V",
                                 resolve="Recalibrate after burn-in and measure the ratio at this 0.6 mW load"))
    else:
        item["gaps"].append(dict(field="typical drift", consequence="Offset and gain drift have no maximum",
                                 resolve="Log all outputs from 15 to 45 °C before pitch accuracy is promised"))

    def source(ident, authority, link, rev, place, keys, verdict):
        return dict(id=f"c31-{code}-{ident}", authority=authority, url=link, revision=rev, locator=place,
                    date="2026-12-31", conditions=" · ".join(f"{k}={item[k]}" for k in keys.split()), verdict=verdict)

    return item, [
        source("maker", "manufacturer", url, revision, locator,
               "manufacturer mpn package suffix value_spec tolerance rating", "PASS - primary-source confirmed"),
        source("order", "supplier", "https://jlcpcb.com/partdetail/" + item["order_code"], "Listing read 2026-12-31",
               "Model, brand, package and part number", "manufacturer mpn package supplier order_code",
               "CONFIRMED - distributor identity only")]


class Quantizer(Circuit):
    """C09's helpers without its instrument. Every part below is requested by this file."""

    def __init__(self, identity):
        Build.__init__(self)
        self.ident, self.key = identity, identity["key"]
        self.study, self.v = self.key.split("-")
        self.ids = identity["controls"]
        self.math, self.special, self.adc = [], {}, {}
        self.pitches = PITCHES[self.study] + MORE.get(self.key, [])
        self.flag = FLAG.get(self.study)
        self.gates = [c[1:] for c in self.ids if c[0] == "i" and c[1:] in GATES]
        self.plug = "iTRIG" in self.ids
        self.logic = bool(self.gates)

    # Parts ---------------------------------------------------------------
    def part(self, key, block, code, kind, role, terminals, **params):
        if code == "quiet":
            return Circuit.part(self, key, block, code, kind, role, terminals, **params)
        if code not in NEW:
            return Build.part(self, key, block, code, kind, role, terminals, **params)
        choice, sources = choose(code)
        self.plan["local"].append(dict(
            id=key, reason=choice["rationale"], test=f"Check {key} pin by pin, then its output at both ends of the range",
            need=dict(id=key, block=block, kind=kind, role=role, terminals=terminals),
            selection=choice, sources=sources, **params))

    def passive(self, key, code, a, b, stress, note="", block="path"):
        self.part(key, block, code, "passive", note or "Local network", f"{a} to {b}" + (f" · {note}" if note else ""),
                  limits=REG[code]["limits"], stress=stress)

    def clamp(self, net):
        self.part(net + "clamp", "path", "C47546", "discrete", "Input clamp", f"1 GND, 2 3V2, 3 {net}")

    def pack(self):
        for (block, family), jobs in self.jobs.items():
            assert family == "amp"
            for i in range(0, len(jobs), 4):
                key = f"{block}Quad{i // 4 + 1}"
                rails = {r: f"{key}{r}" for r in ("VCC", "VEE")}
                for r, ref in rails.items():
                    self.passive(ref, "C14663", r, "GND", 12, "bypass at " + key, block)
                used = [dict(slot=s, function=f) for s, f in zip(AMP_SLOTS, jobs[i:i + 4])]
                spare = [dict(slot=s, function="Plus at ground, minus on its own output, output isolated")
                         for s in AMP_SLOTS[len(used):]]
                # Tracks and the plug sense need no pitch accuracy, so they get the 1 mA package.
                quiet = block == "hands"
                self.part(key, block, "quiet" if quiet else "C2057327", "ic", "Track followers" if quiet else "Precision quad", "OUT/−/+ per slot, 4 VCC, 11 VEE",
                          rails=rails, programming=None,
                          allocation=dict(instance=key, capacity=4, used=used, unused=spare, bypass=list(rails.values())))

    # Input side ----------------------------------------------------------
    def channel(self, name, node, source):
        """1 kΩ and 10 nF in front of one ADC pin. The pin number follows the order of the calls."""
        pin = f"ADC{len(self.adc)}"
        self.adc[name] = pin
        self.amp(name + "buf", node)
        self.resistor(name + "stop", 1, name + "buf", pin, 8)
        self.rc(pin + "store", "C10", pin + " to GND", 4)
        self.clamp(pin)

    def pitch(self, name, source=None):
        node = name + "half"
        self.resistor(name + "top", 51, source or name, node)
        self.resistor(name + "foot", 51, node, "GND", 6)
        self.channel(name, node, source)

    def signed(self, name):
        """−5…+5 V becomes 0…2.85 V. The +REF arm lifts zero, the 100 kΩ foot sets the full scale."""
        node = name + "lift"
        self.resistor(name + "top", 51, name, node)
        self.resistor(name + "up", 51, "+REF", node, 6)
        self.resistor(name + "foot", 51, node, "GND", 6)
        self.resistor(name + "trim", 100, node, "GND", 6)
        self.channel(name, node, name)

    def dial(self, name):
        pin = f"ADC{len(self.adc)}"
        self.adc[name] = pin
        self.resistor(name + "top", 20, name, pin, 6)
        self.resistor(name + "foot", 20, pin, "GND", 6)
        self.rc(pin + "store", "C10", pin + " to GND", 4)
        self.clamp(pin)

    def gate_in(self, name):
        """5 V collector to a 3.3 V pin. 10 kΩ to ground also beats the A2 silicon pull-down fault."""
        pin = f"GP{GATES[name]}"
        self.resistor(name + "drop", 4, name, pin, 6)
        self.resistor(name + "foot", 10, pin, "GND", 4)

    # Output side ---------------------------------------------------------
    def converter(self):
        eight = len(self.pitches) > 4
        key, code = ("dac", "dac8" if eight else "dac4")
        for name, value, volts in (("VDD", "C100", 3.4), ("bulk", "C1u", 3.4), ("VREF", "C1u", 2.6)):
            self.rc("dac" + name, value, ("VREF" if name == "VREF" else "3V2") + " to GND", volts)
        channels = [f"OUT{i} {n}dac" for i, n in enumerate(self.pitches)]
        size = 8 if eight else 4
        parked = [dict(slot=f"OUT{i}", function="Powered down by register, pin open") for i in range(len(channels), size)]
        outs = dict(enumerate([2, 3, 4, 5, 8, 9, 10, 11] if eight else [2, 3, 4, 5]))
        pins = ["1 VREF"] + [f"{outs[i]} " + (self.pitches[i] + "dac" if i < len(self.pitches) else "open") for i in range(size)]
        pins += (["6 GND", "7 3V2", "12 CS", "13 SCLK", "14 SDI", "15 SDO", "16 3V2", "pad GND"] if eight else
                 ["6 GND", "7 3V2", "8 3V2 gain two", "9 GND zero at reset", "10 3V2 reference halved", "11 LDAC",
                  "12 CS", "13 SCLK", "14 SDI", "15 SDO", "16 3V2", "pad GND"])
        rails = {k: "dac" + k for k in ("VDD", "bulk", "VREF")}
        self.part(key, "path", code, "ic", "Pitch converter", ", ".join(pins), rails=rails, programming=None,
                  allocation=dict(instance=key, capacity=size,
                                  used=[dict(slot=c.split()[0], function=c.split()[1]) for c in channels],
                                  unused=parked, bypass=list(rails.values())))
        for net, (gpio, job) in SERIAL.items():
            if net == "LDAC" and eight:
                continue
            self.passive("edge" + net, "C138002", f"GP{gpio}", net, .5, job)
        for net in ("CS",) if eight else ("CS", "LDAC"):
            self.resistor(net + "idle", 10, "3V2", net, 4)
        self.resistor("SCLKidle", 10, "SCLK", "GND", 4)

    def voice(self, name):
        """0…2.5 V becomes 0…10 V. One array holds the foot and the three feedback elements."""
        self.resistor(name + "zero", 100, name + "dac", "GND", 4)
        self.resistor(name + "smooth", 1, name + "dac", name + "ref", 4)
        self.rc(name + "hush", "C10", name + "ref to GND", 4)
        self.part(name + "gain", "path", "quad10k", "other", "Matched gain of four",
                  f"1 GND, 8 {name}sum, 7 {name}sum, 2 {name}a, 3 {name}a, 6 {name}b, 5 {name}b, 4 {name}")
        self.rc(name + "calm", "C22p", f"{name} to {name}sum", 12)
        self.amp(name, name + "ref", name + "sum")

    def pulse_out(self, name):
        pin = f"GP{FLAG_GPIO}"
        self.resistor(name + "idle", 10, pin, "GND", 4)
        self.passive(name + "rise", "C123417", name, name + "sum", 6, "gain 1.55")
        self.resistor(name + "foot", 22, name + "sum", "GND", 4)
        self.amp(name, pin, name + "sum")

    # Whole instrument ----------------------------------------------------
    def build(self):
        self.block("rack", "engine", "power", "Protect the rails and make 5 V references",
                   "Separate feeds for precision parts, lamps and the digital supply",
                   "Shrouded bus, Schottky and PTC per rail, REF5050" + (", UA78L05 and gate threshold" if self.logic else ""))
        self.block("hands", "front", "mixed", "Take the patch and the hand movements",
                   "Every tip is loaded, limited and clamped before a follower",
                   "Input followers, buffered tracks, lamp current servo per fader")
        self.block("send", "front", "analog", "Drive one cable per output",
                   "The tip is sensed, so the 1.5 kΩ limit costs no pitch",
                   "Split feedback with 100 kΩ and 1 nF at each jack")
        for op in ["power", "reference"] + (["logic", "threshold"] if self.logic else []):
            self.call(op, "rack", op)
        self.call("processor", "path", "cpu")
        self.controls_and_jacks()

        self.pitch("REFMON", "+REF")
        for c in self.ids:
            n = c[1:]
            if c[0] == "i" and n not in GATES:
                self.signed(n) if n in SIGNED else self.pitch(n)
        for c in self.ids:
            if c[0] in "sk":
                self.dial(c[1:])
        if self.plug:
            self.dial("PLUG")
        for g in self.gates:
            self.gate_in(g)
        self.converter()
        for n in self.pitches:
            self.voice(n)
        if self.flag:
            self.pulse_out(self.flag)
        self.pack()
        assert len(self.adc) <= 8, self.adc

    def controls_and_jacks(self):
        self.cross("rack", "hands", "supply", ["VCC", "VEE", "GND", "+REF", "GND"] +
                   (["5V", "CREF"] if self.logic else []))
        self.cross("path", "hands", "supply", ["3V2"])
        self.edge("hands", "send", "VCC VEE GND", "supply")
        self.edge("rack", "path", "VCC VEE GND +REF", "supply")
        for c in self.ids:
            prefix, n = c[0], c[1:]
            text = CONTROLS[self.study][n]
            block = "send" if prefix == "o" else "hands"
            op = {"i": "gate" if n in GATES else "input", "o": "cv", "s": "slider", "k": "knob", "t": "toggle"}[prefix]
            extra = {}
            normal = "0 V" if prefix == "i" else None
            if n == "TRIG":
                normal = "PLUGtn, a sense line that reads low while the jack is empty"
                extra = dict(normal=normal, reason="An empty TRIG jack selects free running")
            self.call(op, block, "front" + c, control=c, **extra)
            if prefix == "s":
                self.amp(n, n + " wiper", block="hands")
            self.controls.append(dict(
                id=c, label=n, role=ROLES[prefix], role_alias=None, reason=None, function=text[0],
                priority=text[2], range=RANGE.get((self.key, n), text[1]),
                normal=normal or {"o": "Always driven", "s": "Stays where it is left, up increases",
                                  "k": "Stays where it is left, clockwise increases",
                                  "t": "Up is " + LEGENDS.get(n, ["", ""])[0]}[prefix],
                load={"i": "100 kΩ" if n in GATES else "1 MΩ", "o": "100 kΩ or more, up to 10 nF",
                      "s": "Buffered track", "k": "Buffered track", "t": "10 kΩ to 3V2"}[prefix],
                states=LEGENDS.get(n, []), lamp="Integral red lamp, brighter as the fader goes up" if prefix == "s" else None,
                centre_zero=False, block=block, instance="set after expansion"))
        if self.plug:
            self.rc("PLUGpull", "R1M", "3V2 to PLUGtn", 4, "hands")
            self.amp("PLUG", "PLUGtn", block="hands")
        jacks = [c[1:] for c in self.ids if c[0] == "i"]
        self.cross("hands", "path", "pitch or CV", [n for n in jacks if n not in GATES])
        self.cross("hands", "path", "gate", self.gates + (["PLUG"] if self.plug else []))
        self.cross("hands", "path", "buffered track", [c[1:] for c in self.ids if c[0] in "sk"])
        self.cross("hands", "path", "contact", [c[1:] for c in self.ids if c[0] == "t"])
        self.cross("path", "send", "pitch", self.pitches)
        if self.flag:
            self.cross("path", "send", "gate", [self.flag])
        finish(self, self.ids)
