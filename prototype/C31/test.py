"""Note choice, timing and population of C31, with cases that must fail. No hardware is involved."""

import copy
import csv
import json
import random
from collections import Counter

from prototype.C01.parts import API
from prototype.shared.circuits import check_circuit
from prototype.shared.contract import catalog, digest

from . import notes as N
from .build import ROOT, record
from .frames import PULSE, SETTLE, Frames
from .hardware import GATES, SIGNED

C, A_MINOR = N.Key(0), N.Key(9, "MINOR")


def rejects(what, call, *kinds):
    try:
        call()
    except kinds or (AssertionError, ValueError):
        return
    raise AssertionError("accepted " + what)


def borders(choose, low, high, held=None):
    """Sweep in 0.01 semitone and return [(input, new note)], first note left out."""
    found, step = [], 1 if high > low else -1
    for i in range(round(low * 100), round(high * 100) + step, step):
        new = choose(i / 100, held)
        if new != held:
            found.append((i / 100, new))
        held = new
    return found[1:] if found and found[0][0] == low else found


# Rounding shared by all studies ----------------------------------------
def rounding():
    assert [C.note(i) for i in range(8)] == [0, 2, 4, 5, 7, 9, 11, 12]
    assert [A_MINOR.note(i) for i in range(-7, 1)] == [-3, -1, 0, 2, 4, 5, 7, 9]
    for k in N.KEYS:
        assert all(k.note(k.degree(n)) == n for n in k.between(-12, 96))
        for x in range(-300, 6301, 7):
            n = N.root_note(x / 100, k)
            assert k.has(n) and abs(n - N.clamp(x / 100)) <= 1.0 + 1e-9
    assert N.root_note(1, C) == 2 and N.root_note(1, C, held=0) == 0            # exact tie goes up, unless a note is held
    up, down = borders(lambda x, h: N.root_note(x, C, h), 0, 12), borders(lambda x, h: N.root_note(x, C, h), 12, 0, 12)
    assert len(up) == len(down) == 7
    for (a, _), (b, _) in zip(up, reversed(down)):
        assert .19 <= a - b <= .23, (a, b)
    noise = random.Random(31)
    held, changes = N.root_note(1, C), 0
    for _ in range(5000):                                                      # 8 mV peak around a border
        new = N.root_note(1 + noise.uniform(-.095, .095), C, held)
        changes += new != held
        held = new
    assert changes == 0
    assert sum(N.root_note(1 + noise.uniform(-.3, .3), C, None) == 0 for _ in range(100)) > 20   # without credit it chatters
    assert N.root_note(-20, C) == 0 and N.root_note(99, C) == 60
    assert N.root_note(6, N.Key(6), held=6) == 6 and N.root_note(6, C, held=6) == 7   # a new key drops the held note


def zones():
    for count in (5, 7, 10, 12):
        assert [N.zones(i / count + .5 / count, count) for i in range(count)] == list(range(count))
        assert N.zones(0, count) == N.zones(-3, count) == 0 and N.zones(1, count) == N.zones(9, count) == count - 1
        assert N.zones(1.1 / count, count, 0) == 0 and N.zones(1.13 / count, count, 0) == 1
        assert N.zones(.9 / count, count, 1) == 1 and N.zones(.87 / count, count, 1) == 0


# One idea after the other ------------------------------------------------
def open_triad():
    for k in N.KEYS:
        for root in k.between(0, 60):
            for voices in (3, 4):
                last = N.open_triad(root, k, 0, voices)
                assert last[0] == root and last == sorted(last) and all(map(k.has, last))
                names = [n % 12 for n in last]
                for step in range(1, len(N.OPENING[voices]) + 1):
                    now = N.open_triad(root, k, step, voices)
                    moves = [b - a for a, b in zip(last, now)]
                    assert sorted(moves) == [0] * (voices - 1) + [12] and moves[0] == 0
                    assert [n % 12 for n in now] == names and len(set(now)) == voices
                    last = now
    assert N.open_triad(24, C, 4) == [24, 52, 55]
    device = Frames("P151", "B")
    for _ in range(3):
        device.step(pitch=24, spread=.5, cv=-30)
    seen = [device.step(pitch=24, spread=.5, cv=v / 10)[0] for v in range(-300, 301)]
    assert len(set(seen)) == 5 and seen[0] == (24, 28, 31) and seen[-1] == (24, 52, 55)


def chord_magnet():
    strict = lambda s: (lambda x, h: N.melody(x, 0, C, s, h))
    assert [len(borders(strict(s), 12, 24)) for s in (0, .5, 1)] == [7, 4, 3]
    assert [len(borders(strict(s), 24, 12, 24)) for s in (0, .5, 1)] == [7, 4, 3]
    for k in N.KEYS:
        for root in k.between(0, 11):
            triad, ninth = N.chord_classes(root, k)
            assert len(triad) == 3 and ninth not in triad
            for x in range(0, 601, 5):
                notes = {s: N.melody(x / 10, root, k, s) for s in (0, .5, 1)}
                assert notes[0] == N.root_note(x / 10, k)
                assert notes[.5] % 12 in triad | {ninth} and notes[1] % 12 in triad and min(notes.values()) >= 0
    # Raising STRICT can only move a note towards the chord, once in or out of the ninth.
    for x in range(120, 241):
        path = [N.melody(x / 10, 0, C, s / 50) for s in range(51)]
        assert sum(a != b for a, b in zip(path, path[1:])) <= 2
    assert N.melody(14, 0, C, .5) == 14 and N.melody(14, 0, C, 1) == 16         # D between C and E: tie goes up
    assert N.melody(17, 0, C, 0) == 17 and N.melody(17, 0, C, 1) == 16
    assert N.melody(16, 0, C, 1) == 16 and N.melody(16, 5, C, 1, held=16) == 17  # chord changes under a held E: F, A or C
    assert N.melody(19, 0, C, 1) == 19 and N.melody(19, 4, C, 1, held=19) == 19  # G belongs to both chords and stays


def landing():
    device = Frames("P152", "A")
    at = lambda x, land, chord=0: device.step(pitch=x, chord=chord, strict=0, land=land)[0][0]
    for _ in range(3):
        assert at(17, False) == 17
    for _ in range(4):
        note = at(17, True)
    assert note == 16 and all(at(17, False) == 16 for _ in range(500))           # stays, for any time
    assert all(at(17.45, False) == 16 for _ in range(5))
    assert [at(17.55, False) for _ in range(4)][-1] == 17
    for _ in range(4):
        at(17, True)
    assert [at(17, False, chord=5) for _ in range(4)][-1] == 17                  # a new chord also ends the landing


def rooted_share(reach, rooted=True):
    now, total, worst, rng = N.close_root(0, C), 0, 0, random.Random(5)
    for _ in range(300):
        root = C.note(rng.randrange(7))
        new = N.short_steps(root, C, now, reach, rooted=rooted)
        assert len({n % 12 for n in new}) == 3 and {n % 12 for n in new} == N.chord_classes(root, C)[0]
        assert new[0] < new[1] < new[2] <= new[0] + N.SPREAD_MAX and abs(sum(new) / 3 - N.CENTRE) <= N.REGISTER
        worst = max([worst] + [abs(a - b) for a, b in zip(now, new)])
        total += new[0] % 12 == root % 12
        now = new
    return total / 300, worst


def short_steps():
    shares = [rooted_share(r)[0] for r in (2, 5, 10)]
    assert shares[0] < .45 < .7 < shares[1] < .95 < shares[2], shares
    assert rooted_share(2)[1] <= 4 and rooted_share(10)[1] <= 10
    # The reason for the root rule: without it REACH has no effect from 4 semitones on.
    for start in (N.close_root(r, C) for r in C.between(0, 11)):
        for root in C.between(0, 11):
            assert len({N.short_steps(root, C, start, r, rooted=False) for r in range(4, 11)}) == 1
    for reach in (2, 5, 10):
        now, rounds = N.close_root(0, C), []
        for _ in range(32):
            for root in (5, 7, 0):
                now = N.short_steps(root, C, now, reach)
            rounds.append(now)
        assert len(set(rounds[1:])) == 1
    for k in N.KEYS:                                                            # the same chord again never moves a voice
        for root in k.between(0, 11):
            shape = N.close_root(root, k)
            assert shape[0] % 12 == root % 12 and N.short_steps(root, k, shape, 10) == shape
    assert N.short_steps(0, C, (36, 40, 43), 2) == N.short_steps(12, C, (36, 40, 43), 2)   # octave of CHORD is ignored


def walking():
    for reach in (0, .5, 1):
        device = Frames("P153", "B")
        device.step(pitch=0, reach=reach, center=0)
        path = [device.out]
        for _ in range(20):
            for trig in (True, False, False, False):
                device.step(pitch=0, reach=reach, center=1, plugged=True, trig=trig)
            path.append(device.out)
        assert device.centre == 60 and path[16:] == [path[16]] * 5
        assert max(abs(a - b) for p, q in zip(path, path[1:]) for a, b in zip(p, q)) <= (5 if not reach else 10)


def parallel():
    for k in N.KEYS:
        for root in k.between(0, 60):
            for adds in ((0, 0, 0), (2, 4, 7), (9, 0, 5)):
                base, voices, top = N.parallel(root, k, adds)
                assert base == root and all(map(k.has, voices)) and top == max(voices)
                assert all(k.degree(v) - k.degree(root) == a for v, a in zip(voices, adds))
        for root in (k.between(0, 11)[0], k.between(49, 60)[-1]):
            for shift in range(-35, 36):
                base, voices, _ = N.parallel(root, k, (0, 4, 9), shift)
                assert all(k.has(n) and 0 <= n <= N.CEILING for n in [base, *voices])
                assert all((n - k.note(k.degree(root) + shift + a)) % 12 == 0 for n, a in zip([base, *voices], (0, 0, 4, 9)))
    thirds = [N.parallel(C.note(i), C, (2, 4, 7))[1][0] - C.note(i) for i in range(7)]
    assert thirds == [4, 3, 3, 4, 4, 3, 3]
    device = Frames("P154", "B")
    seen = []
    for i in range(-7, 8):
        for _ in range(3):
            out, _ = device.step(pitch=24, adds=(0, .95, .45), shift=12 * i / 7)
        seen.append(out[0])
        assert out[-1] == max(out[1:4])
    assert seen == [C.note(14 + i) for i in range(-7, 8)]


def sweet_second():
    sizes = lambda side: [len({n % 12 for n in N.allowed(24, C, level, side)}) for level in range(5)]
    assert sizes(1) == sizes(-1) == [7, 6, 5, 4, 2]
    assert all(b < a for a, b in zip(N.SWEET, N.SWEET[1:]))                      # each list is part of the one before
    assert 29 not in N.allowed(24, C, 3) and 17 in N.allowed(24, C, 3)           # F above C is a fourth, below it a fifth
    for k in N.KEYS:
        for lead in k.between(0, 60):
            for level in range(5):
                for x in range(0, 61, 3):
                    two, clash = N.mate(x, lead, k, level)
                    assert k.has(two) and 0 <= two <= 72 and abs(two - lead) % 12 in N.SWEET[level]
                    assert clash == (abs(two - x) > 1.1)
                    above, below = N.mate(x, lead, k, level, side=1)[0], N.mate(x, lead, k, level, side=-1)[0]
                    assert below <= lead <= above
    assert N.mate(31, 24, C, 0, side=-1) == (19, False)                          # G above becomes G below, no clash
    assert N.mate(30, 0, C, 0, side=-1) == (0, True)
    assert N.mate(25.05, 24, C, 4) == (24, False) and N.mate(25.05, 24, C, 4, clash=True) == (24, True)


# When it happens ---------------------------------------------------------
def pulses(device, inputs):
    """Rising edges and lengths of the pulse output, and the frames in which the voices changed."""
    rises, changes, was, out = [], [], False, device.out
    for i, x in enumerate(inputs):
        new, level = device.step(**x)
        if new != out:
            changes.append(i)
        if level and not was:
            rises.append(i)
        was, out = level, new
    return rises, changes


def timing():
    magnet = Frames("P152")
    at = lambda note, chord: dict(pitch=note, chord=chord, strict=1)
    assert pulses(magnet, [at(0, 0)] * 10) == ([], [0])                          # no pulse at power-up
    rises, changes = pulses(magnet, [at(7, 0)] + [at(7, 7)] * 12)                # CHORD is 1 ms late
    assert len(rises) == len(changes) == 1 and rises[0] - changes[0] == SETTLE
    assert pulses(magnet, [at(7, 4)] * 12)[0] == []                              # BASS moves, OUT stays: no MOVE
    moving = [dict(pitch=i * 1.3, chord=0, strict=0) for i in range(40)]
    assert len(pulses(Frames("P152"), moving)[1]) >= 8                           # a fast sweep is not blocked for ever

    steps = Frames("P153")
    play = lambda note, trig: dict(pitch=note, reach=.3, plugged=True, trig=trig)
    pulses(steps, [play(0, True)] * 5)                                           # high at power-up is no edge
    assert steps.out == N.close_root(0, C)
    rises, changes = pulses(steps, [play(0, True)] * 9 + [play(5, False)] * 9)
    assert not changes                                                           # CHORD alone does nothing with a cable in TRIG
    rises, changes = pulses(steps, [play(5, True)] + [play(7, True)] * 12)       # CHORD settles 1 ms after TRIG
    assert changes == [1] and rises == [1 + SETTLE] and {n % 12 for n in steps.out} == {7, 11, 2}
    fast = ([play(0, True)] + [play(0, False)] * 3 + [play(5, True)] + [play(5, False)] * 12)
    pulses(steps, [play(0, False)] * 9)
    assert len(pulses(steps, fast)[0]) == 2                                      # two moves 4 ms apart, two edges
    held = steps.out
    assert not pulses(steps, [dict(play(5, i % 5 == 0), reach=1) for i in range(30)])[1] and steps.out == held   # repeated chord, new REACH
    free = Frames("P153")
    x = dict(pitch=0, reach=.3, plugged=False)
    assert pulses(free, [x] * 9)[0] == [] and len(pulses(free, [dict(x, pitch=5)] * 9)[0]) == 1

    for lag in (-1, 0, 1):                                                       # RESET before, with and after TRIG
        device = Frames("P153", "A")
        quiet = dict(pitch=0, reach=0, plugged=True)
        for note in (5, 7, 2, 7):
            pulses(device, [dict(quiet, pitch=note, trig=True)] + [dict(quiet, pitch=note)] * 9)
        assert device.out != N.close_root(0, C)
        frames = [dict(quiet, trig=i == 3, reset=i == 3 + lag) for i in range(14)]
        rises, changes = pulses(device, frames)
        assert device.out == N.close_root(0, C) and len(rises) == 1, (lag, rises, changes)

    latch = Frames("P154", "A")
    chord = lambda note, high: dict(pitch=note, adds=(.25, .45, .75), latch=high)
    pulses(latch, [chord(0, True)] * 3)
    first = latch.out
    assert first is not None and pulses(latch, [chord(7, True)] * 2000)[1] == []
    assert pulses(latch, [chord(7, False)] * 5)[1] == [1] and latch.out != first
    sweet = Frames("P155")
    pair = lambda a, b: dict(lead=a, mate=b, sweet=1)
    pulses(sweet, [pair(24, 24)] * 5)
    assert len(pulses(sweet, [pair(31, 24)] + [pair(31, 31)] * 6)[1]) == 1       # both inputs step within 1 ms

    first = [device.step(pitch=.0, spread=0)[0] for device in [Frames("P151")]]
    assert first == [(0, 4, 7)]
    triad = Frames("P151")
    x = dict(pitch=0, spread=0, plugged=True)
    pulses(triad, [x] * 3)
    assert not pulses(triad, [dict(x, spread=1, root=.5, minor=True)] * 50)[1]   # controls wait for the next trigger
    assert len(pulses(triad, [dict(x, spread=1, trig=True)] * 5)[1]) == 1
    assert PULSE > SETTLE


# The parts ---------------------------------------------------------------
EXPECTED = {"P151": (194, 205, 205), "P152": (177, 198, 186), "P153": (203, 211, 208),
            "P154": (198, 219, 216), "P155": (177, 180, 188)}


def population(row, plan):
    key = row["key"]
    study, version = key.split("-")
    with (ROOT / (key + ".csv")).open(encoding="utf-8") as stream:
        rows = {r["instance"]: r for r in csv.DictReader(stream)}
    assert len(rows) == row["population"]["fitted"] == EXPECTED[study][("Core", "A", "B").index(version)]
    ids = [c["id"] for c in row["controls"]]
    parts = Counter(r["order_code"] for r in rows.values())
    outs = [i for i in ids if i[0] == "o" and i[1:] not in ("MOVE", "MOVED", "CLASH")]
    assert parts["C1731082"] == len(outs) and parts["C56407603"] == sum(i[0] in "io" for i in ids)
    assert parts["C2862796"] == (len(outs) <= 4) and parts["C2679499"] == (len(outs) > 4)
    assert parts["C2869777"] == bool(sum(i[1:] in GATES for i in ids)) and parts["C39843328"] == 1

    # Rebuild every resistor network from the ledger and solve it, instead of trusting the comments.
    ohm = {"C861458": 51e3, "C105575": 20e3, "C122538": 100e3, "C110776": 1e3, "C99782": 4.7e3, "C98220": 10e3,
           "C123417": 12.1e3, "C114065": 22e3}
    arms = [([e.strip() for e in r["terminals"].split(" · ")[0].split(" to ")], ohm[r["order_code"]])
            for r in rows.values() if r["order_code"] in ohm and r["instance"].count(".") == 0]
    volts = {"GND": 0, "+REF": 5, "3V2": 3.208}

    def node(name, given):
        g = i = 0
        for (a, b), r in arms:
            for here, there in ((a, b), (b, a)):
                if here == name and there in given | volts:
                    g, i = g + 1 / r, i + (given | volts)[there] / r
        assert g
        return i / g

    assert abs(node("REFMONhalf", {}) - 2.5) < 1e-6
    for name in (i[1:] for i in ids if i[0] == "i" and i[1:] not in GATES):
        if name in SIGNED:
            low, middle, high = (node(name + "lift", {name: v}) for v in (-5, 0, 5))
            assert abs(low) < 1e-6 and 1.42 < middle < 1.43 and 2.84 < high < 2.86
        else:
            assert abs(node(name + "half", {name: 5}) - 2.5) < 1e-6
    for gate in (i[1:] for i in ids if i[1:] in GATES):
        pin = f"GP{GATES[gate]}"
        assert 2.0 < 5 * 10 / (10 + 4.7 + 4.7) < 3.2 and any(set(a) == {gate, pin} for a, _ in arms)
    for name in (o[1:] for o in outs):
        text = rows[name + "gain"]["terminals"]
        pins = dict(p.strip().split(" ", 1) for p in text.split(" · ")[0].split(","))
        assert set(pins) == set("12345678")
        path = [(pins[a], pins[b]) for a, b in ("18", "27", "36", "45")]          # element pairs of the array
        assert ("GND", name + "sum") in path and path[1:] == [(name + "a", name + "sum"), (name + "a", name + "b"), (name, name + "b")]
    flags = [i[1:] for i in ids if i in ("oMOVE", "oMOVED", "oCLASH")]
    for flag in flags:
        assert any(a == [flag, flag + "sum"] for a, _ in arms) and 4.9 < 3.208 * (1 + 12.1 / 22) < 5
    pins = [r["terminals"].split()[-1] for r in rows.values() if r["instance"].startswith("ADC") and r["instance"].endswith("clamp")]
    assert sorted(pins) == [f"ADC{i}" for i in range(len(pins))] and len(pins) <= 8
    for r in rows.values():
        if r["kind"] == "passive":
            assert " to " in r["terminals"].split(" · ")[0], r["instance"]
    for c in row["controls"]:
        assert c["priority"] in ("live", "setup", "patch")


def negative(row, plan, identity):
    def change(text, edit):
        copied = copy.deepcopy(row)
        edit(copied)
        rejects(text, lambda: (check_circuit(copied, identity), API["reconcile"](copied, plan)))

    change("a missing part", lambda r: r["population"]["needs"].pop())
    change("a renamed control", lambda r: r["controls"][0].update(id="sOTHER"))
    change("another order code", lambda r: r["population"]["lines"][0].update(order_code="C1"))
    change("a lamp without a fader", lambda r: next(c for c in r["controls"] if c["id"][0] == "s").update(lamp=None))
    change("a test that was run", lambda r: r.update(tests="PASS"))
    change("an unused IC slot that vanished", lambda r: r["population"]["channels"][0]["used"].clear())


def wrong_models():
    """The checks above must notice a broken rule."""
    keep = N.HYST, N.SWEET, N.OPENING, N.price
    try:
        N.OPENING = {3: (1, 1, 2, 2), 4: (0, 1, 2, 3, 1, 2)}
        rejects("a moving root", open_triad)
        N.OPENING = keep[2]
        N.SWEET = keep[1][:3] + (frozenset({0, 5, 7}),) + keep[1][4:]
        rejects("a fourth that comes back", sweet_second)
        N.SWEET = keep[1]
        N.price = lambda c, now, reach, centre, bass, rooted=True: (sum(abs(a - b) for a, b in zip(c, now)), c)
        rejects("chords without a register", short_steps)
        N.price = keep[3]
        rejects("a scale note outside the key", lambda: C.degree(1))
    finally:
        N.HYST, N.SWEET, N.OPENING, N.price = keep


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    for check in (rounding, zones, open_triad, chord_magnet, landing, short_steps, walking, parallel, sweet_second, timing, wrong_models):
        check()
        print("PASS", check.__name__)
    rows = json.loads((ROOT / "records.json").read_text(encoding="utf-8"))
    digests = json.loads((ROOT / "digests.json").read_text())
    identities = {k: i for k, i in catalog()[1].items() if i["circuit_group"] == "C31"}
    assert [r["key"] for r in rows] == list(identities) and len(rows) == 15
    assert sum(len(r["controls"]) for r in rows) == 140
    plans = json.loads((ROOT / "recipes.json").read_text())
    for row in rows:
        assert digest(row) == digests[row["key"]]
        population(row, plans[row["key"]])
    negative(rows[0], *[record(identities["P151-Core"])[1]], identities["P151-Core"])
    texts = [t for r in rows for t in (r["patch"], r["experiment"]["procedure"], r["experiment"]["criterion"], r["experiment"]["risk"])]
    assert len(set(texts)) == len(texts), "copied text"
    print("PASS 15 populations, networks solved from the CSV, copied text and tampering rejected")


if __name__ == "__main__":
    main()
