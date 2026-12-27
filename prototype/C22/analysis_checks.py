"""Bounded proposal calculations. No measured data or executable instrument."""

from itertools import product, groupby
from math import exp, pi, log10
from functools import lru_cache


@lru_cache(None)
def sweep(arms):
    """Normalized conductances. Extreme seven-arm sums occur at common end points."""
    assert arms in (1, 8)
    peaks = [0.0, 0.0]
    for hz in (0, 20, 100, 500, 1000, 2000, 5000, 10000, 15000, 20000):
        s = 2j * pi * hz
        # End-point combinations for both series arms, both shunt networks,
        # feedback, and compensation. Add independent ±1 pF imbalance.
        for bits in product((-1, 1), repeat=7 if arms == 8 else 6):
            r_in, r_shunt, r_active, r_fb, c_p, c_m, *r_off = bits
            g = lambda t: 1 / (1 + t * 0.001)
            cap = lambda t: s * 51000 * (22 + t * 2.1) * 1e-12
            gp = g(r_in)
            vplus = gp / (gp + arms * g(r_shunt) + cap(c_p))
            gain = g(r_active) / (g(r_fb) + cap(c_m))
            noise_gain = 1 + (g(r_active) + (arms - 1) * g(r_off[0] if r_off else 0)) / (
                g(r_fb) + cap(c_m)
            )
            positive = noise_gain * vplus
            # Single dominant pole design scenario, open-loop DC gain taken infinite.
            closed = 1 / (1 + noise_gain * s / (2 * pi * 8e6))
            tap = 1
            if arms == 8:
                tap = 1 / (1 + 210 * (1 / 990000 + s * 100e-12)) / (1 + s / (2 * pi * 8e6))
            common = abs(4 * (positive - gain * tap) * closed)
            peaks[0] = max(peaks[0], common)
            for r, c in product((1485, 1515), (0, 500e-12)):
                jack = 1 / (1 + r * (1 / 100000 + s * c))
                peaks[1] = max(peaks[1], common * abs(jack))

                if arms == 1:
                    # Equal nonzero center survives two preceding 51k/22p stages.
                    stereo = 4 / (1 + s * 51000 * 22e-12) ** 2
                    assert abs(stereo * jack) > 3.5
                    assert abs(stereo * (positive - gain) * closed * jack) + 0.12 * 1.003 + 0.010 < 0.20
                    assert 7.2 < abs(stereo * (positive + gain) * closed * jack) < 8.8
    return peaks


def break_test():
    # ns timing corners converted to µs. Follow the OLD analog node, not just Q.
    # Capacitor release charge enters raw and storage separately.
    max_tail = max_change = 0
    for source, following in product((-5, 5), repeat=2):
        for turnoff, shunt, delay, cap in product((0, 0.2), (0.35, 1.4), (3, 15), (50, 100)):
            assert turnoff < shunt < delay
            raw = source + 4.4 / cap
            stored = source + (raw - source) * (1 - exp(-turnoff / (1485 * 0.019))) + 4.4 / 19000
            # discharge into 1.01k + 210 Ω, largest considered delay to actual closure
            raw *= exp(-(delay - shunt - 0.2) / (1220 * cap * 1e-6))
            max_tail = max(max_tail, abs(raw))
            max_change = max(max_change, abs(stored - source))
            assert abs(raw) < 0.001 and abs(stored - source) < 0.001
            for old_lane in range(8):
                live = [0.0] * 8
                live[old_lane] = raw
                arriving = (old_lane + 1) % 8
                # Five µs after the new close. Include 3k wiper resistance
                # for settling, worst aperture step and full-scale end values.
                live[arriving] = following + (4.4 / cap - following) * exp(-5 / (3210 * cap * 1e-6))
                assert [i for i, v in enumerate(live) if abs(v) > 0.001] == [arriving]
                assert abs(sum(live) - following) < 0.001
                # Only HOLD sees the previous voltage. It cannot enter the sum.
                memory = live.copy()
                memory[old_lane] = stored
                assert abs(sum(memory) - sum(live)) > 4.99
    # Counterexample without the shunt.
    assert 5 * exp(-3 / 100) > 4.8
    return max_tail, max_change


def dac_test():
    # Transaction boundaries including interruption before LDAC.
    phases = [
        "isolated",
        "power",
        "config",
        "gain",
        "sync",
        "write A",
        "write B",
        "ldac",
        "readbacks",
        "status 1",
        "status 2",
        "analog",
        "exercise",
        "ready",
    ]
    for cut in range(len(phases) - 1):
        completed = phases[: cut + 1]
        assert not permit(completed, False, True, True)
    assert permit(phases, False, True, True)
    for i in range(len(phases)):
        # An ACK alone cannot waive any missing observation.
        assert not permit(phases[:i] + phases[i + 1 :], False, True, True)
    previous = (2.133, 0.0)
    intended = (0.0, 2.133)
    partial = (previous[0], intended[1])  # stale A would leave both sides loud
    for observed in (previous, partial, (0.0, 0.0), intended):
        matches = all(abs(x - y) <= 0.020 for x, y in zip(observed, intended))
        assert permit(phases, False, True, matches) == (observed == intended)
    # An alarm zeros the voltages, but clearing the fault restores retained codes.
    # Show why the analog observation and the latched trip are both required.
    for alarm, ref, observed in [
        (True, 2.5, (0.0, 0.0)),
        (False, 0.0, previous),
        (False, 3.0, previous),
        (False, 2.44, previous),
        (False, 2.5, partial),
    ]:
        in_window = 2.20 < ref < 2.67
        agrees = 2.48 <= ref <= 2.52 and max(abs(x - y) for x, y in zip(previous, observed)) <= 0.020
        arm = permit(phases, alarm, in_window, agrees)
        assert not arm
        # A later healthy sample cannot re-arm the fault latch.
        latched_trip = not arm
        recovered = permit(phases, False, True, True)
        assert recovered and not (recovered and not latched_trip)
        if alarm:
            assert in_window and (0.0, 0.0) == observed
            assert sum(10 ** (-(3.1 - 1.5 * v) / 0.66) for v in observed) < 0.000042
    assert not permit(phases, True, True, True)
    assert not permit(phases, False, False, True)
    assert not permit(phases, False, True, False)
    for vdd in (3.14, 3.28):
        assert vdd * (22 * 1.01) / (10 * 0.99 + 22 * 1.01) < 2.48
        assert vdd * (100 * 0.99) / (20 * 1.01 + 100 * 0.99) > 2.52
        for ratio, demand in product((1.5 * 0.999 / 1.001, 1.5 * 1.001 / 0.999), (0, 0.5, 1)):
            # Nominal transfer, calibration must establish actual slope and intercept.
            target = -0.66 * log10(demand) if demand else vdd
            code = round(65536 * (vdd - target) / (1.5 * 2.5))
            assert 0 <= code < 65536
            assert abs(vdd - 1.5 * 2.5 * code / 65536 - target) < 0.00003
            assert (1 + ratio) * vdd * (2 * 0.999) / (2 * 0.999 + 3 * 1.001) > 3.1
    assert 10 ** (-3.1 / 0.660) < 0.000021
    assert 0.8473 * 1515 * 80e-12 < 120e-9
    assert (3 * 36 + 45) + 15 + 10 + 22 == 200 and 250 - 200 == 50


def permit(completed, alarm, reference_window, matching):
    necessary = {
        "isolated",
        "power",
        "config",
        "gain",
        "sync",
        "write A",
        "write B",
        "ldac",
        "readbacks",
        "status 1",
        "status 2",
        "analog",
        "exercise",
        "ready",
    }
    return necessary.issubset(completed) and not alarm and reference_window and matching


def rearm():
    # RUN, direct clock and delayed clock, followed by expected address and HIT count.
    vectors = [
        (0, 1, 1, 1, 0),
        (1, 1, 1, 1, 0),
        (1, 0, 1, 1, 0),
        (1, 0, 0, 1, 0),
        (1, 1, 0, 1, 0),
        (1, 1, 1, 2, 1),
        (0, 1, 1, 1, 1),
        (0, 0, 0, 1, 1),
        (0, 1, 0, 1, 1),
        (1, 1, 0, 1, 1),
        (1, 1, 1, 1, 1),
        (1, 0, 1, 1, 1),
        (1, 0, 0, 1, 1),
        (1, 1, 1, 2, 2),
    ]
    armed = previous = hits = 0
    for run, clock, delayed, address, count in vectors:
        armed = run and (armed or (not clock and not delayed))
        tick = armed and delayed
        if not run:
            stage = 1
        if tick and not previous:
            hits += 1
            stage = stage % 4 + 1
        assert (stage, hits) == (address, count)
        previous = tick


def timeline(actions):
    """Independent logical event oracle, in ms. Never shift a handoff to fit a pulse."""
    events = []
    owner = entered = due = None
    locked = restart = fired = False
    owners = []
    pairs = []
    priority = {"reset": 0, "lock": 1, "release": 2, "clock": 3}
    for now, simultaneous in groupby(actions, key=lambda a: a[0]):
        # A simultaneous reset, lock or release takes priority over a clock.
        batch = list(simultaneous)
        _, action, f = min(batch, key=lambda a: priority[a[1]])
        # Reset wins transport arbitration, but cannot drive the external jack.
        # These events represent qualified levels. Keep observing through reset.
        levels = {name for _, name, _ in batch if name in ("lock", "release")}
        assert len(levels) <= 1
        if levels:
            locked = "lock" in levels
        if due is not None and due < now:
            events.append((due, owner))
            pairs.append((due, now, owner % 6 + 1))
            due = None
            fired = True
        if action == "reset":
            owner = entered = due = None
            restart = fired = False
        elif action == "lock":
            due = None
        elif action == "release":
            restart = owner is not None
        elif action == "clock" and not locked:
            if owner is None or restart:
                owner = owner or 1
                restart = False
                due = None
            else:
                if not fired:
                    events.append((now, owner))
                owner = owner % 6 + 1
                due = now + (now - entered) * (1 - f) if f > 0 else None
            fired = False
            entered = now
            owners.append((now, owner))
    return events, owners, pairs


def conflicts(requests):
    """Return incompatible pairs without altering either logical timestamp."""
    return [(left, right) for left, right in zip(requests, requests[1:]) if right[0] - left[0] < 3]


def transitions():
    def edges(ts, fs):
        return timeline([(t, "clock", f) for t, f in zip(ts, fs)])

    assert edges([0, 250, 750, 1000], [0] * 4)[0] == [(250, 1), (750, 2), (1000, 3)]
    assert edges([0, 500, 600, 1100], [0, 0.5, 0.5, 0])[0] == [(500, 1), (600, 2), (650, 3)]
    assert edges([0, 500, 750], [0, 0.5, 0])[0] == [(500, 1), (750, 2)]
    assert edges([0, 500, 750], [0, 1, 0])[0] == [(500, 1), (500, 2)]
    assert edges([0, 500, 750], [0, 0.999, 0])[0] == [(500, 1), (500.5, 2)]
    times = [0]
    for delta in [500, 250] * 30:
        times.append(times[-1] + delta)
    # After a 500 interval, the 250 half-deadline ties the next edge.
    expected = [
        (times[j - 1] + 125 if j > 1 and j % 2 else times[j], (j - 1) % 6 + 1) for j in range(1, 61)
    ]
    assert edges(times, [0.5] * 61)[0] == expected
    assert len(expected) == 60 and not conflicts(expected)
    last, owners, pairs = edges(times, [float(j % 6 == 5) for j in range(61)])
    assert last == [(times[j - 1] if j % 6 == 0 else times[j], (j - 1) % 6 + 1) for j in range(1, 61)]
    assert len(last) == 60 and len({t for t, _ in last}) == 50
    assert conflicts(last) == [((times[j], 5), (times[j], 6)) for j in range(5, 61, 6)]
    assert all(incoming == 1 for _, _, incoming in pairs) and len(pairs) == 10
    assert [i for t, i in owners] == list(range(1, 7)) * 10 + [1]
    pre = [(250 * i, "clock", 0.5) for i in range(6)]
    events, owners, pairs = timeline(
        pre
        + [
            (1450, "lock", 0),
            (1500, "clock", 0),
            (1750, "clock", 0),
            (2000, "clock", 0),
            (2100, "release", 0),
            (2250, "clock", 1),
            (2500, "clock", 0),
        ]
    )
    assert owners[-2:] == [(2250, 6), (2500, 1)] and events[-2:] == [(1375, 6), (2500, 6)]
    assert pairs[-1] == (1375, 1450, 1)
    events, owners, pairs = timeline(pre + [(1375, "reset", 0), (1500, "clock", 0)])
    assert owners[-1] == (1500, 1) and events[-1][0] < 1375
    assert timeline(pre + [(1375, "lock", 0), (1500, "clock", 0)])[0] == events
    both = edges([0, 250, 500, 750], [0, 0.5, 0.5, 0])[2]
    assert both == [(375, 500, 3), (625, 750, 4)]
    assert edges([0, 250, 500, 750], [0] * 4)[2] == []
    # PAIR changes physical side at each takeover. A predicted completion
    # holds the incoming contribution through a long step.
    for start, stop, incoming in pairs_from_six(times):
        assert incoming == 1 and stop > start
        for u, out, pair in [(0, 2, 0), (0.5, 3, 2), (1, 4, 4)]:
            assert (1 - u) * 2 + u * 4 == out and u * 4 == pair
    assert edges([0, 250, 750], [0, 0.5, 0])[2] == [(375, 750, 3)]
    # Two rising requests closer than 3 ms cannot be distinct physical pulses.
    requests = edges([0, 500, 750], [0, 0.999, 0])[0]
    assert conflicts(requests) == [((500, 1), (500.5, 2))]
    assert not conflicts([(500, 1), (503, 2)])
    assert conflicts([(500, 1), (502.999, 2)])
    assert edges(times, [0] * 61)[0] == [(t, i % 6 + 1) for i, t in enumerate(times[1:])]
    # Equal-time priorities: a reset cancels a started fade, a lock prevents
    # ownership change on that clock, release discards the preceding interval.
    reset = timeline(pre + [(1400, "reset", 0), (1500, "clock", 1)])
    assert reset[2][-1] == (1375, 1400, 1) and reset[1][-1] == (1500, 1)
    # Whether LOCK was already high or arrives at RST, a clock during the
    # high level must never select source one. No new LOCK edge is needed.
    for gate in [
        [(1350, "lock", 0), (1400, "reset", 0)],
        [(1400, "clock", 1), (1400, "lock", 0), (1400, "reset", 0)],
        [(1400, "reset", 0), (1400, "lock", 0), (1400, "clock", 1)],
    ]:
        blocked = pre + gate + [(1500, "clock", 1), (1750, "clock", 1)]
        before = timeline(blocked)
        assert before[1][-1] == (1250, 6) and all(t < 1400 for t, _ in before[0])
        assert all(end <= 1400 for _, end, _ in before[2])
        after = timeline(
            blocked + [(2000, "release", 0), (2000, "clock", 1), (2250, "clock", 1), (2500, "clock", 0)]
        )
        assert after[1] == before[1] + [(2250, 1), (2500, 2)]
        assert after[0] == before[0] + [(2500, 1)] and after[2] == before[2]
    assert timeline([(0, "lock", 0), (250, "reset", 0), (500, "clock", 1)]) == ([], [], [])
    assert timeline(
        [(0, "lock", 0), (250, "reset", 0), (250, "release", 0), (250, "clock", 1), (500, "clock", 1)]
    ) == ([], [(500, 1)], [])
    lock = timeline(
        pre + [(1500, "lock", 0), (1500, "clock", 0), (1510, "release", 0), (1750, "clock", 1)]
    )
    assert lock[1][-1] == (1750, 6) and lock[0][-1] == (1375, 6)
    assert lock == timeline(
        pre
        + [
            (1500, "clock", 0),
            (1500, "lock", 0),
            (1510, "release", 0),
            (1510, "clock", 0),
            (1750, "clock", 1),
        ]
    )


def pairs_from_six(times):
    return timeline([(t, "clock", float(i % 6 == 5)) for i, t in enumerate(times)])[2]


if __name__ == "__main__":
    print("DRY, DIFF scenario V", sweep(8), sweep(1))
    print("Worst raw tail and aperture change V", break_test())
    dac_test()
    rearm()
    transitions()
    print("PASS conditional calculations. NEXT collisions unresolved. Hardware NOT RUN.")
