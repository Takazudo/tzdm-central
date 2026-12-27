"""Offline design witnesses and counterexamples. No firmware or bench measurements."""

import json
import math
import sys
from copy import deepcopy
from importlib import import_module
from itertools import product
from build import HERE, api, catalog, check_circuit, interfaces
from obligations import verify

if not __debug__:
    sys.exit("Assertions required")


def musical_cases():
    # Relay. Edges already high at entry are never events. Time advances on CLK only.
    def waited(entry_high, sequence, limit=None):
        count = 0
        old = entry_high
        for i, (master, cue, override) in enumerate(sequence, 1):
            count += master
            if override or (cue and not old) or count == limit:
                return i
            old = cue
        return None

    stalled = [(1, 1, 0)] * 8
    assert waited(True, stalled) is None
    assert waited(True, stalled[:4] + [(0, 0, 0), (0, 1, 0)]) == 6
    assert waited(False, [(0, 0, 0), (0, 0, 1)]) == 2
    assert waited(False, [(1, 1, 1)], 1) == 1
    for cap in range(1, 9):
        assert waited(True, stalled, cap) == cap
        assert waited(False, [(0, 0, 0)] * 8, cap) is None
    assert 4.7 < 5 * 100000 / 100210 * 100 / 101.5 < 5
    # With the 1.1 MΩ feedback path and collector pessimistically high.
    assert 5.25 * (1 / 0.99 + 1 / 1.089) / (1 / 0.99 + 1 / 1.089 + 1 / 0.101) < 0.86
    assert 4.75 - 1.01 * 2.9 > 1.8
    # Splice. Both controls must reach dry before changing source.
    for bed, insert, k in product((-4, 0, 4), (-4, 0, 4), range(101)):
        f = k / 100
        out = bed + f * (insert - bed)
        rest = bed + (1 - f) * (insert - bed)
        assert abs(out + rest - bed - insert) < 1e-12
        assert abs(out) <= 4 and abs(rest) <= 4
        if bed == insert:
            assert out == rest == bed
        if not insert and k == 100:
            assert out == 0
    tau = (10100 + 210) * 10.5e-9
    assert math.exp(-0.001 / tau) < 0.00011
    assert 0 < 3 * (1 - 1e6 / (1e6 + 10100 + 210)) < 0.04
    # Anchor. Plug state and signal are independent, including a grounded source.
    lands = [0, None, None, None, None]
    assert [2 if x is None else x for x in lands] == [0, 2, 2, 2, 2]
    assert [x is not None for x in lands] == [True, False, False, False, False]
    assert 0.5 * (4 - 1) == 1.5
    assert 1 - math.exp(-10e-6 / (0.99e6 * 9.5e-9)) < 0.0011
    for ohm, cap in product((80990, 121010), (90e-9, 110e-9)):
        assert 0.9 < 2 * (1 - math.exp(-0.010 / (ohm * cap))) < 1.65
        assert 2 * math.exp(-0.002 / ((1010 + 210) * cap)) < 0.15

    # Guest List. Independent modular-distance oracle against a bounded scan.
    def win(old, mask, all_high=False):
        for distance in range(1, 5):
            candidate = (old + distance - 1) % 4 + 1
            if all_high or mask & (1 << (candidate - 1)):
                return candidate
        return None

    for old, mask, override in product(range(5), range(16), (False, True)):
        eligible = [i for i in range(1, 5) if override or mask & (1 << (i - 1))]
        expected = min(eligible, key=lambda i: (i - old - 1) % 4, default=None)
        assert win(old, mask, override) == expected
    cursor, held, skips = 1, 2.5, 0
    for mask in [0] * 8 + [8]:
        winner = win(cursor, mask)
        if winner:
            cursor, held = winner, 4
        else:
            skips += 1
            assert held == 2.5 and cursor == 1
    assert (cursor, held, skips) == (4, 4, 8)
    assert win(win(win(1, 0, True), 0, True), 9) == 4
    assert all(abs(5 * round(65536 * i / 5) / 65536 - i) < 0.00004 for i in range(1, 5))
    # Keyholes. A half-depth key must stop reducing gain above full scale.
    for step in range(101):
        depth = step / 100
        prior = 1
        for key in range(601):
            k = min(1, key / 500)
            gain = 1 - depth * k
            assert 0 <= gain <= prior
            if key >= 500:
                assert gain == 1 - depth
            prior = gain
            for signal in (-4, 4):
                audible = signal * gain
                take = signal - audible
                assert abs(take - signal * depth * k) < 1e-12
    assert 6 * 10.1 / 20 < 3.14
    assert 3 * 36 + 45 + 15 + 10 + 28 < 250
    print(
        "PASS · Relay edge/deadline cases, 909 mix points, landing and slew limits, "
        "160 scans, 60701 depth/key points"
    )


def reject(fn, *args):
    try:
        fn(*args)
    except (ValueError, KeyError):
        return
    raise AssertionError("Uncaught mutation")


def records():
    data = json.loads((HERE / "records.json").read_text())
    plans = json.loads((HERE / "recipes.json").read_text())
    expected = catalog()[1]
    assert len(data) == len(plans) == 15
    assert (HERE / "interfaces.csv").read_text() == interfaces({r["key"]: r for r in data})
    panel = import_module("prototype.panel-tools.adapter") if "--panel" in sys.argv else None
    interfaces_seen = 0
    tests = 0
    pilots = {
        101: ["iWAIT3", "time", "route", "oCV"],
        102: ["iIN5", "route", "oOUT"],
        103: ["iLAND1", "route", "oCV"],
        104: ["iASK2", "time", "route", "oHIT"],
        105: ["iKEY3", "route", "time", "route", "oOPEN"],
    }
    for row in data:
        key = row["key"]
        plan = plans[key]
        pop = row["population"]
        check_circuit(row, expected[key])
        api["reconcile"](row, plan)
        verify(row)
        assert (HERE / pop["csv"]).read_text() == api["expanded_csv"](row)
        by_id = {v: l for l in pop["lines"] for v in l["instances"]}
        assert len(by_id) == len(pop["needs"]) == pop["fitted"]
        readings = {c["subject"]: c["result"] for c in row["calculations"]}
        assert 0 < readings["Hot single short margin"]
        assert math.isclose(
            readings["Hot single short margin"],
            96 - readings["Positive rail"] - 12 / 1.485,
            abs_tol=0.00051,
        )
        assert readings["Output fault"] < 0.4
        gates = sum(c["recipe"] == "gate" for c in plan["calls"])
        five = (
            9 + (gates + 1) * 5.25 / 4.653 + 5.25 / 29.7 + (0.3 if key.startswith("P104") else 0.03)
        )
        assert five < (19.6 if gates > 2 else 13) and five * 0.101 < 2
        controls = {c["id"]: c for c in row["controls"]}
        if panel:
            panel.signal_paths(row, controls, [pilots[int(key[1:4])]])
        for cid, c in controls.items():
            interfaces_seen += 1
            assert c["label"] == cid[1:]
            if cid.startswith("t"):
                assert len(set(c["states"])) == 2 and max(map(len, c["states"])) <= 7
            if panel:
                panel.check_profile(
                    cid, panel.KINDS[c["role"]], by_id[c["instance"]]["mpn"], c["centre_zero"]
                )
        for what in ("missing", "duplicate", "channel", "pair", "control", "terminals"):
            bad = deepcopy(row)
            p = bad["population"]
            if what == "missing":
                p["needs"].pop()
            if what == "duplicate":
                p["lines"][0]["instances"] *= 2
            if what == "channel":
                p["channels"][0]["used"].clear()
            if what == "pair":
                p["links"][0]["second"] = p["links"][0]["first"]
            if what == "control":
                bad["controls"][0]["role"] = "output"
            if what == "terminals":
                next(i for i in p["needs"] if i["id"] == "preload")["terminals"] = "5V to VCC"
                reject(api["reconcile"], bad, plan)
            else:
                reject(check_circuit, bad, expected[key])
            tests += 1
        wrong = deepcopy(row)
        for line in wrong["population"]["lines"]:
            if "preload" in line["instances"]:
                line["order_code"] = "C14675"
        reject(verify, wrong)
        tests += 1
        # Even a balanced ledger must reject a wrong circuit path.
        if key in ("P102-A", "P105-B"):
            bad = deepcopy(row)
            tag = "otherBase" if key == "P102-A" else "fbDiff"
            next(i for i in bad["population"]["needs"] if i["id"] == tag)[
                "terminals"
            ] = "ground to wrong node"
            reject(verify, bad)
            tests += 1
        print(
            key,
            len(controls),
            pop["fitted"],
            len(pop["channels"]),
            len(pop["links"]),
            readings["Hot single short margin"],
        )
    assert interfaces_seen == 253
    print(
        "PASS · 15 versions, 253 controls,",
        tests,
        "rejected mutations",
        "· panel profiles and directed paths" if panel else "· optional adapter not requested",
    )


if __name__ == "__main__":
    musical_cases()
    records()
