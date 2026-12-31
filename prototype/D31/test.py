"""Read the delivered fronts back: python -B -m prototype.D31.test. Needs panels/requirements.txt."""

import json
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
from xml.etree import ElementTree

from .build import ROOT, adapter, circuits, evidence, measure
from .fronts import NOTES, plan

NS = "{http://www.w3.org/2000/svg}"
PARTS = {"in": "C56407603", "out": "C56407603", "knob": "C5830005", "window": "C17590043", "toggle": "C908280"}


def version(pair):
    c, row = pair
    evidence.verify(ROOT, c, row)
    guide = (ROOT / row["comparison"]).read_text()
    study = json.loads((ROOT / row["width_history"]).read_text())
    assert all(row[k] in guide for k in ("gesture", "selection_reason", "reject_test"))
    assert all(measure(t["limit"]) in guide for t in row["rejections"])
    codes = {ref: line["order_code"] for line in c["population"]["lines"] for ref in line["controls"]}
    controls = {x["id"]: x for x in c["controls"]}
    hashes, legends = [], 0
    for layout in row["layouts"]:
        wide = layout["id"] == "Play"
        hp, points, intent = plan(c, wide)
        assert (hp, points, intent) == (layout["hp"], layout["parts"], study[layout["id"]])
        assert {p["control"] for p in points} == controls.keys() == {k for path in intent["signal"] for k in path} - {"path"}
        assert intent["sectors"]["provisional"] and intent["sectors"]["zones"]["kROOT"] == NOTES
        assert controls["tMINOR"]["states"] == ["MINOR", "MAJOR"]
        panel, _ = adapter.build(c, hp, points, intent)
        assert all(codes[p.ref] == PARTS[p.kind] for p in panel.parts)
        for ref, x in controls.items():
            assert [t for p, _, _, t, _ in adapter.art.labels(panel) if p.ref == ref] == [x["label"], *x["states"]]
            legends += 1 + len(x["states"])
        for view in ("visual_evidence", "cut", "plugged", "print"):
            data = (ROOT / layout[view]).read_bytes()
            hashes.append(sha256(data).hexdigest())
            doc = ElementTree.fromstring(data)
            if view != "print":
                assert doc.get("viewBox") == f"0 0 {layout['width_mm']} 128.5"
            else:
                assert doc.find(NS + "text").text == "50 mm · print at 100%"
    return hashes, sum(len(l["parts"]) for l in row["layouts"]), legends, len(row["rejections"])


def main():
    rows = json.loads((ROOT / "records.json").read_text())
    review = (ROOT / "review.md").read_text()
    with ProcessPoolExecutor() as pool:
        found = list(pool.map(version, zip(circuits(), rows, strict=True)))
    hashes = [h for f in found for h in f[0]]
    assert len(set(hashes)) == len(hashes) == 120 == len(list(ROOT.rglob("*.svg")))
    assert all(f"## {r['key']}\n" in review for r in rows)
    texts = [r[k] for r in rows for k in ("gesture", "reject_test")]
    assert len(set(texts)) == len(texts)
    print(f"PASS 15 versions, 120 different drawings, {sum(f[1] for f in found)} positions, "
          f"{sum(f[2] for f in found)} legends, {sum(f[3] for f in found)} failed narrower trials")


if __name__ == "__main__":
    main()
