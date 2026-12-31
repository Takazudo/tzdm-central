"""Decision rules of P166 to P170, written to be run on a desk. No firmware comes from this file."""

from bisect import bisect_right

MODES = {"MAJOR": (0, 2, 4, 5, 7, 9, 11), "MINOR": (0, 2, 3, 5, 7, 8, 10)}
TOP_NOTE = 60  # semitones above 0 V, the 5 V end of every pitch output


def clamp(x, low=0.0, high=1.0):
    return min(high, max(low, x))


def zone(x, count, held=None, band=0.1):
    """Zone of a dial at x = 0…1. A zone edge belongs to the zone above. Band in zones, each side."""
    raw = clamp(x) * count
    if held is not None and held - band <= raw < held + 1 + band:
        return held
    return min(count - 1, int(raw))


def notes(root, mode):
    return [n for n in range(TOP_NOTE + 1) if (n - root) % 12 in MODES[mode]]


# --- P166 -----------------------------------------------------------------------------------------


def smooth(p):
    p = clamp(p)
    return p * p * (3 - 2 * p)


class Stairs:
    """IN + OFFSET picks one of N levels from −5 to +5 V. Each accepted step is one S curve."""

    BAND = 0.020  # V each side of a decision line

    def __init__(self):
        self.n = self.k = None
        self.zone = None
        self.events = []  # (start ms, length ms, level)

    @staticmethod
    def level(k, n):
        return -5 + 10 * k / (n - 1)

    def count(self, steps, cv=0.0):
        self.zone = zone((steps + cv) / 5, 15, self.zone)
        return 2 + self.zone

    def choose(self, v, n):
        x = (clamp(v, -5, 5) + 5) * (n - 1) / 10
        band = self.BAND * (n - 1) / 10
        if n == self.n and self.k - 0.5 - band <= x < self.k + 0.5 + band:
            return self.k
        return min(n - 1, int(x + 0.5))

    def frame(self, t, v, steps, length=0.0, cv=0.0, offset=0.0, allow=True):
        """One 1 ms frame. `allow` is False while a patched clock has not ticked. Returns OUT, EDGE."""
        first = not self.events
        edge = False
        if allow or first:
            n = self.count(steps, cv)
            k = self.choose(v + offset, n)
            level = self.level(k, n)
            if first:
                self.events = [(t, 0, level)]
            elif abs(level - self.events[-1][2]) > 1e-9:
                self.events.append((t, length, level))
                edge = True
            self.n, self.k = n, k
        return self.out(t), edge

    def out(self, t):
        weights = [1.0 if not size else smooth((t - at) / size) for at, size, _ in self.events]
        for i in range(len(weights) - 2, -1, -1):
            weights[i] = max(weights[i], weights[i + 1])
        weights[0] = 1.0
        while len(self.events) > 1 and weights[1] == 1.0:
            self.events.pop(0)
            weights.pop(0)
        out = self.events[0][2]
        for w, a, b in zip(weights[1:], self.events, self.events[1:]):
            out += w * (b[2] - a[2])
        return out


# --- P167 -----------------------------------------------------------------------------------------


class Xorshift:
    def __init__(self, seed=1):
        self.x = seed & 0xFFFFFFFF or 1

    def __call__(self):
        x = self.x
        x ^= x << 13 & 0xFFFFFFFF
        x ^= x >> 17
        x ^= x << 5 & 0xFFFFFFFF
        self.x = x
        return x / 2**32


def neighbours(scale, x):
    i = bisect_right(scale, x)
    return scale[max(0, i - 1)], scale[min(i, len(scale) - 1)]


def chance(p, fuzz):
    """Probability of the upper note at position p between two notes."""
    return float(p >= 0.5) if fuzz <= 0 else clamp((p - (1 - fuzz) / 2) / fuzz)


class Fuzzy:
    BAND = 0.10  # semitone, in favour of the note that sounds
    PERIOD = 125  # ms between free draws

    def __init__(self, seed=1, fair=False):
        self.random, self.fair = Xorshift(seed), fair
        self.debt = 0.5
        self.note = None
        self.due = 0

    def draw(self, chance_up):
        if self.fair:
            self.debt += chance_up
            up = self.debt >= 1
            self.debt -= up
            return up
        return self.random() < chance_up

    def decide(self, x, fuzz, scale):
        low, high = neighbours(scale, x)
        p = 0.0 if low == high else (x - low) / (high - low)
        up = self.draw(chance(p, fuzz))
        self.note = high if up else low
        return "UPPER" if up else "LOWER"

    def trigger(self, volts, fuzz, scale):
        """Cable in TRIG: one decision per rising edge, no memory of the last note."""
        return self.decide(volts * 12, fuzz, scale)

    def free(self, t, volts, fuzz, scale):
        """No cable: 1 ms frames. Returns the side that won, or None if nothing was decided."""
        x = volts * 12
        low, high = neighbours(scale, x)
        if self.note not in (low, high):
            self.due = t + self.PERIOD
            return self.decide(x, fuzz, scale)
        if low == high:
            return None
        lean = self.BAND if self.note == high else -self.BAND
        p = (x - low) / (high - low)
        sure = chance(clamp((x + lean - low) / (high - low)), fuzz)
        if chance(p, fuzz) in (0, 1) and sure in (0, 1):
            wanted = high if sure else low
            self.due = t
            if wanted == self.note:
                return None
            self.note = wanted
            return "UPPER" if sure else "LOWER"
        if t < self.due:
            return None
        self.due = t + self.PERIOD
        return self.decide(x, fuzz, scale)


# --- P168 -----------------------------------------------------------------------------------------


def rungs(v, bottom, top, held, hyst):
    """Six comparators on five equal resistors. Lit at the line, out `hyst` volts lower."""
    lines = [bottom + i * (top - bottom) / 5 for i in range(6)]
    return [v >= line - (hyst if on else 0) for line, on in zip(lines, held)]


def dot(bar, forward):
    wide = [forward, *bar, not forward]
    return [on and not (below and above) for on, below, above in zip(bar, wide, wide[2:])]


# --- P169 -----------------------------------------------------------------------------------------

OFF = -107.0  # dB, the rest position of the control voltage


class Decibels:
    """The level walks the ladder 0, −STEP, −2 STEP … one rung at a time, then silence."""

    BAND = 0.2  # dB each side of a decision line
    SLOT = 3.0  # ms, the shortest time between two MOVE pulses
    PATIENCE = 25.0  # ms, wait for a zero crossing

    def __init__(self):
        self.step = self.target = None
        self.level = self.start = self.goal = OFF
        self.began, self.length = 0.0, 0.0
        self.pending = None

    @staticmethod
    def rungs(step):
        return [-float(step * i) for i in range(60 // step + 1)] + [OFF]

    def request(self, fader, cv, step):
        """Index on the ladder of `step`. An exact tie takes the louder rung."""
        ladder = self.rungs(step)
        wish = -60 * (1 - fader) + 12 * cv
        if wish < -59.4:
            return len(ladder) - 1
        x = clamp(-wish / step, 0, len(ladder) - 2)
        band = self.BAND / step
        if step == self.step and self.target is not None and abs(x - self.target) <= 0.5 + band:
            return self.target
        return max(0, min(len(ladder) - 2, -int(-(x - 0.5) // 1)))

    def frame(self, t, fader, cv, step, fade, tick=None, crossing=None):
        """tick: None without a cable, else True on a clock edge. crossing: None for NOW.

        Returns the level in dB and True when a rung is left.
        """
        self.target = self.request(fader, cv, step)
        self.step = step
        ladder = self.rungs(step)
        span = max(fade, 1e-9)
        self.level = self.start + (self.goal - self.start) * clamp((t - self.began) / span)
        if t - self.began >= span:
            self.level = self.goal
        ready = t - self.began >= max(fade, self.SLOT) if tick is None else tick
        here = min(range(len(ladder)), key=lambda i: (abs(ladder[i] - self.goal), i))
        aligned = abs(ladder[here] - self.goal) < 1e-9
        if self.pending is None:
            if not ready or here == self.target and aligned:
                return self.level, False
            nxt = here if not aligned else here + (self.target > here) - (self.target < here)
            self.pending = (ladder[nxt], t)
        if crossing is False and t - self.pending[1] < self.PATIENCE:
            return self.level, False
        self.start, self.goal, self.began = self.level, self.pending[0], t
        self.pending = None
        if fade <= 0:
            self.level = self.goal
        return self.level, True


# --- P170 -----------------------------------------------------------------------------------------


def nearest(scale, x, held=None, band=0.12):
    """Nearest scale note in semitones. A tie goes up. The sounding note keeps `band` semitones more."""
    low, high = neighbours(scale, x)
    if held in (low, high) and low != high:
        middle = (low + high) / 2 + (band if held == low else -band)
        return high if x >= middle else low
    return high if x - low >= high - x else low


class Sweep:
    WAIT = 1.0  # ms from the last code to MOVE

    def __init__(self):
        self.note = None
        self.start = self.now = 0.0
        self.began, self.length, self.landed = 0.0, 0.0, True

    def frame(self, t, volts, scale, glide=0.0):
        """Returns the pitch in semitones that both the filter and PITCH follow, and MOVE."""
        note = nearest(scale, volts * 12, self.note)
        if self.note is None:
            self.note, self.start, self.now = note, float(note), float(note)
            return self.now, False
        if note != self.note:
            self.start, self.note, self.began, self.length, self.landed = self.now, note, t, glide, False
        p = 1.0 if self.length <= 0 else clamp((t - self.began) / self.length)
        self.now = self.start + (self.note - self.start) * p
        move = not self.landed and t - self.began >= self.length + self.WAIT
        self.landed |= move
        return self.now, move


# --- plug detection, used by every input that behaves differently without a cable ------------------


class Plug:
    """The open jack repeats a pattern that the processor drives through its switched contact."""

    def __init__(self, seed=0x2F6E2B1):
        self.random = Xorshift(seed)
        self.drive, self.plugged, self.same, self.wrong = 0, False, 0, 0

    def frame(self, cable):
        """cable: None if nothing is plugged, else the logic level. One 1 ms frame."""
        seen = self.drive if cable is None else cable
        if seen == self.drive:
            self.same, self.wrong = self.same + 1, 0
        else:
            self.same, self.wrong = 0, self.wrong + 1
        if self.wrong >= 1 and not self.plugged:
            self.plugged = True
        elif self.same >= 32:
            self.plugged = False
        self.drive = int(self.random() < 0.5)
        return self.plugged
