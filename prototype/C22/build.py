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
ti(
    "dac",
    "DAC80502DRXR",
    "WSON-10 (DRX)",
    "C1880990",
    "dual 16 bit DAC",
    "2.7–5.5 V",
    "dac80502",
    "SBAS793A",
    "PDF 2 / 3 pin functions, §7.3, §7.9, §8.3.1–3, I2C §8.5.1.2.3, tables 4, 11–16",
    "DAC80502DRXR",
)
added["vca"]["refs"].append(
    [
        "https://www.thonk.co.uk/shop/ssi2164/",
        "Listing " + today,
        "SKU Ecomp_Chip_SSI_2164_Red, SOP/SOIC-16, tube suffix absent",
        today,
    ]
)
added["vca"]["order_code"] = "Ecomp_Chip_SSI_2164_Red"


def identity(code):
    if code in parts:
        fields, refs, gaps = api["candidate"](code)
        return dict(**fields, gaps=gaps), refs
    item = added[code].copy()
    refs = item.pop("refs")
    service = "Thonk" if code == "vca" else "JLCPCB"
    item.update(suffix=item["mpn"], supplier=service)
    gaps = [
        dict(
            field="assembly",
            consequence="No package or process reservation",
            resolve="Check JLCPCB standard first, then Global Sourcing and exact consignment",
        )
    ]
    if code == "vca":
        gaps.append(
            dict(
                field="order_code",
                consequence="SOP listing does not distinguish tube from reel",
                resolve="Request written SSI2164S-TU tube confirmation before consignment",
            )
        )
    if code == "scan":
        gaps.append(
            dict(
                field="suffix",
                consequence="Distributor mirror does not bind ,118 packing",
                resolve="Get Nexperia 12NC and packing statement for C5645",
            )
        )
    sources = []
    for index, (url, revision, locator, date) in enumerate(refs):
        fields = ["manufacturer", "mpn", "package"]
        if index:
            fields.extend(["supplier", "order_code"])
            verdict = "UNSOURCED" if code == "vca" else "CONFIRMED - distributor identity only"
        else:
            fields.extend(["suffix", "value_spec", "tolerance", "rating"])
            verdict = "UNSOURCED" if code == "scan" else "NEEDS BENCH"
        conditions = " · ".join(f"{k}={item[k]}" for k in fields)
        sources.append(
            dict(
                id=f"lane-{code}-{index}",
                authority="supplier" if index else "project" if code == "scan" else "manufacturer",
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
    "vca": ["2/3/4", "7/6/5", "10/11/12", "15/14/13"],
}
HEAD = {
    AMP: "OUT/−/+ · 4 VCC, 11 VEE",
    SW: "S/SEL/D · 13 VCC, 4 VEE, 5 GND, 12 NC",
    NAND: "A/B/Y · 14 +5 V, 7 GND. INV means both inputs tied together",
    "vca": "IIN/VC/IOUT · 16 VCC, 9 VEE, 8 GND, 1 open for AB",
}
PARK = {
    AMP: "plus ground, local unity feedback, OUT isolated",
    SW: "S, D, SEL grounded",
    NAND: "both inputs ground, output isolated",
    "vca": "IIN, VC and IOUT grounded",
}


class Build:
    def __init__(self, expected):
        self.expected = expected
        self.key = expected["key"]
        self.num = int(self.key[1:4])
        self.a, self.b = self.key.endswith("-A"), self.key.endswith("-B")
        self.cpu = self.num in (106, 110)
        self.n = [6, 8, 5, 4, 6][self.num - 106]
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
        limits = (
            parts[code]["limits"]
            if code in parts
            else (dict(V=75, W=0.1, ohm=499, pct=1) if code == "z" else dict(V=50))
        )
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
            else dict(normal=normal, reason="Follow only the local send when the loop is empty")
        )
        self.call("gate" if gate else "input", "sense", cid, control=cid, **extra)
        self.control(
            cid,
            "sense",
            action,
            "0–5 V rising logic" if gate else span,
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
        self.control(
            cid, "hand", action, span, "physical position, no detent", "10 kΩ linear", lamp=lamp
        )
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
            "Scanned controls and event scheduler"
            if self.cpu
            else "Decoded counter with delayed turn-on",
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
        self.call("threshold", "sense", "threshold")
        self.path("rack", "time", "VCC" if self.cpu else "5V", "power")
        self.path("rack", "time", "GND", "return")
        for s in ("VCC", "VEE", "GND", "5V"):
            self.path("rack", "sense", s, "supply or return")
        for dst in ("out", "route", "hand"):
            self.path("sense", dst, "protected rails and return", "power distribution")
        self.sense("CLK", "Rising step request", gate=True)
        self.sense("RST", "High resets and wins over clock", gate=True)
        self.path("sense", "route", self.details["inputs"], "buffered analog")
        self.path("route", "out", self.details["outputs"], "analog or event")
        if self.cpu:
            self.processor()
        else:
            self.counter()
        getattr(self, "p" + str(self.num))()

    def processor(self):
        self.call("processor", "time", "brain")
        self.path("time", "sense", "3V2", "logic clamp supply")
        self.path("sense", "hand", "3V2", "track supply")
        self.path("hand", "time", "SCAN", "0–3.2 V via 1 kΩ")
        for bit in range(3):
            self.path("time", "hand", "ADDR" + str(bit), "logic")
            self.rc("addr" + str(bit), "hand", R100, "address reset", "S" + str(bit) + " pull down", 3.4)
        self.ic(
            "read",
            "hand",
            "scan",
            "16 3V2, 6/7/8 ground, 11/10/9 address LSB first, 3 Z to SCAN",
            {"3V2": 3.4},
            "13 14 15 12 1 5 2 4".split(),
            ["wiper " + str(i) for i in self.lanes],
            "ground input",
        )
        self.rc("readR", "hand", R1, "acquisition damping", "Z to SCAN", 3.4)
        self.rc("readC", "time", C10, "acquisition reservoir", "ADC0 to ground", 3.4)
        for i in self.lanes:
            self.path("time", "hand", "L" + str(i), "step LED drive")
            self.rc("lampDown" + str(i), "hand", R100, "startup dark", "L" + str(i) + " to ground", 3.4)
        if self.num == 110 or self.b:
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
                ["gain X", "gain Y"] if self.num == 110 else ["captured height"],
                "zero code, DBCheck monitor only",
            )
            self.rc("dacBulk", "route", Cbulk, "DAC supply storage", "pin 1 to ground", 3.4)
            self.rc("dacRef", "route", Cbulk, "reference filter", "pin 10 to ground", 2.6)

    def counter(self):
        def inv(job):
            self.job("time", NAND, job)

        self.ic(
            "wheel",
            "time",
            "count",
            "16 +5 V, 8/13 ground, 14 qualified clock, 15 reset, 12 isolated",
            {"5V": 5.25},
            "3 2 4 7 10 1 5 6 9 11".split(),
            ["lane " + str(i) for i in self.lanes] + ["wrap reset request"],
        )
        self.rc("rise", "time", R100, "startup delay", "5V to READY")
        self.rc("stable", "time", Cbulk, "startup delay", "READY to ground")
        self.local("discharge", "time", "diode", "discrete", "restart", "anode READY, cathode 5V")
        inv("INV RST to /RST")
        inv("READY and /RST to INIT high during reset")
        inv("INV INIT to RUN")
        self.rc("wrapR", "time", R10, "reset stretch", "Qn to WRAP")
        self.rc("wrapC", "time", C1, "reset stretch", "WRAP to ground")
        inv("INV WRAP to /WRAP")
        inv("RUN and /WRAP to counter reset")
        self.rc("clockR", "time", R10, "reset priority", "CLK to DELAY")
        self.rc("clockC", "time", C1, "reset priority", "DELAY to ground")
        inv("INV DELAY to /TICK")
        if self.num == 109:
            inv("INV /TICK to RAWTICK")
            inv("INV CLK to /CLK")
            inv("/CLK and /TICK to NOTLOW")
            inv("INV NOTLOW to LOW")
            inv("LOW and RUN to /SET")
            inv("/SET and /ARMED to ARMED")
            inv("RUN and ARMED to /ARMED")
            inv("ARMED and RAWTICK to /STEP")
            inv("INV /STEP to TICK")
        else:
            inv("INV /TICK to TICK")
        for i in self.lanes:
            k = str(i)
            self.rc("lateR" + k, "time", R10, "nonoverlap", "Q" + str(i - 1) + " to late " + k)
            self.rc("lateC" + k, "time", C1, "nonoverlap", "late " + k + " to ground")
            inv("Q" + str(i - 1) + " and late " + k + " to /L" + k)
            inv("INV /L" + k + " to L" + k)
            self.path("time", "hand", "L" + k, "qualified one-hot")
        self.path("hand", "route", "L1…L" + str(self.n), "switch enables")

    def invert(self, uid, source, output, plus="ground"):
        self.rc(uid + "In", "route", R51, "inverting input", source + " to " + uid + " minus", 12)
        self.rc(uid + "Fb", "route", R51, "closed loop", output + " to " + uid + " minus", 12)
        self.rc(uid + "Cf", "route", "C105620", "HF feedback", output + " to " + uid + " minus", 12)
        self.job("route", AMP, uid + " minus, plus " + plus + " → " + output)

    def vca(self, chip, jobs):
        self.ic(chip, "route", "vca", HEAD["vca"], DUAL, PINS["vca"], jobs, PARK["vca"])
        for j, job in enumerate(jobs):
            k = chip + str(j + 1)
            self.rc(k + "In", "route", R51, "cell input", job.split("/")[0] + " to " + k + " IIN", 12)
            self.rc(k + "Z", "route", "z", "cell compensation", k + " IIN to RC knee", 1)
            self.rc(k + "C", "route", "zc", "cell compensation", k + " RC knee to ground", 12)

    def tia(self, name, node):
        for code, tail in [(R51, "R"), ("C105620", "C")]:
            self.rc(name + tail, "route", code, "transimpedance", name + " to " + node, 12)
        self.job("route", AMP, node + " at minus, plus ground → " + name)

    def p106(self):
        if self.a:
            self.sense(
                "FREEZ", "High retains the committed permutation, low arms the next lap", gate=True
            )
        for i in self.lanes:
            k = str(i)
            self.slider(
                i,
                "R",
                "Raise to play source " + k + " later next lap",
                "low ground, high 3V2",
                "up increases rank 0–1",
            )
            self.sense("IN" + k, "Source CV tied to column " + k)
            self.output("G" + k, "2 ms trigger for source " + k, "low", "0 or 3.2 V")
            self.path("time", "route", "SEL" + k, "3V2 SPST")
            self.path("time", "out", "G" + k, "2 ms trigger")
            self.rc("gDown" + k, "out", R100, "quiet start", "G" + k + " logic to ground", 3.4)
            self.rc(
                "isolate" + k,
                "route",
                R1,
                "overlap protection",
                "IN" + k + " buffer to switch source",
                6,
            )
            self.rc("selDown" + k, "route", R100, "switch inhibit", "SEL" + k + " to ground", 3.4)
            self.job("route", SW, "isolated IN" + k + " / SEL" + k + " / BUS node")
        self.rc("rest", "route", R1M, "open bank default", "BUS node to ground", 12)
        self.path("time", "out", "LAP", "first item pulse")
        self.rc("lapDown", "out", R100, "quiet start", "LAP logic to ground", 3.4)
        self.output("LAP", "2 ms at sorted slot one", "low", "0 or 3.2 V")
        self.output("BUS", "Selected CV with no rank gain", "0 V before play", cv=True)
        if self.b:
            self.rc("accentFb", "route", R51, "accent feedback", "accent to minus")
            self.rc("accentG", "route", R51, "accent gain", "minus to ground")
            self.job("route", AMP, "DA on plus, gain two to accent")
            self.job("route", SW, "accent / VALID / RANK driver input")
            self.rc("rankLow", "route", R1M, "accent discharge", "RANK driver input to ground", 5.25)
            self.output(
                "RANK",
                "Latched fader height on the played column",
                "holds until next event, reset zero",
                "0–5 V",
                True,
            )

    def p107(self):
        self.call("reference", "hand", "ref")
        self.path("hand", "route", "+REF", "POS ladder feed")
        self.sense("IN", "Signal divided between selected destination and dry path")
        self.path("sense", "hand", "IN", "buffered track feed")
        self.path("hand", "route", "LV1…LV8", "attenuated taps")
        if self.a:
            self.switch(
                "TAIL",
                "Choose refresh behavior",
                ["HOLD", "CLEAR"],
                "2 TAIL, 1 ground, 3 +5 V via 1k",
            )
            self.rc("tailDrive", "hand", R1, "contact limit", "5V to throw 3")
            self.rc("tailPull", "hand", R100, "contact default", "TAIL to ground")
            self.rc("tailR", "hand", R10, "bounce filter", "TAIL to mode")
            self.rc("tailC", "hand", Cbulk, "bounce filter", "mode to ground")
            self.path("hand", "time", "mode", "filtered hold request")
            self.job("time", NAND, "mode and RUN to TRACKALL")
            self.job("time", NAND, "INV TRACKALL to HOLD")
        for i in self.lanes:
            k = str(i)
            self.slider(
                i,
                "LV",
                "Raise to divert more of slice " + k,
                "low ground, high buffered IN",
                "up increases send 0–1",
            )
            self.job("route", SW, "LV" + k + " / L" + k + " / raw" + k)
            self.rc("bleed" + k, "route", R1M, "idle discharge", "raw" + k + " to ground", 12)
            self.job("route", AMP, "raw" + k + " follower → tap" + k)
            self.rc("mix" + k, "route", R51, "dry subtraction", "tap" + k + " to DRY minus", 12)
            self.rc("match" + k, "route", R51, "dry balance", "DRY plus to ground", 12)
            if self.b:
                self.rc("wet" + k, "route", R51, "live wet sum", "tap" + k + " to SUM", 12)
            self.rc("dumpR" + k, "time", R1, "delayed clear", "/L" + k + " to release" + k)
            self.rc("dumpC" + k, "time", C1, "delayed clear", "release" + k + " to ground")
            self.job("time", NAND, "/L" + k + " and release" + k + " to /DUMP" + k)
            self.job("time", NAND, "INV /DUMP" + k + " to DUMP" + k)
            self.path("time", "route", "DUMP" + k, "delayed idle clamp")
            self.rc("dumpLimit" + k, "route", R1, "discharge limit", "raw" + k + " to clear" + k, 6)
            self.job("route", SW, "clear" + k + " / DUMP" + k + " / ground")
            self.rc(
                "ladder" + k,
                "route",
                R10,
                "address ladder",
                "tap P" + str(i - 1) + " to " + ("P" + k if i < 8 else "+REF"),
            )
            self.job("route", SW, "P" + str(i - 1) + " / L" + k + " / position, P0 grounded")
            if self.a:
                self.job("time", NAND, "/L" + k + " and HOLD to SAMPLE" + k)
                self.path("time", "route", "SAMPLE" + k, "track when high")
                self.rc(
                    "limit" + k,
                    "route",
                    "C4049550",
                    "charge limit",
                    "tap" + k + " to acquisition " + k,
                    10,
                )
                self.job("route", SW, "acquisition " + k + " / SAMPLE" + k + " / memory " + k)
                for j in "ab":
                    self.rc("store" + k + j, "route", C10, "storage", "memory " + k + " to ground", 10)
            self.output(
                "OUT" + k,
                "Drive " + ("memory " if self.a else "tap ") + k,
                "last sample in hold, otherwise zero" if self.a else "zero",
            )
        self.rc("posIdle", "route", R1M, "address discharge", "position to ground")
        self.rc("dryIn", "route", R51, "dry balance", "IN to DRY plus", 12)
        self.rc("dryFb", "route", R51, "dry feedback", "DRY to DRY minus", 12)
        self.rc("dryCf", "route", "C105620", "dry compensation", "DRY to DRY minus", 12)
        self.rc("dryMatch", "route", "C105620", "dry balance", "DRY plus to ground", 12)
        self.job("route", AMP, "DRY plus and minus balanced nine-arm difference → DRY")
        if self.b:
            self.tia("negativeWet", "SUM")
            self.invert("restore", "negativeWet", "WET")
        self.output("DRY", "Filtered IN less filtered live taps", "tends to filtered IN during blank")
        self.output(
            "POS",
            "Eight address voltages, first is zero",
            "decays during blank, read after 1 ms",
            "0–4.375 V nominal",
            True,
        )
        if self.b:
            self.output("WET", "Sum before individual jack drivers", "zero in blank")

    def p108(self):
        self.call("reference", "hand", "ref")
        self.path("hand", "route", "±REF", "complement and servo reference")
        self.path("hand", "route", "reversible weights", "five switch commons")
        self.sense("A", "Left at low direct weight", span="±4 V")
        self.sense("B", "Right at low direct weight", span="±4 V")
        for k, src in [("U", "+REF"), ("D", "ground")]:
            self.rc("center" + k, "hand", R51, "mirror midpoint", src + " to center")
        self.job("hand", AMP, "center follower → HALF, isolated from five inputs")
        for i in self.lanes:
            k = str(i)
            self.slider(
                i,
                "PAN",
                "Raise to exchange A and B when direct",
                "low ground, high +REF",
                "up increases weight 0–1",
            )
            self.job("hand", AMP, "PAN" + k + " follower → X" + k)
            self.rc("direct" + k, "hand", R51, "mirror input", "X" + k + " to mirror minus")
            self.rc("mirror" + k, "hand", R51, "mirror feedback", "M" + k + " to mirror minus")
            self.job("hand", AMP, "plus HALF, mirror minus " + k + " → M" + k + " = 5 − X" + k)
            self.switch(
                "SWP" + k,
                "Reflect only weight " + k,
                ["MIRROR", "DIRECT"],
                "2 W" + k + ", 1 buffered X" + k + ", 3 mirror M" + k,
            )
            self.rc("protect" + k, "hand", R1, "switch isolation", "W" + k + " to select " + k)
            self.job("route", SW, "select " + k + " / L" + k + " / selected weight")
        self.rc("defaultW", "route", R1M, "break default", "selected weight to ground")
        self.job("route", AMP, "selected weight follower → target")
        if self.b:
            self.control(
                "kSLEW",
                "hand",
                "Clockwise increases transition time",
                "continuous, no click",
                "physical position",
                "100 kΩ rheostat",
            )
            self.local(
                "glide",
                "hand",
                "C5830005",
                "front",
                "continuous",
                "1 target, 2 joined to 3 for clockwise increasing resistance",
                control="kSLEW",
            )
            self.path("route", "hand", "target", "buffered glide drive")
            self.path("hand", "route", "W", "filtered weight")
            self.rc("floor", "hand", R1, "minimum slew", "terminal 3 to glide node")
            self.rc("slew", "hand", Cbulk, "shared time base", "glide node to ground")
            self.job("hand", AMP, "glide node follower → W")
        self.path("hand", "route", "HALF", "mirror midpoint")
        self.invert("complement", "W" if self.b else "target", "D", "HALF")
        for name, source, left, right in [
            ("stay", "D", "A", "B"),
            ("swap", "W" if self.b else "target", "B", "A"),
        ]:
            self.vca(
                name, ["−REF/VC/servo node", left + "/VC/left current", right + "/VC/right current"]
            )
            self.rc(name + "Set", "route", R51, "servo demand", source + " to " + name + " servo node")
            self.rc(name + "Int", "route", "cc", "servo compensation", name + " drive to servo node", 12)
            self.rc(
                name + "Ctl",
                "route",
                "C99782",
                "control current limit",
                name + " rectified drive to three VC pins",
                12,
            )
            self.local(
                name + "Up",
                "route",
                "diode",
                "discrete",
                "positive servo",
                "anode " + name + " drive, cathode to 4.7k",
            )
            self.local(
                name + "Clamp",
                "route",
                "C2500",
                "discrete",
                "servo clamp",
                "1 and 2 ground, 3 " + name + " servo node",
            )
            self.job("route", AMP, name + " inverting servo node, plus ground → drive")
        for k, side in [("L", "left"), ("R", "right")]:
            self.tia("neg" + k, side + " current")
            self.invert("phase" + k, "neg" + k, k)
            self.output(k, side + " speaker feed", "continues with step one on reset", "±4 V")
        if self.a:
            for k, src in [("L", "L"), ("G", "ground")]:
                self.rc("diff" + k, "route", R51, "difference divider", src + " to balanced L", 12)
            self.rc(
                "diffMatch",
                "route",
                "C105620",
                "common-mode balance",
                "balanced L to ground parallel to diffG",
                12,
            )
            self.invert("difference", "R", "DIFF", "balanced L")
            # Same board. Use the remaining hand amplifier channel with both paths named.
            self.job("hand", AMP, self.jobs["route", AMP].pop())
            self.path("route", "hand", "DIFF plus and minus", "local balanced sense pair")
            self.path("hand", "route", "DIFF", "difference output and feedback")
            self.output("DIFF", "Mono L minus R", "zero at matched center", "±8 V")

    def p109(self):
        self.sense("IN", "Dry bus and source for all four loops")
        self.path("sense", "hand", "dry and returns", "five buffered track sources")
        self.path("hand", "route", "mix1…4", "interpolated voltages")
        self.path("out", "sense", "send normals 1…4", "before tip limits")

        self.ic(
            "attack",
            "time",
            "C133954",
            "16 +5 V, 8 GND. Q/A/B/clear/CX/RXCX, complementary outputs isolated",
            {"5V": 5.25},
            ["13/1/2/3/14/15", "5/9/10/11/6/7"],
            ["A ground, B TICK, clear ARMED, Q HIT"],
            "A B clear grounded, timing and outputs isolated",
        )
        self.rc("hitR", "time", "C163425", "pulse width", "5V to pin 15")
        self.rc("hitC", "time", C10, "pulse width", "pin 14 to 15")
        self.path("time", "out", "HIT", "positive pulse")
        self.output("HIT", "Attack marker, independent of wet level", "low", "0 or 5 V")
        for i in self.lanes:
            k = str(i)
            self.job("route", SW, "IN / L" + k + " / send " + k)
            self.rc("silent" + k, "route", R100, "idle send", "send " + k + " to ground", 10)
            self.output("S" + k, "Effect feed " + k, "zero")
            self.rc(
                "norm" + k,
                "sense",
                "C4049550",
                "insertion protection",
                "S" + k + " driver to R" + k + " TN",
                24,
            )
            self.sense("R" + k, "Effect return " + k, "S" + k + " pre-limit through 1.5 kΩ")
            self.slider(
                i,
                "SEND",
                "Raise return fraction on beat " + k,
                "low buffered IN, high buffered R" + k,
                "up increases wet mix 0–1",
            )
            self.rc(
                "mixProtect" + k,
                "route",
                R1,
                "overlap protection",
                "SEND" + k + " wiper to mix switch",
                6,
            )
            self.job("route", SW, "protected SEND" + k + " wiper / L" + k + " / BLEND")
            if self.a:
                self.path("time", "route", "/L" + k, "inactive enable")
                self.rc(
                    "tailIn" + k,
                    "route",
                    "C122538",
                    "inactive send weight",
                    "R" + k + " buffer to tail switch",
                    12,
                )
                self.job("route", SW, "tail resistor " + k + " / /L" + k + " / tail sum")
        self.rc("mixIdle", "route", R1M, "break default", "BLEND to ground", 10)
        if self.a:
            for k in "abcd":
                self.rc(
                    "tailGain" + k, "route", "C122538", "quarter gain", "negative tail to tail sum", 12
                )
            self.rc("tailHF", "route", "C105620", "tail bandwidth", "negative tail to tail sum", 12)
            self.job("route", AMP, "tail sum minus, plus ground → negative tail")
            self.invert("tailRestore", "negative tail", "TAIL")
            self.output("TAIL", "One quarter of each inactive return", "zero with empty idle loops")
        if self.b:
            self.sense("BYP", "High selects dry at OUT, low restores BLEND", gate=True)
            self.job("time", NAND, "INV BYP to /BYP")
            for k, control, source in [("dry", "BYP", "IN"), ("wet", "/BYP", "BLEND")]:
                self.path("time", "route", k + "On", "delayed bypass control")
                self.rc(k + "R", "time", R10, "break delay", control + " to delayed " + k)
                self.rc(k + "C", "time", C1, "break delay", "delayed " + k + " to ground")
                self.job("time", NAND, control + " and delayed " + k + " to /" + k + "On")
                self.job("time", NAND, "INV /" + k + "On to " + k + "On")
                self.job("route", SW, source + " / " + k + "On / FINAL")
            self.rc("bypIdle", "route", R1M, "break default", "FINAL to ground", 10)
        self.output(
            "OUT",
            "Monitor " + ("FINAL" if self.b else "BLEND"),
            "brief break toward zero on address change",
        )

    def p110(self):
        if self.a:
            self.sense(
                "LOCK",
                "High cancels fade, holds owner or inhibits start through reset. Low arms a fresh clock",
                gate=True,
            )
        for i in self.lanes:
            k = str(i)
            self.slider(
                i,
                "FADE",
                "Raise to start leaving IN" + k + " earlier",
                "low ground, high 3V2",
                "up increases overlap 0–1",
            )
            self.sense("IN" + k, "Beat " + k + " signal")
        for bank in "XY":
            for i in self.lanes:
                sel = bank + str(i)
                self.path("time", "route", sel, "one-hot enable")
                self.rc(sel + "Low", "route", R100, "boot inhibit", sel + " to ground", 3.4)
                self.rc(
                    "isolate" + sel,
                    "route",
                    R1,
                    "overlap protection",
                    "IN" + str(i) + " buffer to " + sel + " source",
                    6,
                )
                self.job("route", SW, "isolated IN" + str(i) + " / " + sel + " / " + bank)
            self.rc(bank + "Idle", "route", R1M, "bank release", bank + " to ground", 10)
            self.job("route", AMP, bank + " follower → buffered " + bank)
            self.job("route", SW, "buffered " + bank + " / VALID / safe" + bank)
            self.rc(
                "safe" + bank + "Low",
                "route",
                R100,
                "isolation discharge",
                "safe" + bank + " to ground",
                10,
            )
            for tag, start, count, end in [
                ("Top", "3V2", 3, "plus"),
                ("Foot", "ground", 2, "plus"),
                ("Feed", "DA" if bank == "X" else "DB", 2, "minus"),
                ("Loop", "VC" + bank, 3, "minus"),
            ]:
                for j in range(count):
                    self.rc(
                        bank + tag + str(j),
                        "route",
                        R51,
                        "gain law " + tag,
                        f"{bank} {start} to {end}, series {j + 1} of {count}",
                        5.25,
                    )
            self.job(
                "route", AMP, bank + " bias plus and ratio minus → VC" + bank + " (3V2 − 1.5 × DAC)"
            )
        self.vca("pair", ["safeX/VCX/IX", "safeY/VCY/IY"])
        self.tia("negX", "IX")
        self.tia("negY", "IY")
        for k in "XY":
            self.rc("sum" + k, "route", R51, "sum weight", "neg" + k + " to sum minus", 12)
        self.tia("OUT", "sum minus")
        self.output("OUT", "Positive sum of both weighted signals", "muted until clock")
        self.path("time", "out", "NEXT", "2 ms pulse")
        self.rc("nextIdle", "out", R100, "boot inhibit", "NEXT logic to ground", 3.4)
        self.output(
            "NEXT",
            "One rise requested per onset, simultaneous and sub-3 ms requests unresolved",
            "low",
            "0 or 3.2 V",
        )
        if self.b:
            for k in "XY":
                self.path("time", "route", "take" + k, "incoming gate")
                self.rc(
                    "take" + k + "Low", "route", R100, "boot inhibit", "take" + k + " to ground", 3.4
                )
                self.job("route", SW, "neg" + k + " / take" + k + " / incoming")
            self.rc("incomingIdle", "route", R1M, "pair blanking", "incoming to ground", 10)
            self.invert("polarity", "incoming", "PAIR")
            self.rc("pairLimit", "route", "C4049550", "output limit", "PAIR inverter to tip", 24)
            self.local(
                "pairJack",
                "out",
                "C56407603",
                "front",
                "output",
                "T limited PAIR, S ground, TN isolated",
                control="oPAIR",
            )
            self.control(
                "oPAIR",
                "out",
                "Incoming contribution from onset through takeover",
                "±5 V",
                "zero between transitions",
                "≥100 kΩ, ≤500 pF including cable, one destination",
            )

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

        for edge in self.edges:
            if edge["signal"] == "SDA":
                edge["link"] = next(e["link"] for e in self.signals if e["signal"] == "SDA")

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
        if expected["circuit_group"] != "C22":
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
