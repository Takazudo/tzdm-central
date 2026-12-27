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
from obligations import verify
from pendulum import pendulum

api = run_path(str(HERE.parent / "circuit-tools/validate.py"))
parts = api["recipes"]["PARTS"]
added = json.loads((HERE / "components.json").read_text())


def identity(code):
    if code in parts:
        fields, refs, gaps = api["candidate"](code)
        return dict(**fields, gaps=gaps), refs
    return added[code]


R1, R10, R20, R51, R100, R1M = "C106235", "C98220", "C105575", "C861458", "C14675", "C105578"
C1, C10, C100 = "C163508", "C85973", "C14663"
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


class PinMap(dict):
    def __setitem__(self, pin, job):
        if pin in self or not 0 <= pin <= 47:
            raise ValueError(f"GPIO{pin} conflict on {job}")
        super().__setitem__(pin, job)


class Build:
    def __init__(self, expected):
        self.expected = expected
        self.key = expected["key"]
        self.num = int(self.key[1:4])
        self.a, self.b = self.key.endswith("-A"), self.key.endswith("-B")
        self.cpu = self.num != 126
        self.n = [7, 6, 5, 5, 8][self.num - 126]
        self.lanes = range(1, self.n + 1)
        self.plan = dict(version=1, calls=[], local=[], extras=[])
        self.jobs, self.blocks, self.edges, self.signals = {}, [], [], []
        self.controls = {}
        self.gpio = PinMap()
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
        role = ROLES.get(cid[0], "indicator")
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
            else dict(normal=normal, reason="A plugged zero must override the internal source")
        )
        self.call("gate" if gate else "input", "sense", cid, control=cid, **extra)
        self.control(
            cid,
            "sense",
            action,
            "0–5 V rising logic" if gate else span,
            normal,
            "100 kΩ shunt plus hysteresis path, source ≤100 Ω" if gate else "1 MΩ shunt, source ≤100 Ω",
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
        if gate:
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

    def slider(self, i, prefix, action, ends, span):
        cid = "s" + prefix + str(i)
        lamp = "Lit while lane " + str(i) + " owns the beat, independent of level"
        self.control(cid, "hand", action, span, "physical position, no detent", "10 kΩ linear", lamp=lamp)
        self.local(
            cid,
            "hand",
            "C17590043",
            "front",
            ROLES["s"],
            ends + ", 2 wiper, L isolated, B via lamp resistor to step " + str(i) + ", E ground",
            control=cid,
        )
        self.rc(
            cid + "LED",
            "hand",
            R1 if self.cpu else "C114662",
            "red step current",
            "step " + str(i) + " logic to B",
            3.4 if self.cpu else 5.25,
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
            (
                "RP2354B edge capture and state table"
                if self.cpu
                else "Direction register, jam counter, two-phase decode"
            ),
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
            "Local unity or split feedback, 1.5 kΩ series per jack",
        )
        self.call("power", "rack", "bus")
        self.call("logic", "rack", "logic")
        if self.cpu:
            self.rc(
                "logicPreload",
                "rack",
                "C99782",
                "regulator minimum load",
                "logic.ic pin 1 (+5 V) to ground, independent of collectors",
            )
            self.blocks[0]["topology"] += ", local regulator with permanent 4.7 kΩ preload"
            self.plan["local"][-1].update(
                reason="The CPU and lamps run on 3V2. Maintain UA78L05ACDR load even with all collectors high.",
                test="Verify 1–40 mA at pin 1 and 4.75–5.25 V across static gate patterns, reset and temperature.",
            )
        self.call("threshold", "sense", "threshold")
        self.path("rack", "time", "VCC" if self.cpu else "5V", "power")
        self.path("rack", "time", "GND", "return")
        for s in ("VCC", "VEE", "GND", "5V"):
            self.path("rack", "sense", s, "supply or return")
        for dst in ("out", "route", "hand"):
            self.path("sense", dst, "protected rails and return", "power distribution")
        self.call("reference", "hand", "ref")
        if self.num in (128, 129) and self.b:
            self.blocks[3]["topology"] += " and two buffered PWM filter stages"
            self.blocks[4]["topology"] = "One-hot SPST selection after individual followers"
        if self.cpu:
            self.call("processor", "time", "brain")
            self.path("time", "sense", "3V2", "GPIO clamp rail")
            self.path("sense", "hand", "3V2", "logic supply")
            self.gpio.update({0: "CLK", 1: "RST"})
        internal = self.num == 128
        self.sense(
            "CLK",
            "Rising travel request" if internal else "Advance on rising edge",
            "RATE oscillator through 1 kΩ" if internal else "0 V",
            gate=True,
        )
        self.sense("RST", "High parks transport and vetoes events", gate=True)
        self.bank("CV")
        self.output("CV", "Live selected fader, unquantized", self.details["idle"], "0–5 V", True)
        if self.num == 126:
            pendulum(self)
        else:
            getattr(self, "p" + str(self.num))()

    def bank(self, bus):
        parked = bus == "MAIN"
        for i in self.lanes:
            k = str(i)
            if not parked:
                self.slider(i, "V", self.details["note"] + " " + k, "low ground, high +REF", "0–5 V")
                self.job("hand", AMP, "V" + k + " wiper follower, OUT to minus")
                self.path("hand", "route", "V" + k, "buffered 0–5 V")
            sel = ("P" if parked else "S") + k
            self.rc(
                sel + "Limit",
                "route",
                R1,
                "collision isolation",
                "V" + k + " follower to " + bus + " switch " + k,
            )
            self.rc(sel + "Off", "route", R100, "open on loss of drive", sel + " to ground")
            self.job("route", SW, "isolated V" + k + " / " + sel + " / " + bus)
            self.path("time", "route", sel, "active high one-hot")
            if self.cpu:
                self.gpio[(15 if parked else 7) + i] = sel
            if not parked:
                self.path("route", "hand", sel + " to step " + k, "lamp shares address")
        self.rc(bus + "Rest", "route", R1M, "bank discharge", bus + " to ground", 12)
        self.path("route", "out", bus, "selected voltage to tip feedback driver")

    def event(self, label, action, pin=None):
        if self.cpu:
            self.gpio[pin] = label
        self.path("time", "out", label, "positive logic pulse")
        self.rc(label + "Off", "out", R100, "event default", label + " driver plus to ground")
        self.output(label, action, "0 V", "0 or 3.2 V" if self.cpu else "0 or 5 V")

    def lever(self, label, meaning, states, pin):
        cid = "t" + label
        self.call("toggle", "hand", cid, control=cid)
        self.control(
            cid,
            "hand",
            meaning,
            "ON–ON",
            states[1] + " suggested, retains setting",
            "3.2 V via 10 kΩ",
            states,
        )
        self.gpio[pin] = label
        self.path("hand", "time", label, "high when up, 1 kΩ series")

    def gate(self, label, action, pin):
        self.gpio[pin] = label
        self.sense(label, action, gate=True)

    def p127(self):
        self.gate("CALL", "Queue first raised anchor, ignored during solo", 2)
        self.gate("BACK", "Queue pending note and clear solo on arrival", 3)
        if self.a:
            self.gate("AUTO", "High at transition past 6 requests automatic return", 4)
        for i in self.lanes:
            self.lever(
                "HOME" + str(i),
                "Include note " + str(i) + " in ascending anchor search",
                ["IN", "OUT"],
                21 + i,
            )
        self.event("JUMP", "2 ms on accepted call or return", 5)
        if self.b:
            self.bank("MAIN")
            self.output(
                "MAIN", "Live voltage of saved address during solo", "tracks CV otherwise", "0–5 V", True
            )

    def scaled(self, label, pin, bipolar=False, scan=False):
        block = "hand" if label not in ("FOOT", "SEL") else "sense"
        self.rc(
            label + "Top",
            block,
            R20 if bipolar else R10,
            "scale",
            label + " follower to " + label + " tap",
            12,
        )
        self.rc(
            label + "Foot", block, R20 if bipolar else "C123417", "scale", label + " tap to ground", 6
        )
        if bipolar:
            self.rc(label + "Bias", block, R10, "midscale", "3V2 to FOOT tap", 6)
        self.local(
            label + "Clamp",
            block,
            "C47546",
            "discrete",
            "tap clamp",
            "1 ground, 2 3V2, 3 " + label + " tap",
        )
        if not scan:
            self.adc(block, label, label + " tap", pin)

    def adc(self, block, label, source, pin):
        self.gpio[pin] = label + " ADC" + str(pin - 40)
        self.rc(
            label + "ADC", block, R1, "sampling isolation", source + " via 1 kΩ to " + label + " ADC", 3.4
        )
        self.rc(label + "Hold", "time", C1, "sample reservoir", label + " ADC to ground", 3.4)
        self.path(block, "time", label + "ADC", "conditioned 0–3.2 V")

    def knob(self, label, action, span, pin):
        cid = "k" + label
        self.call("knob", "hand", cid, control=cid)
        self.control(
            cid, "hand", action, span, "retained, no detent", "100 kΩ linear, clockwise increases"
        )
        self.scaled(label, pin, scan=pin is None)

    def p128(self):
        self.gpio[6] = "internal pulse"
        self.path("time", "sense", "RATEclock", "0/3.2 V to CLK normal")
        self.rc("clockProtect", "sense", R1, "normal protection", "RATEclock to CLK TN", 5.25)
        self.rc("clockLow", "sense", R100, "boot inhibit", "RATEclock to ground", 3.4)
        self.path("hand", "sense", "+REF", "FOOT full-speed normal")
        self.rc("footProtect", "sense", "C99782", "normal protection", "+REF to FOOT TN", 10.25)
        self.sense("FOOT", "Signed travel per accepted pulse", "+5 V through 4.7 kΩ")
        self.scaled("FOOT", 40, True)
        self.knob("RATE", "Internal clock frequency", "0.5–20 Hz", 41)
        self.knob("WIDTH", "Requested gate high time", "1–40 ms", 42)
        self.event("GATE", "Width-limited pulse only for completed steps", 4)
        self.event("TURN", "2 ms on change of actual travel direction", 5)
        if self.a:
            self.gate("BRAKE", "High cancels gates and freezes signed residual", 2)
        if self.b:
            self.monitor("DRIVE", "5 V times absolute effective FOOT fraction", "0 V in deadband")

    def p129(self):
        for i in self.lanes:
            self.knob(
                "STEP" + str(i), "Divisor at stage " + str(i) + " for next lap", "five sectors 1–5", None
            )
        for bit in range(3):
            name = "ADDR" + str(bit)
            self.gpio[16 + bit] = name
            self.path("time", "hand", name, "3V2 scanner address")
            self.rc(name + "Off", "hand", R100, "startup scan", name + " to ground", 3.4)
        self.ic(
            "scanIC",
            "hand",
            "scan",
            "16 3V2, 6/7/8 ground, 11/10/9 ADDR0/1/2, 3 Z to SCAN",
            {"3V2": 3.4},
            "13 14 15 12 1 5 2 4".split(),
            ["STEP" + str(i) + " tap" for i in self.lanes],
            "ground",
        )
        self.adc("hand", "SCAN", "scanner Z", 40)
        self.event("HIT", "2 ms per eligible stage", 3)
        self.event("LAP", "2 ms at lap start including rests", 4)
        self.event("CLASH", "2 ms on all five natural qualifiers at lap start", 5)
        if self.a:
            self.gate("FILL", "High at start includes all stages for one lap", 2)
        if self.b:
            self.monitor("COUNT", "1 V per participant in current mask", "0 V before play or on rest")

    def p130(self):
        self.sense("SEL", "Select equal-width span at a boundary", span="0–5 V")
        self.scaled("SEL", 40)
        for i in range(1, 8):
            self.lever("CUT" + str(i), "End fragment after " + str(i), ["CUT", "JOIN"], 15 + i)
        self.event("HIT", "2 ms for every visit including repeats", 3)
        self.event("LAST", "2 ms on terminal note of chosen direction", 4)
        if self.a:
            self.gate("ONCE", "Queue one pass of the following span", 2)
        if self.b:
            self.lever("REV", "Latch reading direction at boundary", ["REV", "FWD"], 23)

    def monitor(self, label, action, idle):
        self.gpio[7] = "PWM for " + label
        self.path("time", "hand", "PWM", "46.875 kHz, logic to averaged voltage")
        self.rc("PWMlow", "hand", R100, "silent reset", "PWM to ground", 3.4)
        for k, source in (("1", "PWM"), ("2", "pole 1 buffer")):
            self.rc("poleR" + k, "hand", R10, "averager", source + " to pole " + k, 3.4)
            self.rc("poleC" + k, "hand", C10, "averager", "pole " + k + " to ground", 3.4)
        self.job("hand", AMP, "pole 1 follower, OUT to minus")
        self.job("hand", AMP, "pole 2 to plus, gain two to " + label)
        for k, source in (("F", label + " gain output"), ("G", "ground")):
            self.rc("gain" + k, "hand", R51, "monitor gain", source + " to pole 2 minus", 7)
        self.path("hand", "out", label, "averaged 0–5 V")
        self.output(label, action, idle, "0–5 V", True)

    def finish(self):
        self.common()
        for (block, code), jobs in self.jobs.items():
            for j in range(0, len(jobs), 4):
                self.ic(
                    block + code + str(1 + j // 4),
                    block,
                    code,
                    HEAD[code],
                    {"5V": 5.25} if code == NAND else DUAL,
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
        else:
            extra("rods", "mechanical", "Red direction light guide", 2)
        out = api["expand"](self.plan, {b["id"]: b["board"] for b in self.blocks}, self.key + ".csv")
        for b in self.blocks:
            b["instances"] = [n["id"] for n in out["population"]["needs"] if n["block"] == b["id"]]
        for k, c in self.controls.items():
            c["instance"] = out["front"][k]
        assert {c for c in self.controls if not c.startswith("extra-")} == set(self.expected["controls"])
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
            controls=[c for k, c in self.controls.items() if not k.startswith("extra-")],
            supplemental=[c for k, c in self.controls.items() if k.startswith("extra-")],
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
        by_id = {instance: line for line in row["population"]["lines"] for instance in line["instances"]}
        for c in row["controls"] + row["supplemental"]:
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
        if expected["circuit_group"] != "C26":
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
