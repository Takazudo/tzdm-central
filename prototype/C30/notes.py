"""Note decisions of all five studies in cents. Desk model only, not firmware."""
from fractions import Fraction
from math import pi

OCTAVE = 1200
TOP = 6000  # 5 V
MAJOR = (0, 2, 4, 5, 7, 9, 11)
MINOR = (0, 2, 3, 5, 7, 8, 10)
HYST = 10


def clamp(x, lo=0, hi=1):
    return min(max(x, lo), hi)


def zone(position, count, present=None, width=.012):
    """Equal zones of a dial or fader. A neighbour is entered only past the line plus `width`."""
    position = clamp(position)
    fresh = min(count - 1, int(position * count))
    if present is None or not 0 <= present < count:
        return fresh
    if present / count - width <= position <= (present + 1) / count + width:
        return present
    return fresh


def spread(classes, root=0):
    """Every allowed pitch from one octave below to one above the range, in cents."""
    return sorted({12 * o * 100 + 100 * (p + root) for o in range(-2, 7) for p in classes})


def nearest(targets, x, present=None, hyst=HYST):
    """Equal shares. A present note keeps an exact tie, a new choice takes the lower note."""
    x = clamp(x, 0, TOP)
    allowed = [t for t in targets if 0 <= t <= TOP]
    if present in allowed:
        i = allowed.index(present)
        low = -OCTAVE if i == 0 else (allowed[i - 1] + present) / 2 - min(hyst, (present - allowed[i - 1]) / 8)
        high = TOP + OCTAVE if i == len(allowed) - 1 else (present + allowed[i + 1]) / 2 + min(hyst, (allowed[i + 1] - present) / 8)
        if low <= x <= high:
            return present
    return min(allowed, key=lambda t: (abs(t - x), t))


class Machine:
    """1 ms ticks. Pitch first, 2 ms wait, 2 ms MOVE, 1 ms rest. One pulse per new note."""
    CONFIRM, WAIT, PULSE, REST = 2, 2, 2, 1

    def __init__(self):
        self.note, self.asked, self.seen, self.clock = None, None, 0, None

    def tick(self, choose):
        """`choose(present)` returns the wanted note or None for no decision."""
        if self.clock is not None:
            self.clock += 1
            if self.clock >= self.WAIT + self.PULSE + self.REST:
                self.clock = None
        if self.clock is None:
            want = choose(self.note)
            self.seen = self.seen + 1 if want == self.asked else 1
            self.asked = want
            if want is not None and want != self.note and self.seen >= self.CONFIRM:
                first = self.note is None
                self.note = want
                if not first:
                    self.clock = 0
        move = self.clock is not None and self.WAIT <= self.clock < self.WAIT + self.PULSE
        return self.note, move


# ---- P146 Two Scale Fade

SCALES = (
    ("PHRYG", (0, 1, 3, 5, 7, 8, 10)), ("MINOR", MINOR), ("DORIAN", (0, 2, 3, 5, 7, 9, 10)),
    ("MIN5", (0, 3, 5, 7, 10)), ("MAJ5", (0, 2, 4, 7, 9)), ("MIXO", (0, 2, 4, 5, 7, 9, 10)),
    ("MAJOR", MAJOR), ("LYDIAN", (0, 2, 4, 6, 7, 9, 11)),
)
HANDOVER = (6, 1, 8, 10, 3, 11, 9, 2, 5, 4, 7)


def path(a, b):
    """All scales between A and B. The root is in every scale, so it never moves."""
    steps = [frozenset(a)]
    for p in HANDOVER:
        if (p in a) != (p in b):
            steps.append(steps[-1] ^ {p})
    return steps


class Fade:
    def __init__(self):
        self.pair, self.step = None, None

    def scale(self, a, b, blend, swap=False):
        a, b = (b, a) if swap else (a, b)
        steps = path(SCALES[a][1], SCALES[b][1])
        if self.pair != (a, b):
            self.pair, self.step = (a, b), None
        self.step = zone(blend, len(steps), self.step)
        return steps[self.step]


def differ(a, b, root, x, memory):
    """Two shadow choices from the pure scales, each with its own hysteresis."""
    pair = tuple(nearest(spread(SCALES[s][1], root), x, m) for s, m in zip((a, b), memory))
    return pair[0] != pair[1], pair


class Flag:
    """DIFFER. Every state lasts at least 2 ms."""

    def __init__(self):
        self.on, self.age = False, 2

    def tick(self, want):
        self.age += 1
        if want != self.on and self.age >= 2:
            self.on, self.age = want, 0
        return self.on


# ---- P147 Heard Scale

class Heard:
    """Pitch classes, newest first, each with the time of its last MARK in ms."""

    def __init__(self):
        self.memory = []

    def event(self, now, hear=None, mark=False, clear=False, freeze=False):
        """Edges inside one 2 ms window belong together. CLEAR runs first, then MARK stores."""
        if clear:
            self.memory = []
        if mark and not freeze:
            p = nearest(range(0, TOP + 1, 100), hear) // 100 % 12
            self.memory = [[p, now]] + [m for m in self.memory if m[0] != p]

    def active(self, keep, now=0, life=None):
        if life is not None and self.memory:
            newest = self.memory[0]
            self.memory = [m for m in self.memory if m is newest or now - m[1] < life]
        return [m[0] for m in self.memory[:keep]]

    def choose(self, x, present, active):
        return nearest(spread(active), x, present) if active else None


def life(position):
    """FADE. Fully left never forgets, then 60 s down to 1 s, equal ratios."""
    return None if position < .04 else 60000 * (1 / 60) ** clamp((position - .04) / .96)


# ---- P148 Bent Degrees

FIVE, SEVEN = (0, 2, 4, 7, 9), (0, 2, 4, 5, 7, 9, 11)
CLOSEST = 30


def notch(position, dead=.05):
    """Centre click. The dead band makes the click an exact zero."""
    u = 2 * clamp(position) - 1
    return 0 if abs(u) <= dead else (abs(u) - dead) / (1 - dead) * (1 if u > 0 else -1)


def amount(position, cv=0, dead=.03):
    return clamp((clamp(position) + cv / 5 - dead) / (1 - dead))


def bends(classes, knobs, depth):
    """Cents per degree. Neighbours that would come closer than 30 cents share the shortfall."""
    b = [50 * k * depth for k in knobs]
    n = len(classes)
    for i in range(n):
        j = (i + 1) % n
        gap = (classes[j] - classes[i]) % 12 * 100 + b[j] - b[i]
        if gap < CLOSEST:
            b[i] -= (CLOSEST - gap) / 2
            b[j] += (CLOSEST - gap) / 2
    return b


def bent(note, root, classes, b):
    return note + b[classes.index((note // 100 - root) % 12)]


# ---- P149 Wide Notes

WIDE = {"MAJOR": (0, 2, 4, 7, 11), "MINOR": (0, 2, 3, 7, 10)}


def weight(position, on=False):
    """Below 2 % a note is off, above 3 % it is on, between the two it stays as it was."""
    return 0 if position < (.02 if on else .03) else clamp(position)


def shares(classes, weights):
    """[(pitch class in cents, share below, share above)], measured round one octave."""
    live = [(100 * p, w) for p, w in zip(classes, weights) if w > 0]
    out = []
    for i, (p, w) in enumerate(live):
        q, v = live[(i + 1) % len(live)]
        r, u = live[i - 1]
        up = (q - p) % OCTAVE or OCTAVE
        down = (p - r) % OCTAVE or OCTAVE
        out.append((p, Fraction(down) * Fraction(w) / Fraction(u + w), Fraction(up) * Fraction(w) / Fraction(v + w)))
    return out


class Catch:
    def __init__(self):
        self.near = 5.

    def choose(self, x, present, classes, weights, root=0, hyst=HYST):
        x = clamp(x, 0, TOP)
        zones = [(p + 100 * root + OCTAVE * o, d, u) for o in range(-2, 7) for p, d, u in shares(classes, weights)]
        zones = [z for z in zones if 0 <= z[0] <= TOP]
        if not zones:
            self.near = 5.
            return None
        zones.sort()
        for i, (p, down, up) in enumerate(zones):
            low = -OCTAVE if i == 0 else p - down
            high = TOP + OCTAVE if i == len(zones) - 1 else p + up
            guard = [min(hyst, float(min(down, zones[i - 1][2])) / 4) if i else 0,
                     min(hyst, float(min(up, zones[i + 1][1])) / 4) if i < len(zones) - 1 else 0]
            if p == present and low - guard[0] <= x <= high + guard[1] or p != present and low < x <= high:
                found = p, low, high
                if p == present:
                    break
        self.near = float(clamp(min(abs(x - found[1]), abs(found[2] - x)) / 100, 0, 5))
        return found[0]


# ---- P150 Vibrato Keeper

class Keeper:
    """10 kHz loop. Two equal poles at SPLIT, a jump gate and an optional glide gate."""
    FS, JUMP, HOLD, BLOCK = 10000, 75, 30, 100

    def __init__(self, split=2, keep=1, minor=False, root=0, slide=False):
        self.targets = spread(MINOR if minor else MAJOR, root)
        self.keep, self.slide = keep, slide
        self.a = 1 - 2.718281828459045 ** (-2 * pi * split / self.FS)
        self.one = self.slow = None
        self.held, self.t, self.sum, self.quiet = 0, 0, 0, 99
        self.blocks, self.glide = [], False
        self.machine, self.note, self.move = Machine(), None, False

    def average(self, back):
        part = self.blocks[-16 - back:len(self.blocks) - back]
        return sum(part) / 16

    def glides(self):
        b = self.blocks
        self.quiet = 0 if len(b) > 1 and abs(b[-1] - b[-2]) > 50 else self.quiet + 1
        if len(b) < 32 or self.quiet < 32:
            self.glide = False
            return
        near, far = self.average(0) - self.average(8), self.average(8) - self.average(16)
        if self.glide:
            self.glide = abs(near) >= 10
        else:
            self.glide = near * far > 0 and min(abs(near), abs(far)) >= 15 and abs(near + far) >= 40

    def sample(self, x):
        if self.slow is None:
            self.one = self.slow = x
        if abs(x - self.slow) > self.JUMP:
            self.held = self.HOLD
        if self.held:
            self.held -= 1
            self.one = self.slow = x
        else:
            self.one += self.a * (x - self.one)
            self.slow += self.a * (self.one - self.slow)
        self.sum += x
        self.t += 1
        if self.t % self.BLOCK == 0:
            self.blocks = (self.blocks + [self.sum / self.BLOCK])[-32:]
            self.sum = 0
            if self.slide:
                self.glides()
        if self.t % 10 == 0:
            self.note, self.move = self.machine.tick(
                lambda p: None if self.glide else nearest(self.targets, self.slow, p))
        fast = x - self.slow
        if self.note is None or self.glide:
            return x, fast, self.move
        return self.note + self.keep * fast, fast, self.move
