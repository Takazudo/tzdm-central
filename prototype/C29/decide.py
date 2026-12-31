"""Note decisions of P141 to P145 in whole numbers. A model for offline tests, not firmware.

Pitch unit: one hundredth of a cent. 1 V = 1 octave = 120,000 units. 0 V is C.
One call of a step function stands for one scan of 125 µs.
"""
from bisect import bisect_left

CENT = 100
SEMI = 100 * CENT
OCTAVE = 12 * SEMI
LOW, HIGH = -2 * OCTAVE, 6 * OCTAVE       # notes that OUT may give
HYST = 8 * CENT                           # past the decision line, each way
SCAN_US = 125
WAIT, PULSE, REST = 12, 16, 8             # scans: 1.5 ms settle, 2 ms high, 1 ms low

MAJOR = [set(range(12)), {0, 2, 4, 5, 7, 9, 11}, {0, 2, 4, 7, 9}, {0, 4, 7}, {0, 7}, {0}]
MINOR = [set(range(12)), {0, 2, 3, 5, 7, 8, 10}, {0, 3, 5, 7, 10}, {0, 3, 7}, {0, 7}, {0}]


def units(volts):
    return round(volts * OCTAVE)


def clamp(x, lo, hi):
    return min(max(x, lo), hi)


def zone(code, count, held=None, full=4096, margin=.15):
    """Which of `count` equal parts of a dial or fader. Leaving a part needs 15 % of a part more."""
    size = full / count
    if held is None:
        return clamp(int(code / size), 0, count - 1)
    while held < count - 1 and code >= (held + 1 + margin) * size:
        held += 1
    while held > 0 and code < (held - margin) * size:
        held -= 1
    return held


def notes(classes, root=0):
    """All allowed notes in the output range."""
    chosen = {(c + root) % 12 for c in classes}
    return [n * SEMI for n in range(LOW // SEMI, HIGH // SEMI + 1) if n % 12 in chosen]


def nearest(x, allowed):
    """The closest allowed note. On an exact tie the upper one."""
    i = bisect_left(allowed, x)
    if i == 0:
        return allowed[0]
    if i == len(allowed):
        return allowed[-1]
    below, above = allowed[i - 1], allowed[i]
    return above if above - x <= x - below else below


def settle(x, held, allowed, hyst=HYST):
    """The plain quantizer. An empty scale keeps the last note."""
    if not allowed:
        return held
    best = nearest(x, allowed)
    if held is None or held not in allowed:
        return best
    return best if abs(x - held) - abs(x - best) > 2 * hyst else held


# P141 Twelve Doors

def fold(note):
    """Bring a transposed note back into the range by whole octaves. Its name stays."""
    while note > HIGH:
        note -= OCTAVE
    while note < LOW:
        note += OCTAVE
    return note


def doors(x, held, mask, hold=False):
    return held if hold and held is not None else settle(x, held, notes(mask))


def semitone(v, held=None, hyst=15 * CENT):
    """ROOT and SHIFT come through the slow converter, so only whole semitones pass."""
    best = (v + SEMI // 2) // SEMI
    if held is None or abs(v - held * SEMI) > SEMI // 2 + hyst:
        return best
    return held


# P142 Thinning Scale

def thin(step, root=0, minor=False):
    return notes((MINOR if minor else MAJOR)[step], root)


# P143 Leaning Snap. The line and its band are parts per thousand of the gap between two notes.

def line(lean):
    """LEAN 0…1000: the line sits at 22 % to 78 % of the way up to the next note."""
    return 220 + 56 * lean // 100


def band(hyst, gap):
    """HYST 0…1000: half band 0…16 % of the gap, never under the common 8 cents."""
    return max(HYST, gap * 16 * hyst // 100_000)


def lean(x, held, allowed, where, hyst):
    def cut(i):
        """Line between note i and the next one, and its band."""
        a, gap = allowed[i], allowed[i + 1] - allowed[i]
        return a + gap * where // 1000, band(hyst, gap)

    if held in allowed:
        i = allowed.index(held)
        above = i + 1 == len(allowed) or x <= sum(cut(i))
        below = i == 0 or x >= cut(i - 1)[0] - cut(i - 1)[1]
        if above and below:
            return held
    i = clamp(bisect_left(allowed, x + 1) - 1, 0, len(allowed) - 2)
    return allowed[i + 1] if x >= cut(i)[0] else allowed[i]


class Glide:
    """Every move takes the same time. It ends exactly on the note."""

    def __init__(self, at):
        self.start = self.end = self.at = at
        self.k = self.n = 0

    def step(self, target, scans):
        if target != self.end:
            self.start, self.end, self.k, self.n = self.at, target, 0, scans
        if self.k < self.n:
            self.k += 1
            self.at = self.start + (self.end - self.start) * self.k // self.n
        else:
            self.at = self.end
        return self.at


# P144 Patient Note

class Patient:
    def __init__(self):
        self.held = self.waiting = None
        self.time = 0

    def step(self, x, allowed, dwell, width, now=False):
        """`dwell` in scans, `width` 150…1000 parts per thousand of the way to the next line."""
        best = settle(x, self.held, allowed)
        if self.held is None or self.held not in allowed or best == self.held:
            self.held, self.waiting, self.time = best, None, 0
            return self.held
        if best != self.waiting:
            self.waiting, self.time = best, 0
        i = allowed.index(best) + (1 if x >= best else -1)
        gap = abs(allowed[i] - best) if 0 <= i < len(allowed) else OCTAVE
        self.time = self.time + 1 if 2000 * abs(x - best) <= gap * width else 0
        if now or self.time >= dwell:
            self.held, self.waiting, self.time = best, None, 0
        return self.held


# P145 Octave Tiles

def tiles(div, stretch=0, odd=False):
    """Step number and pitch of every tile. STRETCH 0…1000 widens the interval by 0…10 %."""
    size = OCTAVE + OCTAVE * stretch // 10_000
    found = []
    for n in range(LOW * div // size - 1, HIGH * div // size + 2):
        at = (2 * n * size + div) // (2 * div)
        if LOW <= at <= HIGH and not (odd and n % div % 2):
            found.append((n, at))
    return found


def tile(x, held, grid, same_grid):
    """`held` is a step number. A new DIV renames all steps, so then only the input counts."""
    at = dict(grid)
    best = {p: n for n, p in grid}[nearest(x, [p for _, p in grid])]
    if held not in at or not same_grid:
        return best
    return best if abs(x - at[held]) - abs(x - at[best]) > 2 * HYST else held


# Change trigger

class Trigger:
    """One pulse after OUT has settled. Changes during a pulse share the next one."""

    def __init__(self, at):
        self.told = self.at = at
        self.age = self.high = self.low = 0
        self.up = None

    def step(self, at):
        """Level after this scan. `up` keeps the direction of the present pulse."""
        self.age = 0 if at != self.at else self.age + 1
        self.at = at
        if self.high:
            self.high -= 1
            self.low = 0 if self.high else REST
        elif self.low:
            self.low -= 1
        if not self.high and not self.low and self.age >= WAIT and self.at != self.told:
            self.up, self.told, self.high = self.at > self.told, self.at, PULSE
        return self.high > 0
