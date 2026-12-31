"""Offline model of the five note choices. Plain Python, no firmware.

Pitch is a float in semitones above C at 0 V, so volts = pitch / 12. A degree counts scale
notes upward from the root nearest above 0 V. Every choice returns integers in semitones.
"""
from itertools import product

SCALE = {"MAJOR": (0, 2, 4, 5, 7, 9, 11), "MINOR": (0, 2, 3, 5, 7, 8, 10)}
HYST = 0.10          # semitones, each side of a border
TOP_IN = 60          # 5 V, the highest pitch taken from a jack
EPS = 1e-9


class Key:
    """One root and mode. note(0) is the root in the octave that starts at 0 V."""

    def __init__(self, root=0, mode="MAJOR"):
        self.root, self.steps = root % 12, SCALE[mode]

    def note(self, degree):
        octave, step = divmod(degree, 7)
        return self.root + 12 * octave + self.steps[step]

    def degree(self, note):
        octave, rest = divmod(note - self.root, 12)
        return 7 * octave + self.steps.index(rest)

    def has(self, note):
        return (note - self.root) % 12 in self.steps

    def between(self, low, high):
        return [n for n in range(low, high + 1) if self.has(n)]


def zones(position, count, held=None, band=0.12):
    """Equal zones on a dial, a fader or a sum of both. `position` is 0...1, `band` a part of one zone."""
    x = min(max(position, 0.0), 1.0) * count
    if held is not None and held - band <= x <= held + 1 + band:
        return held
    return min(int(x), count - 1)


def nearest(x, notes, held=None, cost=None, hyst=HYST):
    """Cheapest note. A tie goes to the lower penalty, then upward. A held note keeps `hyst` past its border."""
    cost = cost or (lambda n: 0.0)
    price = {n: abs(x - n) + cost(n) for n in notes}
    best = min(notes, key=lambda n: (round(price[n], 9), cost(n), -n))
    if held in price and price[held] <= price[best] + 2 * hyst + EPS:
        return held
    return best


def clamp(x, low=0.0, high=float(TOP_IN)):
    return min(max(x, low), high)


def root_note(x, key, held=None):
    """The scale note for a pitch input. Used by all five studies."""
    x = clamp(x)
    return nearest(x, key.between(-1, TOP_IN + 1), held)


# P151 -----------------------------------------------------------------------
OPENING = {3: (1, 2, 1, 2), 4: (1, 3, 2, 1, 3, 2)}   # which voice goes up an octave at each step


def open_triad(root, key, step, voices=3):
    """Stack thirds of the key, then raise one voice by an octave per step. ONE never moves."""
    first = key.degree(root)
    chord = [key.note(first + 2 * i) for i in range(voices)]
    for voice in OPENING[voices][:step]:
        chord[voice] += 12
    return chord


# P152 -----------------------------------------------------------------------
FULL = 2.5           # semitones, more than the widest way (2) from a scale note to a chord note


def penalties(strict):
    """Penalty in semitones for (other scale notes, the ninth). Flat rests at 0, 1/2 and 1 of the fader."""
    ramp = lambda a, b: min(max((strict - a) / (b - a), 0.0), 1.0) * FULL
    return ramp(.04, .46), ramp(.54, .96)


def chord_classes(root, key):
    d = key.degree(root)
    return {key.note(d + i) % 12 for i in (0, 2, 4)}, key.note(d + 1) % 12


def melody(x, root, key, strict, held=None, land=False):
    """Chord notes are free, all others cost distance. LAND asks the full price while high."""
    triad, ninth = chord_classes(root, key)
    other, ninth_cost = (FULL, FULL) if land else penalties(strict)
    cost = lambda n: 0.0 if n % 12 in triad else ninth_cost if n % 12 == ninth else other
    # At full price a note is out. This matters only at 0 V, where the chord note above can be 4 semitones away.
    return nearest(clamp(x), [n for n in key.between(0, TOP_IN + 3) if cost(n) < FULL], held, cost)


class Landing:
    """P152-A. A note reached under LAND stays after the fall, until NOTE has moved 0.5 semitone or the chord changes."""

    def __init__(self):
        self.out = self.last = self.anchor = None
        self.was = False

    def step(self, x, root, key, strict, land):
        if self.was and not land:
            self.anchor = self.last       # inputs under LAND, so a step that comes with the fall counts
        if land or self.anchor and (abs(x - self.anchor[0]) > .5 or root != self.anchor[1]):
            self.anchor = None
        self.was, self.last = land, (x, root)
        if not self.anchor:
            self.out = melody(x, root, key, strict, self.out, land)
        return self.out


# P153 -----------------------------------------------------------------------
LOW, HIGH = 0, 84    # 0 V to 7 V
SPREAD_MAX = 16      # outer voices at most a tenth apart
REGISTER = 6         # the mean of the voices stays this close to the centre
CENTRE = 36          # 3 V, fixed in Core and A
WALK = 3             # semitones that the working centre follows CENTER at each chord
REACH = (2.0, 10.0)  # semitones at the two ends of the fader


def voicings(root, key):
    """All ordered chords in range. V1 < V2 < V3, each chord note once."""
    d = key.degree(root)
    classes = [key.note(d + i) % 12 for i in (0, 2, 4)]
    tones = [n for n in range(LOW, HIGH + 1) if n % 12 in classes]
    for i, a in enumerate(tones):
        near = [n for n in tones[i + 1:] if n - a <= SPREAD_MAX]
        for j, b in enumerate(near):
            for c in near[j + 1:]:
                if len({a % 12, b % 12, c % 12}) == 3:
                    yield a, b, c


def price(chord, now, reach, centre, bass, rooted=True):
    """The first number that differs decides. Range comes before REACH, or the chords would drift away."""
    jumps = [abs(a - b) for a, b in zip(chord, now)]
    mean3 = sum(chord) - 3 * centre
    return (max(abs(mean3) - 3 * REGISTER, 0), sum(max(j - reach, 0) for j in jumps),
            rooted and chord[0] % 12 != bass % 12, sum(jumps), max(jumps), abs(mean3), chord)


def short_steps(root, key, now, reach, centre=CENTRE, rooted=True):
    return min(voicings(root, key), key=lambda c: price(c, now, reach, centre, root, rooted))


def walk(centre, wanted):
    return centre + min(max(wanted - centre, -WALK), WALK)


def close_root(root, key, centre=CENTRE):
    """RESET and power-up. Close root position with its mean nearest to the centre, the lower one on a tie."""
    d = key.degree(root) % 7
    shapes = [[key.note(d + 7 * o + i) for i in (0, 2, 4)] for o in range(-1, 8)]
    shapes = [tuple(s) for s in shapes if s[0] >= LOW and s[2] <= HIGH]
    return min(shapes, key=lambda s: (abs(sum(s) - 3 * centre), s))


# P154 -----------------------------------------------------------------------
CEILING = 96         # 8 V


def parallel(root, key, adds, shift=0):
    """Count degrees, never semitones. A note above 8 V or below 0 V moves by octaves until it fits."""
    base = key.degree(root) + shift

    def fit(degree):
        while key.note(degree) > CEILING:
            degree -= 7
        while key.note(degree) < 0:
            degree += 7
        return key.note(degree)

    voices = [fit(base + a) for a in adds]
    return fit(base), voices, max(voices)


# P155 -----------------------------------------------------------------------
# Distance from the LOWER to the UPPER note, modulo an octave, in semitones.
SWEET = (
    frozenset(range(12)),                       # any scale note
    frozenset({0, 2, 3, 4, 5, 7, 8, 9, 10}),    # without semitone, tritone and major seventh
    frozenset({0, 3, 4, 5, 7, 8, 9}),           # thirds, fourth, fifth, sixths, octave
    frozenset({0, 3, 4, 7, 8, 9}),              # the fourth goes, as in two-voice counterpoint
    frozenset({0, 7}),                          # fifth and octave
)


def allowed(lead, key, level, side=0):
    """Scale notes that may sound with LEAD. side +1 keeps them at or above LEAD, -1 at or below."""
    low, high = max(0, lead if side > 0 else 0), min(72, lead if side < 0 else 72)
    return [n for n in key.between(low, high) if abs(n - lead) % 12 in SWEET[level]]


def to_side(x, lead, side):
    """Whole octaves only, so the note name that was played survives."""
    while side > 0 and x < lead - .5:
        x += 12
    while side < 0 and x > lead + .5:
        x -= 12
    return x


def mate(x, lead, key, level, held=None, side=0, clash=False):
    """TWO and CLASH. CLASH compares with the voltage at MATE after its octave move, border 1 semitone."""
    x = to_side(clamp(x), lead, side)
    two = nearest(x, allowed(lead, key, level, side), held)
    moved = abs(two - x)
    return two, moved > 1 + (-HYST if clash else HYST)


KEYS = [Key(r, m) for r, m in product(range(12), SCALE)]
