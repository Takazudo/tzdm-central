"""Join musical choices to the reviewed proposals. No site writes or hardware verdicts."""
import argparse
from collections import Counter
import csv
import json
import re
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT.parent))
from prototype.shared.contract import GROUPS, catalog, decode, digest, require, unique
from prototype.shared.groups import records, owned

VERSIONS = ("Core", "A", "B")
VERDICTS = {"advance", "develop further", "combine", "hold"}
VIEWS = ("visual_evidence", "cut", "plugged", "print")


def editorial(names, rows):
    rows = list(rows)
    require(unique((r["id"] for r in rows), "study") == names.keys(), "missing or extra study")
    by_id = {r["id"]: r for r in rows}
    decisions = {}
    reasons = set()
    for key, row in by_id.items():
        peer = row["compare"]
        require(peer in names and peer != key, key + " broken comparison")
        require(len(row) == 8 and None not in row, key + " malformed decision")
        for version in VERSIONS:
            reason = row["reason" + version]
            variant = key + "-" + version
            require(row[version] in VERDICTS, variant + " decision")
            require(reason and len(reason.split()) >= 6 and reason not in reasons, variant + " reason")
            reasons.add(reason)
            decisions[variant] = dict(decision=row[version], reason=reason, relative=peer)
    for left, right in (("P006", "P106"), ("P007", "P111"), ("P008", "P126"),
                        ("P131", "P132"), ("P133", "P134"), ("P136", "P137"), ("P139", "P140"),
                        ("P141", "P147"), ("P151", "P154"), ("P161", "P163")):
        require(by_id[left]["compare"] == right and by_id[right]["compare"] == left, left + " pair")
    for study, peer in (("P135", "P136"), ("P138", "P137"),
                        ("P156", "P159"), ("P169", "P166"),
                        ("P171", "P046"), ("P203", "P091"), ("P234", "P036")):
        require(by_id[study]["compare"] == peer, study + " comparison")
    return decisions


def baseline():
    project = ROOT.parent
    inventory = project / ".claude/skills/component-spec-audit/references/inventory.json"
    rows = decode(inventory.read_text())["lines"] + decode((project / "catalog/usage.json").read_text())["parts"]
    return {(r["manufacturer"], r["mpn"], r["package"], r["lcsc"]) for r in rows}


def burden(pop, known):
    # Compare distinct proposed identities, never total quantities or implied substitution.
    common, extra, uncertain = set(), set(), []
    previous = {item[:2] for item in known}
    for line in pop["lines"]:
        item = tuple(line[k] for k in ("manufacturer", "mpn", "package", "order_code"))
        if not all(item):
            uncertain.append(line["id"])
        elif line["supplier"] in {"LCSC", "JLCPCB"} and item in known:
            common.add(item)
        elif item[:2] in previous:
            uncertain.append(line["id"])
        else:
            extra.add((line["supplier"], *item))
    gaps = [line for line in pop["lines"] if line["gaps"]]
    return dict(reuseCandidates=len(common), newCandidates=len(extra), unresolvedLines=len(uncertain),
                newParts=sorted({part[2] for part in extra}),
                openLines=len(gaps), nonstandardLines=sum(l["assembly"] != "standard" for l in pop["lines"]),
                packagesWithChannels=len(pop["channels"]), fitted=pop["fitted"])


def compare(identity, circuit, design, known):
    key = identity["key"]
    for record in (circuit, design):
        require(record["key"] == key and record["family"] == identity["family"]
                and record["scope"] == "proposal" and record["hold"] is True
                and record["tests"] == "NOT RUN", key + " scope")
    require(design["circuit_sha256"] == digest(circuit), key + " circuit changed")
    require(identity["delta"] == circuit["delta"], key + " branch changed")
    require(unique((c["id"] for c in circuit["controls"]), key) == set(identity["controls"]), key + " controls")
    folder = ROOT / identity["design_group"]
    owned(folder, design["comparison"])
    owned(ROOT / identity["circuit_group"], circuit["analysis"])
    layouts = design["layouts"]
    require(unique((l["id"] for l in layouts), key) == {"Compact", "Play"}, key + " fronts")
    for layout in layouts:
        require(layout["height_mm"] == 128.5 and layout["pass"] and not layout["generator_errors"]
                and layout["cable_path"] and layout["grouping"], key + " geometry")
        for view in VIEWS:
            owned(folder, layout[view])
    hp = {l["id"]: l["hp"] for l in layouts}
    selected = design["selected"]
    require(hp.get(selected) == min(hp.values()) and design["rejections"], key + " selection")
    require(design["gesture"] and design["reject_test"] and circuit["experiment"]["risk"], key + " test")
    selected_panel = next(l for l in layouts if l["id"] == selected)
    return dict(difficulty=circuit["experiment"]["risk"], nextTest=design["reject_test"],
                cables=selected_panel["cable_path"], key=key, family=identity["family"], hold=True, selected=selected, hp=hp,
                **burden(circuit["population"], known))


def collect():
    yield from _collect_groups(GROUPS)


def _collect_groups(numbers):
    """Workers validate the whole register, then join disjoint groups in the temporary tree."""
    names, identities = catalog()
    with (HERE / "choices.tsv").open(encoding="utf-8", newline="") as stream:
        choices = editorial(names, csv.DictReader(stream, delimiter="\t"))
    require(choices.keys() == identities.keys(), "version coverage")
    known = baseline()
    for number in numbers:
        group = {k: i for k, i in identities.items() if i["design_group"] == "D" + number}
        circuits = records(ROOT, "C" + number, group)
        designs = records(ROOT, "D" + number, group)
        for key, identity in group.items():
            c, d = circuits[key], designs[key]
            row = compare(identity, c, d, known)
            row.update(choices[key], name=names[key[:4]])
            yield row, c, d


def validate_sets(rows, sets):
    versions = {r["key"]: r for r in rows}
    require(unique((s["id"] for s in sets), "shortlist") == {"first", "limited", "reuse"}, "sets")
    for group in sets:
        choices = group["choices"]
        require(2 <= len(choices) <= 6 and choices.keys() <= versions.keys(), "set size or link")
        unique((k[:4] for k in choices), "one version per study")
        picks = [versions[k] for k in choices]
        require(all(p["decision"] == "advance" and choices[p["key"]].strip() for p in picks), "pick")
        total = sum(p["hp"][p["selected"]] for p in picks)
        require(total == group["hp"], group["id"] + " HP")
        if group["id"] == "limited":
            require(total <= 20, "space budget")
        if group["id"] == "reuse":
            require(all(p["newCandidates"] == p["unresolvedLines"] == 0 for p in picks), "reuse budget")
        if group["id"] == "first":
            require(len({p["family"] for p in picks}) == len(picks), "first set variety")


def documents():
    for name in ("README.md", "lessons.md"):
        text = (HERE / name).read_text(encoding="utf-8")
        links = re.findall(r"\]\(([^)]+)\)", text)
        require(links, name + " links missing")
        for link in links:
            path = (HERE / link).resolve()
            require(path.is_relative_to(ROOT.parent) and path.is_file(), name + " broken link " + link)


def projection():
    documents()
    rows = [r for r, _, _ in collect()]
    sets = decode((HERE / "sets.json").read_text(encoding="utf-8"))
    validate_sets(rows, sets)
    return dict(version=1, hold=True, decisions=rows, sets=sets)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", type=Path, help="write a new JSON projection")
    args = parser.parse_args()
    data = projection()
    rows = data["decisions"]
    if args.export:
        with args.export.open("x", encoding="utf-8") as stream:
            json.dump(data, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
    print(len(rows), "decisions,", len({r["family"] for r in rows}), "families,",
          2 * len(rows), "fronts,", dict(Counter(r["decision"] for r in rows)))
    print("Physical hold. Editorial consistency and links only.")


if __name__ == "__main__":
    main()
