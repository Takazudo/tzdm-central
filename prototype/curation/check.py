"""Join musical choices to the reviewed proposals. No site writes or hardware verdicts."""
import argparse
from collections import Counter
import csv
import json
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
    for left, right in (("P006", "P106"), ("P007", "P111"), ("P008", "P126")):
        require(by_id[left]["compare"] == right and by_id[right]["compare"] == left, left + " pair")
    return decisions


def baseline():
    project = ROOT.parent
    inventory = project / ".claude/skills/component-spec-audit/references/inventory.json"
    rows = decode(inventory.read_text())["lines"] + decode((project / "catalog/usage.json").read_text())["parts"]
    return {(r["manufacturer"], r["mpn"], r["package"], r["lcsc"]) for r in rows if r["lcsc"]}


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
    return dict(key=key, family=identity["family"], hold=True, selected=selected, hp=hp,
                **burden(circuit["population"], known))


def collect():
    names, identities = catalog()
    with (HERE / "choices.tsv").open(encoding="utf-8", newline="") as stream:
        choices = editorial(names, csv.DictReader(stream, delimiter="\t"))
    require(choices.keys() == identities.keys(), "version coverage")
    known = baseline()
    for number in GROUPS:
        group = {k: i for k, i in identities.items() if i["design_group"] == "D" + number}
        circuits = records(ROOT, "C" + number, group)
        designs = records(ROOT, "D" + number, group)
        for key, identity in group.items():
            c, d = circuits[key], designs[key]
            row = compare(identity, c, d, known)
            row.update(choices[key], name=names[key[:4]])
            yield row, c, d


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", type=Path, help="write a new JSON projection")
    args = parser.parse_args()
    rows = [r for r, _, _ in collect()]
    if args.export:
        with args.export.open("x", encoding="utf-8") as stream:
            json.dump(rows, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
    print(len(rows), "decisions,", len({r["family"] for r in rows}), "families,",
          2 * len(rows), "fronts,", dict(Counter(r["decision"] for r in rows)))
    print("Physical hold. Editorial consistency and links only.")


if __name__ == "__main__":
    main()
