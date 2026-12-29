"""Exercise the finished export checker with isolated, single-field corruptions."""
import argparse
import csv
from io import StringIO
import json
from pathlib import Path
import shutil
import tempfile

from prototype.shared.contract import catalog
from prototype.site.check import check_outputs


def encode(payload):
    return json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode() + b"\n"


def exercise(dist, complete=False):
    keys = [key for key, row in catalog()[1].items() if complete or row["design_group"] in ("D01", "D22")]
    check_outputs(dist, keys)
    data = dist / "prototype-data"
    accepted = []

    def reject(label, file, changed):
        original = file.read_bytes()
        assert changed != original
        file.write_bytes(changed)
        try:
            check_outputs(dist, keys)
        except ValueError as error:
            print(label, "rejected", error)
        else:
            accepted.append(label)
        finally:
            file.write_bytes(original)

    parts = data / "P001-Core.csv"
    for field in ("mpn", "block"):
        with parts.open(newline="", encoding="utf-8") as stream:
            rows = list(csv.reader(stream))
        rows[1][rows[0].index(field)] = "wrong"
        stream = StringIO()
        csv.writer(stream).writerows(rows)
        reject(field, parts, stream.getvalue().encode())

    detail = data / "P001-Core.json"
    payload = json.loads(detail.read_bytes())
    payload["circuit"]["diagram"]["blocks"][0]["behavior"] = "Wrong behavior"
    reject("architecture", detail, encode(payload))
    toggle = data / "P001-A.json"
    for suffix, url in (("official", "https://example.invalid/withheld"), ("mirror", None)):
        payload = json.loads(toggle.read_bytes())
        sid = "src-toggle-2ms1t1b1m2qes-5-" + suffix
        next(s for s in payload["circuit"]["sources"] if s["id"] == sid)["url"] = url
        reject("source " + suffix, toggle, encode(payload))
    drawing = data / "P001-Core-Compact-print.svg"
    reject("ruler", drawing, drawing.read_bytes().replace(b"m0 -2h50m", b"m0 -2h45m", 1))
    index = data / "index.json"
    for key in ("P001-Core", "P107-A"):
        payload = json.loads(index.read_bytes())
        next(r for r in payload["versions"] if r["key"] == key)["recommendation"] = "Wrong advice"
        reject(key + " recommendation", index, encode(payload))
    if complete:
        page = dist / "docs/prototype/p140/index.html"
        reject("return order", page, page.read_bytes().replace(b"HP25", b"HP52"))
    if accepted:
        raise AssertionError(f"Corruptions accepted: {accepted}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--all", action="store_true", help="check the complete collection instead of the pilot")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        for path in ("docs/prototype", "prototype-data"):
            shutil.copytree(args.source / path, Path(folder) / path)
        exercise(Path(folder), args.all)
