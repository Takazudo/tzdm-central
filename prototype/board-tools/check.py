"""Verify committed B groups from their files alone. No generator and no network.

python3 prototype/board-tools/check.py B29 [B30 ...]

This does not reuse the layout code: copper contact, clearance, values and nets are
worked out again from the JSON files and the fitted CSV.
"""
import json
import re
import sys
from decimal import Decimal
from importlib import import_module
from itertools import combinations
from math import hypot
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if __package__ in (None, ""):
    sys.path.insert(0, str(ROOT.parent))

from prototype.shared.contract import decode, digest, require, unique

population = import_module("prototype.board-tools.population")
build = import_module("prototype.board-tools.build")
CLEARANCE, EDGE = .2, .3        # own choice for these drawings, no fabrication rule
LANDS = {"r-narrow": ("R_Narrow", 1, .8, 1), "r-wide": ("R_Wide", 1.5, 1, 1.5),
         "c-narrow": ("C_Narrow", 1, .8, 1.2), "testpad": ("TestPad", 0, 1.5, 1.5)}


def shape(x1, y1, x2, y2, radius, layers, net, name):
    """An axis-aligned core with a radius covers every conductor these files can hold."""
    return dict(core=(min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2)), r=radius, layers=layers, net=net, name=name)


def gap(a, b):
    p, q = a["core"], b["core"]
    dx, dy = max(p[0] - q[2], q[0] - p[2], 0), max(p[1] - q[3], q[1] - p[3], 0)
    return hypot(dx, dy) - a["r"] - b["r"]


def copper(circuit, board):
    lands = {f["id"]: f["libraryId"] for f in circuit["footprints"]}
    where = {p["component"]: p for p in board["placements"]}
    require(where.keys() == {c["id"] for c in circuit["components"]}, "placements differ from components")
    net_of = {(t["component"], t["pin"]): n["id"] for n in circuit["nets"] for t in n["terminals"]}
    found = []
    for part in circuit["components"]:
        name, offset, w, h = LANDS[part["footprint"]]
        require(lands[part["footprint"]] == "ZudoSynthetic:" + name, "land identity")
        spot = where[part["id"]]
        x, y = map(float, spot["at"])
        for pin, side in (("tip", 0),) if offset == 0 else (("a", -1), ("b", 1)):
            dx, dy, pw, ph = side * offset, 0, w, h
            for _ in range(spot["clockwise"] // 90):
                dx, dy, pw, ph = -dy, dx, ph, pw
            at = x + dx, y + dy
            net, name = net_of[part["id"], pin], f"{part['id']}.{pin}"
            found.append(shape(*at, *at, w / 2, {"F.Cu"}, net, name) if offset == 0 else
                         shape(at[0] - pw / 2, at[1] - ph / 2, at[0] + pw / 2, at[1] + ph / 2, 0, {"F.Cu"}, net, name))
    pads = len(found)
    for s in board["segments"]:
        found.append(shape(*map(float, s["start"] + s["end"]), float(s["width"]) / 2, {s["layer"]}, s["net"], s["id"]))
    for v in board["vias"]:
        found.append(shape(*map(float, v["at"] * 2), float(v["diameter"]) / 2, {"F.Cu", "B.Cu"}, v["net"], v["id"]))
    return found, pads


def continuity(circuit, board):
    """One contact group per net, clearance between nets, no loose copper, all inside the outline."""
    shapes, pads = copper(circuit, board)
    group = list(range(len(shapes)))

    def top(i):
        while group[i] != i:
            i = group[i]
        return i

    for (i, a), (j, b) in combinations(enumerate(shapes), 2):
        if not a["layers"] & b["layers"]:
            continue
        distance = gap(a, b)
        if a["net"] == b["net"]:
            if distance <= 0:
                group[top(i)] = top(j)
        else:
            require(distance >= CLEARANCE - 1e-9,
                    f"{a['name']} ({a['net']}) is {distance:.3f} mm from {b['name']} ({b['net']})")
    for net in circuit["nets"]:
        islands = {top(i) for i, s in enumerate(shapes) if s["net"] == net["id"]}
        require(len(islands) == 1, f"net {net['id']}: {len(islands)} separate pieces of copper")
    x1, y1, x2, y2 = map(float, board["outline"]["start"] + board["outline"]["end"])
    for s in shapes:
        a, b, c, d = s["core"]
        inside = min(a - x1, b - y1, x2 - c, y2 - d) - s["r"]
        require(inside >= EDGE - 1e-9, f"{s['name']}: {inside:.3f} mm to the board edge")
    return pads


def pin_known(point, row, names):
    """The pin must be named by the part's terminals, its channel table or the net it sits on."""
    text = " ".join([row["terminals"], row["channels"], *(n.rpartition("/")[2] for n in names)])
    return re.search(r"(?<![A-Za-z0-9])" + re.escape(point["pin"]) + r"(?![A-Za-z0-9])", text)


def pin_function(point, row, names):
    """An amplifier slot such as 8/9/10 lists output, minus and plus, and its function names all three."""
    for used in (json.loads(row["channels"] or "null") or {"used": ()})["used"]:
        slot, m = used["slot"].split("/"), re.fullmatch(r"(?:\w+: )?(\S+)(?: [a-z ]+)? from \+ (\S+) and − (\S+)(?: unity feedback)?", used["function"])
        if m and len(slot) == 3 and point["pin"] in slot:
            wanted = (m[1], m[3], m[2])[slot.index(point["pin"])]
            return wanted in names
    return True


def one_net_per_pin(mapping):
    """The same pin may stand on several tiles. Then the nets must share a name of the CSV."""
    seen = {}
    for entry in mapping["tiles"]:
        nets = {n["name"]: set(n["ends"]) for n in entry["nets"]}
        for p in entry["points"]:
            pin = p["instance"], p["pin"]
            seen[pin] = seen.get(pin, nets[p["net"]]) & nets[p["net"]]
            require(seen[pin], f"{mapping['key']} {entry['id']}: {p['instance']} pin {p['pin']} is on another net elsewhere")


def tile(entry, circuit, board, pop, area):
    parts, points = ({p["id"]: p for p in entry[k]} for k in ("parts", "points"))
    components = {c["id"]: c for c in circuit["components"]}
    require(components.keys() == parts.keys() | points.keys() and not parts.keys() & points.keys(), "component map")
    require(len(components) <= 32 and len(circuit["nets"]) <= 32, "over the generator limits")
    names = {n["name"]: n for n in entry["nets"]}
    require({n["name"] for n in circuit["nets"]} == names.keys(), "net map")
    unique((e for n in names.values() for e in n["ends"]), "CSV end on two nets")
    at = {(t["component"], t["pin"]): n["name"] for n in circuit["nets"] for t in n["terminals"]}
    unique(((t["component"], t["pin"]) for n in circuit["nets"] for t in n["terminals"]), "terminal")
    require(at.keys() == {(c, p) for c in parts for p in "ab"} | {(c, "tip") for c in points}, "open pin")
    for name, net in names.items():
        require(len(net["ends"]) == 1 or net["because"], f"{name}: joined CSV ends without a reason")
        used = {e for p in parts.values() for e, n in zip(population.ends(pop[p["instance"]]), p["nets"]) if n == name}
        # An end that no drawn part carries must at least belong to a test point on that net.
        for end in set(net["ends"]) - used:
            require(any(p["net"] == name for p in points.values()), f"{name}: nothing carries {end}")
    for ident, p in parts.items():
        row, c = pop[p["instance"]], components[ident]
        require(row["draw"] == c["symbol"] and row["line"] == p["line"] and row["mpn"] == p["mpn"], f"{ident}: CSV identity")
        kind, value = population.measure(c["value"] + (" V 1V" if c["symbol"] == "capacitor" else " 1%"))
        require(kind == c["symbol"] and value == row["value"] and p["value"] == c["value"], f"{ident}: CSV value")
        nets = [at[ident, "a"], at[ident, "b"]]
        require(nets == p["nets"], f"{ident}: mapped nets")
        for end, net in zip(population.ends(row), nets):
            require(end in names[net]["ends"], f"{ident}: CSV end {end} is not on {net}")
    for ident, p in points.items():
        row = pop[p["instance"]]
        require(not row["draw"], f"{ident}: test point on a drawable part")
        require(at[ident, "tip"] == p["net"], f"{ident}: net")
        require(pin_known(p, row, names[p["net"]]["ends"]), f"{ident}: {p['instance']} names no pin {p['pin']}")
        require(pin_function(p, row, set(names[p["net"]]["ends"])), f"{ident}: {p['instance']} pin {p['pin']} has another function")
    size = [float(n) for n in board["outline"]["end"]]
    require(board["outline"]["start"] == ["0", "0"] and size == [float(n) for n in entry["size"]], "outline")
    require(size[0] <= area[0] and size[1] <= area[1], f"{size} mm does not fit the narrower front's board {area}")
    continuity(circuit, board)


def revision(manifest, resources):
    """The generator's own input revision, recomputed from the committed bytes."""
    inputs = [["manifest", build.sha(resources["zpg.json"]), "zpg", "1"]]
    for row in manifest["circuits"]:
        inputs.append(["circuit:" + row["id"], build.sha(resources[row["file"]]), "circuit-json", "1"])
    for row in manifest["boards"]:
        inputs.append(["board:" + row["id"], build.sha(resources[row["file"]]), "board-layout", "1"])
    return build.sha(json.dumps([1, sorted(inputs)], separators=(",", ":")).encode())


def view_matches(view, manifest, resources, receipt):
    """Bind the generator's own report to these exact sources."""
    require(view["revision"]["manifest"] == receipt["revision"] == revision(manifest, resources), "view of other sources")
    parts = {p["id"]: p for p in view["parts"]}
    expected = {}
    for row in manifest["circuits"]:
        for c in json.loads(resources[row["file"]])["components"]:
            expected[f"{row['id']}:{c['id']}"] = (c["value"], c["ref"], row["id"])
    require({k: (p["value"], p["ref"], p["board"]) for k, p in parts.items()} == expected, "view parts")
    require(all(len(n["groups"]) == 1 for b in view["boards"] for n in b["nets"]), "view reports an open net")
    nets = {row["id"]: len(json.loads(resources[row["file"]])["nets"]) for row in manifest["circuits"]}
    require({b["id"]: len(b["nets"]) for b in view["boards"]} == nets, "view nets")


def version(folder, circuit, design, receipt, csv, core=None):
    key = circuit["key"]
    files = {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*") if p.is_file()}
    mapping = decode(files["map.json"].decode())
    manifest = decode(files["zpg.json"].decode())
    expected = {"map.json", "zpg.json", "view.json"} | {x["file"] for k in ("circuits", "boards") for x in manifest[k]}
    require(files.keys() == expected, f"{key}: missing or extra files {sorted(files.keys() ^ expected)}")
    pop = population.read_csv(csv)
    require((mapping["key"], mapping["circuit"], mapping["csv"], mapping["fitted"]) ==
            (key, digest(circuit), build.sha(csv.read_bytes()), len(pop)), f"{key}: stale circuit")
    ids = [t["id"] for t in mapping["tiles"]]
    own = [t for t in mapping["tiles"] if t["id"].startswith("own")]
    require({"in", "out"} <= set(ids) and bool(own) != bool(mapping["no_own"]), f"{key}: tile set")
    require(ids == [x["id"] for x in manifest["boards"]] == [x["id"] for x in manifest["circuits"]] ==
            [x["id"] for x in manifest["blocks"]], f"{key}: manifest")
    drawn = unique((p["instance"] for t in mapping["tiles"] for p in t["parts"]), f"{key}: part drawn twice")
    if core is not None and own:
        same = lambda i: i in core and all(core[i][f] == pop[i][f] for f in ("value_spec", "terminals"))
        require(any(not same(p["instance"]) for t in own for p in t["parts"]),
                f"{key}: its own tile shows only parts that Core has too")
    one_net_per_pin(mapping)
    width, height = population.board_area(design)
    require(sum(a * b for a, b in (t["size"] for t in mapping["tiles"])) <= width * height,
            f"{key}: the tiles need more area than the board of the narrower front")
    for entry in mapping["tiles"]:
        try:
            tile(entry, decode(files[f"circuits/{entry['id']}.json"].decode()),
                 decode(files[f"boards/{entry['id']}/board.json"].decode()), pop, population.board_area(design))
        except (KeyError, ValueError) as error:
            raise ValueError(f"{key} {entry['id']}: {error}") from error
    require(receipt["files"] == {n: build.sha(b) for n, b in files.items() if n != "view.json"} and
            receipt["view"] == build.sha(files["view.json"]), f"{key}: receipt")
    view_matches(json.loads(files["view.json"]), manifest, files, receipt)
    return len(drawn), len(pop)


def check_group(group):
    require(re.fullmatch(r"B(29|3[0-4])", group), f"unknown board group {group}")
    folder = ROOT / group
    build.save(folder, build.sources(group), True)
    circuits, designs = population.group(group[1:])
    receipt = decode((folder / "receipt.json").read_text("utf-8"))
    require(receipt["commit"] == build.PIN and receipt["versions"].keys() == circuits.keys(), f"{group}: receipt")
    require({p.name for p in folder.iterdir() if p.is_dir() and p.name != "__pycache__"} == set(circuits), f"{group}: folders")
    drawn = fitted = 0
    for key, circuit in circuits.items():
        base = ROOT / f"C{group[1:]}"
        core = None if key.endswith("Core") else population.read_csv(base / f"{key[:4]}-Core.csv")
        d, f = version(folder / key, circuit, designs[key], receipt["versions"][key],
                       base / circuit["population"]["csv"], core)
        drawn, fitted = drawn + d, fitted + f
    print(f"{group} · {len(circuits)} versions · {drawn} of {fitted} fitted parts drawn · every net in one piece"
          " · generator NOT RUN here")


if __name__ == "__main__":
    try:
        require(sys.argv[1:], "name one or more groups, for example B29")
        for name in sys.argv[1:]:
            check_group(name)
    except (OSError, KeyError, ValueError) as error:
        sys.exit(f"FAIL {error}")
