"""Check the final public projections against the authored circuit and panel records."""
from collections import Counter
import csv
import re
from html import unescape
from itertools import groupby
from pathlib import Path
from xml.etree import ElementTree

from prototype.index.packing import expand
from prototype.site.drawings import drawing as encode_drawing, restore
from prototype.shared.contract import catalog, decode, require
from prototype.shared.groups import owned, records

SOURCE = Path(__file__).resolve().parents[1]


def originals(keys):
    # Bound memory to one group even for a complete export.
    versions = catalog()[1]
    for group, members in groupby(keys, key=lambda key: versions[key]["design_group"]):
        expected = list(members)
        circuits = records(SOURCE, versions[expected[0]]["circuit_group"], expected)
        designs = records(SOURCE, group, expected)
        for key in expected:
            yield circuits[key], designs[key], SOURCE / group


def check_csv(path, key, pop):
    needs = {n["id"]: n for n in pop["needs"]}
    lines = {i: line for line in pop["lines"] for i in line["instances"]}
    with path.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream, strict=True)
        expanded = list(reader)
        require(len(set(reader.fieldnames)) == len(reader.fieldnames), f"{key}: duplicate columns")
    require(len(expanded) == len(lines) == pop["fitted"] and
            {r["instance"] for r in expanded} == set(lines) == set(needs), f"{key}: fitted instances")
    for row in expanded:
        instance = row["instance"]
        need, line = needs[instance], lines[instance]
        expected = dict(key=key, instance=instance, line=line["id"], block=need["block"], role=need["role"],
                        physical_hold="HOLD", hardware_tests="NOT RUN",
                        open_fields=", ".join(g["field"] for g in line["gaps"]),
                        source_ids=", ".join(line["evidence"]))
        for field in ("board_role", "description", "value_spec", "tolerance", "rating", "manufacturer",
                      "mpn", "suffix", "package", "supplier", "order_code", "assembly"):
            expected[field] = line[field] or "Unresolved"
        require(row == expected, f"{key}: incorrect CSV fields for {instance}")
    return expanded


def advice(path, fallback):
    # An explicit curation paragraph takes precedence over the opening recommendation.
    intro = path.read_text(encoding="utf-8").partition("\n## Compare ")[0]
    paragraphs = intro.strip().split("\n\n")[2:]
    if path.parents[1].name in ("D27", "D28"):
        return next(p.strip() for p in paragraphs if p.startswith("Choose "))
    if "D29" <= path.parents[1].name <= "D52":
        return fallback
    for paragraph in paragraphs:
        if paragraph.startswith("**Curation.** "):
            return paragraph[len("**Curation.** "):].strip().replace("**", "")
    return next((p.strip().replace("**", "") for p in paragraphs if not p.startswith(("#", "|"))), fallback)


def check_outputs(dist: Path, keys):
    policy = decode((SOURCE.parent / "circuit/publication/selection.json").read_text(encoding="utf-8"))
    selected = set(policy["sourceIds"])
    linkable = set(policy["linkableSourceIds"])
    data = dist / "prototype-data"
    index = expand(decode((data / "index.json").read_text()))
    rows = index["versions"]
    require([r["key"] for r in rows] == keys, "incorrect version sequence")
    counts = Counter()
    for row, (circuit, design, directory) in zip(rows, originals(keys), strict=True):
        key = row["key"]
        page = unescape((dist / row["path"].lstrip("/") / "index.html").read_text())
        detail = decode((data / f"{key}.json").read_text())
        c, d = detail["circuit"], detail["design"]
        for record in (c, d):
            require(record["key"] == key and record["hold"] and record["tests"] == "NOT RUN",
                    f"{key}: missing physical hold")
        for source, public in zip(circuit["sources"], c["sources"], strict=True):
            sid = source["id"]
            url = source["url"]
            if "/.claude/" in url or (sid in selected and sid not in linkable):
                url = None
            require(public == dict(source, url=url), f"{key}: incorrect source projection for {sid}")
        pop = circuit["population"]
        require(c["population"] == {k: v for k, v in pop.items() if k != "csv"}, f"{key}: population")
        blocks = circuit["diagram"]["blocks"]
        # Graphite collapses ASCII whitespace in prose, including alignment
        # spaces in the ORDER diagrams. JSON must retain the exact source.
        visible = re.sub(r"[ \t\r\n\f]+", " ", page)
        require(c["diagram"]["blocks"] == blocks and
                all(re.sub(r"[ \t\r\n\f]+", " ", b[k]) in visible
                    for b in blocks for k in ("purpose", "behavior")), f"{key}: blocks")
        expanded = check_csv(data / f"{key}.csv", key, pop)
        require(row["fitted"] == pop["fitted"], f"{key}: fitted count")
        require(Counter(r["assembly"] for r in expanded) == row["burden"], f"{key}: assembly")
        terms = {index["terms"][i] for i in row["parts"]}
        require(all(not v or v in terms for line in pop["lines"] for v in (line["mpn"], line["order_code"])),
                f"{key}: missing component search term")
        require(row["selected"] == d["selected"] == design["selected"], f"{key}: wrong selection")
        expected = advice(owned(directory, design["comparison"]), design["selection_reason"])
        require(expected == row["recommendation"] and expected in page, f"{key}: recommendation")
        if key >= "P141":
            require(not any("](" in note or note in (row["patch"], expected) for note in detail["notes"]), f"{key}: guide text")
        for suffix in ("csv", "json"):
            require(f"/prototype-data/{key}.{suffix}" in page, f"{key}: missing static download")
        require(set(row["panels"]) == {"Compact", "Play"}, f"{key}: missing front")
        for layout in design["layouts"]:
            name = layout["id"]
            size = row["panels"][name]
            require(size == {k: layout[k] for k in ("hp", "width_mm", "height_mm")}, f"{key}: size")
            for view in ("visual_evidence", "cut", "plugged", "print"):
                file = data / f"{key}-{name}-{view}.svg"
                require(f"/prototype-data/{file.name}" in page, f"{key}: missing static front")
                drawing = file.read_bytes()
                original = owned(directory, layout[view]).read_bytes()
                require(drawing == encode_drawing(key, original) and restore(drawing) == original, f"{file.name}: changed drawing")
                root = ElementTree.fromstring(drawing)
                w, h = map(float, root.attrib["viewBox"].split()[2:])
                expected_size = (max(60, size["width_mm"] + 10), 150) if view == "print" else (
                    size["width_mm"], size["height_mm"])
                require((w, h) == expected_size, f"{file.name}: wrong drawing scale")
                if view == "print":
                    ruler = root.find(".//*[@id='reference']")
                    require(ruler is not None and ruler.get("d") == "M5 138v4m0 -2h50m0 -2v4" and
                            all(root.get(k, "").endswith("mm") and float(root.get(k)[:-2]) == v
                                for k, v in (("width", w), ("height", h))),
                            f"{file.name}: invalid print scale or ruler")
                counts["drawings"] += 1
        counts["fitted instances across alternatives"] += len(expanded)
        counts["grouped lines"] += len(pop["lines"])
    print("Verified public projections", dict(counts), flush=True)
