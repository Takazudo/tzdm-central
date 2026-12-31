"""Generate a B group from its hand layout. Without --zpg only the sources, which needs no generator.

python3 prototype/board-tools/build.py B29 [--check] [--zpg CHECKOUT]
"""
import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
from importlib import import_module
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if __package__ in (None, ""):
    sys.path.insert(0, str(ROOT.parent))
    __package__ = "prototype.board-tools"
    import_module(__package__)

from prototype.shared.contract import digest, require

population = import_module("prototype.board-tools.population")
PIN = "50c0b4ade712a6cbda04be6f52edb3fbbc8f4893"
UPSTREAM = "https://github.com/Takazudo/zudo-pcb-gen"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def encode(data, indent=1):
    return (json.dumps(data, ensure_ascii=False, indent=indent) + "\n").encode("utf-8")


def project(key, circuit, tiles, csv_bytes, no_own=None):
    """Source files of one version, relative to its folder."""
    ids = [t.id for t in tiles]
    require({"in", "out"} <= set(ids) and len(set(ids)) == len(ids), f"{key}: need tiles 'in' and 'out'")
    require(any(i.startswith("own") for i in ids) != bool(no_own),
            f"{key}: need an 'own' tile, or a reason why this version has no resistor or capacitor of its own")
    files, circuits, blocks, boards, sheets = {}, [], [], [], []
    for tile in tiles:
        design, board = tile.resources()
        files[f"circuits/{tile.id}.json"] = encode(design)
        files[f"boards/{tile.id}/board.json"] = encode(board)
        circuits.append(dict(id=tile.id, file=f"circuits/{tile.id}.json"))
        blocks.append(dict(id=tile.id, circuit=tile.id, board=tile.id))
        boards.append(dict(id=tile.id, file=f"boards/{tile.id}/board.json"))
        sheets.append(dict(id=tile.id, title=tile.title,
                           parts=[f"{tile.id}:{c['id']}" for c in design["components"]]))
    files["zpg.json"] = encode(dict(version=1, product=key.lower(), circuits=circuits, blocks=blocks,
                                    sheets=sheets, boards=boards))
    files["map.json"] = encode(dict(key=key, circuit=digest(circuit), csv=sha(csv_bytes),
                                    fitted=circuit["population"]["fitted"], no_own=no_own,
                                    tiles=[t.mapping() for t in tiles]))
    return files


def counts(mapping, pop):
    """Drawn and fitted numbers. Test points are pins of undrawn parts and never count."""
    drawn = [p["instance"] for t in mapping["tiles"] for p in t["parts"]]
    of = lambda kind, items: sum(pop[i]["draw"] == kind for i in items)
    rest = {}
    for instance, row in pop.items():
        if not row["draw"]:
            name = "inductor or special passive" if row["kind"] == "passive" else row["kind"]
            rest[name] = rest.get(name, 0) + 1
    return dict(resistors=(of("resistor", drawn), of("resistor", pop)),
                capacitors=(of("capacitor", drawn), of("capacitor", pop)),
                parts=(len(drawn), len(pop)), points=sum(len(t["points"]) for t in mapping["tiles"]), undrawable=rest)


def readme(group, layout, entries):
    lines = [f"# {layout.TITLE}", "",
             "**Physical hold. Hardware tests NOT RUN.** These are small routed tiles for a part of each circuit, "
             "not finished PCBs.", "", layout.INTRO.strip(), "",
             "| Version | Tiles, mm | Resistors | Capacitors | All fitted parts | Test points |",
             "| --- | --- | --- | --- | --- | --- |"]
    details, missing = [], {}
    for key, mapping, pop in entries:
        c = counts(mapping, pop)
        sizes = " · ".join(f"{t['id']} {t['size'][0]:g} × {t['size'][1]:g}" for t in mapping["tiles"])
        ratio = lambda name: f"{c[name][0]} / {c[name][1]}"
        lines.append(f"| [{key}]({key}/map.json) | {sizes} | {ratio('resistors')} | {ratio('capacitors')} | "
                     f"{ratio('parts')} | {c['points']} |")
        missing[key] = c["undrawable"]
        details += ["", f"### {key}", ""] + [f"- **{t['title']}** ({t['id']}). {t['note']}" for t in mapping["tiles"]]
        if mapping["no_own"]:
            details.append(f"- No tile of its own. {mapping['no_own']}")
    kinds = sorted({k for row in missing.values() for k in row})
    lines += ["", "Numbers are drawn / fitted. A test point stands for one pin of a fitted part that the generator "
              "cannot draw. It is not a part of the module and is not counted.", "",
              "## What the tiles show", *details, "", "## What is missing", "",
              "Fitted parts that have no drawing at all, by kind. The remaining resistors and capacitors are listed "
              f"in the [CSV files](../C{group[1:]}/README.md).", "",
              "| Version | " + " | ".join(kinds) + " |", "| --- |" + " --- |" * len(kinds)]
    lines += [f"| {key} | " + " | ".join(str(row.get(k, 0)) for k in kinds) + " |" for key, row in missing.items()]
    lines += ["", "Land patterns are the generator's synthetic ones, not the package drawings. No solder mask, "
              "silkscreen, ground plane, thermal, DRC or fit check was made.", "", "## Reproduce", "", "```sh",
              f"python3 prototype/board-tools/build.py {group} --check",
              f"python3 prototype/board-tools/check.py {group}",
              f"python3 prototype/board-tools/build.py {group} --check --zpg \"$ZPG\"", "```", "",
              f"The first two need only Python. The last one replays every project twice with "
              f"[zudo-pcb-gen]({UPSTREAM}/tree/{PIN}) at `{PIN[:12]}`. See the "
              "[tool guide](../board-tools/README.md).", ""]
    return "\n".join(lines).encode("utf-8")


def sources(group):
    layout = import_module(f"prototype.{group}.layout")
    circuits, _ = population.group(group[1:])
    files, entries = {}, []
    for key, circuit in circuits.items():
        path = ROOT / f"C{group[1:]}" / circuit["population"]["csv"]
        pop = population.read_csv(path)
        made = project(key, circuit, layout.version(key, pop), path.read_bytes(), getattr(layout, "NO_OWN", {}).get(key))
        files.update({f"{key}/{name}": data for name, data in made.items()})
        entries.append((key, json.loads(made["map.json"]), pop))
    files["README.md"] = readme(group, layout, entries)
    return files


def replay(checkout, folder):
    """Two compilations of every project by the pinned generator. Returns {key: view bytes}."""
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "views"
        run = subprocess.run(["node", str(Path(__file__).with_name("replay.mjs")), str(checkout), PIN, str(folder), str(out)],
                             capture_output=True, text=True)
        require(run.returncode == 0, "replay failed\n" + run.stderr.strip())
        return {p.stem: p.read_bytes() for p in sorted(out.iterdir())}


def save(folder, files, check):
    for name, data in files.items():
        path = folder / name
        if check:
            require(path.is_file() and path.read_bytes() == data, f"{path.relative_to(ROOT)}: drift, run build.py")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)


def receipt(folder, files, views):
    """Join source hashes to the view that the generator made from them."""
    rows = {}
    for key, data in sorted(views.items()):
        view = json.loads(data)
        rows[key] = dict(files={n.split("/", 1)[1]: sha(b) for n, b in sorted(files.items()) if n.startswith(key + "/")},
                         view=sha(data), revision=view["revision"]["manifest"])
    return encode(dict(generator=UPSTREAM, commit=PIN, versions=rows))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("group")
    parser.add_argument("--check", action="store_true", help="compare with the committed files, write nothing")
    parser.add_argument("--zpg", type=Path, help="clean zudo-pcb-gen checkout at the pinned commit")
    args = parser.parse_args()
    folder = ROOT / args.group
    files = sources(args.group)
    save(folder, files, args.check)
    if args.zpg:
        views = replay(args.zpg, folder)
        extra = {f"{key}/view.json": data for key, data in views.items()}
        extra["receipt.json"] = receipt(folder, files, views)
        save(folder, extra, args.check)
    print(f"{args.group} · {len(files)} source files {'match' if args.check else 'written'}"
          + (f" · {len(views)} projects compiled twice, same bytes" if args.zpg else " · generator NOT RUN"))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError) as error:
        sys.exit(f"FAIL {error}")
