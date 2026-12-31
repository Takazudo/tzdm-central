"""Offline tests of the tile tools on one existing version, in a temporary directory.

python3 prototype/board-tools/test.py [--zpg CHECKOUT]
"""
import json
import shutil
import sys
import tempfile
from importlib import import_module
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent))

from prototype.shared.contract import digest, require
from prototype.shared.fixtures import reject

build = import_module("prototype.board-tools.build")
check = import_module("prototype.board-tools.check")
example = import_module("prototype.board-tools.example")
population = import_module("prototype.board-tools.population")
T = import_module("prototype.board-tools.tiles")


def stub(files):
    """The few fields of a portable view that the offline check reads. Not a generator result."""
    manifest = json.loads(files["zpg.json"])
    circuits = {c["id"]: json.loads(files[c["file"]]) for c in manifest["circuits"]}
    return dict(revision=dict(manifest=check.revision(manifest, files)),
                parts=[dict(id=f"{k}:{c['id']}", value=c["value"], ref=c["ref"], board=k)
                       for k, v in circuits.items() for c in v["components"]],
                boards=[dict(id=k, nets=[dict(id=n["id"], groups=[1]) for n in v["nets"]]) for k, v in circuits.items()])


def values():
    for spec, expected in {"4.7k 1%": ("resistor", "4.7k"), "499000 Ω": ("resistor", "499k"), "10 MΩ": ("resistor", "10M"),
                           "1.2 1%": ("resistor", "1.2"), "10u 50V X5R": ("capacitor", "10u"), "560 pF C0G": ("capacitor", "560p"),
                           "100 nF C0G": ("capacitor", "100n"), "1.5k 1% 0.5W": ("resistor", "1.5k")}.items():
        kind, value = population.measure(spec)
        require((kind, population.short(kind, value)) == expected, spec)
    for spec in ("4.7u 2.9A", "SS14", "10k linear, red lamp"):
        require(population.measure(spec)[1] is None, spec)
    row = lambda text, name="a.b": dict(instance=name, terminals=text)
    require(population.ends(row("tip to ground · screened at 12 V")) == ["a/tip", "GND"], "scoped end")
    require(population.ends(row("CONV to GP1 (SIO output)", "edge")) == ["CONV", "GP1"], "local end")
    reject("A to B", lambda: population.ends(row("OUT across feedback")))
    reject("both ends", lambda: population.ends(row("GND to return")))
    print("PASS values and terminal names")


def authoring(pop):
    def tile():
        t = T.Tile("own", "Test", 30, 30, pop, "Test")
        t.net("A", "GND")
        t.net("B", "tap1")
        return t

    t = tile()
    reject("no drawable", lambda: t.part("pathamp1", 5, 5))
    reject("declare a net", lambda: t.part("ref1", 5, 5))
    reject("already on", lambda: t.net("C", "tap1"))
    reject("explain why", lambda: t.net("C", "tap2", "tap3"))
    reject("not drawn", lambda: t.point("X", 5, 5, "A", "ref0", 1))
    pads = t.part("ref0", 5, 5)
    reject("a track joins", lambda: t.track(pads.a, pads.b))
    reject("no straight track", lambda: t.track(pads.a, (7, 9)))
    reject("duplicate", lambda: t.part("ref0", 15, 5))
    reject("two terminals", t.resources)
    reject("generator refuses", lambda: T.Tile("own", "ERROR, the distance", 20, 13, pop, ""))
    t = tile()
    t.part("ref0", 5, 5, id="b")
    reject("names a net and a part", t.resources)
    print("PASS rejected 11 authoring errors")


def write(folder, files):
    for name, data in files.items():
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        (folder / name).write_bytes(data)


def main(checkout):
    circuits, designs = population.group("14")
    circuit, design = circuits[example.KEY], designs[example.KEY]
    csv = ROOT / "C14" / circuit["population"]["csv"]
    pop = population.read_csv(csv)
    values()
    authoring(pop)
    make = lambda: build.project(example.KEY, circuit, example.version(example.KEY, pop), csv.read_bytes())
    files = make()
    require(files == make(), "generation is not repeatable")
    mapping = json.loads(files["map.json"])
    totals = build.counts(mapping, pop)
    require(totals["parts"] == (21, len(pop)) and totals["points"] == 15
            and totals["resistors"][1] + totals["capacitors"][1] + sum(totals["undrawable"].values()) == len(pop),
            "counts do not add up")
    text = build.readme("B14", example, [(example.KEY, mapping, pop)]).decode()
    require("| 19 / 78 | 2 / 68 | 21 / 201 | 15 |" in text, "group README counts")
    reject("'own' tile", lambda: build.project(example.KEY, circuit, example.version(example.KEY, pop)[:2], b""))

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / "group"
        folder = root / example.KEY

        def run(change=None, core=None, view=None):
            """A consistent submission with one defect: receipt and view follow the changed sources."""
            made = {k: json.loads(v) for k, v in files.items()}
            if change:
                change(made)
            data = {k: build.encode(v) for k, v in made.items()}
            shutil.rmtree(root, ignore_errors=True)
            shown = json.dumps(view or stub(data)).encode()
            write(folder, data | {"view.json": shown})
            receipt = dict(files={k: build.sha(v) for k, v in data.items()}, view=build.sha(shown),
                           revision=check.revision(made["zpg.json"], data))
            return check.version(folder, circuit, design, receipt, csv, core)

        drawn, fitted = run()
        require((drawn, fitted) == (21, circuit["population"]["fitted"]), f"coverage {drawn} / {fitted}")
        board = lambda m, k="own": m[f"boards/{k}/board.json"]
        own = lambda m: m["circuits/own.json"]
        entry = lambda m, i=2: m["map.json"]["tiles"][i]

        def swap(m):
            a, b = (next(n for n in own(m)["nets"] if n["id"] == k)["terminals"] for k in ("tap1", "tap3"))
            a[0], b[0] = b[0], a[0]

        cases = [
            ("separate pieces", lambda m: board(m)["segments"].pop()),
            ("separate pieces", lambda m: board(m)["vias"].pop()),
            ("mm from", lambda m: board(m)["segments"][0].update(net="gnd")),
            ("mm from", lambda m: board(m)["segments"].append(
                dict(id="s99", net="note", layer="F.Cu", start=["2", "4"], end=["2", "12.1"], width="0.3"))),
            ("board edge", lambda m: board(m)["segments"].append(
                dict(id="s99", net="note", layer="F.Cu", start=["2", "4"], end=["0.4", "4"], width="0.3"))),
            ("CSV value", lambda m: own(m)["components"][0].update(value="52k")),
            ("CSV value", lambda m: entry(m)["parts"][0].update(value="52k")),
            ("CSV identity", lambda m: entry(m)["parts"][0].update(mpn="OTHER")),
            ("mapped nets", swap),
            ("part drawn twice", lambda m: entry(m)["parts"][1].update(instance="average0")),
            ("test point on a drawable", lambda m: entry(m)["points"][0].update(instance="ref0")),
            ("names no pin", lambda m: entry(m)["points"][-1].update(pin="99")),
            ("has another function", lambda m: entry(m)["points"][2].update(pin="6")),
            ("on another net elsewhere", lambda m: entry(m, 0)["points"][1].update(pin="7")),
            ("more area", lambda m: entry(m).update(size=[40, 120])),
            ("does not fit", lambda m: (board(m)["outline"].update(end=["40", "30"]), entry(m).update(size=[40, 30]))),
            ("without a reason", lambda m: entry(m)["nets"][0]["ends"].append("tap9")),
            ("stale circuit", lambda m: m["map.json"].update(csv="0" * 64)),
            ("stale circuit", lambda m: m["map.json"].update(fitted=21)),
            ("tile set", lambda m: m["map.json"].update(no_own="None")),
            ("missing or extra files", lambda m: m.update({"circuits/spare.json": {}})),
        ]
        for reason, change in cases:
            reject(reason, lambda: run(change))
        reject("only parts that Core has", lambda: run(core=pop))
        view = stub(files)
        view["boards"][0]["nets"][0]["groups"].append(2)
        reject("open net", lambda: run(view=view))
        view = stub(files)
        view["parts"].pop()
        reject("view parts", lambda: run(view=view))
        view = stub(files) | dict(revision=dict(manifest="0" * 64))
        reject("other sources", lambda: run(view=view))
        print(f"PASS {drawn} of {fitted} fitted parts drawn, rejected {len(cases) + 4} defective projects")

        if not checkout:
            print("NOT RUN: replay with the pinned generator, pass --zpg")
            return
        run()
        views = build.replay(checkout, root)
        real = json.loads(views[example.KEY])
        run(view=real)
        shorted = json.loads(files["boards/own/board.json"])
        shorted["segments"].pop()
        (folder / "boards/own/board.json").write_bytes(build.encode(shorted))
        reject("contact groups", lambda: build.replay(checkout, root))
        print(f"PASS pinned generator agrees: {len(real['parts'])} components, {len(real['boards'])} boards, "
              f"{len(views[example.KEY]):,} bytes. A missing track fails there too")


if __name__ == "__main__":
    main(Path(sys.argv[2]) if sys.argv[1:2] == ["--zpg"] else None)
