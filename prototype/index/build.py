"""Join reviewed proposals to the public site. Standard library only."""
import argparse
import csv
import hashlib
import json
import re
import shutil
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from html import unescape
from pathlib import Path
from tempfile import TemporaryDirectory

from prototype.curation.check import _collect_groups, documents, validate_sets
from prototype.parts.register import count_lines
from prototype.shared.contract import GROUPS, catalog, decode, require
from prototype.shared.designs import index_entry
from prototype.shared.groups import owned
from prototype.site.compiler import SOURCE, VIEWS, project, write_json
from . import pages, fronts, packing
from .procedures import PROCEDURES

DOCS = SOURCE.parent / "doc/src/content/docs"
REGISTER = ("candidates.csv", "reuse.csv", "where-used.csv", "gaps.csv")
RECEIPT = SOURCE / "index/downloads.sha256"
FRONTS = SOURCE / "index/fronts.sha256"
SETS = {"first": (892, 77, 796), "limited": (341, 42, 341), "reuse": (602, 55, 515)}


def table(name):
    with owned(SOURCE / "parts", name).open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def check_downloads(target, keys):
    allowed = {"index.json", *REGISTER}
    for key in keys:
        allowed.update((key + ".json", key + ".csv"))
        allowed.update(f"{key}-{layout}-{view}.svg" for layout in ("Compact", "Play") for view in VIEWS)
    require({p.name for p in target.iterdir()} == allowed | {"fronts.json"}, "unexpected or missing downloads")
    require(len(allowed) == 7805, "download count")
    hashes = []
    total = largest = 0
    for name in sorted(allowed):
        data = owned(target, name).read_bytes()
        total += len(data)
        if name.endswith(".json") and name != "index.json":
            largest = max(largest, len(data))
        require(len(data) < 5_000_000, name + " exceeds file budget")
        hashes.append(hashlib.sha256(data).hexdigest() + "  " + name)
    data = owned(target, "fronts.json").read_bytes()
    total += len(data)
    require(len(data) < 600_000, "review front projection size")
    projection = hashlib.sha256(data).hexdigest() + "  fronts.json\n"
    search = (target / "index.json").stat().st_size
    print(f"{len(allowed)} downloads + fronts.json ({len(data)} bytes), {total} bytes, index {search}, largest option JSON {largest}", flush=True)
    require(search < 1_500_000 and largest < 1_200_000 and total < 850_000_000, "review publication size")
    return ("\n".join(hashes) + "\n", projection)


def render_groups(target, numbers):
    identities = catalog()[1]
    matrix = {r["route"]: r for r in table("where-used.csv")}
    output = {}
    trials = lines = fitted = controls = 0
    table_data = decode(fronts.TABLE.read_text())
    for choice, circuit, design in _collect_groups(numbers):
        key = choice["key"]
        identity = identities[key]
        info = index_entry(choice["name"], identity, circuit, design)
        quantities, assembly = count_lines(circuit)
        require(quantities == {r: int(q[key]) for r, q in matrix.items() if q[key]}, key + " usage")
        require(all(t["limit"]["actual_mm"] < t["limit"]["required_mm"] and
                    0 < t["hp"] < info["hp"] for t in design["rejections"]), key + " narrower trial")
        pop = circuit["population"]
        trials += len(design["rejections"])
        fitted += pop["fitted"]
        lines += len(pop["lines"])
        controls += len(circuit["controls"])
        mpns = {line["mpn"] for line in pop["lines"]}
        panel = fronts.project_fronts(table_data, info, circuit, design)
        row = project(info, circuit, design, target)
        # Local guide navigation has no meaning as plain text in the viewer.
        file = target / f"{key}.json"
        detail = json.loads(file.read_text())
        notes = [re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", note)
                 for note in detail["notes"] if not note.startswith(("[Bare]", "[Compare the family]"))]
        detail["notes"] = [n.replace("architecture/dimensions.mdx", "Panel and board dimensions")
                           for n in notes]
        behavior = detail["circuit"]["behavior"]
        if procedure := PROCEDURES.get(key[:4]):
            require(procedure.reference in behavior["processing"], key + " procedure reference")
            behavior["processing"] = behavior["processing"].replace(procedure.reference, "")
            behavior["procedure"] = row["path"] + "#" + procedure.anchor
        write_json(file, detail)
        require(assembly == row["burden"], key + " assembly")
        output[key] = (choice, row, panel, mpns, pages.engineering(circuit, choice))
    return output, trials, lines, fitted, controls


def render(target):
    documents()
    names, identities = catalog()
    candidates = table("candidates.csv")
    matrix = {r["route"]: r for r in table("where-used.csv")}
    require(len(candidates) == len(matrix) == 162 and {r["route"] for r in candidates} == matrix.keys(),
            "incorrect research routes")
    for name in REGISTER:
        shutil.copyfile(owned(SOURCE / "parts", name), target / name)
    decisions, versions, terms, mpns = {}, {}, {}, {}
    panels = []
    studies = defaultdict(list)
    trials = lines = fitted = controls = 0
    # Interleave groups to balance the extra polygon work on P171–P260.
    # Only the parent assigns global term IDs, in exact register order.
    joined = {}
    with ProcessPoolExecutor(max_workers=3) as pool:
        jobs = [pool.submit(render_groups, target, GROUPS[i::3]) for i in range(3)]
        for job in jobs:
            group, t, n, f, c = job.result()
            require(joined.keys().isdisjoint(group), "overlapping projections")
            joined.update(group)
            trials += t
            lines += n
            fitted += f
            controls += c
    require(joined.keys() == identities.keys(), "incomplete projection")
    for key in identities:
        choice, row, panel, mpns[key], engineering = joined[key]
        panels.append(panel)
        decisions[key] = choice
        versions[key] = row
        row["parts"] = [terms.setdefault(t, len(terms)) for t in row["parts"]]
        studies[key[:4]].append((row, choice, engineering))

    require(list(versions) == list(identities) and len(versions) == 780 and len(studies) == 260
            and len({r["family"] for r in versions.values()}) == 45, "collection coverage")
    require((controls, lines, fitted) == (8185, 118240, 151926), "proposal ledger changed")
    sets = decode(owned(SOURCE / "curation", "sets.json").read_text())
    validate_sets(list(decisions.values()), sets)
    for group in sets:
        keys = group["choices"]
        actual = (sum(versions[k]["fitted"] for k in keys), len(set.union(*(mpns[k] for k in keys))),
                  sum(versions[k]["burden"].get("unresolved", 0) for k in keys))
        require(actual == SETS[group["id"]], "recheck proposed set with parts exporter")
    print(f"{len(versions)} choices, {sum(len(v['layouts']) for v in panels)} panels, {trials} narrower failures, {lines} lines, {fitted} instances "
          "across alternatives. Physical hold. Tests NOT RUN.", flush=True)
    content = {
        "prototype": pages.collection({s: [v[0] for v in group] for s, group in studies.items()}),
        "prototype/first-picks": pages.picks(sets, versions, SETS),
        "research/prototype-parts": pages.research(candidates),
    }
    for study, group in studies.items():
        # static_version consumes the diagram blocks before serializing the small search index.
        content["prototype/" + study.lower()] = pages.detail(group, names)
    write_json(target / "fronts.json", packing.fronts(panels))
    write_json(target / "index.json", packing.search(list(versions.values()), list(terms)))
    return content, check_downloads(target, versions)


def check_pages(dist, keys):
    """Verify the diagram bundles and the actual destination of every example."""
    register = unescape((dist / "docs/research/prototype-parts/index.html").read_text())
    examples = defaultdict(list)
    for row in table("candidates.csv"):
        examples[row["example_version"]].append(row)
    bundles = Counter()
    edges = calculations = 0
    for key in keys:
        version = json.loads((dist / "prototype-data" / (key + ".json")).read_text())["circuit"]
        behavior = version["behavior"]
        require(not re.search(r"(engineering|evidence)\.md", behavior["processing"] or ""), key + " private reference")
        if procedure := PROCEDURES.get(key[:4]):
            path = "docs/prototype/" + key[:4].lower() + "/"
            html = (dist / path / "index.html").read_text()
            require(behavior["procedure"] == "/" + path + "#" + procedure.anchor and
                    re.search(r'<h2 [^>]*\bid="?' + procedure.anchor + r'"?[ >]', html), key + " procedure target")
        paths = version["diagram"]["edges"]
        bundles[key[:4]] += len({(e["source"], e["destination"], e["kind"]) for e in paths})
        edges += len(paths)
        calculations += len(version["calculations"])
        lines = {line["id"]: line for line in version["population"]["lines"]}
        for row in examples.pop(key, []):
            line = lines[row["example_line"]]
            fields = ("manufacturer", "mpn", "suffix", "package", "supplier", "order_code")
            link = pages.address(key, "&part=" + line["id"])
            require(link in register and all(row[k] == (line[k] or "") for k in fields),
                    f"{key}: incorrect candidate link for {row['route']}")
    require(not examples, "unlinked candidates")
    for study, expected in bundles.items():
        page = (dist / "docs/prototype" / study.lower() / "index.html").read_text()
        require(len(re.findall(r'<div class="?prototype-signal"?>', page)) == expected and
                page.count(" signal flow<a") == page.count(" calculations<a") == 3,
                f"{study}: missing signal diagram or calculations")
    print(f"{edges} directed connections in {sum(bundles.values())} bundles, "
          f"{calculations} calculations, {len(table('candidates.csv'))} candidate examples")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--write", action="store_true", help="refresh the reviewed pages and download hashes")
    action.add_argument("--output", type=Path, help="verify and emit downloads to the site build")
    action.add_argument("--check", type=Path, help="audit the complete built site")
    args = parser.parse_args()
    if args.check:
        from prototype.site.check import check_outputs
        keys = list(catalog()[1])
        require(check_downloads(args.check / "prototype-data", keys) == (RECEIPT.read_text(), FRONTS.read_text()), "built file drift")
        check_outputs(args.check, keys)
        check_pages(args.check, keys)
        return

    # Stage beside the destination, so a fresh build can move the complete
    # verified directory without a second copy of all 7,806 files.
    if args.output:
        args.output.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=args.output) as folder:
        target = Path(folder) / "prototype-data"
        target.mkdir()
        content, hashes = render(target)
        for name, value in content.items():
            file = DOCS / name / "index.mdx"
            if args.write:
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text(value, encoding="utf-8")
            else:
                require(file.read_text(encoding="utf-8") == value, "stale page " + name)
        if args.write:
            RECEIPT.write_text(hashes[0])
            FRONTS.write_text(hashes[1])
        else:
            require(hashes == (RECEIPT.read_text(), FRONTS.read_text()), "review changed downloads before publication")
            destination = args.output / "prototype-data"
            if destination.exists():
                shutil.copytree(target, destination, dirs_exist_ok=True)
            else:
                target.rename(destination)


if __name__ == "__main__":
    main()
