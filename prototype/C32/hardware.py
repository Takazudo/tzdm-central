"""Fitted obligations of one melody quantizer. Net names are the same in every terminals field."""
import json
from collections import Counter
from math import exp

from prototype.C01.interface import finish
from prototype.C01.parts import API, PINS, REG, Build
from prototype.shared.contract import ROLES

from .front import CONTACTS, FACE, LEGEND, WIDER

R = {"10R": "C109318", "33R": "C138002", "1k": "C106235", "1k5": "C4049550", "2k2": "C114662", "4k7": "C99782",
     "10k": "C98220", "20k": "C105575", "37k4": "C163425", "100k": "C14675", "1M": "C105578"}
C = {"1n": "C163508", "10n": "C85973", "100n": "C14663", "1u": "C15849"}
V3, VREF = 3.208, 2.5
EVENTS = {"iCLK", "iTRIG", "iRESET", "iWRITE", "iKILL"}
PITCH_IN = {"iIN", "iSOURCE"}          # 0…5 V through two equal arms
DETECT = {"P156-A": ["iCLK"], "P157-A": ["iSOURCE"], "P159": ["iTRIG"], "P160": ["iTRIG"], "P160-A": ["iTRIG", "iCLK"]}
OWNER = API["recipes"]["ev"]["ROOT"] / ".claude/skills"

CHOSEN = {
    "knob": dict(manufacturer="Bourns", mpn="PTV09A-4025F-B103", suffix="PTV09A-4025F-B103",
                 package="9 mm potentiometer, rear mount, 25 mm flat shaft (THT)", value_spec="10k linear",
                 tolerance="20%", rating="50 mW 20 V DC", supplier="JLCPCB", order_code="C7262626"),
    "array": dict(manufacturer="Vishay Beyschlag", mpn="ACASA1003U1003P1AT", suffix="ACASA1003U1003P1AT",
                  package="ACAS 0612", value_spec="Four isolated 100 kΩ", tolerance="0.05% and 5 ppm/K to the array axis",
                  rating="100 V, 0.1 W per element", supplier="JLCPCB", order_code="C1731054"),
    "dac": dict(manufacturer="Texas Instruments", mpn="DAC80502DRXT", suffix="DAC80502DRXT", package="WSON-10 DRX",
                value_spec="Dual 16 bit DAC with 2.5 V reference", tolerance="1 LSB INL, reference 5 ppm/K",
                rating="2.7…5.5 V supply", supplier="DigiKey", order_code="296-DAC80502DRXTTR-ND"),
}
WHY = {"knob": "Ratiometric dial on the filtered converter supply, no amplifier or clamp",
       "array": "One film sets the output gain, so the ratios drift together",
       "dac": "Reference and converter in one part, second channel parked"}
GAPS = {"knob": [("track law", "Zone borders shift with a 20% track and end resistance", "Measure both stops and the middle")],
        "array": [("stock", "Listing showed no stock on 2026-12-18", "Recheck, else buy the same part number elsewhere")],
        "dac": [("current supplier evidence", "Order code comes from a listing read on 2026-12-27",
                 "Reopen the DigiKey page before ordering"),
                ("gain drift", "The sheet gives gain and offset drift as typical values only",
                 "Log three notes from 15 to 35 °C against the budget")]}


def choose(name):
    fields = dict(CHOSEN[name], assembly="unresolved", rationale=WHY[name])
    fields["gaps"] = [dict(field="assembly", consequence="No confirmed process",
                           resolve="Ask JLCPCB, then Global Sourcing, then consign " + fields["mpn"])]
    fields["gaps"] += [dict(field=a, consequence=b, resolve=c) for a, b, c in GAPS[name]]

    def claim(keys):
        return " · ".join(f"{k}={fields[k]}" for k in keys.split())
    primary = "manufacturer mpn package suffix value_spec tolerance rating"
    order = "manufacturer mpn package supplier order_code"
    if name == "knob":
        rows = json.loads((OWNER/"component-bourns-ptv09a-pots/sources.json").read_text("utf-8"))["sources"]
        rows = {s["authority_class"]: s for s in rows if s["source_id"].startswith("src-ptv09a-4025f-b103")}
        maker, shop = rows["MANUFACTURER_PRIMARY"], rows["DISTRIBUTOR_IDENTITY"]
        found = [(s["authoritative_url"], s["revision"], s["locator"], s["retrieval_date"]) for s in (maker, shop)]
    elif name == "array":
        found = [("https://www.vishay.com/docs/28770/acasat.pdf", "28770, 15-Jun-2026",
                  "p1 ratings, p2 circuits, p3 accuracy grade U and part number, p8 size", "2026-12-31"),
                 ("https://jlcpcb.com/partdetail/C1731054", "Listing read 2026-12-18",
                  "Model, brand and code, as recorded by tzdm-ao", "2026-12-18")]
    else:
        found = [("https://www.ti.com/lit/ds/symlink/dac80502.pdf", "SBAS793A, April 2020",
                  "Pin functions, §7.3 reference limits, §7.5, §7.6, §8.3.2 and GAIN register", "2026-12-31"),
                 ("https://www.digikey.com/en/products/detail/texas-instruments/DAC80502DRXT/12352213",
                  "Listing read 2026-12-27", "Model, package and tape code", "2026-12-27")]
    return fields, [
        dict(id=f"melody-{name}-{who}", authority=who, url=url, revision=rev, locator=loc, date=date,
             conditions=claim(keys), verdict=verdict)
        for (url, rev, loc, date), who, keys, verdict in zip(
            found, ("manufacturer", "supplier"), (primary, order),
            ("PASS - primary-source confirmed", "CONFIRMED - distributor identity only"))]


class Frame(Build):
    def __init__(self, identity):
        super().__init__()
        self.ident, self.key = identity, identity["key"]
        self.study, self.v = self.key.split("-")
        self.math = []
        self.ids = identity["controls"]
        self.pitched = self.study in ("P158", "P159", "P160")
        self.detect = DETECT.get(self.key, DETECT.get(self.study, []))

    # Parts --------------------------------------------------------------
    def part(self, key, block, code, kind, role, terminals, **params):
        if code not in CHOSEN:
            return super().part(key, block, code, kind, role, terminals, **params)
        selection, sources = choose(code)
        self.plan["local"].append(dict(
            id=key, reason=role + " needs " + terminals, test="Check " + key + " against its pin table before power",
            need=dict(id=key, block=block, kind=kind, role=role, terminals=terminals),
            selection=selection, sources=sources, **params))

    def r(self, key, value, a, b, volts, block):
        self.part(key, block, R[value], "passive", f"{a} to {b}", f"{a} to {b}", limits=REG[R[value]]["limits"], stress=volts)

    def c(self, key, value, a, b, volts, block):
        self.part(key, block, C[value], "passive", f"{a} to {b}", f"{a} to {b}", limits=REG[C[value]]["limits"], stress=volts)
        return key

    def diode(self, key, block, code, role, terminals):
        self.part(key, block, code, "discrete", role, terminals)

    def number(self, subject, formula, result, units, assumptions):
        self.math.append(dict(subject=subject, formula=formula, result=round(float(result), 5), units=units,
                              assumptions=assumptions))

    # Front --------------------------------------------------------------
    def event(self, ident, normal):
        n = ident[1:]
        self.part("jack"+n, "hands", "C56407603", "front", "input", f"T {n}tip, S GND, TN {normal}", control=ident, normal=normal)
        self.r(n+"load", "100k", n+"tip", "GND", 12, "hands")
        self.r(n+"arm", "100k", n+"tip", n+"plus", 12, "hands")
        self.r(n+"hyst", "1M", n+"Q", n+"plus", 12, "hands")
        self.r(n+"pull", "10k", "3V2", n+"Q", 3.4, "hands")
        self.diode(n+"clamp", "hands", "C47546", "Event clamp", f"1 GND, 2 VCC, 3 {n}plus")
        self.job("cmp", f"{n}Q open collector, minus TRIP, plus {n}plus", "hands")
        self.bits.append(n+"Q")

    def voltage(self, ident, normal):
        n = ident[1:]
        self.part("jack"+n, "hands", "C56407603", "front", "input", f"T {n}tip, S GND, TN {normal}", control=ident, normal=normal)
        self.r(n+"load", "1M", n+"tip", "GND", 12, "hands")
        self.r(n+"arm", "4k7", n+"tip", n+"sense", 12, "hands")
        self.diode(n+"clamp", "hands", "C155248", "Rail clamp", f"Series pair, VEE to {n}sense to VCC")
        self.amp(n+"buf", n+"sense", block="hands")

    def fader(self, ident, top="3V2"):
        n = ident[1:]
        self.part("track"+n, "hands", "C17590043", "front", ROLES["s"],
                  f"1 GND, 2 {n}wip, 3 {top}, B {n}anode, E {n}lamp, L open", control=ident)
        self.amp(n+"anode", n+"wip", n+"lamp", "hands")
        self.r(n+"glow", "2k2", n+"lamp", "GND", 12 if top != "3V2" else 3.4, "hands")
        self.diode(n+"back", "hands", "C2500", "Lamp return", f"1 {n}lamp, 3 {n}anode, 2 open")

    def dial(self, ident):
        n = ident[1:]
        self.part("dial"+n, "hands", "C5440403" if ident[0] == "b" else "knob", "front", ROLES[ident[0]],
                  f"1 GND, 2 {n}wip, 3 3V2", control=ident)

    # Converter inputs, GP40 upwards ---------------------------------------
    def sample(self, n, source, kind):
        pin = n+"adc"
        if kind == "track":
            self.r(n+"iso", "1k", source, pin, 3.4, "scan")
        elif kind == "half":
            self.r(n+"top", "4k7", source, pin, 12, "scan")
            self.r(n+"foot", "4k7", pin, "GND", 6, "scan")
        else:
            self.r(n+"top", "20k", source, pin, 14, "scan")
            self.r(n+"lift", "10k", "3V2", pin, 5, "scan")
            self.r(n+"foot", "10k", pin, "GND", 5, "scan")
        self.c(n+"store", "10n", pin, "GND", 4, "scan")
        if kind != "track":
            self.diode(n+"catch", "scan", "C47546", "Converter clamp", f"1 GND, 2 3V2, 3 {pin}")
        self.adc.append(n)

    # Outputs --------------------------------------------------------------
    def pitch_out(self):
        self.part("jackOUT", "send", "C56407603", "front", "output", "T OUTtip, S GND, TN open", control="oOUT")
        self.r("feedDAC", "10R", "3V2", "VDAC", .2, "send")
        rails = {"VDD": self.c("nearDAC", "100n", "VDAC", "GND", 3.4, "send"),
                 "bulk": self.c("bulkDAC", "1u", "VDAC", "GND", 3.4, "send"),
                 "VREFIO": self.c("storeREF", "1u", "VREF", "GND", 3.4, "send")}
        self.part("pitchDAC", "send", "dac", "ic", "Pitch converter",
                  "1 VDAC, 2 DACA, 3 GND for zero scale at reset, 4 GND, 5 GND for SPI, 6 DCLK, 7 SYNC, 8 TX, "
                  "9 DACB open, 10 VREF", rails=rails, programming=None,
                  allocation=dict(instance="pitchDAC", capacity=2, used=[dict(slot="2", function="A, pitch DACA")],
                                  unused=[dict(slot="9", function="B, zero code, output open")],
                                  bypass=list(rails.values())))
        self.r("holdSYNC", "10k", "3V2", "SYNC", 3.4, "send")
        self.r("DACfoot", "100k", "DACA", "GND", 3.4, "send")
        self.part("ratio", "send", "array", "other", "Output gain of four",
                  "1 OUTtip, 8 MINUS, 2 GND, 7 MINUS, 3 GND, 6 MINUS, 4 VREF, 5 MINUS")
        self.c("OUTfast", "1n", "OUTdrv", "MINUS", 24, "send")
        self.r("OUTlimit", "1k5", "OUTdrv", "OUTtip", 24, "send")
        self.amp("OUTdrv", "DACA", "MINUS", "send")
        if self.pitched:
            self.r("tapREF", "1k", "VREF", "VREFfar", 3.4, "send")

    def gate_out(self, ident):
        n = ident[1:]
        self.part("jack"+n, "send", "C56407603", "front", "output", f"T {n}tip, S GND, TN open", control=ident)
        self.r(n+"top", "10k", n, n+"div", 3.4, "send")
        self.r(n+"foot", "37k4", n+"div", "GND", 3.4, "send")
        self.r(n+"gain", "100k", n+"drv", n+"fb", 12, "send")
        self.r(n+"base", "100k", n+"fb", "GND", 12, "send")
        self.r(n+"limit", "1k5", n+"drv", n+"tip", 24, "send")
        self.amp(n+"drv", n+"div", n+"fb", "send")
        self.gates.append(n)

    def pack(self):
        """One pool of amplifiers on the front board, whichever block asks first."""
        self.jobs["hands", "amp"] += self.jobs.pop(("send", "amp"), [])
        for (block, family), jobs in self.jobs.items():
            code, desc, slots, park = PINS[family]
            slots = slots.split()
            for start in range(0, len(jobs), len(slots)):
                key = ("quad" if family == "amp" else "pair")+str(1+start//len(slots))
                rails = {net: self.c(key+net, "100n", net, "GND", 12, block)
                         for net in (("VCC", "VEE") if family == "amp" else ("VCC",))}
                used = [dict(slot=s, function=f) for s, f in zip(slots, jobs[start:start+len(slots)])]
                self.part(key, block, code, "ic", "Amplifiers" if family == "amp" else "Comparators", desc,
                          rails=rails, programming=None,
                          allocation=dict(instance=key, capacity=len(slots), used=used,
                                          unused=[dict(slot=s, function=park.replace("+REF", "TRIP")) for s in slots[len(used):]],
                                          bypass=list(rails.values())))


def surface(b):
    b.bits, b.adc, b.gates, wipers = [], [], [], []
    events = [c for c in b.ids if c in EVENTS]
    if events:
        b.r("tripTop", "10k", "3V2", "TRIP", 3.4, "hands")
        b.r("tripFoot", "10k", "TRIP", "GND", 3.4, "hands")
        b.c("tripStore", "100n", "TRIP", "GND", 3.4, "hands")
    for i in b.ids:
        n, p = i[1:], i[0]
        action, span, normal, load, priority = FACE[b.study][n]
        span = WIDER.get((b.key, n), span)
        lamp, block = None, "hands"
        if p == "i":
            if i in b.detect:
                normal = "PROBE" + n
                b.r("probe"+n, "10k", "PROBE", "PROBE"+n, 12, "hands")
            (b.event if i in EVENTS else b.voltage)(i, normal)
            if i not in EVENTS:
                wipers.append(n+"buf")
        elif p == "s":
            live = i == "sSPAN"
            b.fader(i, "INbuf" if live else "3V2")
            lamp = ("Red follows IN after SPAN while it is positive, dark below 0 V" if live
                    else "Red grows with travel, dark at the foot")
            if live:
                b.amp("SPANbuf", "SPANwip", block="hands")
            wipers.append("SPANbuf" if live else n+"wip")
        elif p in "kb":
            b.dial(i)
            wipers.append(n+"wip")
        elif p == "t":
            b.call("toggle", "hands", "lever"+n, control=i)
            b.bits.append(n)
        else:
            block = "send"
            b.pitch_out() if n == "OUT" else b.gate_out(i)
        b.controls.append(dict(
            id=i, label=LEGEND.get(n, n), role=ROLES[p], role_alias=None,
            reason="Shorter print keeps the name clear of the hand" if n in LEGEND else None,
            function=action, priority=priority, range=span, normal=normal, load=load,
            states=CONTACTS.get(n, []), lamp=lamp, centre_zero=p == "b", block=block, instance="pending"))
    if "sSPAN" in b.ids:
        wipers.remove("INbuf")
    if b.detect:
        b.diode("probeCatch", "hands", "C47546", "Probe clamp", "1 GND, 2 3V2, 3 PROBE")
    b.cross("rack", "hands", "supply", ["VCC", "VEE", "GND"])
    b.edge("hands", "send", "VCC VEE GND 3V2", "supply")
    b.cross("brain", "hands", "logic supply", ["3V2", "GND"]+(["PROBE"] if b.detect else []))
    b.edge("brain", "scan", "3V2 GND", "logic supply")
    b.cross("hands", "scan", "voltage", wipers)
    if b.bits:
        b.cross("hands", "brain", "3.2 V state", b.bits)
    b.cross("brain", "send", "serial pitch", ["TX", "DCLK", "SYNC"])
    b.cross("brain", "send", "3.2 V event", b.gates)
    for name in wipers:
        n = name[:-3]
        kind = "track" if name.endswith("wip") else "half" if "i"+n in PITCH_IN and n != "SPAN" else "signed"
        b.sample(n, name, kind)
    if b.pitched:
        b.cross("send", "scan", "reference copy", ["VREFfar"])
        b.r("VREFiso", "1k", "VREFfar", "VREFadc", 3.4, "scan")
        b.c("VREFstore", "10n", "VREFadc", "GND", 4, "scan")
        b.adc.append("VREF")
    b.edge("scan", "brain", " ".join(n+"adc" for n in b.adc), "0…3.2 V")
    for n, pad in (("TX", 11), ("DCLK", 10), ("SYNC", 9)):
        b.r("damp"+n, "33R", f"GP{pad}", n, .5, "brain")
    finish(b, b.ids)
    b.pins = {f"GP{12+i}": n for i, n in enumerate(b.gates)}
    b.pins.update({f"GP{16+i}": n for i, n in enumerate(b.bits)})
    if b.detect:
        b.pins["GP24"] = "PROBE"
    b.pins.update({f"GP{40+i}": n+"adc" for i, n in enumerate(b.adc)})
    assert len(b.adc) <= 8 and len(b.bits) <= 8 and len(b.gates) <= 4, b.key


# Error arithmetic, millivolts at the jack. Limits are quoted in engineering.md.
def pitch_error(low, high, kelvin=10):
    """Worst sum over the played range after a two-point calibration at room temperature."""
    def at(out):
        d = (out+VREF)/4
        return {"converter INL, 1 LSB × 4": 4*VREF/65536*1000,
                "code rounding, half LSB × 4": 2*VREF/65536*1000,
                "reference drift, 5 ppm/K": 5e-6*kelvin*abs(out)*1000,
                "array tracking, 5 ppm/K each": 5e-6*kelvin*(abs(out-d)+2*d+abs(d-VREF))*1000,
                "DAC gain and offset drift, 3 × typical": 4*kelvin*(3e-6*VREF+6e-6)*1000,
                "amplifier drift, 2.5 µV/K × 4": 4*2.5e-6*kelvin*1000,
                "bias current, 1 nA × 100 kΩ": .1,
                "calibration meter": .5}
    return max((at(v) for v in (low, 0, high)), key=lambda e: sum(e.values()))


def choice_error():
    """How far the input border can move, IN on the half network, millivolts at IN."""
    lsb = V3/4096*2*1000
    return {"converter, 4 LSB for 9 effective bits": 4*lsb,
            "reference reading, 4 LSB of 3192 at 5 V": 4/(VREF/V3*4096)*5000,
            "clamp leakage, 2 µA in 2.35 kΩ × 2": 2e-6*2350*2*1000,
            "divider tracking, 200 ppm/K at 5 V": 5000*.5*200e-6*10}


RANGE = {"P156": (-2, 5.1), "P157": (0, 4.92), "P158": (0, 6.1), "P158-B": (-1, 7.1), "P159": (-.2, 5.3), "P160": (-2, 7)}


def budget(b, population):
    low, high = RANGE.get(b.key, RANGE[b.study])
    e = pitch_error(low, high)
    total = sum(e.values())
    b.number("Output law", "4 × DACA − VREF, highest note", high, "V",
             f"Lowest {low} V".replace("-", "−")+". DAC full scale 2.5 V gives −2.5…+7.5 V. Array pins 1-8 feedback, 2-7 and 3-6 ground, 4-5 VREF")
    b.number("Pitch error sum", " + ".join(f"{v:.3f}" for v in e.values()), total, "mV", "; ".join(e))
    b.number("Pitch error in cents", f"{total:.3f} mV × 1.2", total*1.2, "cent",
             f"Worst sum within ±10 °C of the calibration, {low}…{high} V".replace("-", "−")+". Limit ±3. Ageing excluded, recalibrate yearly")
    assert total*1.2 <= 3, (b.key, total*1.2)
    b.number("Settling left at the trigger", "5 V × exp(−1.5 ms / 105 µs)", 5000*exp(-1.5/.105), "mV",
             "100 kΩ × 1 nF +5%. OUT is written 1.5 ms before HIT rises")
    b.number("Trigger level", "3.208 × 37.4/47.4 × 2", V3*37.4/47.4*2, "V", "No load. 4.99 V into 100 kΩ behind 1.5 kΩ")
    if b.pitched:
        c = choice_error()
        b.number("Note choice error", " + ".join(f"{v:.2f}" for v in c.values()), sum(c.values()), "mV",
                 "; ".join(c)+". Worst sum at 5 V. A semitone border is 41.67 mV away from the note")
    if any(i in EVENTS for i in b.ids):
        trip = V3/2
        b.number("Event rise", "1.604 × 1.1", trip*1.1, "V", "Tip voltage, collector low")
        b.number("Event fall", "1.604 × 1.099 − 3.208 × 0.099", trip*(1+100/1010)-V3*100/1010, "V", "Collector pulled to 3V2 through 10 kΩ")
        b.number("Event threshold shift", "2 µA × 100 kΩ × 1010 kΩ / 1110 kΩ", 2e-6*1e5*1010/1110, "V",
                 "Hot limit of the clamp leakage, lowers both levels. Low ≤0.8 V and high ≥2.2 V stay valid")
    b.number("Converter pins", "8 − "+str(len(b.adc)), 8-len(b.adc), "spare", ", ".join(f"{k} {v}" for k, v in b.pins.items()))
    q = Counter()
    for line in population["lines"]:
        q[line["mpn"]] += line["qty"]
    dual = 6*q["OPA4197IPWR"]
    lamps = V3/2.2*(q["PTL30-10R0-103B2"]-(b.study == "P156"))+(5/2.2 if b.study == "P156" else 0)
    cpu = 4.5*50/(11.3*.8)+3
    plus = dual+lamps+cpu+q["LM393BIPWR"]+6
    b.number("Positive rail", f"{dual} + {lamps:.2f} + {cpu:.2f} + {q['LM393BIPWR']} + 6", plus, "mA",
             "Amplifiers 1.5 mA per section, lamps at full travel, 50 mA at 4.5 V through an 80% buck, comparators, cable drive")
    b.number("Negative rail", f"{dual} + 3", dual+3, "mA", "Amplifiers and cable drive")
    b.number("Hot margin", "96 − larger rail", 96-plus, "mA", "PTC hold 120 mA at 50 °C, 80% used. Inrush and shorts excluded")
    assert plus < 96


def assemble(identity):
    b = Frame(identity)
    b.block("rack", "engine", "power", "Protect both rails", "Polarity, overload and storage",
            "Keyed bus, Schottky and PTC per rail, 10 µF each")
    b.block("hands", "front", "mixed", "Read cables and hands", "Clamp, buffer and compare next to the jack",
            "Followers, lamp servos and event comparators on ±12 V, dials on 3V2")
    b.block("send", "front", "mixed", "Make volts from the chosen note", "Update OUT, wait, then raise the triggers",
            "16 bit DAC, matched gain of four that senses the tip, triggers at gain two")
    b.block("brain", "engine", "logic", "Choose the note and the moment", "pending",
            "RP2354B at 48 MHz, 4 kHz tick, integral flash")
    b.block("scan", "engine", "mixed", "Fit every voltage to 0…3.2 V", "Continuous dividers, one converter pin each",
            "RC per pin, Schottky clamp where a cable can reach it")
    b.call("power", "rack", "rack")
    b.call("processor", "brain", "cpu")
    b.edge("rack", "brain", "VCC GND", "supply")
    surface(b)
    b.pack()
    return b
