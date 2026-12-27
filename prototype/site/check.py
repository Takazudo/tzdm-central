"""Check the final public projections, including every instance and every drawing."""
import csv
from pathlib import Path
from collections import Counter
import json
from xml.etree import ElementTree

from prototype.shared.contract import require
from prototype.site.compiler import VIEWS


def check_outputs(dist: Path, keys):
    data = dist / "prototype-data"
    index = json.loads((data / "index.json").read_text())
    rows = index["versions"]
    require([r["key"] for r in rows] == keys, "incorrect version sequence")
    counts = Counter()
    for row in rows:
        key = row["key"]
        page = (dist / row["path"].lstrip("/") / "index.html").read_text()
        detail = json.loads((data / f"{key}.json").read_text())
        c, d = detail["circuit"], detail["design"]
        for record in (c, d):
            require(record["key"] == key and record["hold"] and record["tests"] == "NOT RUN",
                    f"{key}: missing physical hold")
        pop = c["population"]
        expected = {(i, line["id"]) for line in pop["lines"] for i in line["instances"]}
        with (data / f"{key}.csv").open(newline="", encoding="utf-8") as stream:
            expanded = list(csv.DictReader(stream))
        require(len(expanded) == len(expected) == row["fitted"] == pop["fitted"] and
                expected == {(r["instance"], r["line"]) for r in expanded}, f"{key}: fitted count")
        require(all(r["key"] == key and r["physical_hold"] == "HOLD" and
                    r["hardware_tests"] == "NOT RUN" for r in expanded), f"{key}: CSV status")
        require(Counter(r["assembly"] for r in expanded) == row["burden"], f"{key}: assembly")
        terms = {index["terms"][i] for i in row["parts"]}
        require(all(not v or v in terms for line in pop["lines"] for v in (line["mpn"], line["order_code"])),
                f"{key}: missing component search term")
        require(row["selected"] == d["selected"], f"{key}: wrong selection")
        for suffix in ("csv", "json"):
            require(f"/prototype-data/{key}.{suffix}" in page, f"{key}: missing static download")
        for name, size in row["panels"].items():
            for view in VIEWS:
                file = data / f"{key}-{name}-{view}.svg"
                require(f"/prototype-data/{file.name}" in page, f"{key}: missing static front")
                root = ElementTree.parse(file).getroot()
                w, h = map(float, root.attrib["viewBox"].split()[2:])
                expected_size = (max(60, size["width_mm"] + 10), 150) if view == "print" else (
                    size["width_mm"], size["height_mm"])
                require((w, h) == expected_size, f"{file.name}: wrong drawing scale")
                counts["drawings"] += 1
        counts["fitted instances across alternatives"] += len(expanded)
        counts["grouped lines"] += len(pop["lines"])
    print("Verified public projections", dict(counts), flush=True)
