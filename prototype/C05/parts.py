"""Electrical obligations, before package rollup. All local circuits live on Front."""

from collections import defaultdict
from pathlib import Path
import json, sys
from runpy import run_path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from prototype.shared.contract import ROLES, catalog
from prototype.shared.circuits import check_circuit

api = run_path(str(HERE.parent / "circuit-tools/validate.py"))
parts = api["recipes"]["PARTS"]
local = json.loads((HERE / "candidates.json").read_text())
R1, R4, R10, R20, R51, R100, R1M = "C106235 C99782 C98220 C105575 C861458 C14675 C105578".split()
C1, C10, C100, C1U = "C163508 C85973 C14663 C15849".split()
dual = {"VCC": 12, "VEE": 12}
logic = {"5V": 5.25}
# Part, rails, slot order, terminal functions, parking.
packages = {
    "amp": (
        "C2057327",
        dual,
        "1/2/3 7/6/5 8/9/10 14/13/12",
        "OUT, minus, plus. 4 VCC 11 VEE",
        "plus grounded, local unity, unloaded",
    ),
    "cmp": (
        "C2869777",
        {"VCC": 12},
        "1/2/3 7/6/5",
        "collector, minus, plus. 8 VCC 4 GND",
        "plus grounded, minus CREF, open collector",
    ),
    "nand": (
        "nand",
        logic,
        "1/2/3 4/5/6 9/10/8 12/13/11",
        "A, B, Y. 14 5V 7 GND",
        "inputs grounded, output open",
    ),
    "ff": (
        "ff",
        logic,
        "1/2/3/4/5/6 13/12/11/10/9/8",
        "clear low, D, clock, preset low, Q, complement. 14 5V 7 GND",
        "preset and clear high, D and clock low, outputs open",
    ),
    "mux": (
        "mux",
        dual,
        "3/1/2 14/16/15 11/9/10 6/8/7",
        "S, positive select, D. 13 VCC 4 VEE 5 GND 12 isolated",
        "ground all three",
    ),
    "vca": (
        "vca",
        dual,
        "2/3/4 7/6/5 10/11/12 15/14/13",
        "input current, control, output current. 16 VCC 9 VEE 8 GND 1 open AB",
        "current ports and control grounded",
    ),
}


def selection(code):
    if code in parts:
        fields, refs, gaps = api["candidate"](code)
        return dict(**fields, gaps=gaps), refs
    item = local[code].copy()
    refs = item.pop("refs")
    item.update(supplier="Thonk" if code == "vca" else "JLCPCB", suffix=item["mpn"])

    def gap(field, c, r):
        return dict(field=field, consequence=c, resolve=r)

    gaps = [
        gap(
            "assembly",
            "Service route unconfirmed",
            "Review standard assembly, Global Sourcing, then approved consignment",
        ),
        gap(
            "application",
            "Timing or dynamic load may exceed " + item["mpn"] + " limits",
            "Check stated test at hot and cold corners against exact package tables",
        ),
    ]
    if code == "vca":
        gaps.append(
            gap(
                "order_code",
                "SKU does not specify tube packing",
                "Obtain supplier confirmation of SSI2164S-TU before consignment",
            )
        )
    sources = []
    for i, (url, rev, loc, date) in enumerate(refs):
        fields = ["manufacturer", "mpn", "package"] + (
            ["supplier", "order_code"] if i else ["value_spec", "rating", "tolerance", "suffix"]
        )
        state = (
            ("UNSOURCED" if code == "vca" else "CONFIRMED - distributor identity only")
            if i
            else "NEEDS BENCH"
        )
        sources.append(
            dict(
                id=f"event-{code}-{i}",
                url=url,
                authority="supplier" if i else "manufacturer",
                revision=rev,
                locator=loc,
                date=date,
                verdict=state,
                conditions=" · ".join(f"{f}={item[f]}" for f in fields)
                + (
                    " · identity only"
                    if i
                    else " · verify 5 V logic or protected ±11.3 V application separately"
                ),
            )
        )
    return (
        dict(
            **item,
            assembly="unresolved",
            gaps=gaps,
            rationale="Selected for the named terminal function under the report assumptions",
        ),
        sources,
    )


class Ledger:
    def __init__(self, spec):
        self.key = spec["key"]
        self.spec = spec
        self.n = int(self.key[1:4])
        self.a = self.key.endswith("-A")
        self.b = self.key.endswith("-B")
        self.cpu = self.n in [21, 23, 24]
        self.plan = dict(version=1, calls=[], local=[], extras=[])
        self.jobs = defaultdict(list)
        self.blocks = {}
        self.edges = []
        self.controls = []
        self.pins = []

    def block(self, k, domain, purpose, behavior, topology):
        self.blocks[k] = dict(
            id=k,
            domain=domain,
            purpose=purpose,
            behavior=behavior,
            topology=topology,
            board="Rear" if k in ["power", "engine"] else "Front",
            instances=[],
        )

    def path(self, x, y, s, t):
        self.edges.append(
            dict(
                source=x,
                destination=y,
                signal=s,
                kind=t,
                output=x + " sends " + s,
                input=y + " receives " + s,
                link=None,
            )
        )

    def call(self, k, b, uid, **kw):
        self.plan["calls"].append(dict(id=uid, block=b, recipe=k, **kw))

    def add(self, uid, b, code, kind, role, pins, **kw):
        selected, sources = selection(code)
        need = dict(id=uid, kind=kind, block=b, role=role, terminals=pins)
        self.plan["local"].append(
            dict(
                id=uid,
                need=need,
                selection=selected,
                sources=sources,
                reason=role + " for " + self.key + " · " + pins,
                test="Verify "
                + uid
                + " under the stated experiment, including polarity, timing and rail loading",
                **kw,
            )
        )

    def rc(self, k, b, code, role, pins, v=5.25):
        limits = (
            parts[code]["limits"]
            if code in parts
            else (dict(V=75, W=0.1, ohm=499, pct=1) if code == "z" else dict(V=50))
        )
        self.add(k, b, code, "passive", role, pins, stress=v, limits=limits)

    def job(self, b, f, s):
        self.jobs[b, f].append(s)

    def pack(self):
        for (block, f), jobs in self.jobs.items():
            code, rails, slots, pins, idle = packages[f]
            slots = slots.split()
            size = len(slots)
            for i in range(0, len(jobs), size):
                uid = f"{block}_{f}{i//size+1}"
                caps = {rail: uid + "_" + rail for rail in rails}
                for rail, v in rails.items():
                    self.rc(
                        caps[rail], block, C100, "rail bypass", uid + " " + rail + " to ground", v
                    )
                group = jobs[i : i + size]
                alloc = dict(
                    instance=uid,
                    capacity=size,
                    used=[dict(slot=s, function=j) for s, j in zip(slots, group)],
                    unused=[dict(slot=s, function=idle) for s in slots[len(group) :]],
                    bypass=list(caps.values()),
                )
                self.add(
                    uid,
                    block,
                    code,
                    "ic",
                    block + " " + f,
                    pins,
                    allocation=alloc,
                    rails=caps,
                    programming=None,
                )

    def mates(self):
        crossings = [
            e
            for e in self.edges
            if self.blocks[e["source"]]["board"] != self.blocks[e["destination"]]["board"]
        ]
        for i in range(0, len(crossings), 2):
            group = crossings[i : i + 2]
            self.path("power", "receive", "GND", "dedicated return")
            group.append(self.edges[-1])
            key = "pair" + str(i // 2 + 1)
            for e in group:
                e["link"] = key
            self.call("stack", "power", key, other="receive", signals=[e["signal"] for e in group])

    def finish(self):
        def extra(key, description, qty, category="mechanical", controls=None):
            if qty:
                self.plan["extras"].append(
                    dict(
                        id=key,
                        category=category,
                        description=description,
                        qty=qty,
                        controls=controls or [],
                    )
                )

        for prefix, label in [
            ("i", "Black nut and silver 6 × 9 × 0.5 washer"),
            ("o", "Red nut and silver 6 × 9 × 0.5 washer"),
            ("t", "Lever washer, nut and 1.4 mm spacer set"),
            ("k", "Jtung LS10125ZW D insert with line opposite flat"),
        ]:
            ids = [x for x in self.spec["controls"] if x.startswith(prefix)]
            extra(prefix + "Kit", label, len(ids), "finish", ids)
        extra("face", "Grounded 1.5 mm black 3U panel", 1)
        extra("posts", "12 mm removable insulating standoff", 4)
        extra("fix", "Stack screw", 8)
        extra("rack", "Rack screw and washer set", 2)
        extra("lead", "Shrouded rack ribbon", 1, "lead")
        if self.cpu:
            extra("debug", "3V2 SWD service lead", 1, "lead")
        self.pack()
        self.mates()
        out = api["expand"](
            self.plan, {k: v["board"] for k, v in self.blocks.items()}, self.key + ".csv"
        )
        for n in out["population"]["needs"]:
            self.blocks[n["block"]]["instances"].append(n["id"])
        for c in self.controls:
            c["instance"] = out["front"][c["id"]]
        return dict(
            key=self.key,
            family=self.spec["family"],
            delta=self.spec["delta"],
            scope="proposal",
            version=1,
            hold=True,
            tests="NOT RUN",
            analysis=self.key + ".md",
            controls=self.controls,
            supplemental=[],
            population=out["population"],
            sources=out["sources"],
            diagram=dict(
                drawing=self.key + ".md", blocks=list(self.blocks.values()), edges=self.edges
            ),
        )
