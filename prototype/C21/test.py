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


def relay_trace(words, plugged=(), limit=None):
    """Offline reservation schedule, in µs, for stable jack configurations.
    Input tokens are qualified rises. LOWn certifies two observed lows. QUIET
    begins a continuous RST/CLK low interval. Return even a partial reset run.
    """
    tail = beats = 0
    armed = resetting = False
    quiet = overload = None
    reservations, starts, windows, rejected, blinks = [], [], [], [], []
    previous = -20
    last = None
    for t, *signals in words:
        assert t > previous and t % 20 == 0
        previous = t
        if "RST" in signals:
            starts = [x for x in starts if x[0] < t]
            windows = [(start, min(stop, t)) for start, stop in windows if start < t]
            blinks = [(start, t if end is None else end) for start, end in blinks if start < t]
            tail = beats = 0
            armed, resetting = False, True
            last = overload = quiet = None
            continue
        if resetting:
            if "QUIET" in signals:
                quiet = t
            if quiet is None or t - quiet < 1000:
                if "CLK" in signals:
                    quiet = None
                continue
            resetting = False
        if overload is not None:
            continue
        active = tail in plugged
        # Input eligibility for a plugged lane begins only on actual playback.
        if active and t >= last + 40 and f"LOW{tail}" in signals:
            armed = True
        beats += int(active and t > last and "CLK" in signals)
        choices = [
            ("NEXT", "NEXT" in signals),
            ("WAIT", armed and f"WAIT{tail}" in signals),
            ("LIMIT", active and limit is not None and beats == limit),
            ("CLK", not active and "CLK" in signals),
        ]
        cause = next((name for name, yes in choices if yes), None)
        if cause is None:
            continue
        # Future starts only. A slot due at this timestamp is already free.
        if sum(start > t for start, *_ in starts) == 3:
            overload = t
            rejected.append(t)
            blinks.append((last + 3000, None))
            continue
        tail = tail % 5 + 1
        beats, armed = 0, False
        last = t if last is None else max(t, last + 3200)
        reservations.append((t, tail, cause))
        starts.append((last, tail, tail in plugged))
        windows.append((last + 1000, last + 3000))
    return reservations, starts, windows, rejected, blinks


def played(words, plugged=(), limit=None):
    """Independent one-to-one timing and capacity checks for uninterrupted runs."""
    winners, starts, pulses, rejected, blinks = relay_trace(words, plugged, limit)
    assert not rejected and not blinks
    assert len(winners) == len(starts) == len(pulses)
    for i, ((t, lane, _), (time, owner, park), window) in enumerate(zip(winners, starts, pulses)):
        assert owner == lane == i % 5 + 1 and park == (lane in plugged)
        assert 0 <= time - t <= 9600 and window == (time + 1000, time + 3000)
        if i:
            assert window[0] - pulses[i - 1][1] >= 1200
            assert time - pulses[i - 1][1] >= 200
    return winners, starts, pulses


def relay_cases():
    enter = [(0, "NEXT"), (40, "LOW1")]
    for limit in (None, 1):
        for trigger, cause in [("NEXT", "NEXT"), ("WAIT1", "WAIT"), ("CLK", "LIMIT")]:
            winners, starts, pulses = played(enter + [(5000, trigger)], {1, 2}, limit)
            if trigger == "CLK" and limit is None:
                assert starts == [(0, 1, True)]
                continue
            assert winners == [(0, 1, "NEXT"), (5000, 2, cause)]
            assert starts == [(0, 1, True), (5000, 2, True)]
            assert pulses == [(1000, 3000), (6000, 8000)]
    # The old touching-window case and independent sources in either order.
    for first, second in (("NEXT", "CLK"), ("CLK", "NEXT")):
        for delta in (20, 1000, 2000, 3000, 3180, 3200, 3220, 5000):
            wins, starts, pulses = played([(0, first), (delta, second)], {2})
            assert wins == [(0, 1, first), (delta, 2, second)]
            second_start = max(3200, delta)
            assert starts == [(0, 1, False), (second_start, 2, True)]
            assert pulses == [(1000, 3000), (second_start + 1000, second_start + 3000)]
    assert played(enter + [(2000, "WAIT1")], {1})[2] == [(1000, 3000), (4200, 6200)]
    # A reservation neither changes PARK early nor opens the next WAIT.
    early = [(0, "NEXT"), (20, "CLK"), (80, "LOW2"), (1800, "WAIT2")]
    assert played(early, {2})[1] == [(0, 1, False), (3200, 2, True)]
    assert played(early + [(5400, "LOW2"), (6600, "WAIT2")], {2})[0][-1] == (6600, 3, "WAIT")
    # A closed wait cannot advance again. NEXT can still reserve through it.
    chain = enter + [(1600, "WAIT1"), (2000, "NEXT"), (2040, "LOW2"), (3100, "WAIT2"), (5000, "CLK")]
    wins, starts, pulses = played(chain, {1, 2})
    assert wins == [(0, 1, "NEXT"), (1600, 2, "WAIT"), (2000, 3, "NEXT"), (5000, 4, "CLK")]
    assert starts == [(0, 1, True), (3200, 2, True), (6400, 3, False), (9600, 4, False)]
    assert played(enter + [(60, "CLK")], {1}, 1)[2] == [(1000, 3000), (4200, 6200)]
    # No deadline on a pending note or on the service word itself.
    for edge in (3000, 3200):
        trace = [(0, "NEXT"), (2000, "NEXT"), (edge, "CLK"), (edge + 10000, "CLK")]
        assert played(trace, {2}, 1)[0] == [
            (0, 1, "NEXT"),
            (2000, 2, "NEXT"),
            (edge + 10000, 3, "LIMIT"),
        ]
    hold = [(0, "NEXT", "WAIT1"), (1000, "WAIT2")] + [(5000 + i * 10000, "CLK") for i in range(8)]
    assert len(played(hold, {1})[0]) == 1
    fresh = hold[:6] + [(37000, "LOW1"), (39000, "WAIT1")]
    assert played(fresh, {1})[0][-1] == (39000, 2, "WAIT")
    for limit in range(1, 9):
        assert played(hold[: limit + 2], {1}, limit)[0][-1] == (
            5000 + (limit - 1) * 10000,
            2,
            "LIMIT",
        )
        assert len(played(hold[:2], {1}, limit)[0]) == 1
    for signals, cause in [(("NEXT", "WAIT1", "CLK"), "NEXT"), (("WAIT1", "CLK"), "WAIT")]:
        wins, starts, _ = played(enter + [(2000, *signals), (2020, "LOW2")], {1, 2}, 1)
        assert wins == [(0, 1, "NEXT"), (2000, 2, cause)] and starts[-1] == (3200, 2, True)
    assert played([(0, "NEXT", "CLK"), (10000, "CLK")], {1}, 1)[0] == [
        (0, 1, "NEXT"),
        (10000, 2, "LIMIT"),
    ]
    # Repeated bursts exactly at the guaranteed envelope and sustained independent streams.
    burst = [(0, "NEXT"), (20, "CLK"), (2000, "NEXT"), (4000, "NEXT")]
    repeated = [(base + t, signal) for base in range(0, 128000, 12800) for t, signal in burst]
    assert [x[0] for x in played(repeated)[1]] == list(range(0, 128000, 3200))
    for phase in range(20, 10000, 20):
        pair = [
            event
            for base in range(0, 50000, 10000)
            for event in ((base, "CLK"), (base + phase, "NEXT"))
        ]
        assert len(played(pair)[2]) == 10
    # Overload: first refused winner cannot change the tail. Drain, latch and await reset.
    fast = burst + [(t, "NEXT") for t in range(6000, 12001, 2000)]
    ignored = [(14000, "NEXT"), (24000, "CLK"), (30000, "NEXT")]
    wins, starts, pulses, refused, blink = relay_trace(fast + ignored)
    assert len(wins) == 7 and refused == [12000] and blink == [(22200, None)]
    assert [x[1] for x in starts] == [1, 2, 3, 4, 5, 1, 2]
    assert pulses == [(t + 1000, t + 3000) for t in range(0, 22400, 3200)]
    # A winner on a due slot can take the freed entry with all three pending again.
    assert played(fast[:-1] + [(12800, "NEXT")])[1][-1] == (22400, 3, False)
    # Reset during the drain truncates the active pulse and cancels future reservations.
    cut = relay_trace(fast + [(12100, "RST", "CLK")])
    assert cut[1][-1][:2] == (9600, 4) and cut[2][-1] == (10600, 12100) and not cut[4]
    reset = [(32000, "RST", "NEXT"), (34000, "QUIET"), (34980, "NEXT"), (37000, "NEXT")]
    recovered = relay_trace(fast + ignored + reset)
    assert recovered[4] == [(22200, 32000)] and recovered[1] == starts + [(37000, 1, False)]
    assert recovered[2] == pulses + [(38000, 40000)]
    # Clock interrupting the reset release invalidates the first quiet period.
    interrupted = [
        (0, "RST"),
        (1000, "QUIET"),
        (1980, "CLK"),
        (2200, "NEXT"),
        (3000, "QUIET"),
        (4200, "NEXT"),
    ]
    assert relay_trace(interrupted)[2] == [(5200, 7200)]
    # Reset outranks a due service and all simultaneous input sources.
    assert relay_trace(enter + [(2000, "WAIT1"), (3200, "RST", "NEXT", "CLK")], {1}, 1)[1] == [
        (0, 1, True)
    ]
    assert relay_trace(enter + [(2000, "RST", "NEXT", "WAIT1", "CLK")], {1}, 1)[2] == [(1000, 2000)]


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
        "PASS · Relay 499 phases, bursts, overload, reset, priority and deadlines, 909 mix points, 16 glide corners, "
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
            mutations.extend(["recovery", "capacity", "merged", "abort"])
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
            elif mutation == "capacity":
                numbers["Maximum playback delay"]["result"] = 6.4
            elif mutation == "merged":
                next(c for c in bad["controls"] if c["id"] == "oHIT")[
                    "function"
                ] = "Merge touching pulses"
            elif mutation == "abort":
                bad["behavior"]["failure"] = "Drop all reserved notes on overload"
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
