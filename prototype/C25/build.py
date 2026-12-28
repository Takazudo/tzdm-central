"""Expand fifteen independent functional requests into the v1 evidence format."""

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

api = run_path(str(HERE.parent / "circuit-tools/validate.py"))
parts = api["recipes"]["PARTS"]
added = json.loads((HERE / "components.json").read_text())
today = "2026-12-27"


def ti(key, mpn, package, code, value, rating, doc, rev, locator, listing):
    added[key] = dict(
        manufacturer="Texas Instruments",
        mpn=mpn,
        package=package,
        order_code=code,
        value_spec=value,
        rating=rating,
        tolerance="See limits at operating supply and temperature",
        refs=[
            [f"https://www.ti.com/lit/ds/symlink/{doc}.pdf", rev, locator, today],
            [
                "https://jlcpcb.com/partdetail/" + listing + "/" + code,
                "Part detail read " + today,
                "Manufacturer, MPN, package and JLCPCB Part #",
                today,
            ],
        ],
    )


ti(
    "count",
    "CD4017BM96",
    "SOIC-16",
    "C11349",
    "decoded decade counter",
    "3–18 V",
    "cd4017b",
    "SCHS027C",
    "PDF 0 / 3-51 pin diagram and operating conditions, addendum CD4017BM96",
    "TexasInstruments-CD4017BM96",
)


def identity(code):
    if code in parts:
        fields, refs, gaps = api["candidate"](code)
        return dict(**fields, gaps=gaps), refs
    if isinstance(added[code], list):
        return added[code]
    item = added[code].copy()
    refs = item.pop("refs")
    service = "JLCPCB"
    item.update(suffix=item["mpn"], supplier=service)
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
                id=f"lane-{code}-{index}",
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
AMP, SW, NAND = "C2057327", "mux", "nand"
DUAL = {"VCC": 12, "VEE": 12}
PINS = {
    AMP: ["1/2/3", "7/6/5", "8/9/10", "14/13/12"],
    SW: ["3/1/2", "14/16/15", "11/9/10", "6/8/7"],
    NAND: ["1/2/3", "4/5/6", "9/10/8", "12/13/11"],
}
HEAD = {
    AMP: "OUT/−/+ · 4 VCC, 11 VEE",
    SW: "S/SEL/D · 13 VCC, 4 VEE, 5 GND, 12 NC",
    NAND: "A/B/Y · 14 +5 V, 7 GND. INV means both inputs tied together",
}
PARK = {
    AMP: "plus ground, local unity feedback, OUT isolated",
    SW: "S, D, SEL grounded",
    NAND: "both inputs ground, output isolated",
}


FF, TIMER, CMP = "C6761", "C133954", "C2869777"
PINS.update(
    {
        FF: ["1/2/3/4/5/6", "13/12/11/10/9/8"],
        TIMER: ["13/1/2/3/14/15", "5/9/10/11/6/7"],
        CMP: ["1/2/3", "7/6/5"],
    }
)
HEAD.update(
    {
        FF: "/CLR,D,CLK,/PRE,Q,/Q. 14 +5, 7 ground",
        TIMER: "Q/A/B/clear/CX/RXCX. 16 +5, 8 ground, 4 and 12 complements open",
        CMP: "collector/−/+ with 8 VCC and 4 ground, external pulls to 5 V",
    }
)
PARK.update(
    {
        FF: "clear, D, clock ground, preset +5, Q and complement open",
        TIMER: "A/B/clear ground, outputs and timing open",
        CMP: "inputs ground and +REF respectively, collector open",
    }
)


class Build:
    def __init__(self, expected):
        self.expected = expected
        self.key = expected["key"]
        self.num = int(self.key[1:4])
        self.a, self.b = self.key.endswith("-A"), self.key.endswith("-B")
        self.cpu = self.num == 122
        self.n = [5, 5, 4, 4, 6][self.num - 121]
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
        limits = parts[code]["limits"] if code in parts else dict(V=50)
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
            else dict(normal=normal, reason="Insert a cable to break the clock even at zero volts")
        )
        self.call("gate" if gate else "input", "sense", cid, control=cid, **extra)
        self.control(
            cid,
            "sense",
            action,
            ("0–5 V rising edge" if label in ("CLK", "SHIFT") else "0–5 V level") if gate else span,
            normal,
            "100 kΩ shunt plus hysteresis path" if gate else "1 MΩ shunt, source ≤100 Ω",
        )
        if gate and self.cpu:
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
        if gate and (self.cpu or label in ("CLK", "RST")):
            self.path("sense", "time", label, "conditioned logic")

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

    def logic(self, expression, block="route"):
        self.job(block, NAND, expression)

    def rc_pair(self, uid, block, source, target, r, c, role):
        self.rc(uid + "R", block, r, role, source + " to " + target)
        self.rc(uid + "C", block, c, role, target + " to ground")

    def follow(self, source, target, block="route"):
        self.job(block, AMP, f"{target} / {target} / {source}")

    def common(self):
        d = self.details
        self.block(
            "rack",
            "power",
            "Protect rack rails",
            "Supply logic independently of precision tracks",
            "Keyed ±12 V, diode and PTC per leg, local 5 V linear regulator",
        )
        self.block(
            "time",
            "mixed",
            "Identify the arrival",
            d["timing"],
            (
                "Two phase indices with GPIO banking"
                if self.cpu
                else "Decoded counter, first-event inhibit and delayed aperture"
            ),
        )
        self.block(
            "sense",
            "mixed",
            "Terminate incoming cables",
            "Compare external edges and isolate modulation",
            "Tip shunts, limit resistors and clamps, hysteresis on gates",
        )
        self.block(
            "hand",
            "mixed",
            "Play the contour",
            d["gesture"],
            "Local reference, linear faders and isolated lamp currents",
        )
        self.block("route", "mixed", d["purpose"], d["route"], d["topology"])
        self.block(
            "out",
            "analog",
            "Drive patched loads",
            d["outputs"],
            "Split feedback for voltage, local feedback for logic",
        )
        self.call("power", "rack", "bus")
        self.call("logic", "rack", "supply")
        self.call("threshold", "sense", "trip")
        self.call("reference", "hand", "reference")
        for signal in ["VCC", "VEE", "5V", "GND"]:
            self.path("rack", "sense", signal, "supply or return")
        for target in ("hand", "route", "out"):
            self.path("sense", target, "VCC, VEE, 5V, GND", "distribution")
        self.path("rack", "time", "VCC" if self.cpu else "5V", "supply")
        self.path("rack", "time", "GND", "return")
        self.path("hand", "route", "buffered levels, +REF", "analog")
        self.path("route", "out", d["outputs"], "voltage")
        normal = "0 V"
        if self.num in (121, 122):
            normal = "internal RATE through 1 kΩ"
            self.rc("send", "sense", R1, "normal protection", "local square to CLK switch TN")
        self.sense("CLK", "Advance on rise. Patched low stops.", normal, True)
        self.sense("RST", "Hold high to rewind and inhibit", gate=True)
        if self.cpu:
            self.processor()
        else:
            self.counter()
        getattr(self, "p" + str(self.num))()

    def timer(self, name, start, r, block="time", fall=False):
        self.rc(name + "R", block, r, "pulse charge", "5V to " + name + " RXCX")
        self.rc(name + "C", block, C10, "pulse storage", name + " CX to RXCX")
        if fall:
            # An idle A=0, B=1 pair can fire on release of clear (SCHS166F p.2).
            self.rc_pair(
                name + "Arm", block, start, name + "B", R10, C1, "delayed falling-edge qualification"
            )
        pins = start + " / " + name + "B" if fall else "ground / " + start
        self.job(block, TIMER, name + " / " + pins + " / RUN / " + name + " CX / " + name + " RXCX")

    def counter(self):
        n = lambda s: self.logic(s, "time")
        self.ic(
            "wheel",
            "time",
            "count",
            "16 +5 V, 8/13 ground, 14 ADV, 15 RESET, 12 open",
            {"5V": 5.25},
            "3 2 4 7 10 1 5 6 9 11".split(),
            ["position " + str(i) for i in self.lanes] + ["wrap Qn"],
        )
        self.rc_pair("powerOn", "time", "5V", "READY", R100, Cbulk, "cold start")
        self.local("restart", "time", "diode", "discrete", "restart", "READY anode, 5V cathode")
        self.rc_pair("wrap", "time", "Qn", "WRAP", R10, C1, "reset width")
        self.rc_pair("settle", "time", "CLK", "LATE", R10, C1, "reset priority")
        for e in (
            "INV RST → /RST",
            "READY, /RST → INIT",
            "INV INIT → RUN",
            "INV WRAP → /WRAP",
            "RUN, /WRAP → RESET",
            "INV CLK → /CLK",
            "INV LATE → /LATE",
            "/CLK, /LATE → NOTLOW",
            "INV NOTLOW → LOW",
            "RUN, LOW → /SET",
            "/SET, /ARM → ARM",
            "RUN, ARM → /ARM",
            "INV /LATE → DELAYED",
            "ARM, DELAYED → /TICK",
            "INV /TICK → TICK",
        ):
            n(e)
        self.timer("WAIT", "TICK", "C163425")
        n("INV WAIT → SAMPLE")
        self.job("time", FF, "RUN / 5V / SAMPLE / 5V / SEEN / open")
        self.rc_pair("seen", "time", "SEEN", "VALID", R10, C1, "first clock guard")
        n("WAIT, VALID → /ADV")
        n("INV /ADV → ADV")
        for i in self.lanes:
            k = str(i)
            q = "Q" + str(i - 1)
            self.rc_pair("lane" + k, "time", q, "late" + k, R10, C1, "break before make")
            n(f"{q}, late{k} → /L{k}")
            n(f"INV /L{k} → L{k}")
            self.path("time", "hand", "L" + k, "one-hot 5 V")
        self.path("hand", "route", "L1…L" + str(self.n), "bank enables")
        if self.num != 123:
            self.path("time", "route", "RUN", "low clears latches and pulses")
            self.path("time", "route", "WAIT", "sample on falling edge")
            self.logic("INV WAIT → SAMPLE")
            self.timer("OPEN", "WAIT", R100, "route", True)
            self.rc_pair("lateGate", "route", "OPEN", "DEFER", R10, C1, "allow latch to resolve")
            self.logic("OPEN, DEFER → /WINDOW")
            self.logic("INV /WINDOW → WINDOW")

    def bank(self, prefix, target, select="L", shared=False):
        for i in self.lanes:
            label = prefix + str(i)
            if not shared:
                cid = "s" + label
                self.control(
                    cid,
                    "hand",
                    self.details["tracks"][prefix] + " " + str(i),
                    "0–5 V up",
                    "physical, no detent",
                    "10 kΩ linear",
                    lamp="HEAD position" if self.cpu else "Lit throughout position " + str(i),
                )
                self.local(
                    cid,
                    "hand",
                    "C17590043",
                    "front",
                    ROLES["s"],
                    f"low ground, high +REF, wiper 2 to {label} follower, E ground, L open, B via {cid}LED",
                    control=cid,
                )
                self.rc(
                    cid + "LED",
                    "hand",
                    "C99782" if not self.cpu else R1,
                    "step lamp",
                    f"{select}{i} to {label} B",
                )
                self.follow(label, "buf" + label, "hand")
            self.rc(
                target + "Iso" + str(i), "route", R1, "overlap isolation", f"buf{label} to {target}S{i}"
            )
            if not self.cpu:
                self.job("route", SW, f"{target}S{i} / {select}{i} / raw{target}")
        if self.cpu:
            for j, group in enumerate(([1, 2, 3, 4], [5])):
                self.ic(
                    target + "Bank" + str(j),
                    "route",
                    SW,
                    HEAD[SW],
                    DUAL,
                    PINS[SW],
                    [f"{target}S{i} / {select}{i} / raw{target}" for i in group],
                    PARK[SW],
                )
        self.rc(target + "Bleed", "route", R1M, "bank release", "raw" + target + " to ground")
        self.follow("raw" + target, target)

    def levers(self, prefix, action, states):
        for i in self.lanes:
            k = prefix + str(i)
            self.switch(
                k, action + " " + str(i), states, f"2 to {k} anode, 1 L{i} when up, 3 ground down"
            )
            self.local(k + "OR", "hand", "diode", "discrete", "mask OR", k + " anode to MASK cathode")
        self.rc("maskLoad", "hand", R100, "open contact default", "MASK to ground")
        self.path("hand", "route", "MASK", "selected up contact")
        self.logic("INV MASK → /MASK")

    def capture(self, name, source):
        inverse = "/" + name if name in ("YES", "HIGH") else "open"
        self.job("route", FF, f"RUN / {source} / SAMPLE / 5V / {name} / {inverse}")

    def pulse(self, name, condition, action):
        self.logic(f"{condition}, WINDOW → /{name}tip")
        self.logic(f"INV /{name}tip → {name}tip")
        self.output(name, action, "low", "0 or 5 V logic")

    def cv(self, name, action, idle="live first position", span="0–5 V"):
        self.output(name, action, idle, span, True)

    def compare(self, name, minus, plus, block="route"):
        self.job(block, CMP, f"{name} / {minus} / {plus}")
        self.rc(name + "Pull", block, "C99782", "open collector pull", "5V to " + name)

    def math(self, target, positive, negative):
        # Vout = (1+len(negative)) mean(positive) - sum(negative)
        for sign, signals in (("P", positive), ("M", negative + [target])):
            for i, x in enumerate(signals):
                self.rc(
                    target + sign + str(i), "route", R51, "ratio weight", x + " to " + target + sign, 12
                )
        self.job("route", AMP, f"{target} / {target}M / {target}P")

    def p121(self):
        self.bank("V", "CV")
        self.call("knob", "hand", "tide", control="kTIDE")
        self.control(
            "kTIDE",
            "hand",
            "Clockwise raises the waterline",
            "0–5 V",
            "physical, continuous",
            "100 kΩ linear",
        )
        self.controls["kTIDE"]["priority"] = "live"
        self.local(
            "rate",
            "hand",
            "C5830005",
            "front",
            ROLES["k"],
            "3 to timing R, 2 and 1 to OSC capacitor",
            control="kRATE",
        )
        self.control(
            "kRATE",
            "hand",
            "Clockwise shortens charge path",
            "about 1.4–15 Hz nominal",
            "physical, continuous",
            "100 kΩ rheostat",
        )
        self.path("hand", "sense", "OSC", "timing ramp")
        self.path("sense", "hand", "square", "5 V timing drive")
        self.compare("OSCraw", "OSC", "tripOSC", "sense")
        for i, x in enumerate(("5V", "ground", "square")):
            self.rc("level" + str(i), "sense", R100, "Schmitt level", x + " to tripOSC")
        self.logic("INV OSCraw → /square", "sense")
        self.logic("INV /square → square (local square)", "sense")
        self.rc("speed", "hand", R10, "minimum period", "square to RATE 3")
        self.rc("cycle", "hand", "C23733", "period", "OSC to ground")
        self.sense("SEA", "Add to TIDE without moving RATE", span="±2.5 V")
        self.path("sense", "route", "SEA", "bipolar CV")
        self.path("hand", "route", "TIDE", "buffered threshold")
        # The negative arms give noise gain three. Present CV/3 at the plus input.
        self.math("DEPTH", ["CV", "ground", "ground"], ["TIDE", "SEA"])
        for k, xs in [("decision", ["DEPTH", "+REF", "+REF"]), ("tie", ["ground", "+REF", "+REF"])]:
            for j, x in enumerate(xs):
                self.rc(k + str(j), "route", R51, "comparison translation", x + " to " + k, 12)
        for j in range(4):
            self.rc("favor" + str(j), "route", R1M, "equality bias", f"tie to ground, series {j+1} of 4")
        self.compare("above", "tie", "decision")
        self.capture("HIGH", "above")
        if self.b:
            self.levers("REST", "Up mutes both on arrival", ["REST", "PLAY"])
            self.capture("ALLOW", "/MASK")
            for name, cond in [("highOK", "HIGH"), ("lowOK", "/HIGH")]:
                self.logic(f"{cond}, ALLOW → /{name}")
                self.logic(f"INV /{name} → {name}")
        self.cv("CV", "Live level, including silent beats")
        self.pulse("HIGH", "highOK" if self.b else "HIGH", "At or above the waterline")
        self.pulse("LOW", "lowOK" if self.b else "/HIGH", "Below the waterline")
        if self.a:
            self.cv("DEPTH", "Live CV minus TIDE minus SEA", "live signed distance", "±7.5 V")

    def processor(self):
        # Gate collectors can all be high, including while RST is held.
        self.rc("logicLoad", "rack", "C99782", "5 V minimum load", "+5 V to ground")
        self.call("processor", "time", "cpu")
        self.path("time", "sense", "3V2", "clamp supply")
        self.path("sense", "hand", "3V2", "switch and knob rail")
        self.path("time", "sense", "local square", "GPIO3 to normal only")
        self.rc("oscLow", "sense", R100, "boot silence", "local square to ground")
        for name in ("RATE", "SPAN"):
            self.local(
                "k" + name,
                "hand",
                "C5830005",
                "front",
                ROLES["k"],
                "1 ground, 3 3V2, 2 via isolation to ADC",
                control="k" + name,
            )
            self.control(
                "k" + name,
                "hand",
                "Clockwise faster" if name == "RATE" else "Clockwise extends next lap",
                "0.5–12 Hz" if name == "RATE" else "3 / 4 / 5 sectors",
                "physical, no click",
                "100 kΩ linear",
            )
            self.rc(name + "Feed", "hand", R1, "ADC isolation", name + " wiper to " + name)
            self.path("hand", "time", name, "0–3.2 V control voltage")
            self.rc(name + "Cap", "time", C10, "ADC acquisition", name + " to ground", 3.4)
        self.controls["kSPAN"]["priority"] = "live"
        for i in self.lanes:
            k = "HIT" + str(i)
            self.call("toggle", "hand", k, control="t" + k)
            self.control(
                "t" + k,
                "hand",
                "Enable GO" + (" and BACK" if self.a else "") + " at " + str(i),
                "maintained ON–ON",
                "physical, off suggested",
                "10 kΩ to 3V2",
                ["ON", "OFF"],
            )
            self.path("hand", "time", k, "active low contact")
            for bank in ("H", "T"):
                line = bank + str(i)
                self.path("time", "hand" if bank == "H" else "route", line, "one-hot GPIO")
                self.rc(
                    line + "Boot",
                    "hand" if bank == "H" else "route",
                    R100,
                    "startup isolate",
                    line + " to ground",
                    3.4,
                )
        self.path("hand", "route", "H1…H5", "forward gates")

    def p122(self):
        if self.b:
            self.sense("SHIFT", "Rising edge backs up TAIL alone", gate=True)
        self.bank("V", "HEAD", "H")
        self.bank("V", "TAIL", "T", True)
        self.cv("HEAD", "Forward live fader")
        self.cv("TAIL", "Reverse live fader", "last active position")
        events = {"GO": "Forward contact ON", "MEET": "Identical addresses on a clock"}
        if self.a:
            events["BACK"] = "Reverse contact ON"
        for name, meaning in events.items():
            self.path("time", "out", name, "2 ms GPIO")
            self.rc(name + "Boot", "out", R100, "startup silence", name + " logic to ground", 3.4)
            self.output(name, meaning, "low", "0 or 3.2 V logic")

    def extreme(self, name, left, right, high):
        for j, src in enumerate((left, right)):
            tag = name + str(j)
            pin = "1 sense, 2 bus" if high else "1 bus, 2 sense"
            self.job("route", AMP, f"{tag} drive / {tag} sense / {src}")
            self.local(
                tag + "D",
                "route",
                "C2500",
                "discrete",
                "conduct and recover",
                f"{tag} 3 drive, {pin} on {name} bus",
            )
            self.rc(tag + "R", "route", "C114065", "diode servo", f"{name} bus to {tag} sense", 12)
            self.rc(tag + "C", "route", "C105622", "local stability", f"{tag} drive to {tag} sense", 12)
        self.rc(
            name + "Pull",
            "route",
            "C114065",
            "winner bias",
            name + " bus to " + ("VEE" if high else "VCC"),
            18,
        )
        self.follow(name + " bus", name)

    def p123(self):
        self.bank("LO", "U")
        self.bank("HI", "V")
        self.sense("IN", "Live signal to limit")
        self.path("sense", "route", "IN", "bipolar CV")
        self.extreme("FLOOR", "U", "V", False)
        self.extreme("CEIL", "U", "V", True)
        self.extreme("raised", "IN", "FLOOR", True)
        self.extreme("limited", "raised", "CEIL", False)
        for x in ("IN", "FLOOR", "CEIL"):
            for i, src in enumerate([x, "+REF", "+REF"]):
                self.rc(
                    "shift" + x + str(i), "route", R51, "common mode translation", src + " to S" + x, 12
                )
        self.compare("insideLow", "SFLOOR", "SIN")
        self.compare("insideHigh", "SIN", "SCEIL")
        self.logic("insideLow, insideHigh → EDGE")
        self.output(
            "EDGE",
            "High for either outside region",
            "tracks live clamp even during reset",
            "0 or 5 V logic",
        )
        for x, fn in [("FLOOR", "Lower of the pair"), ("CEIL", "Upper of the pair")]:
            self.cv(x, fn)
        if self.a:
            self.sense("FLIP", "High selects reflection", gate=True)
            self.path("sense", "route", "FLIP", "level gate")
            self.math("mirror", ["FLOOR", "CEIL"], ["limited"])
            self.logic("INV FLIP → /FLIP")
            for s, g in [("limited", "/FLIP"), ("mirror", "FLIP")]:
                self.rc(s + "Safe", "route", R1, "switch isolation", s + " to " + s + "Source")
                self.job("route", SW, s + "Source / " + g + " / FIT")
            self.rc("fitRelease", "route", R1M, "break return", "FIT to ground")
        else:
            self.follow("limited", "FIT")
        self.cv(
            "FIT", "Inverted inside interval when FLIP high" if self.a else "Nearest allowed voltage"
        )
        if self.b:
            self.math("GAP", ["CEIL", "ground"], ["FLOOR"])
            self.cv("GAP", "Nonnegative corridor width, ideal")

    def memory(self, name, source, gate):
        self.rc(name + "Limit", "route", R1, "hold acquisition", source + " to " + name + "Source", 5.25)
        self.job("route", SW, f"{name}Source / {gate} / {name}Cap")
        self.rc(name + "Reset", "route", R1, "reset current limit", name + "Zero to ground")
        self.job("route", SW, f"{name}Zero / CLEAR / {name}Cap")
        for j in "ab":
            self.rc(name + j, "route", C10, "charge storage", name + "Cap to ground")
        self.follow(name + "Cap", name)

    def p124(self):
        self.bank("A", "A")
        self.bank("B", "B")
        self.sense("X", "0 preserves, 5 exchanges. Half travel at 2.5 V", span="0–5 V")
        self.path("sense", "route", "X", "blend CV")
        weight = "X"
        if self.b:
            self.sense("STAY", "High holds weight only", gate=True)
            self.path("sense", "route", "STAY", "level gate")
            self.logic("INV RUN → CLEAR")
            self.logic("INV STAY → /STAY")
            self.logic("RUN, /STAY → /TRACK")
            self.logic("INV /TRACK → TRACK")
            self.memory("weight", "X", "TRACK")
            weight = "weight"
        self.ic(
            "cross",
            "route",
            "AD",
            "SOIC 6 VCC, 3 VEE. X1/X2/Y1/Y2/Z/W",
            DUAL,
            ["7/8/1/2/4/5"],
            ["B / A / " + weight + " / ground / ground / product"],
        )
        self.math("trade", ["product"], ["ground"])
        self.math("LEFT", ["A", "trade"], ["ground"])
        self.math("RIGHT", ["B", "ground"], ["trade"])
        for a, b in (("A", "B"), ("B", "A")):
            for tag, src, bias in [("P", a, "+REF"), ("M", b, "ground")]:
                key = a + tag
                self.rc(key + "Sum", "route", R20, "match window", src + " to " + key)
                self.rc(key + "Bias", "route", R1M, "match width", bias + " to " + key)
            self.compare(a + "ok", a + "M", a + "P")
        self.logic("Aok, Bok → /CLOSE")
        self.logic("INV /CLOSE → CLOSE")
        self.capture("MATCH", "CLOSE")
        self.pulse("JOIN", "MATCH", "Source pair differs by less than nominal 100 mV")
        self.cv("LEFT", "A plus common trade")
        self.cv("RIGHT", "B minus common trade")
        if self.a:
            self.math("SUM", ["A", "B"], [])
            self.cv("SUM", "Arithmetic mean, independent of X")

    def p125(self):
        self.bank("V", "LINE")
        self.levers("SET", "Up underlines visit", ["ON", "OFF"])
        self.logic("INV RUN → CLEAR")
        if self.b:
            self.sense("READ", "High promotes every arrival", gate=True)
            self.path("sense", "route", "READ", "level gate")
            self.logic("INV READ → /READ")
            self.logic("/MASK, /READ → CHOSEN")
        else:
            self.logic("INV /MASK → CHOSEN")
        self.capture("YES", "CHOSEN")
        self.pulse("MARK", "YES", "Marked arrival")
        self.pulse("BACK", "/YES", "Unmarked arrival")
        self.cv("LINE", "Current live voltage")
        gate = "MARKtip"
        if self.a:
            self.memory("PREV", "NOTE", "MARKtip")
            self.timer("GAP", "MARKtip", "C163425", "route", True)
            self.timer("UPDATE", "GAP", R100, "route", True)
            gate = "UPDATE"
            self.cv("PREV", "Old NOTE taken before update", "clear to zero")
        self.memory("NOTE", "LINE", gate)
        self.cv("NOTE", "Voltage sampled on marked visits", "clear to zero")

    def finish(self):
        self.common()
        for (block, code), jobs in self.jobs.items():
            width = len(PINS[code])
            for j in range(0, len(jobs), width):
                self.ic(
                    block + code + str(1 + j // width),
                    block,
                    code,
                    HEAD[code],
                    (
                        {"5V": 5.25}
                        if code in (NAND, FF, TIMER)
                        else ({"VCC": 12} if code == CMP else DUAL)
                    ),
                    PINS[code],
                    jobs[j : j + width],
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

        def extra(uid, category, description, qty=1, ids=None):
            if qty:
                self.plan["extras"].append(
                    dict(id=uid, category=category, description=description, controls=ids or [], qty=qty)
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
        if self.cpu:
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
        by_id = {instance: line for line in row["population"]["lines"] for instance in line["instances"]}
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
        if expected["circuit_group"] != "C25":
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
