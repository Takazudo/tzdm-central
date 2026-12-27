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


def relay_trace(words, plugged, limit=None):
    """Qualified snapshots in µs. LOWn means two confirmed post-entry lows.
    Edge tokens are rises, and a reset terminates this single armed run.
    """
    lane = beats = 0
    armed = False
    arrivals, windows = [], []
    previous = -20
    for t, *signals in words:
        assert t > previous and t % 20 == 0
        previous = t
        if "RST" in signals:
            windows = [(start, min(stop, t)) for start, stop in windows if start < t]
            lane = 0
            break
        active = lane in plugged
        armed |= active and f"LOW{lane}" in signals
        beats += int(active and "CLK" in signals)
        choices = [
            ("NEXT", "NEXT" in signals),
            ("WAIT", armed and f"WAIT{lane}" in signals),
            ("LIMIT", active and limit is not None and beats == limit),
            ("CLK", not active and "CLK" in signals),
        ]
        cause = next((name for name, yes in choices if yes), None)
        if cause:
            lane = lane % 5 + 1
            arrivals.append((t, lane, cause, lane in plugged))
            beats, armed = 0, False
            windows.append((t + 1000, t + 3000))
    distinct = all(b[0] - a[1] >= 1200 for a, b in zip(windows, windows[1:]))
    return arrivals, windows, distinct, lane


def relay_cases():
    enter = [(0, "NEXT"), (40, "LOW1")]
    for limit in (None, 1):
        for trigger, cause in [("NEXT", "NEXT"), ("WAIT1", "WAIT"), ("CLK", "LIMIT")]:
            advances, pulses, distinct, owner = relay_trace(enter + [(5000, trigger)], {1, 2}, limit)
            if trigger == "CLK" and limit is None:
                assert owner == 1 and len(advances) == 1
                continue
            assert advances == [(0, 1, "NEXT", True), (5000, 2, cause, True)]
            assert pulses == [(1000, 3000), (6000, 8000)] and distinct and owner == 2
    # Held high on entry and an off-lane edge cannot release a waiting lane.
    hold = [(0, "NEXT", "WAIT1"), (1000, "WAIT2")] + [(5000 + i * 10000, "CLK") for i in range(8)]
    assert relay_trace(hold, {1})[3] == 1
    fresh = hold[:6] + [(37000, "LOW1"), (39000, "WAIT1")]
    assert relay_trace(fresh, {1})[0][-1] == (39000, 2, "WAIT", False)
    for limit in range(1, 9):
        assert relay_trace(hold[: limit + 2], {1}, limit)[0][-1] == (
            5000 + (limit - 1) * 10000,
            2,
            "LIMIT",
            False,
        )
        assert relay_trace(hold[:2], {1}, limit)[3] == 1
    for signals, cause in [(("NEXT", "WAIT1", "CLK"), "NEXT"), (("WAIT1", "CLK"), "WAIT")]:
        result = relay_trace(enter + [(5000, *signals), (5020, "LOW2")], {1, 2}, 1)
        assert result[0][-1] == (5000, 2, cause, True) and len(result[0]) == 2
    assert relay_trace([(0, "NEXT", "CLK"), (10000, "CLK")], {1}, 1)[0][-1] == (
        10000,
        2,
        "LIMIT",
        False,
    )
    assert relay_trace(enter + [(2000, "NEXT", "CLK", "WAIT1", "RST")], {1}, 1)[1:] == (
        [(1000, 2000)],
        True,
        0,
    )
    # Later words still act before a HIT starts or while it is high.
    for delta in (20, 1000, 2000, 3000, 3180, 3200, 5000):
        arrivals, windows, distinct, owner = relay_trace([(0, "NEXT"), (delta, "CLK")], {2})
        assert owner == 2 and arrivals[-1] == (delta, 2, "CLK", True)
        assert windows[-1] == (delta + 1000, delta + 3000)
        assert distinct == (delta >= 3200)
    assert relay_trace(enter + [(2000, "WAIT1")], {1})[2:] == (False, 2)


def glide_cases():
    # Rejection witnesses for the former direct multiplier load.
    for r in (1000, 1210):
        parallel = 1 / (1 / 6020 + 1 / r)
        assert parallel < 2000 and 5 / parallel > 0.004
    for r, shunt, nf, direction in product((990, 1010), (0, 210), (90, 110), (-1, 1)):
        tau = (r + shunt) * nf / 1000  # µs
        peak = direction * 5250 / (r + shunt)
        assert abs(peak) + 5250 / 6013.98 + 5250 / 1485 < 10.5
        assert abs(peak) ** 2 * r / 1000 < 28
        assert 0 < tau <= 134.2
        # RC stability and settling screen only. Both model poles decay.
        slow = max(tau, 110)
        x = (2000 - 310) / slow
        assert 0 < 5.25 * (1 + x) * math.exp(-x) < 0.0003
        assert all(0 < math.exp(-20 / us) < 1 for us in (tau, 110))
    assert 110e-9 * 5.25 * 100 < 58e-6


def musical_cases():
    relay_cases()
    glide_cases()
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
        "PASS · Relay timed collisions and deadlines, 909 mix points, 16 glide corners, "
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
        # The numerical budget must agree with both channel and passive allocation.
        mutations = []
        if key.startswith("P101"):
            mutations.append("recovery")
        if key.startswith("P102"):
            mutations.extend(
                [
                    "diagram",
                    "split",
                    "old budget",
                    "LAP",
                    "selector",
                    "limit",
                    "missing budget",
                    "duplicate budget",
                ]
            )
            if key == "P102-A":
                mutations.append("REST")
        if key == "P103-A":
            mutations.extend(["direct", "buffer", "pulse", "rail", "shunt", "peak"])
        for mutation in mutations:
            bad = deepcopy(row)
            p = bad["population"]
            parts = {r["id"]: r for r in p["needs"]}
            slots = [j for ic in p["channels"] for j in ic["used"]]
            numbers = {r["subject"]: r for r in bad["calculations"]}
            if mutation == "recovery":
                bad["behavior"]["timing"] = "Discard requests within 10 ms"
            elif mutation == "diagram":
                next(block for block in bad["diagram"]["blocks"] if block["id"] == "out")[
                    "topology"
                ] = "split feedback"
            elif mutation == "peak":
                numbers["Glide follower peak"]["result"] = 4
            elif mutation == "split":
                next(j for j in slots if j["function"].startswith("out/oOUT "))[
                    "function"
                ] = "out/oOUT plus CV, split feedback at tip and driver"
            elif mutation == "old budget":
                bad["calculations"].append(dict(subject="Loaded full scale", result=5.075))
            elif mutation in ("LAP", "REST"):
                numbers[mutation + " loaded tip"]["result"] = 5.075
            elif mutation == "selector":
                next(j for j in slots if "/ LAP /" in j["function"])[
                    "function"
                ] = "wrong / LAP / LAP driver input"
            elif mutation == "limit":
                parts["oOUT.limit"]["terminals"] = "tip to ground"
            elif mutation == "missing budget":
                bad["calculations"].remove(numbers["OUT loaded tip"])
            elif mutation == "duplicate budget":
                bad["calculations"].append(numbers["LAP loaded tip"])
            elif mutation == "direct":
                parts["glideR"]["terminals"] = "weighted to GLIDE 1"
            elif mutation == "buffer":
                next(j for j in slots if j["function"].startswith("glideDrive "))[
                    "function"
                ] = "parked"
            elif mutation == "pulse":
                numbers["Signal allowance remaining"]["result"] -= 6.5
            elif mutation == "rail":
                numbers["Positive rail"]["result"] = 80.2
            elif mutation == "shunt":
                next(j for j in slots if "/ SHARP /" in j["function"])[
                    "function"
                ] = "glideDrive / SHARP / glideC"
            reject(verify, bad)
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
