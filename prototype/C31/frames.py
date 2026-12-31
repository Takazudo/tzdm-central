"""One millisecond frames around notes.py: when a choice is made, and when a pulse may rise.

This is the reference for firmware that does not exist yet. Pitch in semitones, gates as bool,
dials and faders 0...1.
"""
from .notes import (CENTRE, REACH, Key, Landing, SCALE, close_root, clamp, mate, melody, open_triad,
                    parallel, root_note, short_steps, walk, zones)

WAIT = 1        # frames from a TRIG edge to the reading of the pitch
AGREE = 2       # equal frames before a free-running choice is taken
LATEST = 5      # a moving input is taken after this many frames in any case
SETTLE = 2      # frames from new voltages to the rise of a pulse
PULSE = 5


def ramp(position, low, high):
    return low + (high - low) * min(max(position, 0.0), 1.0)


class Frames:
    def __init__(self, study, version="CORE"):
        self.study, self.version = study, version
        self.now, self.out, self.held = 0, None, {}
        self.wish, self.since, self.first = None, 0, 0
        self.last = {}
        self.due = self.reset_due = None
        self.rise = None
        self.centre = CENTRE
        self.landing = Landing()

    def zone(self, name, position, count):
        self.held[name] = zones(position, count, self.held.get(name))
        return self.held[name]

    def edge(self, name, level):
        was, self.last[name] = self.last.get(name, True), level   # a gate that is high at power-up is no edge
        return level and not was

    def take(self, out):
        self.moved_now = self.out is not None and out != self.out
        self.out = out
        if self.moved_now:
            self.rise = self.now + SETTLE

    def settle(self, wish):
        """Free running. Two equal frames, so that two cables that change together count as one change."""
        if wish == self.out:
            self.wish = None
            return
        if self.wish is None:
            self.first = self.now
        self.since = self.since + 1 if wish == self.wish else 1
        self.wish = wish
        if self.out is None or self.since >= AGREE or self.now - self.first >= LATEST - 1:
            self.take(wish)
            self.wish = None

    def step(self, root=0.0, minor=False, **x):
        self.now += 1
        key = Key(self.zone("ROOT", root, 12), "MINOR" if minor else "MAJOR")
        getattr(self, self.study.lower())(key, x)
        pulse = self.rise is not None and self.rise <= self.now < self.rise + PULSE
        return self.out, pulse

    def note(self, name, x, key):
        self.held[name] = root_note(x, key, self.held.get(name))
        return self.held[name]

    def triggered(self, x):
        """True in the frame that reads the pitch. RESET in the same window is remembered."""
        if self.edge("TRIG", x.get("trig", False)) and self.due is None:
            self.due = self.now + WAIT
        if self.edge("RESET", x.get("reset", False)):
            self.reset_due = self.now + WAIT
        if self.due is not None and self.now >= self.due:
            self.due = None
            return True
        return False

    def p151(self, key, x):
        go = self.triggered(x)
        voices = 4 if self.version == "A" else 3
        if x.get("plugged") and self.out is not None and not go:
            return
        step = self.zone("SPREAD", x["spread"] + x.get("cv", 0.0) / 60, 7 if voices == 4 else 5)
        wish = tuple(open_triad(self.note("IN", x["pitch"], key), key, step, voices))
        self.take(wish) if go or self.out is None else self.settle(wish)

    def p152(self, key, x):
        root = self.note("CHORD", x["chord"], key)
        if self.version == "A":
            out = self.landing.step(x["pitch"], root, key, x["strict"], x.get("land", False))
        else:
            self.held["OUT"] = out = melody(x["pitch"], root, key, x["strict"], self.held.get("OUT"))
        third = (key.note(key.degree(root) + 2),) if self.version == "B" else ()
        before = self.out
        self.settle((out, root) + third)
        if before and self.out[0] == before[0] and self.rise == self.now + SETTLE:
            self.rise = None      # only OUT makes a MOVE pulse

    def p153(self, key, x):
        go = self.triggered(x)
        wanted = ramp(x["center"], 12, 60) if self.version == "B" else CENTRE
        chord = (self.note("CHORD", x["pitch"], key) % 12, key.root, key.steps)
        reset = self.reset_due is not None and self.now >= self.reset_due
        if self.out is None or reset:
            self.reset_due, self.centre, self.sounding = None, wanted, chord
            self.take(close_root(self.held["CHORD"], key, wanted))
            return
        if not x.get("plugged"):
            self.since = self.since + 1 if chord == self.wish else 1
            self.wish = chord
            go = chord != self.sounding and self.since >= AGREE
        if go and (chord != self.sounding or self.centre != wanted):      # a repeated chord keeps its voicing
            self.sounding = chord
            self.centre = walk(self.centre, wanted)
            self.take(short_steps(self.held["CHORD"], key, self.out, ramp(x["reach"], *REACH), self.centre))

    def p154(self, key, x):
        if self.version == "A" and x.get("latch") and self.out is not None:
            self.wish = None
            return
        adds = [self.zone(f"ADD{i}", x["adds"][i], 10) for i in range(3)]
        shift = 0
        if self.version == "B":
            raw = clamp(x.get("shift", 0.0), -60, 60) * 7 / 12       # 1 V is seven degrees
            held = self.held.get("SHIFT")
            shift = held if held is not None and abs(raw - held) <= .6 else int(raw // 1 + (raw % 1 >= .5))
            self.held["SHIFT"] = shift
        base, voices, top = parallel(self.note("IN", x["pitch"], key), key, adds, shift)
        self.settle((base, *voices) + ((top,) if self.version == "B" else ()))

    def p155(self, key, x):
        level = self.zone("SWEET", x["sweet"] + x.get("cv", 0.0) / 60, 5)
        lead = self.note("LEAD", x["lead"], key)
        side = (-1 if x.get("below") else 1) if self.version == "A" else 0
        two, clash = mate(x["mate"], lead, key, level, self.held.get("TWO"), side, self.held.get("CLASH", False))
        self.held["TWO"], self.held["CLASH"] = two, clash
        self.settle((lead, two, clash))
