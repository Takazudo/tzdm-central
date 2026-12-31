"""Two boards for five timing rules: buffered hands and sends in front, supplies, processor and conversion behind."""
from collections import Counter

from prototype.C01.interface import finish
from prototype.C01.parts import Build
from prototype.C14.magnet import CONVERTERS
from prototype.C19.parts import API, REG, Instrument
from prototype.shared.contract import ROLES
from .studies import CONTACTS, CONTROLS, TITLE

SLOTS = ["1/2/3", "7/6/5", "8/9/10", "14/13/12"]
CMP = ["1/2/3", "7/6/5"]
SELECT = ["3/1/2", "14/16/15", "11/9/10", "6/8/7"]
EDGES, CV = {"GATE", "CLK", "RESET", "HIT", "CLEAR"}, {"S-CV", "R-CV"}
EVENT_PINS, SWITCH_PIN, SEND_PINS, ADC_PIN = range(12, 16), 16, range(20, 24), 40
PINS = {"sar": "1 REF4, 2 AVDD, 3 code, 4 GND, 5 GND, 6 CONV, 7 RX, 8 SCK, 9 3V2, 10 3V2",
        "pair": "1 VDD, 2 raw, 3 GND, 4 GND, 5 GND, 6 SCK, 7 SYNC, 8 TX, 9 open, 10 VREFIO"}
SOURCES = {"sar": ("SBAS614C", "Pin functions p4, electrical characteristics p6-8, 3-wire CS mode and ordering addendum"),
           "pair": ("SBAS793A", "DRX pin functions p3, reference limits p5, electrical characteristics p6-7, GAIN register p31 and ordering addendum")}


class Timing(Instrument):
    def __init__(self, identity):
        Build.__init__(self)
        self.ident, self.idx = identity, int(identity["key"][1:4])
        self.v = identity["key"].split("-")[1]
        self.math, self.special, self.quads = [], {"cell": []}, []
        self.held = self.idx == 161 and self.v == "B"
        self.ratio = self.idx == 164 and self.v == "B"
        self.block("rack", "engine", "power", "Protect both rails and make the 5 V reference",
                   "Fuse, diode and reservoir per rail. +REF feeds the pots, the gate threshold" +
                   (", the converter scaling" if self.held else ", the ratio converter" if self.ratio else "") + ".",
                   "Shrouded bus header, 1206L016WR, SS14 and REF5050 with 1 µF noise filter")
        self.block("clock", "engine", "logic", "Run the timing rule", TITLE[self.idx][1],
                   "RP2354B with buck, 3.2 V regulator, crystal, RUN, BOOT and SWD")
        self.block("path", "engine", "mixed", "Bring the hands into the processor",
                   "Halve each buffered 0…5 V, filter it and clamp it to 3V2.",
                   "10 kΩ pair, 10 nF and BAT54S per channel")
        self.block("hands", "front", "mixed", "Receive cables and hands",
                   "Compare every event with 1.67 V and buffer every wiper.",
                   "LM393B with hysteresis, OPA4191 followers, fader lamp servo")
        self.block("send", "front", "analog", "Drive one cable per section",
                   "Raise 3.2 V logic to 5 V. All tips stay low while the processor pins float.",
                   "OPA4191 with gain 1.55, 1.5 kΩ behind it")
        self.call("power", "rack", "rack")
        self.call("processor", "clock", "cpu")
        self.reference()
        self.edge("rack", "clock", "VCC GND", "power")
        self.edge("clock", "path", "3V2", "power")
        self.edge("path", "clock", "scan voltages", "0…2.7 V")
        self.edge("hands", "send", "VCC VEE GND", "power")
        self.cross("rack", "hands", "power", ["VCC", "VEE", "GND"])
        self.cross("rack", "hands", "reference", ["+REF", "GND"])
        self.cross("clock", "hands", "logic supply", ["3V2", "GND"])

    def reference(self):
        self.chip("standard", "C194571", "2 VCC, 4 GND, 5 NR, 6 +REF, 1/3/7/8 open", [("1", "5 V reference")], ["VCC"], "rack")
        self.raw("refBulk", "C13585", "VCC to GND · at the reference", 12, "rack")
        self.rc("refFilter", "C1u", "NR to GND", 6, "rack")
        self.raw("refESR", "C137771", "+REF to refTank", .2, "rack")
        self.raw("refStore", "C13585", "refTank to GND", 6, "rack")

    # Sections are allotted by board, so an amplifier package can serve hands and sends together.
    def amp(self, name, plus, minus=None, block="hands"):
        self.job("quad", (block, name, plus, minus or name), "engine" if block in ("pitch", "path") else "front")

    def quad_packs(self):
        for (board, family), jobs in list(self.jobs.items()):
            if family != "quad":
                continue
            for i in range(0, len(jobs), 4):
                key, home = f"{board}Quad{i // 4 + 1}", jobs[i][0]
                used = [dict(slot=s, function=f"{b}: {out} from + {p} and − {m}")
                        for s, (b, out, p, m) in zip(SLOTS, jobs[i:i + 4])]
                spare = [dict(slot=s, function="Unity feedback, + to GND, output isolated") for s in SLOTS[len(used):]]
                rails = {r: self.rc(key + r, "C100", f"{r} to GND · at {key}", 12, home) for r in ("VCC", "VEE")}
                self.part(key, home, "quiet", "ic", "Followers and drivers", "OUT/−/+ per section, 4 VCC, 11 VEE",
                          rails=rails, programming=None, allocation=dict(instance=key, capacity=4, used=used,
                          unused=spare, bypass=list(rails.values())))
            jobs.clear()

    def event(self, control, n):
        self.part("tip" + n, "hands", "C56407603", "front", "input", f"T {n}, S GND, TN GND", control=control, normal="0 V")
        for tag, value, ends in [("load", 100, n + " to GND"), ("sense", 100, f"{n} to {n}plus"),
                                 ("hyst", "1M", f"{n}Q to {n}plus"), ("pull", 10, f"3V2 to {n}Q")]:
            self.rc(n + tag, f"R{value}", ends, 12, "hands")
        self.part(n + "clamp", "hands", "C47546", "discrete", "Limit the event excursion", f"1 GND, 2 VCC, 3 {n}plus")
        self.job("event", (n + "Q", n + "plus"), "hands")

    def event_packs(self):
        jobs = self.jobs.pop(("hands", "event"))
        for i in range(0, len(jobs), 2):
            key = f"events{i // 2 + 1}"
            used = [dict(slot=s, function=f"{q} open collector from + {p} and − EDGE") for s, (q, p) in zip(CMP, jobs[i:i + 2])]
            spare = [dict(slot=s, function="+ to GND, − to EDGE, collector isolated") for s in CMP[len(used):]]
            rail = self.rc(key + "VCC", "C100", f"VCC to GND · at {key}", 12, "hands")
            self.part(key, "hands", "C2869777", "ic", "Event comparators", "collector/−/+ per section, 8 VCC, 4 GND",
                      rails={"VCC": rail}, programming=None,
                      allocation=dict(instance=key, capacity=2, used=used, unused=spare, bypass=[rail]))

    def voltage_in(self, control, n):
        """1 MΩ, 4.7 kΩ, low leakage clamp and follower. Net n is the follower output."""
        self.part("tip" + n, "hands", "C56407603", "front", "input", f"T {n}tip, S GND, TN GND", control=control, normal="0 V")
        self.rc(n + "load", "R1M", n + "tip to GND", 12, "hands")
        self.rc(n + "limit", "R4", f"{n}tip to {n}sense", 12, "hands")
        self.part(n + "clamp", "hands", "C155248", "discrete", "Low leakage input clamp", f"1 VEE, 2 VCC, 3 {n}sense")
        self.amp(n, n + "sense")

    def gate_out(self, control, n, source=None):
        """3.2 V logic to 5 V. The 4.7 kΩ also beats the RP2350-E9 input leakage at reset."""
        self.front(control, "C56407603", f"T {n}tip, S GND, TN open", "send")
        cmd = source or n + "cmd"
        if not source:
            self.rc(n + "idle", "R4", cmd + " to GND", 4, "send")
        self.raw(n + "gain", "C123417", f"{n}drive to {n}neg", 6, "send")
        self.rc(n + "foot", "R22", n + "neg to GND", 6, "send")
        self.rc(n + "lead", "C22p", f"{n}drive to {n}neg", 6, "send")
        self.rc(n + "limit", "R15", f"{n}drive to {n}tip", 24, "send")
        self.amp(n + "drive", cmd, n + "neg", "send")

    def voltage_out(self, control, n, source, double=False):
        """Pitch send. DC is sensed at the tip, fast feedback stays at the driver. Two equal resistors double it."""
        self.front(control, "C56407603", f"T {n}tip, S GND, TN open", "send")
        self.rc(n + "limit", "R15", f"{n}drive to {n}tip", 24, "send")
        self.rc(n + "remote", "R51" if double else "R100", f"{n}tip to {n}neg", 24, "send")
        if double:
            self.rc(n + "foot", "R51", n + "neg to GND", 6, "send")
        self.rc(n + "fast", "C1", f"{n}drive to {n}neg", 24, "send")
        self.amp(n + "drive", source, n + "neg", "send")

    def scan(self, names):
        assert len(names) <= 8
        for n in names:
            pin = n + "adc"
            if n in CV:
                self.resistor(n + "feed", 20, n, pin)
                self.resistor(n + "bias", 20, "+REF", pin, 6)
                self.resistor(n + "guard", 100, "+REF", pin, 6)
            else:
                self.resistor(n + "feed", 10, n, pin)
            self.resistor(n + "half", 10, pin, "GND", 6)
            self.rc(n + "hold", "C10", pin + " to GND", 6)
            self.part(n + "catch", "path", "C47546", "discrete", "Limit the converter pin", f"1 GND, 2 3V2, 3 {pin}")

    def smooth(self, n):
        self.edge("clock", "path", f"{n} pulses", "3.2 V PWM at 93.75 kHz")
        self.rc(n + "one", "R4", f"{n}pwm to {n}mid", 4)
        self.rc(n + "oneC", "C10", n + "mid to GND", 4)
        self.rc(n + "two", "R10", f"{n}mid to {n}dc", 4)
        self.rc(n + "twoC", "C10", n + "dc to GND", 4)

    def convert(self, name, function):
        """The records of the accepted converters, with this circuit's own pins and proof points."""
        mpn, package, _, spec, rating, order, index, _, _, _, _ = CONVERTERS[name]
        fields = dict(manufacturer="Texas Instruments", mpn=mpn, package=package, suffix=mpn, supplier="DigiKey",
                      order_code=order, value_spec=spec, tolerance="See conditioned INL and offset limits", rating=rating,
                      assembly="unresolved", rationale=function, gaps=[
                          dict(field="assembly", consequence="No process acceptance",
                               resolve="Check JLCPCB, then Global Sourcing, then consignment for " + mpn),
                          dict(field="supplier evidence date", consequence="Order code read 2026-12-27, not repeated for this group",
                               resolve="Read the supplier page again before buying " + mpn)])
        rev, where = SOURCES[name]
        link = "https://www.ti.com/lit/ds/symlink/" + ("ads8866" if name == "sar" else "dac80502") + ".pdf"
        sources = []
        for maker in (True, False):
            keys = "manufacturer mpn package " + ("suffix value_spec tolerance rating" if maker else "supplier order_code")
            sources.append(dict(id=name + ("TI" if maker else "DK"), authority="manufacturer" if maker else "supplier",
                url=link if maker else f"https://www.digikey.com/en/products/detail/texas-instruments/{mpn}/{index}",
                revision=rev if maker else "Listing 2026-12-27", locator=where if maker else "Model, package and tape order code",
                date="2026-12-31" if maker else "2026-12-27",
                conditions=" · ".join(k + "=" + fields[k] for k in keys.split()),
                verdict="PASS - primary-source confirmed" if maker else "CONFIRMED - distributor identity only"))
        caps = dict(AVDD="C1u", DVDD="C1u") if name == "sar" else dict(VDD="C100", VREFIO="C1u")
        nets = dict(DVDD="3V2")
        rails = {k: self.rc(name + k, v, f"{nets.get(k, k)} to GND · at {name}", 6, "pitch") for k, v in caps.items()}
        self.plan["local"].append(dict(id=name, reason=function, test="Log code error over range, temperature and lamp steps",
            need=dict(id=name, block="pitch", kind="ic", role=spec, terminals=PINS[name]), selection=fields, sources=sources,
            rails=rails, programming=None, allocation=dict(instance=name, capacity=1, unused=[],
            used=[dict(slot="1", function=function)], bypass=list(rails.values()))))

    def hold_pitch(self):
        """Copy PITCH to HELD and null the copy through one shared measuring path."""
        self.block("pitch", "engine", "mixed", "Copy the pitch without a sagging capacitor",
                   "Measure PITCH and HELD with the same follower, network and converter. Step the DAC until both read alike.",
                   "TMUX6112, ADS8866, DAC80502 and one OPA4191")
        self.cross("hands", "pitch", "pitch", ["PITCH"])
        self.cross("pitch", "send", "pitch", ["HELD"])
        self.edge("clock", "pitch", "SCK TX SYNC CONV PICKIN PICKOUT", "3.2 V SPI and select")
        self.edge("pitch", "clock", "RX", "3.2 V SPI")
        self.edge("rack", "pitch", "VCC VEE GND +REF", "power")
        five = lambda key, ends: self.resistor(key, 51, *ends.split(" to "), 8, "pitch")
        jobs = [("PITCH", "PICKIN"), ("HELD", "PICKOUT")]
        rails = {r: self.rc("select" + r, "C100", f"{r} to GND · at select", 12, "pitch") for r in ("VCC", "VEE")}
        self.part("select", "pitch", "mux", "ic", "Comparison switch", "S/SEL/D per switch, 13 VCC, 4 VEE, 5 GND, 12 NC",
                  rails=rails, programming=None, allocation=dict(instance="select", capacity=4, bypass=list(rails.values()),
                  used=[dict(slot=s, function=f"{src} to PICK while {sel} is high") for s, (src, sel) in zip(SELECT, jobs)],
                  unused=[dict(slot=s, function="S, SEL and D to GND") for s in SELECT[2:]]))
        for sel in ("PICKIN", "PICKOUT"):
            self.resistor(sel + "idle", 10, sel, "GND", 4, "pitch")
        self.rc("pickIdle", "R1M", "PICK to GND", 12, "pitch")
        self.amp("pickBuf", "PICK", block="pitch")
        five("armIn", "pickBuf to fourth")
        five("armRef", "+REF to fourth")
        five("armA", "fourth to GND")
        five("armB", "fourth to GND")
        self.amp("codeBuf", "fourth", block="pitch")
        self.part("codeDamp", "pitch", "snub", "passive", "Converter kick damping", "codeBuf to code",
                  limits=dict(V=75, W=.1, pct=1, ohm=499), stress=1)
        self.rc("codeHold", "C1", "code to GND", 6, "pitch")
        five("refTop", "+REF to four")
        for i, (upper, lower) in enumerate(zip(["four", "fourA", "fourB", "fourC"], ["fourA", "fourB", "fourC", "GND"]), 1):
            five(f"refLeg{i}", f"{upper} to {lower}")
        self.amp("fourBuf", "four", block="pitch")
        self.raw("refDamp", "C138002", "fourBuf to REF4", .2, "pitch")
        for i in (1, 2):
            self.raw(f"refTank{i}", "C45783", "REF4 to GND", 6, "pitch")
        self.raw("supplyDamp", "C138002", "3V2 to AVDD", .2, "pitch")
        self.convert("sar", "Compare PITCH with HELD")
        self.raw("dacDamp", "C138002", "3V2 to VDD", .2, "pitch")
        self.convert("pair", "Write HELD, channel B parked")
        self.resistor("syncIdle", 10, "SYNC", "3V2", 4, "pitch")
        self.resistor("convIdle", 10, "CONV", "GND", 4, "pitch")
        self.rc("rawR", "R1", "raw to rawdc", 4, "pitch")
        self.rc("rawC", "C10", "rawdc to GND", 6, "pitch")
        for key, ends in [("back", "HELD to sum"), ("legA", "sum to GND"), ("legB", "sum to GND"),
                          ("legC", "sum to legMid"), ("legD", "legMid to GND"), ("downA", "+REF to downMid"), ("downB", "downMid to sum")]:
            five(key, ends)
        self.rc("backC", "C22p", "HELD to sum", 12, "pitch")
        self.amp("HELD", "rawdc", "sum", "pitch")

    def ratio_pitch(self):
        """One DAC channel on the 5 V reference. It gives half of RATIO, because undivided its reference is over the limit at 5 V."""
        self.block("pitch", "engine", "mixed", "Give the ratio as a pitch", "One volt per octave of ratio, 2 V at 1/1.",
                   "DAC80502 on +REF with REF-DIV 1 and BUFF-GAIN 1, one 1 kΩ and 10 nF pole, doubled in the send")
        self.edge("clock", "pitch", "SCK TX SYNC", "3.2 V SPI")
        self.edge("rack", "pitch", "+REF GND", "power")
        self.cross("pitch", "send", "pitch", ["HALF"])
        self.raw("dacDamp", "C138002", "+REF to VDD", .2, "pitch")
        self.convert("pair", "Write half of RATIO, channel B parked")
        self.resistor("syncIdle", 10, "SYNC", "3V2", 4, "pitch")
        self.rc("rawR", "R1", "raw to HALF", 6, "pitch")
        self.rc("rawC", "C10", "HALF to GND", 6, "pitch")

    def surface(self):
        ids = self.ident["controls"]
        events, wipers, sends, dc = [], [], [], []
        for i, value, ends in [("edgeTop", 20, "+REF to EDGE"), ("edgeFoot", 10, "EDGE to GND")]:
            self.rc(i, f"R{value}", ends, 6, "hands")
        self.rc("edgeHold", "C100", "EDGE to GND", 6, "hands")
        for c in ids:
            p, n = c[0], c[1:]
            function, span, priority = CONTROLS[self.idx][c]
            block, lamp, states, normal, load = "hands", None, [], "Clockwise increases", "Buffered, 100 kΩ track"
            if p == "i" and n in EDGES:
                self.event(c, n)
                events.append(n + "Q")
                normal, load = "0 V", "100 kΩ to ground, 100 kΩ to the comparator"
            elif p == "i":
                self.voltage_in(c, n)
                (dc if n == "PITCH" else wipers).append(n)
                normal, load = "0 V", "1 MΩ"
            elif p == "o":
                block, normal, load = "send", "Low until fired", "1.5 kΩ, for 100 kΩ or more"
                if n in ("HELD", "RATIO"):
                    self.voltage_out(c, n, "HALF" if n == "RATIO" else n, n == "RATIO")
                    normal, load = "Last value", "1.5 kΩ inside the loop, 10 kΩ or more, up to 10 nF"
                elif n == "RAMP":
                    self.smooth(n)
                    self.gate_out(c, n, "RAMPdc")
                    normal = "0 V while parked"
                else:
                    self.gate_out(c, n)
                    sends.append(n + "cmd")
            elif p == "t":
                self.call("toggle", "hands", "sw" + n, control=c)
                states, load = CONTACTS[n], "10 kΩ pull-up, active low"
                normal = states[0] + " with the contact open"
            else:
                if p == "s":
                    self.front(c, "C17590043", f"1 GND, 3 +REF, 2 {n}wiper, B {n}anode, E {n}lamp, L open")
                    self.amp(n + "anode", n + "wiper", n + "lamp")
                    self.rc(n + "shine", "R2", n + "lamp to GND", 6, "hands")
                    self.part(n + "return", "hands", "C2500", "discrete", "Lamp reverse bypass", f"1 {n}lamp, 3 {n}anode, 2 open")
                    normal, load, lamp = "Up increases", "Buffered, 10 kΩ track", "Red, brighter as the lever rises"
                else:
                    self.front(c, "C5830005", f"1 GND, 2 {n}wiper, 3 +REF")
                self.amp(n, n + "wiper")
                wipers.append(n)
            self.controls.append(dict(id=c, label=n, role=ROLES[p], role_alias=None, reason=None, function=function,
                priority=priority, range=span, normal=normal, load=load, states=states, lamp=lamp, centre_zero=False,
                block=block, instance="unallocated"))
        toggles = [c[1:] for c in ids if c[0] == "t"]
        self.cross("hands", "clock", "events and switch", events + toggles)
        self.cross("hands", "path", "buffered controls", wipers)
        self.cross("clock", "send", "3.2 V logic", sends)
        if "oRAMP" in ids:
            self.cross("path", "send", "0…3.2 V", ["RAMPdc"])
        if self.held:
            self.hold_pitch()
        if self.ratio:
            self.ratio_pitch()
        self.scan(wipers)
        self.pins = ([f"GP{pin} {n}" for pin, n in zip(EVENT_PINS, events)] + [f"GP{SWITCH_PIN} {n}" for n in toggles] +
                     [f"GP{pin} {n}" for pin, n in zip(SEND_PINS, sends)] + (["GP28 RAMPpwm"] if "oRAMP" in ids else []) +
                     [f"GP{ADC_PIN + i} {n}adc" for i, n in enumerate(wipers)] +
                     (["GP0 RX", "GP6 CONV", "GP10 PICKIN", "GP11 PICKOUT"] if self.held else []) +
                     (["GP1 SYNC", "GP2 SCK", "GP3 TX"] if self.held or self.ratio else []))


def input_delay(b):
    b.number("Input delay", "2 agreeing samples + 1 output tick, 0.1 ms each", .3, "ms",
             "Largest delay of an edge. The smallest is 0.2 ms. It is the same for every input, so relations between inputs stay within one tick.")


def budget(b, pop):
    q = Counter()
    for line in pop["lines"]:
        q[line["mpn"]] += line["qty"]
    lamps = q["PTL30-10R0-103B2"]
    parts = {"OPA4191IPWR": 1, "LM393BIPWR": 1, "TMUX6112PWR": .05}
    idle = sum(q[m] * v for m, v in parts.items())
    ref = 1.3 + 5 / 30 + .5 * lamps + .05 * q["PTV09A-4025F-B104"] + 1.5 * (b.held or b.ratio)
    cpu = 48 * 4.75 / (.8 * 11.3)
    sends = .15 * sum(c["role"] == "output" for c in b.controls)
    plus = idle + ref + 2.31 * lamps + cpu + sends + 1
    minus = idle + 1
    b.number("+12 V load", f"{idle:.2f} + {ref:.2f} + {2.31 * lamps:.2f} + {cpu:.2f} + {sends:.2f} + 1", plus, "mA",
             "Amplifiers and comparators, reference with pots, lamps at full travel, processor, gates, 1 mA reserve. "
             "Processor side assumed 48 mA at 4.75 V through a buck at 80 %. Not measured.")
    b.number("−12 V load", f"{idle:.2f} + 1", minus, "mA", "Quad amplifiers and 1 mA reserve.")
    b.number("Fuse margin", f"0.80 × 120 − {plus:.2f}", 96 - plus, "mA", "120 mA hold current derated to 50 °C. Start-up surge not included.")


def assemble(identity):
    b = Timing(identity)
    b.surface()
    b.quad_packs()
    b.event_packs()
    assert not any(b.jobs.values())
    finish(b, identity["controls"])
    b.plan["extras"].extend([
        dict(id="case", category="mechanical", description="Powered 3U case, not part of this proposal", qty=1, controls=[]),
        dict(id="leads", category="lead", description="Mono patch cables for a full patch",
             qty=sum(c[0] in "io" for c in identity["controls"]), controls=[]),
        dict(id="boards", category="mechanical", description="Front and engine boards, not drawn", qty=2, controls=[])])
    return b
