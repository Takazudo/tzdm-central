"""Note decisions of P156 to P160 as offline Python. No firmware, audio or device access.

Pitch is counted in semitones above C at 0 V, so volts = pitch / 12.
A degree is a whole number of scale steps above the root in the same octave as C at 0 V.
"""
from math import floor

MAJOR = (0, 2, 4, 5, 7, 9, 11)
MINOR = (0, 2, 3, 5, 7, 8, 10)
HYST = .12          # semitones past a border before a tracked note changes, 10 mV
WINDOW = 1.0        # ms after a clock or trigger in which RESET, WRITE and IN still count


class Key:
    def __init__(self, root=0, minor=False):
        self.root, self.scale = root % 12, MINOR if minor else MAJOR

    def pitch(self, degree):
        octave, step = divmod(degree, 7)
        return self.root + 12*octave + self.scale[step]

    def nearest(self, x):
        """Nearest scale note as a degree. An exact tie takes the upper note."""
        d = 7*floor((x-self.root)/12)
        while self.pitch(d+1) <= x:
            d += 1
        low, high = self.pitch(d), self.pitch(d+1)
        return d+1 if x-low >= high-x else d

    def track(self, x, held):
        """Keep the held degree until the input is HYST past the border of its zone."""
        low = (self.pitch(held-1)+self.pitch(held))/2-HYST
        high = (self.pitch(held)+self.pitch(held+1))/2+HYST
        return held if low <= x <= high else self.nearest(x)

    def after(self, pitch, up):
        """Next scale note strictly above or below any sounding pitch."""
        d = self.nearest(pitch)
        while self.pitch(d) <= pitch if up else self.pitch(d) >= pitch:
            d += 1 if up else -1
        while (self.pitch(d-1) > pitch) if up else (self.pitch(d+1) < pitch):
            d -= 1 if up else -1
        return self.pitch(d)


def bound(x, lo, hi):
    return min(max(x, lo), hi)


def zone(x, count, held=None, guard=.1):
    """Dial travel 0…1 to one of `count` equal zones, with `guard` of a zone as memory."""
    u = bound(x, 0, 1)*count
    if held is not None and held-guard <= u <= held+1+guard:
        return held
    return min(count-1, floor(u))


def expo(x, low, high):
    return low*(high/low)**bound(x, 0, 1)


# P156 -----------------------------------------------------------------------
class Runner:
    """Chase the input note by note. `turns` holds the turning points still to visit."""
    LIMIT = 64
    LOW, HIGH = -24, 60

    def __init__(self, key, x):
        self.key = key
        self.seen = key.nearest(bound(x, self.LOW, self.HIGH))
        self.now, self.turns, self.way = key.pitch(self.seen), [], 0

    def path(self):
        found, here = [], self.now
        for goal in self.turns:
            while here != goal:
                here = self.key.after(here, goal > here)
                found.append(here)
        return found

    def listen(self, x):
        d = self.key.track(bound(x, self.LOW, self.HIGH), self.seen)
        if d == self.seen:
            return
        self.seen, goal = d, self.key.pitch(d)
        if self.turns:
            before = self.turns[-2] if len(self.turns) > 1 else self.now
            if (self.turns[-1] > before) == (goal > self.turns[-1]):
                self.turns.pop()
        self.turns.append(goal)
        if len(self.turns) == 1 and goal == self.now:
            self.turns.clear()
        if len(self.path()) > self.LIMIT:
            self.straighten()

    def straighten(self):
        """Overfull or new key: forget detours, keep one unbroken run to the present note."""
        goal = self.key.pitch(self.seen)
        self.turns = [] if goal == self.now else [goal]

    def rekey(self, key, x):
        self.key = key
        self.seen = key.nearest(bound(x, self.LOW, self.HIGH))
        self.straighten()

    def step(self):
        """One slot of SPEED or one CLK. Returns (pitch, turn) or None when nothing waits."""
        if not self.turns:
            return None
        up = self.turns[0] > self.now
        self.now = self.key.after(self.now, up)
        if self.now == self.turns[0]:
            self.turns.pop(0)
        way = 1 if up else -1
        turn, self.way = self.way == -way, way
        return self.now, turn


# P157 -----------------------------------------------------------------------
EDGE = 14           # degrees each side of the root, two octaves


def walk(pos, leap, home, u):
    """One clock. u in 0…1 is a random number or SOURCE / 5 V. Low is down, high is up."""
    if not leap:
        return pos
    down = .5 if not pos else (1+home)/2 if pos > 0 else (1-home)/2
    u = bound(u, 0, 1-1e-9)
    if u < down:
        step = -(leap-floor(u/down*leap))
    else:
        step = 1+floor((u-down)/(1-down)*leap)
    if pos*step < 0 and abs(step) > abs(pos):
        # HOME also shortens the part of a homeward step that would pass the root.
        over = floor((1-home)*(abs(step)-abs(pos))+.5)
        step = (abs(pos)+over)*(1 if step > 0 else -1)
    new = pos+step
    return 2*EDGE-new if new > EDGE else -2*EDGE-new if new < -EDGE else new


class Walker:
    def __init__(self):
        self.pos, self.armed = 0, True

    def clock(self, leap, home, u, repeat=0., r=1.):
        """Returns (degree, stayed). An armed RESET plays the root and never counts as a repeat."""
        if self.armed:
            self.pos, self.armed = 0, False
            return 0, False
        new = self.pos if r < repeat else walk(self.pos, leap, home, u)
        same, self.pos = new == self.pos, new
        return new, same


def settled(leap, home, repeat=0., grid=5040):
    """Exact long-run share of each degree, from the step table rather than from random runs."""
    size = 2*EDGE+1
    table = [[0.]*size for _ in range(size)]
    for i in range(size):
        for k in range(grid):
            table[i][walk(i-EDGE, leap, home, (k+.5)/grid)+EDGE] += (1-repeat)/grid
        table[i][i] += repeat
    p = [1/size]*size
    for _ in range(1500):
        # Half a step of rest removes the even and odd alternation, not the balance.
        q = [0.]*size
        for i, row in enumerate(table):
            for j, w in enumerate(row):
                if w:
                    q[j] += p[i]*w
        p = [(a+b)/2 for a, b in zip(p, q)]
    return p


# P158 -----------------------------------------------------------------------
class Phrase:
    def __init__(self):
        self.slots, self.at, self.armed = [None]*8, 0, True

    def clock(self, key, length, move, write=False, x=0., back=False):
        """Returns (pitch or None for an empty slot, start of loop)."""
        first = length-1 if back else 0
        nxt = self.at-1 if back else self.at+1
        self.at = first if self.armed or not 0 <= nxt < length else nxt
        self.armed = False
        if write:
            self.slots[self.at] = key.nearest(bound(x, 0, 60))
        d = self.slots[self.at]
        return None if d is None else key.pitch(d+move), self.at == first


# P159 -----------------------------------------------------------------------
def ornament(degree, turns, above):
    """Main note, then `turns` pairs of neighbour and main. It always ends on the main note."""
    side = degree+(1 if above else -1)
    return [degree]+[side, degree]*turns


def beats(count, rate, swell=0.):
    """Start time of each note in ms. SWELL shortens the gaps evenly in pitch terms, down to a quarter."""
    t, found = 0., [0.]
    for k in range(count-1):
        t += 1000/rate * 2**(-2*swell*(k/(count-2) if count > 2 else 0))
        found.append(t)
    return found


# P160 -----------------------------------------------------------------------
STAIR = (-24, 84)
RATIOS = ((1, 4), (1, 3), (1, 2), (2, 3), (3, 4), (1, 1), (3, 2), (2, 1))


def limits(key):
    lo = key.nearest(STAIR[0])
    hi = key.nearest(STAIR[1])
    return lo+(key.pitch(lo) < STAIR[0]), hi-(key.pitch(hi) > STAIR[1])


def fold(u, lo, hi):
    """Reflect an unbounded staircase at both ends of the range."""
    span = 2*(hi-lo)
    v = (u-lo) % span
    return lo+(v if v <= hi-lo else span-v)


class Echo:
    """One voice. Times in ms. Controls are read again before every repeat."""
    def __init__(self):
        self.start = None

    def note(self, now, degree):
        self.start, self.last, self.count, self.rung = degree, now, 0, degree

    def due(self, delay, repeat):
        return None if self.start is None or self.count >= repeat else self.last+delay

    def repeat(self, key, now, step, repeat):
        """Returns (pitch, last)."""
        self.count += 1
        self.last = now
        self.rung += step
        return key.pitch(fold(self.rung, *limits(key))), self.count >= repeat

    def kill(self):
        self.start = None


def tail(key, degree, step, repeat, delay=200.):
    e = Echo()
    e.note(0, degree)
    found = [(0, key.pitch(degree), False)]
    while (t := e.due(delay, repeat)) is not None:
        found.append((t, *e.repeat(key, t, step, repeat)))
    return found


def clocked(period, dial, held=None):
    """DELAY picks one of eight ratios of the measured clock while CLK has a cable."""
    a, b = RATIOS[zone(dial, 8, held)]
    return bound(period*a/b, 10, 8000)


# Plug detection -------------------------------------------------------------
def unplugged(sent, seen):
    """16 probe bits must all come back. One wrong bit means a cable, also one that rests at 0 V."""
    return len(sent) == len(seen) == 16 and list(sent) == list(seen)
