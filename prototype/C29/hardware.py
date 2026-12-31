"""One precise pitch path for all fifteen versions, and the front that belongs to each version."""
from math import ceil, log

from prototype.C01.interface import finish
from prototype.C01.parts import REG, VALUES, Build, select
from prototype.shared.contract import ROLES

from .studies import DOOR, LABEL, ROLE, STATES

VALUE = dict(VALUES, R33="C138002", Rref="C109318", Resr="C137771", C10u="C13585", C22u="C45783")
OHM = dict(R15=1500, R1=1e3, R2=2200, R4=4700, R10=1e4, R20=2e4, R37=37400, R51=51e3, R100=1e5, R1M=1e6,
           R33=33, Rref=10, Resr=1.2)
TI = "https://www.ti.com/lit/ds/symlink/"
NEW = {
    "adc": dict(
        manufacturer="Texas Instruments", mpn="ADS8866IDGSR", package="VSSOP-10 (DGS)", supplier="LCSC",
        order_code="C455432", value_spec="16 bit SAR converter, 100 kSPS", tolerance="INL ±2 LSB maximum",
        rating="AVDD 2.7 to 3.6 V, REF 2.5 to 5 V",
        rationale="The converter inside the processor has no published linearity, so IN gets its own",
        source=(TI + "ads8866.pdf", "SBAS614C, March 2019",
                "Pin functions p3, §7.1 p5, §7.5 p6, §7.6 timing and the package option addendum"),
        gap=("reference transient", "Codes can move while the reference pin takes its charge",
             "Read a steady 0 V and 5 V input for 10 minutes and compare the spread with 2 codes")),
    "dac": dict(
        manufacturer="Texas Instruments", mpn="DAC80501ZDGSR", package="VSSOP-10 (DGS)", supplier="LCSC",
        order_code="C1852033", value_spec="16 bit voltage DAC with 2.5 V reference, starts at zero",
        tolerance="INL ±1 LSB maximum", rating="VDD 2.7 to 5.5 V",
        rationale="Its reference also feeds the output offset, so zero and span move together",
        source=(TI + "dac80501.pdf", "SBAS794E, August 2023",
                "Table 6-1, §7.3, §7.5 p6 to p8, §8.3 and the package option addendum"),
        gap=("reference drift", "5 ppm/°C is characterised on the DQF package only",
             "Log OUT at 17, 32 and 47 °C and compare with the budget line")),
    "array": dict(
        manufacturer="Vishay Beyschlag", mpn="ACASA1003U1003P1AT", package="ACAS 0612 AT", supplier="JLCPCB",
        order_code="C1731054", value_spec="Four matched 100 kΩ thin film elements",
        tolerance="0.1 % absolute, 0.05 % relative, 5 ppm/K tracking", rating="100 V, 0.1 W per element",
        rationale="Single 25 ppm/K resistors break the ±3 cent budget on their own",
        source=("https://www.vishay.com/docs/28770/acasat.pdf", "28770, 15-Jun-2026",
                "Circuits p2, accuracy grade U p3, part number table p3, dimensions p8"),
        gap=("ageing", "0.05 % relative change is allowed after 1000 h at full rated load",
             "Repeat the two point calibration after 1000 h of use and record the change")),
}


def choose(code):
    if code not in NEW:
        return select(code)
    x = NEW[code]
    url, revision, locator = x["source"]
    pick = {k: v for k, v in x.items() if k not in ("source", "gap")}
    pick.update(suffix=x["mpn"], assembly="unresolved", gaps=[
        dict(field="assembly", consequence="No agreed assembly route",
             resolve="Check " + x["order_code"] + " with JLCPCB, then Global Sourcing, then consignment"),
        dict(zip(("field", "consequence", "resolve"), x["gap"]))])

    def claim(keys):
        return " · ".join(k + "=" + pick[k] for k in keys.split())
    lcsc = x["supplier"] == "LCSC"
    return pick, [
        dict(id=code + "-maker", authority="manufacturer", url=url, revision=revision, locator=locator,
             date="2026-12-31", verdict="PASS - primary-source confirmed",
             conditions=claim("manufacturer mpn package suffix value_spec tolerance rating")),
        dict(id=code + "-order", authority="supplier", locator="Model, brand, package and part number",
             url=("https://www.lcsc.com/product-detail/%s.html" if lcsc else "https://jlcpcb.com/partdetail/%s")
             % x["order_code"], date="2026-12-31" if lcsc else "2026-12-18",
             revision="Listing read " + ("2026-12-31" if lcsc else "2026-12-18"),
             verdict="CONFIRMED - distributor identity only",
             conditions=claim("manufacturer mpn package supplier order_code"))]


class Module(Build):
    def __init__(self, identity):
        super().__init__()
        self.ident, self.key = identity, identity["key"]
        self.idx, self.v = int(self.key[1:4]), self.key.split("-")[1]
        self.ids = identity["controls"]
        self.math, self.gpio = [], {}
        self.slow, self.levels, self.events, self.voltages = [], [], [], []

    # Parts

    def part(self, key, block, code, kind, role, terminals, **params):
        if code not in NEW:
            return super().part(key, block, code, kind, role, terminals, **params)
        pick, sources = choose(code)
        self.plan["local"].append(dict(
            id=key, reason=role + " needs " + pick["mpn"], need=dict(
                id=key, block=block, kind=kind, role=role, terminals=terminals),
            test="Check marking, pin 1 and supply of " + key + " before the first signal",
            selection=pick, sources=sources, **params))

    def wire(self, key, value, a, b, block, volts=12, note=""):
        """One resistor or capacitor. The two ends are always net names."""
        code = VALUE[value]
        self.part(key, block, code, "passive", ("Resistor " if value[0] == "R" else "Capacitor ") + value[1:],
                  f"{a} to {b}" + (" · " + note if note else ""), stress=volts, limits=REG[code]["limits"])
        return key

    def rc(self, key, val, ends, v=5.3, block="path"):
        """The shared package allocator names the package, the wire list needs the rail."""
        owner, rail = ends.removesuffix(" bypass to GND").split(" ")
        return self.wire(key, val, rail, "GND", block, v, "at " + owner)

    def chip(self, key, block, code, role, pins, slots, bypass):
        rails = {net + str(i): self.wire(f"{key}{net}{i}", value, net, "GND", block, volts, "at " + key)
                 for i, (net, value, volts) in enumerate(bypass)}
        self.part(key, block, code, "ic", role, pins, rails=rails, programming=None,
                  allocation=dict(instance=key, capacity=len(slots), used=[
                      dict(slot=s, function=f) for s, f in slots], unused=[], bypass=list(rails.values())))

    def quad(self, key, block, code, role, nets):
        """Four equal elements on pins 1-8, 2-7, 3-6 and 4-5."""
        self.part(key, block, code, "passive", role, ", ".join(
            f"{i + 1} {a} and {8 - i} {b}" for i, (a, b) in enumerate(nets)),
            limits=dict(V=100, W=.1, ohm=1e5, pct=.1), stress=12)

    def number(self, subject, formula, result, units, assumptions):
        self.math.append(dict(subject=subject, formula=formula, result=round(float(result), 5),
                              units=units, assumptions=assumptions))

    # Front

    def jack(self, c, block, terminals, **params):
        self.part("jack" + c[1:], block, "C56407603", "front", ROLES[c[0]], terminals, control=c, **params)

    def voltage_in(self, c, n):
        self.jack(c, "hands", f"T tip{n}, S GND, TN GND", normal="0 V")
        self.wire(n + "load", "R1M", "tip" + n, "GND", "hands")
        self.wire(n + "series", "R4", "tip" + n, "sense" + n, "hands")
        self.part(n + "clamp", "hands", "C155248", "discrete", "Low leakage clamp", f"1 VEE, 2 VCC, 3 sense{n}")
        self.amp(n, "sense" + n, block="hands")

    def gate_in(self, c, n):
        if not self.events:
            self.wire("tripTop", "R20", "+REF", "TRIP", "hands", 5.1)
            self.wire("tripFoot", "R10", "TRIP", "GND", "hands", 5.1)
            self.wire("tripStore", "C100", "TRIP", "GND", "hands", 5.1)
        self.jack(c, "hands", f"T tip{n}, S GND, TN GND", normal="0 V")
        self.wire(n + "load", "R100", "tip" + n, "GND", "hands")
        self.wire(n + "series", "R100", "tip" + n, "plus" + n, "hands")
        self.wire(n + "hyst", "R1M", n, "plus" + n, "hands")
        self.wire(n + "pull", "R10", "3V2", n, "hands", 3.4)
        self.part(n + "clamp", "hands", "C47546", "discrete", "Gate clamp", f"1 GND, 2 VCC, 3 plus{n}")
        self.job("cmp", f"{n} from + plus{n} and − TRIP, pull-up to 3V2", "hands")
        self.events.append(n)

    def voltage_out(self, c, n, source):
        """The amplifier feels the tip, so the cable load does not move the pitch."""
        self.jack(c, "send", f"T tip{n}, S GND, TN open")
        self.amp("drive" + n, source, "minus" + n, "hands")
        self.wire(n + "limit", "R15", "drive" + n, "tip" + n, "send", 24)
        self.wire(n + "sense", "R100", "tip" + n, "minus" + n, "send", 24)
        self.wire(n + "fast", "C1", "drive" + n, "minus" + n, "send", 24)
        self.voltages.append(source)

    def logic_out(self, c, n):
        """0/5 V from a 3V2 port without a 5 V regulator."""
        self.jack(c, "send", f"T tip{n}, S GND, TN open")
        self.wire(n + "off", "R4", "g" + n, "GND", "send", 3.4)
        self.amp("drive" + n, "g" + n, "gain" + n, "hands")
        self.wire(n + "top", "R20", "drive" + n, "gain" + n, "send")
        self.wire(n + "foot", "R37", "gain" + n, "GND", "send")
        self.wire(n + "limit", "R15", "drive" + n, "tip" + n, "send", 24)
        self.levels.append(n)

    def fader(self, c, n):
        self.part("fader" + n, "hands", "C17590043", "front", ROLES["s"],
                  f"1 GND, 3 +REF, 2 wiper{n}, B lamp{n}, E {n}, L open", control=c)
        self.amp("lamp" + n, "wiper" + n, n, "hands")
        self.wire(n + "lamp", "R2", n, "GND", "hands", 5.1)
        self.part(n + "return", "hands", "C2500", "discrete", "Lamp reverse path", f"1 {n}, 3 lamp{n}, 2 open")
        self.slow.append(n)

    def dial(self, c, n):
        signed = c[0] == "b"
        self.part("dial" + n, "hands", "C5440403" if signed else "C5830005", "front", ROLES[c[0]],
                  f"1 {'-REF' if signed else 'GND'}, 2 wiper{n}, 3 +REF", control=c)
        self.amp(n, "wiper" + n, block="hands")
        self.slow.append(n)

    def lever(self, c, n):
        self.call("toggle", "hands", "front" + c, control=c)

    # Engine

    def supply(self):
        self.call("power", "rack", "power")
        self.part("standard", "rack", "C194571", "ic", "Five volt reference",
                  "2 VCC, 4 GND, 5 noise, 6 +REF, 1/3/7/8 open", programming=None,
                  rails=dict(VCC=self.wire("standardVCC", "C10u", "VCC", "GND", "rack", 12, "at standard")),
                  allocation=dict(instance="standard", capacity=1, unused=[], bypass=["standardVCC"],
                                  used=[dict(slot="6", function="+REF")]))
        self.wire("standardNoise", "C1u", "noise", "GND", "rack", 5.1)
        self.wire("standardESR", "Resr", "+REF", "store", "rack", .2, "steady state")
        self.wire("standardStore", "C10u", "store", "GND", "rack", 5.1)

    def negative(self):
        """Only the signed dials need −5 V."""
        self.wire("negArm", "R51", "+REF", "zero", "rack", 5.1)
        self.wire("negBack", "R51", "-REF", "zero", "rack", 5.1)
        self.wire("negPole", "C22p", "-REF", "zero", "rack", 5.1)
        self.amp("-REF", "GND", "zero", "pitch")

    def measure(self):
        """IN −10…+10 V becomes 0…5 V. The same +REF sets the offset and the converter scale."""
        self.quad("inArray", "pitch", "array", "Input scaling",
                  [("IN", "mean"), ("+REF", "mean"), ("+REF", "mean"), ("GND", "mean")])
        self.wire("meanPole", "C1", "mean", "GND", "pitch", 6)
        self.amp("adcDrive", "mean", block="pitch")
        self.wire("adcSeries", "R2", "adcDrive", "adcIn", "pitch", 11.3)
        self.wire("adcBucket", "C1", "adcIn", "GND", "pitch", 6)
        self.amp("refDrive", "+REF", block="pitch")
        self.wire("refSeries", "Rref", "refDrive", "refAdc", "pitch", .2, "steady state")
        self.chip("adc", "pitch", "adc", "Pitch input converter",
                  "1 refAdc, 2 3V2, 3 adcIn, 4 GND, 5 GND, 6 CONV, 7 RX, 8 SCLK, 9 3V2, 10 3V2",
                  [("3", "IN through adcIn")], [("refAdc", "C22u", 5.1), ("refAdc", "C22u", 5.1),
                                                ("3V2", "C1u", 3.4), ("3V2", "C100", 3.4)])

    def play(self):
        """PITCH = 4 × dacOut − ref25, so −2.5…+7.5 V from one 2.5 V reference."""
        self.chip("dac", "pitch", "dac", "Pitch output converter",
                  "1 3V2, 2 dacOut, 3 open, 4 GND, 5 GND, 6 DCLK, 7 SYNC, 8 TX, 9 open, 10 vrefio",
                  [("2", "PITCH through dacOut")], [("3V2", "C1u", 3.4), ("3V2", "C100", 3.4),
                                                    ("vrefio", "C1u", 2.6)])
        self.amp("ref25", "vrefio", block="pitch")
        self.quad("outArray", "pitch", "array", "Output scaling",
                  [("PITCH", "sum"), ("ref25", "sum"), ("GND", "sum"), ("GND", "sum")])
        self.wire("pitchPole", "C22p", "PITCH", "sum", "pitch", 10)
        self.amp("PITCH", "dacOut", "sum", "pitch")

    def difference(self):
        self.quad("errArray", "pitch", "array", "Matched difference",
                  [("PITCH", "errPlus"), ("errPlus", "GND"), ("IN", "errMinus"), ("errMinus", "ERROR")])
        self.wire("errPole", "C22p", "ERROR", "errMinus", "pitch", 12)
        self.amp("ERROR", "errPlus", "errMinus", "pitch")

    def index(self):
        self.wire("idxOne", "R4", "PWM", "idxA", "mind", 3.4)
        self.wire("idxOneC", "C10", "idxA", "GND", "mind", 3.4)
        self.wire("idxTwo", "R4", "idxA", "idxB", "mind", 3.4)
        self.wire("idxTwoC", "C10", "idxB", "GND", "mind", 3.4)
        self.wire("idxTop", "R20", "INDEX", "idxGain", "mind", 5.1)
        self.wire("idxFoot", "R37", "idxGain", "GND", "mind", 5.1)
        self.amp("INDEX", "idxB", "idxGain", "pitch")
        self.gpio["PWM"] = 15

    def think(self):
        self.call("processor", "mind", "cpu")
        serial = [("RX", 0, None), ("CONV", 1, "GND"), ("SCLK", 2, "GND"), ("SYNC", 3, "3V2"),
                  ("DCLK", 10, "GND"), ("TX", 11, "GND")]
        for net, pin, rest in serial:
            self.wire("edge" + net, "R33", "GP" + str(pin), net, "mind", .5, "damping, steady state")
            if rest:
                self.wire("rest" + net, "R10", net, rest, "mind", 3.4)
            self.gpio[net] = pin
        for pin, n in enumerate(self.levels, 12):
            self.gpio["g" + n] = pin
        for pin, n in enumerate(self.events, 8):
            self.gpio[n] = pin
        for pin, c in enumerate([c for c in self.ids if c[0] == "t"], 16):
            self.gpio[c[1:]] = pin
        for pin, n in enumerate(self.slow, 40):
            net = "GP" + str(pin)
            self.gpio[n] = pin
            if self.signed(n):
                # The 100 kΩ guard keeps −5 V clear of the converter's lower end.
                self.wire(n + "feed", "R20", n, net, "mind", 12)
                self.wire(n + "lift", "R20", "+REF", net, "mind", 5.1)
                self.wire(n + "guard", "R100", "+REF", net, "mind", 5.1)
            else:
                self.wire(n + "feed", "R10", n, net, "mind", 12)
            self.wire(n + "foot", "R10", net, "GND", "mind", 3.4)
            self.wire(n + "bucket", "C10", net, "GND", "mind", 3.4)
            self.part(n + "limit", "mind", "C47546", "discrete", "Port clamp", f"1 GND, 2 3V2, 3 {net}")

    def signed(self, n):
        return "b" + n in self.ids or "i" + n in self.ids

    # Whole instrument

    def surface(self):
        for c in self.ids:
            kind, n = c[0], c[1:]
            function, span = ROLE[self.idx].get(n) or ROLE["all"][n]
            block, lamp, states, priority = "hands", None, [], "live"
            normal, load = "Clockwise increases, no click", "100 kΩ track, buffered"
            if kind == "i":
                normal, priority = "0 V", "patch"
                if n in ("HOLD", "NOW"):
                    self.gate_in(c, n)
                    load = "100 kΩ to ground beside 100 kΩ sense"
                else:
                    self.voltage_in(c, n)
                    load = "1 MΩ, then 4.7 kΩ"
                    if n != "IN":
                        self.slow.append(n)
            elif kind == "o":
                block, priority, normal = "send", "patch", "Switch contact open"
                if n in ("OUT", "ERROR", "INDEX"):
                    self.voltage_out(c, n, {"OUT": "PITCH"}.get(n, n))
                    load = "100 kΩ or more, up to 10 nF, tip sensed"
                else:
                    self.logic_out(c, n)
                    load = "100 kΩ or more, 1.5 kΩ in series"
            elif kind == "t":
                self.lever(c, n)
                states, priority = STATES.get(n, DOOR), "live" if self.idx == 141 else "setup"
                normal, load = f"{states[0]} up is the open contact, {states[1]} down the grounded one", "10 kΩ pull-up to 3V2"
            elif kind == "s":
                self.fader(c, n)
                normal, load, lamp = "Up increases", "10 kΩ track", "Red follows the wiper, dark at the bottom"
            else:
                self.dial(c, n)
                if kind == "b":
                    normal, load = "Centre click is zero", "10 kΩ track, buffered"
            if n in ("ROOT", "HYST", "FINE", "SHIFT") and kind in "kb":
                priority = "secondary"
            self.controls.append(dict(
                id=c, label=LABEL.get(n, n), role=ROLES[kind], role_alias=None,
                reason="A sharp reads as a sharp, IDs hold letters only" if n in LABEL else None,
                function=function, priority=priority, range=span, normal=normal, load=load, states=states,
                lamp=lamp, centre_zero=kind == "b", block=block, instance="set by the build"))

    def connect(self):
        self.cross("rack", "hands", "supply", ["VCC", "VEE", "GND", "+REF", "GND"] +
                   (["-REF"] if any(c[0] == "b" for c in self.ids) else []))
        self.edge("hands", "send", "VCC VEE GND", "supply")
        self.edge("hands", "send", " ".join("drive" + c[1:] for c in self.ids if c[0] == "o"), "amplifier to limit")
        self.edge("rack", "pitch", "VCC VEE GND +REF", "supply")
        self.edge("rack", "mind", "VCC GND +REF", "supply")
        self.edge("pitch", "mind", "RX", "serial")
        self.edge("mind", "pitch", "CONV SCLK SYNC DCLK TX 3V2" + (" idxB" if "PWM" in self.gpio else ""), "serial")
        self.cross("hands", "pitch", "buffered pitch", ["IN"])
        self.cross("hands", "mind", "buffered setting", self.slow)
        levers = [c[1:] for c in self.ids if c[0] == "t"]
        if levers or self.events:
            self.cross("mind", "hands", "contact supply", ["3V2", "GND"])
        self.cross("hands", "mind", "contact", levers + self.events)
        self.cross("pitch", "send", "voltage", self.voltages)
        self.cross("mind", "send", "level", ["g" + n for n in self.levels])


def assemble(identity):
    b = Module(identity)
    b.block("rack", "engine", "power", "Protect the bus and make +5 V",
            "Both rails pass a Schottky diode and a resettable fuse. +REF starts with VCC.",
            "Shrouded header, SS14, 1206L016, REF5050" + (
                ", inverter for −REF" if any(c[0] == "b" for c in b.ids) else ""))
    b.block("hands", "front", "mixed", "Turn jacks, faders, dials and levers into clean signals",
            "Every wiper and tip is buffered beside its part.",
            "Quad followers, lamp servo for each fader, local amplifiers of the output drivers")
    b.block("send", "front", "analog", "Drive one cable per output",
            "Pitch outputs feel the tip. Level outputs give 0 or about 4.9 V.",
            "1.5 kΩ limit, 100 kΩ and 1 nF split feedback, or gain 1.53 before the limit")
    b.surface()
    b.supply()
    if any(c[0] == "b" for c in b.ids):
        b.negative()
    b.measure()
    b.play()
    if "oERROR" in b.ids:
        b.difference()
    if "oINDEX" in b.ids:
        b.index()
    b.think()
    b.block("pitch", "engine", "mixed", "Measure IN and make PITCH",
            "One matched array scales each converter. No trimmer.",
            "ADS8866 with IN and +REF in one array, DAC80501 with its own reference in the second array")
    b.connect()
    b.pack()
    finish(b, b.ids)
    return b


# Limits that every version shares

SPAN = (-2, 6)              # volts, both calibration points
WARM = 15                   # kelvin each way from the calibration temperature


def out_budget(volts):
    """Worst case in millivolts after a two point calibration at −2 V and +6 V."""
    d, ref, track = (volts + 2.5) / 4, 2.5, 5e-6 * WARM
    lsb = 10_000 / 65536
    return {
        "Meter used for the calibration": .10,
        "DAC linearity, ±1 LSB at the point and at the fit": 2 * lsb,
        "DAC rounding, half a code": lsb / 2,
        "DAC reference, 5 ppm/°C": abs(volts) * 5e-3 * WARM,
        "DAC offset and gain drift, twice the typical figure": 2 * (.002 * WARM * 4 + 2.5e-3 * WARM * 4 * d / 2.5),
        "Array tracking, 5 ppm/K on each element":
            1000 * track * (abs(3 * d - ref) + abs(ref - d) + 2 * d),
        "Amplifier drift, 2.5 µV/°C": .0025 * WARM * (1 + 4 + 1),
        "Amplifier input current, 100 pA assumed in 100 kΩ": .02,
        "Ground step between the boards, allowance": .10,
        "Supply change, allowance": .05,
    }


def in_budget(volts):
    """Worst case in millivolts of the voltage that the decision sees, calibrated at 0 V and +5 V."""
    lsb, mean, track = 20_000 / 65536, (volts + 10) / 4, 5e-6 * WARM
    return {
        "Meter used for the calibration": .10,
        "ADC linearity, ±2 LSB at the point and at the fit": 4 * lsb,
        "ADC rounding and noise, one code": lsb,
        "+REF, 8 ppm/°C": abs(volts) * 8e-3 * WARM,
        "ADC offset drift, twice the typical figure": 2 * .0015 * WARM * 4,
        "Array tracking, 5 ppm/K on each element":
            1000 * track * (abs(volts - mean) + 2 * abs(5 - mean) + mean),
        "Amplifier drift, 2.5 µV/°C": .0025 * WARM * (1 + 4 + mean / 5 * 4),
    }


def total(budget):
    return sum(budget.values())


def cents(millivolts):
    return 1.2 * millivolts


def tail(cable_nf, step=8.0, load=100e3, until=1.5e-3):
    """Largest error in volts after `until` for a step at the tip sensed driver. Ideal amplifier."""
    r, tau, dt = 1500, 100e3 * 1e-9, 2e-8
    target, tip = step, 0.0
    drive = step
    for _ in range(int(until / dt)):
        drive += dt * (target - tip) / tau
        if cable_nf:
            tip += dt * ((drive - tip) / r - tip / load) / (cable_nf * 1e-9)
        else:
            tip = drive * load / (load + r)
    return abs(target - tip)


def common_numbers(b):
    n = b.number
    n("Input step", "20 V / 65536", 20_000 / 65536, "mV", "IN −10…+10 V over the full converter, 0.37 cent")
    n("Output step", "4 × 2.5 V / 65536", 10_000 / 65536, "mV", "0.18 cent. Settings REF-DIV 1 and BUFF-GAIN 1 keep "
      "the DAC at 0…2.5 V from 3V2")
    for v in (0, 5, 6):
        n(f"OUT error at {v} V", "Sum of ten lines, see engineering notes", cents(total(out_budget(v))), "cents",
          "Worst case sum, not a statistical one. Calibrated at −2 V and +6 V, ±15 °C, target 3 cents")
    n("Decision error at 5 V", "Sum of seven lines, see engineering notes", cents(total(in_budget(5))), "cents",
      "Moves the place where the note changes, never the note itself")
    n("OUT settled", "1.5 ms after a step of 8 V into 10 nF and 100 kΩ",
      1.2e6 * max(tail(0), tail(10)), "millicents", "Ideal amplifier with 1.5 kΩ, 100 kΩ and 1 nF")
    n("IN to trigger", "0.5 + 0.125 + 1.5", 2.125, "ms", "Mean of four readings, one scan, settling wait")
    n("Trigger level", "3.208 × (1 + 20 / 37.4) × 100 / 101.5", 3.208 * (1 + 20 / 37.4) * 100 / 101.5, "V",
      "Into 100 kΩ, nominal 3V2")
    n("Converter input after a fault", "(11.3 − 0) / 2.2", 11.3 / 2.2, "mA",
      "Driver stuck at VCC with the converter unpowered. The part allows 10 mA")
    n("Converter input recovery", "2.2 kΩ × 1.06 nF × ln(65536)", 2.2 * 1.06 * log(65536), "µs",
      "The scan leaves 110 µs between two conversions")
    if b.slow:
        n("Setting recovery", "5 kΩ × 10.5 nF × ln(4096)", 5 * 10.5 * log(4096), "µs",
          "Internal converter, " + ", ".join(f"{s} on GP{b.gpio[s]}" for s in b.slow))


def current(b, pop):
    q = {}
    for line in pop["lines"]:
        q[line["mpn"]] = q.get(line["mpn"], 0) + line["qty"]
    both = 5.2 * q["OPA4197IPWR"]
    lamps = 2.31 * q.get("PTL30-10R0-103B2", 0)
    ref = 1.2 + .1 + .55 * q.get("PTL30-10R0-103B2", 0) + 1.2 * q.get("PTV09A-4225F-B103", 0) + \
        .06 * q.get("PTV09A-4025F-B104", 0) + .25 * len(b.slow) + (.17 if b.events else 0)
    logic = 24 + 2 + 2 + .35 * sum(c[0] == "t" for c in b.ids) + .35 * len(b.events)
    feed = 4.5 * logic / (11.3 * .8) + 1
    drive = 1.0 * sum(c[0] == "o" for c in b.ids) + 1
    plus = both + lamps + ref + feed + drive + q.get("LM393BIPWR", 0)
    minus = both + drive + (1.2 * q.get("PTV09A-4225F-B103", 0))
    b.number("Amplifier packages", f"{q['OPA4197IPWR']} × 5.2", both, "mA", "1.3 mA maximum per channel, both rails")
    b.number("Logic on 3V2", "24 + 2 + 2 + 0.35 per lever or gate", logic, "mA",
             "Processor allowance, DAC maximum 2 mA, ADC and pull-ups")
    b.number("Positive rail", f"{both:g} + {lamps:g} + {ref:.2f} + {feed:.2f} + {drive:g} + "
             f"{q.get('LM393BIPWR', 0)}", plus, "mA", "Amplifiers, lamps, +REF, logic through the buck, outputs, comparators")
    b.number("Negative rail", f"{both:g} + {minus - both:g}", minus, "mA", "Amplifiers, outputs and −REF loads")
    b.number("Hot margin", "0.80 × 120 − larger rail", 96 - max(plus, minus), "mA",
             "Fuse holds 120 mA at 50 °C. Continuous estimate without inrush")
    assert max(plus, minus) < 96 and ref < 10, b.key


def scans(milliseconds):
    return ceil(milliseconds * 8)
