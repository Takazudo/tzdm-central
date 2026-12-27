"""Design arithmetic and population checks. No measurements or processor implementation."""

import csv
import itertools
import json
import math
from collections import Counter

from prototype.shared.contract import catalog

from .build import ROOT
from .review import regressions

# Independent population checkpoints in Core, A, B order. Re-review on topology change.
EXPECTED = {
    66: [189, 205, 237],
    67: [134, 164, 150],
    68: [194, 220, 219],
    69: [201, 222, 208],
    70: [203, 229, 244],
}


def check(r):
    k = r["key"]
    n = int(k[1:4])
    v = k.split("-")[1]
    p = r["population"]
    needs = {i["id"]: i for i in p["needs"]}
    parts = Counter()
    for line in p["lines"]:
        parts[line["mpn"]] += line["qty"]
        assert line["qty"] == len(line["instances"])
    fixed = EXPECTED[n][["Core", "A", "B"].index(v)]
    assert len(needs) == p["fitted"] == sum(parts.values()) == fixed
    with (ROOT / (k + ".csv")).open() as fp:
        entries = list(csv.DictReader(fp))
    assert len(entries) == fixed and {e["instance"] for e in entries} == set(needs)
    regressions(r, needs, entries)
    assert parts["HX PZ2.54-1x3P TP-YQ"] == len(p["links"]) + (n == 69) + (n == 70)
    assert parts["PM254V-11-03-H85"] == len(p["links"])
    assert parts["IDC2.54-01-05PZS"] == 1 and parts["1206L016WR"] == 2
    assert parts["PTL30-10R0-103B2"] == sum(c["id"].startswith("s") for c in r["controls"])
    assert len({ch["instance"] for ch in p["channels"]}) == sum(
        o["kind"] == "ic" for o in needs.values()
    )
    for ch in p["channels"]:
        assert len({x["slot"] for x in ch["used"] + ch["unused"]}) == ch["capacity"]
        assert all(needs[s]["kind"] == "passive" for s in ch["bypass"])
    assert all(0 < q["result"] < 96 for q in r["calculations"][-3:])
    if n == 66:
        assert parts["CD74HC221M96"] == int(v == "B")
        assert all("q" + str(i) + "pmargin" in needs for i in range(5))
        width = 2 if v == "A" else 1
        for x in range(-1050, 3051):
            code = [x >= t * 1000 for t in range(-1, 4)]
            if width == 2:
                code = [code[1], code[1], code[3], code[3], False]
            shift = 2 - sum(code)
            assert 0 <= x + 1000 * shift < 1000 * width
        assert 1.5 < 0.7 * 37.4 * 0.1 < 4
    if n == 67:
        assert ("fifthTop" in needs) == (v == "A")
        assert ("VOICEcap" in needs) == (v == "B")
        for d in [-0.35, -0.25, -0.15, 0.15, 0.25, 0.35]:
            distance = -(d - 2 * max(d, 0))
            assert distance == abs(d)
            assert [distance < 0.2 or (last and distance <= 0.3) for last in [False, True]] == [
                abs(d) < 0.2,
                abs(d) <= 0.3,
            ]
        assert math.isclose(5 * 7 / 60, 7 / 12)
    if n == 68:
        assert {"riseLiftp", "riseLiftm"} <= needs.keys()
        assert all(0 < (rise + 10) / 3 < 11.3 - 2 for rise in [-6, 6])
        assert ("trailC" in needs) == (v == "A")
        assert ("CURVEcap" in needs) == (v == "B")
        for j in range(-100, 410):
            hinges = [-max(j - 100 * i, 0) for i in range(4)]
            a, b, c = [y - x for x, y in itertools.pairwise(hinges)]
            w = [100 - a, a - b, b - c, c]
            assert sum(w) == 100 and min(w) >= 0
            if j == 150:
                assert sum(z * t for z, t in zip(w, [0, 0.6 if v == "A" else 0.2, 0.8, 0])) == (
                    70 if v == "A" else 50
                )
    if n == 69:
        assert parts["ADS8866IDGSR"] == parts["DAC80502DRXT"] == parts["RP2354B"] == 1
        assert ("snapClamp" in needs) == (v == "A")
        assert ("potPULL0" in needs) == (v != "B")
        for steps in (6, 12):
            assert len({round(j * steps / 1200) for j in range(1201)}) == steps + 1
        for note in range(4001):
            adc = round(((note / 1000 + 15) / 8) * 65536 / 4)
            decoded = adc * 32 / 65536 - 15
            raw = round((decoded + 5) * 65536 / 10)
            assert abs(raw * 10 / 65536 - 5 - note / 1000) * 1200 < 0.385
    if n == 70:
        assert parts["SSI2164S-TU"] == 1 and parts["AD633ARZ"] == (v == "B")
        assert ("leadloop" in needs) == (v == "A")
        for a in range(6):
            for cap in range(6):
                first = min(a, cap) if v == "A" else 0
                total = 3 if v == "A" else a + 3
                g = min(1, (cap - first) / total)
                out = [first if v == "A" else g * a, 2 * g, g]
                assert math.isclose(sum(out), min(a + 3, cap)) and out[1] == 2 * out[2]
    print(k, fixed, "proposed parts, analytical checks passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    records = json.loads((ROOT / "records.json").read_text())
    assert len(records) == 15 and {r["key"] for r in records} == {
        k for k, i in catalog()[1].items() if i["circuit_group"] == "C14"
    }
    for row in records:
        check(row)
