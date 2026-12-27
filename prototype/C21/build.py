"""Beat studies. Reuse C22 v1 export, pooled switch, gate translation and DAC supervision conventions."""

import json
import csv
import io
import sys
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from prototype.shared.contract import catalog, ROLES
from prototype.shared.circuits import check_circuit
from studies import study, report, summary
from obligations import verify

api = run_path(str(HERE.parent / "circuit-tools/validate.py"))
parts = api["recipes"]["PARTS"]
added = json.loads((HERE / "components.json").read_text())


def identity(code):
    if code in parts:
        fields, refs, gaps = api["candidate"](code)
        return dict(**fields, gaps=gaps), refs
    item = added[code].copy()
    refs = item.pop("refs")
    item.update(suffix=item["mpn"], supplier="JLCPCB")
    gaps = [
        dict(
            field="assembly",
            consequence="No package or process reservation",
            resolve="Check JLCPCB standard first, then Global Sourcing and exact consignment",
        )
    ]
    sources = []
    for index, (url, revision, locator, date) in enumerate(refs):
        fields = ["manufacturer", "mpn", "package"]
        if index:
            fields.extend(["supplier", "order_code"])
            verdict = "CONFIRMED - distributor identity only"
        else:
            fields.extend(["suffix", "value_spec", "tolerance", "rating"])
            verdict = "NEEDS BENCH"
        conditions = " · ".join(f"{k}={item[k]}" for k in fields)
        sources.append(
            dict(
                id=f"beat-{code}-{index}",
                authority="supplier" if index else "manufacturer",
                url=url,
                revision=revision,
                locator=locator,
                date=date,
                conditions=conditions
                + (" · Identity only" if index else " · See operating limits in report"),
                verdict=verdict,
            )
        )
    gaps.append(
        dict(
            field="application",
            consequence=item["mpn"] + " untested under this dynamic load",
            resolve="Verify exact terminal roles, hot ratings and the version experiment before adoption",
        )
    )
    item.update(
        assembly="unresolved",
        rationale="Proposed exact role, confirm service and evidence gaps",
        gaps=gaps,
    )
    return item, sources


R1, R10, R20, R51, R100, R1M = "C106235", "C98220", "C105575", "C861458", "C14675", "C105578"
C1, C10, C100, Cbulk = "C163508", "C85973", "C14663", "C15849"
AMP, SW = "C2057327", "mux"
DUAL = {"VCC": 12, "VEE": 12}
PINS = {AMP: ["1/2/3", "7/6/5", "8/9/10", "14/13/12"], SW: ["3/1/2", "14/16/15", "11/9/10", "6/8/7"]}
HEAD = {AMP: "OUT/−/+ · 4 VCC, 11 VEE", SW: "S/SEL/D · 13 VCC, 4 VEE, 5 GND, 12 NC"}
PARK = {AMP: "plus ground, local unity feedback, OUT isolated", SW: "ground S, D and SEL"}


class Build:
    def __init__(self, expected):
        self.expected = expected
        self.key = expected["key"]
        self.num = int(self.key[1:4])
        self.a, self.b = self.key.endswith("-A"), self.key.endswith("-B")
        self.n = [5, 6, 5, 4, 6][self.num - 101]
        self.pins = {}
        self.lanes = range(1, self.n + 1)
        self.plan = dict(version=1, calls=[], local=[], extras=[])
        self.jobs, self.blocks, self.edges, self.signals = {}, [], [], []
        self.controls = {}
        self.details = study(self.num, self.key.split("-")[1])

    def block(self, name, domain, purpose, behavior, topology):
        self.blocks.append(
            dict(
                id=name,
                domain=domain,
                board="Rear" if name in ("rack", "time") else "Front",
                purpose=purpose,
                behavior=behavior,
                topology=topology,
                instances=[],
            )
        )

    def path(self, src, dst, signal, kind):
        edge = dict(
            source=src,
            destination=dst,
            signal=signal,
            kind=kind,
            output=src + " " + signal,
            input=dst + " " + signal,
            link=None,
        )
        self.edges.append(edge)
        if (src in ("rack", "time")) != (dst in ("rack", "time")):
            if not any(existing["signal"] == signal for existing in self.signals):
                self.signals.append(edge)

    def call(self, op, block, uid, **kw):
        self.plan["calls"].append(dict(recipe=op, block=block, id=uid, **kw))

    def local(self, uid, block, code, kind, role, terminals, **extra):
        choice, refs = identity(code)
        need = dict(id=uid, block=block, kind=kind, role=role, terminals=terminals)
        self.plan["local"].append(
            dict(
                id=uid,
                reason=role + " needs " + terminals,
                test="Check "
                + uid
                + " under "
                + self.details["experiment"]["procedure"]
                + " Reject on incorrect polarity, overload or failed criterion.",
                need=need,
                selection=choice,
                sources=refs,
                **extra,
            )
        )

    def rc(self, uid, block, code, job, terminals, stress=5.25):
        limits = parts[code]["limits"]
        self.local(uid, block, code, "passive", job, terminals, limits=limits, stress=stress)

    def ic(self, uid, block, code, terminals, rails, slots, jobs, park="isolated"):
        caps = {}
        for i, (rail, volts) in enumerate(rails.items()):
            cap = uid + "By" + str(i)
            self.rc(cap, block, C100, "package bypass", uid + " " + rail + " to ground", volts)
            caps[rail] = cap
        used = [dict(slot=p, function=j) for p, j in zip(slots, jobs)]
        idle = [dict(slot=p, function=park) for p in slots[len(jobs) :]]
        assert len(used) == len(jobs)
        self.local(
            uid,
            block,
            code,
            "ic",
            uid + " · " + block,
            terminals,
            rails=caps,
            programming=None,
            allocation=dict(
                instance=uid, capacity=len(slots), used=used, unused=idle, bypass=list(caps.values())
            ),
        )

    def job(self, block, code, job):
        self.jobs.setdefault((block, code), []).append(job)

    def control(self, cid, block, action, span, normal, load, states=None, lamp=None):
        role = ROLES[cid[0]]
        self.controls[cid] = dict(
            id=cid,
            label=cid[1:],
            role=role,
            role_alias=None,
            reason=None,
            function=action,
            priority="patch" if cid[0] in "io" else "secondary" if cid[0] == "k" else "live",
            range=span,
            normal=normal,
            load=load,
            states=states or [],
            lamp=lamp,
            centre_zero=False,
            block=block,
            instance="pending",
        )

    def output(self, label, action, inactive, span="±5 V", cv=False):
        cid = "o" + label
        self.call("cv" if cv else "audio", "out", cid, control=cid)
        self.control(
            cid, "out", action, span, inactive, "≥100 kΩ, ≤500 pF including cable, one destination"
        )

    def sense(self, label, action, normal="0 V", gate=False, span="±5 V"):
        cid = "i" + label
        extra = (
            {}
            if normal == "0 V"
            else dict(normal=normal, reason="Use the named substitute only on an empty jack")
        )
        self.call("gate" if gate else "input", "sense", cid, control=cid, **extra)
        self.control(
            cid,
            "sense",
            action,
            (
                (
                    "0–5 V sampled level"
                    if label.startswith(("ASK", "ALL", "RST"))
                    else "0–5 V rising logic"
                )
                if gate
                else span
            ),
            normal,
            (
                "100 kΩ shunt plus hysteresis path, source ≤100 Ω"
                if gate
                else "1 MΩ shunt, source ≤100 Ω"
            ),
        )
        if gate:
            self.rc(cid + "Top", "sense", R20, "logic scaling", label + " collector to divided logic")
            self.rc(cid + "Low", "sense", R20, "logic scaling", label + " divided logic to foot")
            self.rc(cid + "Foot", "sense", R10, "logic scaling", label + " foot to ground")
            self.local(
                cid + "Clamp",
                "sense",
                "C47546",
                "discrete",
                "GPIO clamp",
                "1 ground, 2 3V2, 3 divided " + label,
            )
            self.pin(label, "sense", False, "conditioned logic")

    def switch(self, label, action, states, wiring):
        cid = "t" + label
        self.control(
            cid,
            "hand",
            action,
            "maintained ON–ON",
            states[1] + " suggested, physical position retained",
            "contact at signal level",
            states,
        )
        self.local(cid, "hand", "C908280", "front", ROLES["t"], wiring, control=cid)

    def slider(self, i, prefix, action, ends, span):
        cid = "s" + prefix + str(i)
        lamp = "Lit while lane " + str(i) + " owns the beat, independent of level"
        if self.num == 101:
            lamp += ". Final owner blinks at 4 Hz after queue overload"
        self.control(
            cid, "hand", action, span, "physical position, no detent", "10 kΩ linear", lamp=lamp
        )
        self.local(
            cid,
            "hand",
            "C17590043",
            "front",
            ROLES["s"],
            ends + ", 2 wiper, L isolated, B via lamp resistor to L" + str(i) + ", E ground",
            control=cid,
        )
        self.rc(
            cid + "LED",
            "hand",
            R1,
            "red step current",
            "L" + str(i) + " logic to B",
            3.4,
        )

    def common(self):
        self.block(
            "rack",
            "power",
            "Reject reverse power",
            "Feed both boards from keyed ±12 V",
            "Diodes, PTCs and reservoirs",
        )
        self.block(
            "time",
            "mixed",
            "Choose the active lane",
            self.details["timing"],
            "Atomic digital snapshot and scheduled analog switching",
        )
        self.block(
            "sense",
            "mixed",
            "Condition patch inputs",
            "Clamp and compare gates, buffer signal tips",
            "Grounded sleeve, normal switch, local limit and clamp",
        )
        self.block(
            "hand",
            "mixed",
            "Show which lane owns the beat",
            self.details["gesture"],
            "Independent red lamps, linear tracks and local control nodes",
        )
        self.block(
            "route",
            "analog",
            "Transfer the active signal",
            self.details["route"],
            self.details["topology"],
        )
        self.block(
            "out",
            "analog",
            "Isolate cables",
            self.details["outputs"],
            "Output roles assigned below",
        )
        self.call("power", "rack", "bus")
        self.call("logic", "rack", "logic")
        self.call("threshold", "sense", "threshold")
        self.path("rack", "time", "VCC", "buck input")
        self.path("rack", "time", "GND", "return")
        for s in ("VCC", "VEE", "GND", "5V"):
            self.path("rack", "sense", s, "supply or return")
        for dst in ("out", "route", "hand"):
            self.path("sense", dst, "protected rails and return", "power distribution")
        self.call("processor", "time", "brain")
        self.call("reference", "hand", "ref")
        self.path("time", "sense", "3V2", "logic clamp supply")
        if self.num in (104, 105) or (self.num == 101 and self.b):
            self.path("sense", "hand", "3V2", "track or logic supply")
        if self.num != 105:
            self.path("hand", "route", "+REF", "5 V reference for events or gain")
        self.path("route", "out", self.details["outputs"], "buffered audio, voltage or event")
        clock = "Advance on a qualified rise"
        if self.num == 101:
            clock = "Start or reserve after an empty tail" + (
                ", count LIMIT only on a playing wait" if self.b else ", ignore on a patched lane"
            )
        self.sense("CLK", clock, gate=True)
        self.sense("RST", "High cancels pending actions and holds reset", gate=True)
        self.rc("preload", "sense", "C99782", "regulator minimum load", "5V to ground")
        for i in self.lanes:
            self.pin("L" + str(i), "hand", True, "step LED drive")
            self.rc(
                "lampDown" + str(i), "hand", R100, "startup dark", "L" + str(i) + " to ground", 3.4
            )
        getattr(self, "p" + str(self.num))()
        drivers = []
        for call in self.plan["calls"]:
            if call["recipe"] in ("cv", "audio"):
                feedback = "split feedback" if call["recipe"] == "cv" else "local unity"
                drivers.append(call["control"][1:] + " " + feedback)
        next(block for block in self.blocks if block["id"] == "out")["topology"] = ", ".join(
            drivers + ["1.5 kΩ per jack"]
        )

    def dac(self, second):
        assert self.num in (104, 105)
        for s in ("SDA", "SCL"):
            self.path("time", "route", s, "3V2 open-drain I2C")
            self.rc(s + "Bias", "route", "C4049550", "bus pull-up", s + " to 3V2", 3.4)
        self.path("route", "time", "SDA", "ACK and register readback on same contact")
        self.path("time", "route", "ARM", "GPIO28 permission, low on reset")
        self.path("route", "time", "VALID", "GPIO30 actual switch enable")
        self.rc("armLimit", "route", R1, "veto current limit", "ARM to VALID", 3.4)
        self.rc("armLow", "route", R10, "default isolate", "VALID to ground", 3.4)
        for tag, hi, lo in [("lo", R10, "C114065"), ("hi", R20, R100)]:
            self.rc(tag + "Head", "route", hi, "reference threshold", "3V2 to " + tag, 3.4)
            self.rc(tag + "Foot", "route", lo, "reference threshold", tag + " to ground", 3.4)
        self.ic(
            "window",
            "route",
            "C2869777",
            "8 VCC, 4 ground, collector/minus/plus. Both collectors veto VALID",
            {"VCC": 12},
            ["1/2/3", "7/6/5"],
            ["VALID / lo / VREFIO", "VALID / VREFIO / hi"],
        )
        for label in ["VREFIO", "DA", "DB"]:
            self.path("route", "time", label + "Check", "ADC monitor, 0–2.5 V")
            self.rc(
                label + "Probe", "route", R1, "ADC isolation", label + " to " + label + "Check", 3.4
            )
            self.rc(label + "Sample", "time", C1, "ADC reservoir", label + "Check to ground", 3.4)
        self.path("sense", "route", "3V2", "DAC supply")
        self.ic(
            "levels",
            "route",
            "dac",
            "1 and 5 3V2, 3/4/7 ground (zero start, I2C address 0x48), 6 SCL, 8 SDA, 10 VREFIO, 2 DA, 9 DB",
            {"3V2": 3.4},
            ["2", "9"],
            (
                ["sampled pitch", "address"]
                if second
                else ["sampled pitch" if self.num == 104 else "gain"]
            ),
            "zero code, DBCheck monitor only",
        )
        self.rc("dacBulk", "route", Cbulk, "DAC supply storage", "pin 1 to ground", 3.4)
        self.rc("dacRef", "route", Cbulk, "reference filter", "pin 10 to ground", 2.6)

    def pin(self, name, block, drive, kind, adc=None):
        number = len([p for p in self.pins if p < 26]) if adc is None else adc + 40
        assert (number < 26 or 40 <= number < 48) and number not in self.pins
        self.pins[number] = name
        src, dst = ("time", block) if drive else (block, "time")
        self.path(src, dst, name, f"GPIO{number} {kind}")

    def select(self, name):
        self.pin(name, "route", True, "3V2 switch command")
        self.rc(name + "Low", "route", R100, "reset inhibit", name + " to ground", 3.4)

    def event(self, name, action):
        self.select(name)
        self.job("route", SW, f"+REF / {name} / {name} driver input")
        self.rc(name + "Zero", "route", R100, "idle event low", name + " driver input to ground")
        self.output(name, action, "Low outside event", "0 or nominal +5 V")

    def tracks(self, prefix, action):
        rail = "3V2" if self.num in (104, 105) else "+REF"
        for i in self.lanes:
            self.slider(
                i, prefix, f"Raise to increase {action} on {i}", f"3 {rail}, 1 ground", "0 to full"
            )
        if self.num != 104:
            self.path("hand", "route", prefix + " wipers", "unipolar level")
            for i in self.lanes:
                self.select("SEL" + str(i))
                self.job("route", SW, f"{prefix}{i} wiper / SEL{i} / weight")
            self.rc("weightZero", "route", R1M, "open bank discharge", "weight to ground")

    def presence(self, prefix):
        for i in self.lanes:
            name = prefix + str(i)
            self.sense(
                name,
                (
                    "Reserve once after low then rise on this playing wait"
                    if prefix == "WAIT"
                    else "Substitute voltage before scaling"
                ),
                "pilot via 1 MΩ to 5V, empty selects " + ("CLK" if prefix == "WAIT" else "WAVE"),
                gate=prefix == "WAIT",
                span="0–5 V",
            )
            if prefix == "LAND":
                self.rc(name + "Load", "sense", R100, "pilot return", name + " tip to ground", 12)
                self.controls["i" + name]["load"] = "90.9 kΩ (100 kΩ parallel 1 MΩ), source ≤100 Ω"
            self.rc(name + "Pilot", "sense", R1M, "normal contact bias", name + " TN to 5V")
            self.rc(name + "Pull", "sense", R10, "presence pull", "P" + str(i) + " to 3V2", 3.4)
            self.pin("P" + str(i), "sense", False, "open collector high means inserted")
        for i in (1, 3, 5):
            self.ic(
                "detect" + str(i),
                "sense",
                "C2869777",
                "8 VCC, 4 ground, OUT/−/+",
                {"VCC": 12},
                ["1/2/3", "7/6/5"],
                [f"P{j} / CREF / {prefix}{j} TN" for j in (i, i + 1) if j <= 5],
                "collector isolated, minus CREF, plus ground",
            )

    def product(self, name, x1, x2, y1, y2, base="ground"):
        # Feed half the output back at Z to recover 5 V weighting.
        self.ic(
            name,
            "route",
            "product",
            "SOIC 6 VCC, 3 VEE, 4 midpoint, 5 output " + name,
            DUAL,
            ["7/8/1/2"],
            [f"X1 {x1}, X2 {x2}, Y1 {y1}, Y2 {y2}"],
        )
        for end, node in [("Fb", name), ("Base", base)]:
            self.rc(
                name + end,
                "route",
                "C705772",
                "product scaling",
                node + " to " + name + " midpoint",
                10,
            )

    def p101(self):
        self.tracks("V", "note voltage")
        self.presence("WAIT")
        self.sense("NEXT", "Reserve one advance regardless of cue", gate=True)
        self.event("HIT", "One 2 ms pulse per played arrival, starting 1 ms after selection begins")
        self.output("CV", "Selected live weight", "Remain on active note", "0–5 V", True)
        if self.a:
            self.event("PARK", "High continuously for an occupied waiting step")
        if self.b:
            self.control(
                "kLIMIT",
                "hand",
                "Clockwise extends deadline, eight marked sectors",
                "1–8 clocks",
                "Physical setting, no click",
                "100 kΩ",
            )
            self.local(
                "kLIMIT",
                "hand",
                "C5830005",
                "front",
                ROLES["k"],
                "3 3V2, 1 ground, 2 to LIMIT resistor",
                control="kLIMIT",
            )
            self.adc("LIMIT", "hand", "LIMIT wiper", 0, C10)

    def p102(self):
        self.tracks("MIX", "insert share")
        self.sense("BED", "Shared dry signal", span="±4 V peak")
        normal = "Buffered BED via 1 kΩ"
        if self.b:
            self.switch(
                "DARK",
                "Choose the empty insert",
                ["CUT", "BED"],
                "2 empty bus, 1 up ground, 3 down buffered BED",
            )
            normal = "DARK bus via 1 kΩ, CUT grounds and BED repeats dry"
            self.path("sense", "hand", "BED follower", "audio")
            self.path("hand", "sense", "empty bus", "BED or 0 V")
        self.path("sense", "route", "BED and six IN followers", "audio")
        for i in self.lanes:
            name = "IN" + str(i)
            self.sense(name, "Replace empty source for slice " + str(i), normal, span="±4 V peak")
            self.rc(
                name + "Feed",
                "sense",
                R1,
                "normal isolation",
                ("empty bus" if self.b else "BED follower") + " to " + name + " TN",
            )
            self.job("route", SW, f"{name} follower / I{i} / chosen")
            self.select("I" + str(i))
        self.rc("wetPark", "route", R1M, "startup dry", "wetC to ground")
        self.rc("audioZero", "route", R1M, "idle insert discharge", "chosen to ground")
        self.job("route", AMP, "INSERT follower of chosen")
        self.job("route", AMP, "mix follower of weight")
        self.select("FADE")
        self.select("PLAY")
        for tag, park in [("wet", "ground")] + ([("rest", "+REF")] if self.a else []):
            self.job("route", SW, f"mix / PLAY / {tag}R input")
            self.job("route", SW, f"{park} / FADE / {tag}R input")
            self.rc(tag + "R", "route", R10, "edge slew", tag + "R input to " + tag + "C")
            self.rc(tag + "C", "route", C10, "edge reservoir", tag + "C to ground")
            self.job("route", AMP, tag + "Q follower of " + tag + "C")
        self.product("blend", "INSERT", "BED", "wetQ", "ground", "BED")
        self.output(
            "OUT", "blend, wetQ increases the insert share", "BED between slices", "±4 V peak"
        )
        self.event("LAP", "2 ms only on six to one")
        if self.a:
            self.rc("restPark", "route", R1M, "startup dry complement", "restC to +REF")
            self.product("other", "INSERT", "BED", "+REF", "restQ", "BED")
            self.output(
                "REST", "other, restQ reduces the insert share", "BED between slices", "±4 V peak"
            )

    def p103(self):
        self.tracks("AMT", "applied fraction")
        self.sense("WAVE", "Moving source", span="0–5 V")
        self.presence("LAND")
        self.path("sense", "route", "WAVE and five LAND followers", "unipolar modulation")
        for name in ["WAVE"] + ["LAND" + str(i) for i in self.lanes]:
            self.select("USE" + name)
            self.job("route", SW, f"{name} follower / USE{name} / source")
        self.rc("sourceZero", "route", R1M, "source discharge", "source to ground")
        self.job("route", AMP, "selected follower of source")
        self.rc("bridge", "route", R1, "step isolation", "weight to memory")
        self.rc("memory", "route", C10, "bridge selector break", "memory to ground")
        self.job("route", AMP, "amount follower of memory")
        self.product("weighted", "selected", "ground", "amount", "ground")
        self.event("FIX", "2 ms on entry to a patched lane")
        if self.a:
            self.control(
                "kGLIDE",
                "hand",
                "Clockwise lengthens release from a landing",
                "about 0.1–10 ms time constant",
                "Physical setting, no click",
                "100 kΩ",
            )
            self.local(
                "kGLIDE",
                "hand",
                "C5830005",
                "front",
                ROLES["k"],
                "1 after glideR, 2 and 3 tied to glideC",
                control="kGLIDE",
            )
            self.job("route", AMP, "glideDrive follower of weighted, local feedback before glideR")
            self.rc("glideR", "hand", R1, "minimum time", "glideDrive to GLIDE 1")
            self.rc("glideC", "hand", C100, "glide storage", "glideC to ground")
            self.select("SHARP")
            self.job("route", SW, "after glideR / SHARP / glideC")
            self.path("route", "hand", "glideDrive", "0–5 V")
            self.path("hand", "route", "glideC and after glideR", "local slew and shunt nodes")
        self.output(
            "CV",
            "glideC follows weighted" if self.a else "weighted landing or moving signal",
            "Selected source continues",
            "0–5 V",
            True,
        )
        if self.b:
            self.product("moving", "WAVE", "ground", "amount", "ground")
            self.output(
                "FREE",
                "moving, WAVE at current weight even on a landing",
                "Continues with CV",
                "0–5 V",
                True,
            )

    def adc(self, name, block, source, channel, cap=C1):
        self.rc(name + "Iso", block, R1, "ADC isolation", source + " to " + name, 3.4)
        self.rc(name + "Sample", "time", cap, "ADC reservoir", name + " to ground", 3.4)
        self.pin(name, block, False, "filtered ADC", channel)

    def converted(self, name, channel):
        self.job("route", AMP, f"{name}Double noninverting from {channel}, minus {name}Divider")
        self.rc(name + "Feed", "route", R51, "DAC gain", name + "Double to " + name + "Divider")
        self.rc(name + "Leg", "route", R51, "DAC gain", name + "Divider to ground")
        self.job("route", SW, f"{name}Double / VALID / {name} node")
        self.rc(name + "Idle", "route", R100, "isolation discharge", name + " node to ground")

    def p104(self):
        self.tracks("V", "captured pitch")
        self.path("hand", "sense", "YES normal bus 1–4", "four isolated request levels")
        for i, ch in zip(self.lanes, [0, 4, 5, 6]):
            s = str(i)
            self.adc("F" + s, "hand", "V" + s + " wiper", ch)
            self.switch(
                "YES" + s,
                "Permission without ASK" + s,
                ["YES", "NO"],
                "2 to normal resistor, 1 up 5V, 3 down ground",
            )
            self.rc(
                "yes" + s, "hand", R1, "normal isolation", "YES" + s + " common to ASK" + s + " TN"
            )
            self.sense(
                "ASK" + s, "Admit lane " + s, "YES" + s + " via 1 kΩ, YES high or NO low", True
            )
        self.dac(self.a)
        self.converted("pitch", "DA")
        self.output("CV", "pitch node from last winning fader", "Hold through SKIP", "0–5 V", True)
        self.event("HIT", "2 ms per successful scan")
        self.event("SKIP", "2 ms per empty scan")
        if self.a:
            self.converted("index", "DB")
            self.output(
                "WHO",
                "index node equals winning position in volts",
                "Retain through SKIP, zero at reset",
                "1–4 V",
                True,
            )
        if self.b:
            self.sense("ALL", "High makes every lane eligible", gate=True)

    def p105(self):
        self.tracks("DEP", "modulation depth")
        self.sense("IN", "Shared audio", span="±4 V peak")
        self.path("sense", "route", "IN and six KEY followers", "audio and envelopes")
        self.path("hand", "sense", "+REF for empty keys", "constant 5 V")
        for i in self.lanes:
            name = "KEY" + str(i)
            self.sense(
                name,
                "Depth envelope " + str(i),
                "+REF via 1 kΩ, full while selected",
                span="0–5 V, capped through 6 V",
            )
            self.rc(name + "Feed", "sense", R1, "normal isolation", "+REF to " + name + " TN")
            self.job("route", SW, f"{name} follower / SEL{i} / key")
        self.rc("keyZero", "route", R1M, "idle key discharge", "key to ground", 6)
        self.job("route", AMP, "env follower of key")
        self.rc("halve", "route", R10, "key scaling", "env to half", 6)
        self.rc("foot", "route", R10, "key scaling", "half to ground", 6)
        self.local("guard", "route", "C47546", "discrete", "ADC clamp", "1 ground, 2 3V2, 3 half")
        self.adc("ENV", "route", "half", 0)
        self.adc("DEP", "route", "weight", 4)
        if self.a:
            self.control(
                "tLIFT",
                "hand",
                "Reverse the gain response",
                "maintained ON–ON",
                "Physical position, DUCK suggested",
                "10 kΩ pull",
                ["LIFT", "DUCK"],
            )
            self.call("toggle", "hand", "lift", control="tLIFT")
            self.pin("LIFT", "hand", False, "active low mode")
        self.dac(False)
        self.converted("gain", "DA")
        self.rc("ramp", "route", R10, "gain smoothing", "gain node to level")
        self.rc("smooth", "route", C10, "gain filter", "level to ground")
        self.job("route", AMP, "open follower of level")
        self.product("audible", "IN", "ground", "open", "ground")
        self.output("OUT", "audible, audio times gain", "Zero target in mute", "±4 V peak")
        self.output("OPEN", "open, five volts per unity gain", "Zero during mute", "0–5 V", True)
        if self.b:
            for uid, source, node in [
                ("in", "IN", "sum"),
                ("zero", "ground", "sum"),
                ("out", "audible", "sub"),
                ("fb", "removed", "sub"),
            ]:
                self.rc(
                    uid + "Diff", "route", R51, "complement difference", source + " to " + node, 10
                )
            self.job("route", AMP, "removed / sub / sum, IN minus audible")
            self.output("TAKE", "removed before the cable loss", "IN during mute", "±4 V peak")

    def finish(self):
        self.common()
        for (block, code), jobs in self.jobs.items():
            for j in range(0, len(jobs), 4):
                self.ic(
                    block + code + str(1 + j // 4),
                    block,
                    code,
                    HEAD[code],
                    DUAL,
                    PINS[code],
                    jobs[j : j + 4],
                    PARK[code],
                )
        for i in range(0, len(self.signals), 2):
            group = self.signals[i : i + 2]
            if all(e["signal"] != "GND" for e in group):
                ret = dict(
                    source="rack",
                    destination="sense",
                    signal="GND",
                    kind="local return",
                    output="return",
                    input="ground",
                    link=None,
                )
                self.edges.append(ret)
                group.append(ret)
            uid = "link" + str(1 + i // 2)
            for edge in group:
                edge["link"] = uid
            self.call("stack", "rack", uid, other="sense", signals=[e["signal"] for e in group])

        for edge in self.edges:
            if edge["signal"] == "SDA":
                edge["link"] = next(e["link"] for e in self.signals if e["signal"] == "SDA")

        def extra(uid, category, description, qty=1, ids=None):
            if qty:
                self.plan["extras"].append(
                    dict(
                        id=uid,
                        category=category,
                        description=description,
                        controls=ids or [],
                        qty=qty,
                    )
                )

        for prefix, name in [
            ("i", "black jack nut and silver washer"),
            ("o", "red jack nut and silver washer"),
            ("t", "toggle nut, washer and 1.4 mm spacer"),
            ("k", "Jtung LS10125ZW D knob, line opposite flat"),
        ]:
            ids = [c for c in self.controls if c.startswith(prefix)]
            extra(prefix + "Finish", "finish", name, len(ids), ids)
        extra("plate", "mechanical", "Grounded black aluminium 3U front, 1.5 mm")
        extra("posts", "mechanical", "12 mm insulating stack standoff", 4)
        extra("stackFix", "mechanical", "Stack fixing screw", 8)
        extra("rackFix", "mechanical", "Rack screw and washer", 2)
        extra("ribbon", "lead", "Keyed rack ribbon")
        extra("probe", "lead", "Removable 3V2 SWD lead")
        out = api["expand"](self.plan, {b["id"]: b["board"] for b in self.blocks}, self.key + ".csv")
        for b in self.blocks:
            b["instances"] = [n["id"] for n in out["population"]["needs"] if n["block"] == b["id"]]
        for k, c in self.controls.items():
            c["instance"] = out["front"][k]
        assert set(self.controls) == set(self.expected["controls"])
        diagram = dict(blocks=self.blocks, edges=self.edges, drawing=self.key + ".md")
        row = dict(
            scope="proposal",
            version=1,
            key=self.key,
            family=self.expected["family"],
            hold=True,
            tests="NOT RUN",
            delta=self.expected["delta"],
            analysis=self.key + ".md",
            controls=list(self.controls.values()),
            supplemental=[],
            diagram=diagram,
            population=out["population"],
            sources=out["sources"],
            patch=self.details["patch"],
            experiment=self.details["experiment"],
        )
        text = report(row, self)
        check_circuit(row, self.expected)
        api["reconcile"](row, self.plan)
        verify(row)
        return row, text + "\n" + api["table"](row)


def interfaces(rows):
    buffer = io.StringIO(newline="")
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(
        [
            "version",
            "source",
            "label",
            "role",
            "priority",
            "function",
            "range",
            "normal",
            "load",
            "up",
            "down",
            "lamp",
            "block",
            "instance",
            "mpn",
            "order_code",
        ]
    )
    for key, row in rows.items():
        by_id = {
            instance: line for line in row["population"]["lines"] for instance in line["instances"]
        }
        for c in row["controls"]:
            line = by_id[c["instance"]]
            writer.writerow(
                [
                    key,
                    c["id"],
                    c["label"],
                    c["role"],
                    c["priority"],
                    c["function"],
                    c["range"],
                    c["normal"],
                    c["load"],
                    *(c["states"] or ["", ""]),
                    c["lamp"],
                    c["block"],
                    c["instance"],
                    line["mpn"],
                    line["order_code"],
                ]
            )
    return buffer.getvalue()


def files():
    rows, plans = {}, {}
    for key, expected in catalog()[1].items():
        if expected["circuit_group"] != "C21":
            continue
        build = Build(expected)
        row, md = build.finish()
        rows[key] = row
        plans[key] = build.plan
        yield row["analysis"], md
        yield row["population"]["csv"], api["expanded_csv"](row)
    assert len(rows) == 15
    yield "interfaces.csv", interfaces(rows)
    yield "README.md", summary(list(rows.values()))
    for name, data in [("records", list(rows.values())), ("recipes", plans)]:
        yield name + ".json", json.dumps(data, ensure_ascii=False, indent=2) + "\n"


if __name__ == "__main__":
    for path, body in files():
        if "--check" in sys.argv:
            if (HERE / path).read_bytes() != body.encode():
                raise ValueError("Drift in " + path)
        else:
            (HERE / path).write_text(body, encoding="utf-8")
