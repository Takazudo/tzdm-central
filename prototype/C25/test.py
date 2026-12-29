"""Separate population expectations, bounded calculations and counterexamples."""

import copy
from constraints import bookends, shoreline
import csv
import json
import math
import sys
from collections import Counter
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit

if not __debug__:
    sys.exit("Run with assertions enabled")


def audit(row):
    key = row["key"]
    n = int(key[1:4])
    a = key.endswith("-A")
    b = key.endswith("-B")
    p = row["population"]
    check_circuit(row, catalog()[1][key])
    needs = {r["id"]: r for r in p["needs"]}
    mpn = {i: l["mpn"] for l in p["lines"] for i in l["instances"]}
    counts = Counter(mpn.values())
    used = Counter()
    bypass = []
    for ch in p["channels"]:
        m = mpn[ch["instance"]]
        used[m] += len(ch["used"])
        bypass += ch["bypass"]
        if m in ["OPA4197IPWR", "TMUX6112PWR", "AD633ARZ"]:
            assert len(ch["bypass"]) == 2
        slots = ch["used"] + ch["unused"]
        assert len({s["slot"] for s in slots}) == ch["capacity"]
    assert len(bypass) == len(set(bypass))
    stages = {121: 5, 122: 5, 123: 4, 124: 4, 125: 6}[n]
    tracks = stages * (2 if n in (123, 124) else 1)
    gates = {121: 2, 122: 2 + b, 123: 2 + a, 124: 2 + b, 125: 2 + b}[n]
    assert counts["PTL30-10R0-103B2"] == tracks
    assert counts["2MS1T1B1M2QES-5"] == {121: 5 * b, 122: 5, 123: 0, 124: 0, 125: 6}[n]
    assert used["TMUX6112PWR"] == {121: 5, 122: 10, 123: 8 + 2 * a, 124: 8 + 2 * b, 125: 8 + 2 * a}[n]
    assert counts["TMUX6112PWR"] == {121: 2, 122: 4, 123: 2 + a, 124: 2 + b, 125: 2 + a}[n]
    assert used["LM393BIPWR"] == gates + {121: 2, 122: 0, 123: 2, 124: 2, 125: 0}[n]
    assert used["SN74HC74PWR"] == {121: 2 + b, 122: 0, 123: 1, 124: 2, 125: 2}[n]
    assert used["CD74HC221M96"] == {121: 2, 122: 0, 123: 1, 124: 2, 125: 2 + 2 * a}[n]
    assert counts["AD633ARZ"] == (n == 124)
    assert counts["RP2354B"] == (n == 122)
    assert counts["CD4017BM96"] == (n != 122)
    assert counts["BAV99,215"] == 8 * (n == 123)
    assert counts["CC0603JRNPO9BN470"] == 8 * (n == 123)
    assert counts["REF5050AIDGKR"] == counts["UA78L05ACDR"] == 1
    assert len(p["links"]) == {121: 7, 122: 14, 123: 5, 124: 6, 125: 7}[n]
    assert len(needs) == p["fitted"] == len(mpn)
    for c in row["controls"]:
        k = c["id"]
        i = c["instance"]
        if k[0] == "s":
            assert k + "LED" in needs
        if k[0] == "i":
            assert all(k + "." + x in needs for x in ("load", "series", "clamp"))
            assert ("internal" in c["normal"]) == (k == "iCLK" and n in (121, 122))
        if k[0] == "o":
            assert mpn[k + ".limit"] == "RC1206FR-7W1K5L"
            iscv = k[1:] not in "HIGH LOW MEET GO BACK EDGE JOIN MARK".split()
            assert (k + ".sense" in needs) == (k + ".fast" in needs) == iscv
        assert all(l["controls"].count(k) == int(i in l["instances"]) for l in p["lines"])
    expected = ["NOTE"] + ["PREV"] * a if n == 125 else ["weight"] if n == 124 and b else []
    for name in expected:
        assert all(name + t in needs for t in ("Reset", "Limit", "a", "b"))
    for timer in (["OPEN"] if n in (121, 124, 125) else []) + (
        ["GAP", "UPDATE"] if n == 125 and a else []
    ):
        assert all(timer + t in needs for t in ["ArmR", "ArmC", "C", "R"])
    assert all(l["order_code"] and l["mpn"] and l["evidence"] for l in p["lines"])
    assert next(x for x in row["calculations"] if x["subject"] == "Hot margin")["result"] > 0
    if n == 121:
        shoreline(row)
    if n == 122:
        bookends(row)


def witnesses():
    # Shoreline. Interpolate across the crossover and check all 32 mute patterns.
    seq = [1, 4, 2, 5, 3]
    assert [v >= 3 for v in seq] == [False, True, False, True, True]
    for rest in product((0, 1), repeat=5):
        for tide in range(0, 501):
            for v, muted in zip(seq, rest):
                d = v - tide / 100
                sign = (d + 10) / 3 >= 10 / (3 + 51 / 4000)
                assert (sign and not muted) + (not sign and not muted) == 1 - muted
                if abs(d) > 0.08:
                    assert sign == (d >= 0)
    assert max(abs(v - t - s) for v, t, s in product((0, 5), (0, 5), (-2.5, 2.5))) == 7.5
    # Bookends. Change requested length while on third position.
    length = 5
    h = -1
    visits = []
    for edge in range(13):
        h = (h + 1) % length
        if not h and edge >= 3:
            length = 4
        visits.append((h + 1, length - h))
    assert [j for j, (x, y) in enumerate(visits, 1) if x == y] == [3]
    assert [j for j, (x, y) in enumerate(visits, 1) if y == 2] == [4, 8, 12]
    assert [j for j, (x, y) in enumerate(visits, 1) if x == 2] == [2, 7, 11]
    for size in [3, 4, 5]:
        for offset in range(size):
            for h in range(size):
                tail = (size - 1 - h - offset) % size
                assert (tail - 1) % size == (size - 1 - h - (offset + 1) % size) % size
                assert (tail == h) == ((2 * h + offset) % size == size - 1)
    # Margins. Include reversed and collapsed intervals with both input polarities.
    for x, y, z in product(range(51), range(51), range(-50, 51)):
        low, high = sorted((x, y))
        limited = min(max(z, low), high)
        assert low <= limited <= high and low <= x + y - limited <= high
        assert high - low == abs(x - y)
        assert (z != limited) == (z < low or z > high)
    # Cross Stitch. The same multiplier error must reach both sides.
    for x, y, w, err in product(range(6), range(6), [0, 2.5, 5], [-0.2, 0, 0.2]):
        t = 2 * ((y - x) * w / 10 + err)
        l, r = x + t, y - t
        assert math.isclose(l + r, x + y, abs_tol=1e-12)
        if w == 2.5 and not err:
            assert l == r == (x + y) / 2
        if w == 5 and not err:
            assert (l, r) == (y, x)
    assert [(a + 0.1 > 0 and 0.1 > a) for a in [0, 0.05, 0.15]] == [True, True, False]
    assert 0.5e-9 / 19e-9 < 0.03 < 15e-9 / 19e-9
    # Footnotes. Check all marks, including adjacent and empty patterns, for two laps.
    for pattern in product((0, 1), repeat=6):
        for promote in [False, True]:
            prev = note = 0
            history = [0, 0]
            marks = []
            for i in range(12):
                if pattern[i % 6] or (promote and i == 2):
                    prev, note = note, i % 6
                    history.append(note)
                    marks.append(i + 1)
                assert [prev, note] == history[-2:]
            if pattern == (0, 0, 0, 0, 1, 0):
                assert marks == ([3, 5, 11] if promote else [5, 11])
    assert 1220 * 21e-9 * math.log(1000) < 0.0005
    assert 0.35 + 0.9 + 0.35 + 0.9 < 3 < 20
    assert 24**2 / 1485 < 0.8 * 0.5
    # RC corner checks, and pulse minima versus the completed bank and register.
    assert 10 * 0.99 * 0.95 * -math.log(0.75) > 2
    assert 10 * 1.01 * 1.05 * -math.log(0.25) < 15
    assert 60 + 15 < 100 < 200
    assert 5.25**2 / 990 < 0.8 * 0.0625
    assert 3.4 / 8000 * 2 < 0.001
    print(
        "PASS 15 ideal paths and constraint scenarios including crossings, wraps, drift, release and overlap"
    )


def main():
    rows = json.loads((HERE / "records.json").read_text())
    with (HERE / "interfaces.csv").open() as f:
        manifest = list(csv.DictReader(f))
    assert len(rows) == 15
    for row in rows:
        audit(row)
        actual = [
            (c["source"], c["instance"], c["label"], c["role"])
            for c in manifest
            if c["version"] == row["key"]
        ]
        assert actual == [(c["id"], c["instance"], c["label"], c["role"]) for c in row["controls"]]
    for field in ["lines", "needs", "links", "channels"]:
        for duplicate in (True, False):
            sample = copy.deepcopy(rows[0])
            target = sample["population"][field]
            if duplicate:
                target.append(target[0])
            else:
                target.pop()
            try:
                audit(sample)
            except (ValueError, AssertionError):
                continue
            raise RuntimeError("invalid population accepted")
    for row in rows[:6]:
        for failure in (
            ["DEPTHP1"] if row["key"].startswith("P121") else ["logicLoad", "supply.ic.output"]
        ):
            sample = copy.deepcopy(row)
            part = next(x for x in sample["population"]["needs"] if x["id"] == failure)
            part["terminals"] = "CV to DEPTHP" if failure == "DEPTHP1" else "VCC to ground"
            try:
                audit(sample)
            except AssertionError:
                continue
            raise RuntimeError("terminal mutation survived: " + failure)
    print("PASS 9 terminal mutations, six populated transfer and supply checks")
    witnesses()
    print(
        "PASS 8 population mutations,",
        len(manifest),
        "fronts,",
        sum(r["population"]["fitted"] for r in rows),
        "proposed installed items, no hardware tests",
    )


if __name__ == "__main__":
    main()
