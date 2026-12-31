"""Offline reference model of the five timing rules. Plain Python, no firmware.

Time is counted in ticks of 0.1 ms. Phase is counted in clocks since the last RESET, so a tempo
change moves everything that still waits. Every machine takes one tick at a time through step().
"""
from math import floor, log2

TICK_MS = .1
GRACE = 50                    # 5 ms, a hit this late still counts as on the line
LONGEST = 40000               # 4 s, a longer gap starts the tempo measurement again
LOST = 2.5                    # clock periods without an edge before the grid is given up
EPS = 1e-9
P161_DIV = (.25, .5, 1, 2, 3, 4)
P162_DIV = (1, 2, 4, 8)
P165_STEPS = (0, 1, 2, 3, 4, 8)
P165_CAPS = (1, 2, 3, 4, 8, None)
RATIOS = {"1/4": (1, 4), "1/3": (1, 3), "1/2": (1, 2), "2/3": (2, 3), "1": (1, 1), "3/2": (3, 2),
          "2": (2, 1), "3": (3, 1), "4": (4, 1)}
EVEN = ("1/4", "1/2", "1", "2", "4")
TRIPLE = ("1/3", "2/3", "3/2", "3")


def zone(x, count, old=None, band=.15):
    """Position 0…1 on a dial without clicks. A border moves away from the present zone by `band` zones."""
    place = min(max(x, 0), 1) * count
    if old is not None and old - band <= place <= old + 1 + band:
        return old
    return min(int(place), count - 1)


class Clock:
    """Count and phase from bare edges. The next period is assumed equal to the last one."""

    def __init__(self):
        self.last = self.period = None
        self.count, self.zero, self.cold = -1, False, True

    def step(self, t, edge=False, reset=False):
        self.t, self.edge, self.gap, self.restart, self.gone = t, edge, None, False, False
        if self.period and not edge and t - self.last > LOST * self.period:
            self.period, self.cold, self.gone = None, True, True
        if edge:
            self.gap = t - self.last if self.last is not None else None
            fits = not self.cold and self.gap <= LONGEST
            self.period, self.cold = self.gap if fits else None, False
            self.count = 0 if self.zero else self.count + 1
            self.restart, self.zero, self.last = self.zero, False, t
        if reset:
            if self.last is not None and t - self.last <= GRACE:
                self.count, self.restart = 0, True
            else:
                self.count, self.zero = -1, True

    @property
    def running(self):
        return self.period is not None

    @property
    def phase(self):
        """Never passes the next whole number before its edge has come."""
        return self.count + min((self.t - self.last) / self.period, 1 - 1e-6)

    def grace(self, spacing):
        """5 ms, or an eighth of a line on a dense grid. In clocks."""
        return min(GRACE / self.period, spacing / 8)


class Pulse:
    def __init__(self):
        self.end = self.last = -10**9

    def fire(self, t, length):
        self.end, self.last = t + length, t

    def high(self, t):
        return t < self.end


# --- P161 ------------------------------------------------------------------------------------
class GridPull:
    """Delay a whole gate toward the next line. Queue of four, one gate per line."""
    LIMIT = 4
    GAP = 10                                    # 1 ms low before a new rise

    def __init__(self, pitch=False):
        self.clock, self.queue, self.sound = Clock(), [], None
        self.before, self.claimed, self.newest = False, None, None
        self.held, self.lead, self.common = 0., 10 if pitch else 0, None
        self.lost = 0

    def step(self, t, gate=False, clk=False, reset=False, pull=1., div=1, drop=False, pitch=0.):
        c = self.clock
        c.step(t, clk, reset)
        if reset:
            self.queue, self.sound, self.claimed, self.newest = [], None, None, None
        if c.gone and self.queue:               # one shared delay keeps the spacing of what waits
            self.common = t - self.queue[0]["rise"]
            self.claimed = None
        rise, fall = gate and not self.before, self.before and not gate
        self.before = gate
        if rise:
            self.newest = None
            if (drop and self.queue) or len(self.queue) >= self.LIMIT:
                self.lost += 1
            else:
                e = dict(rise=t, fall=None, at=None, line=None, pitch=None)
                if c.running:
                    e["at"], e["line"] = c.phase, self.line(c, div)
                    self.claimed = e["line"]
                self.queue.append(e)
                self.newest = e
        if fall and self.newest:
            self.newest["fall"] = t
        for e in self.queue:                    # sequencers often move the pitch just after the gate
            if e["pitch"] is None and t >= e["rise"] + self.lead:
                e["pitch"] = pitch
        if self.queue and self.due(self.queue[0], t, pull):
            e = self.queue.pop(0)
            if not self.queue:
                self.common = None
            start = t + self.lead
            if self.sound and self.level(t):
                start = max(start, t + self.GAP)
            self.sound = dict(e, start=start, source=e)
            self.held = e["pitch"]
        waits = any(e["line"] is not None and pull * (e["line"] - e["at"]) > EPS for e in self.queue)
        return dict(OUT=self.level(t), WAIT=waits, HELD=self.held)

    def line(self, c, div):
        spacing = 1 / div
        n = floor(c.phase / spacing + EPS)
        late = c.phase - n * spacing
        aim = n * spacing if late <= c.grace(spacing) + EPS else (n + 1) * spacing
        if self.claimed is not None and aim <= self.claimed + EPS:
            aim = (floor(self.claimed / spacing + EPS) + 1) * spacing
        return aim

    def due(self, e, t, pull):
        if t < e["rise"] + self.lead:
            return False
        if self.common is not None:
            return t >= e["rise"] + self.common
        if not self.clock.running or e["line"] is None:
            return True
        return self.clock.phase + EPS >= e["at"] + pull * max(e["line"] - e["at"], 0)

    def level(self, t):
        s = self.sound
        if not s or t < s["start"]:
            return False
        fall = s["source"]["fall"]
        return fall is None or t < max(fall - s["rise"], 10) + s["start"]


# --- P162 ------------------------------------------------------------------------------------
class SwungCatch:
    """Collect hits and put them on the next swung line."""

    def __init__(self):
        self.clock, self.out, self.grid, self.miss = Clock(), Pulse(), Pulse(), Pulse()
        self.k, self.fired, self.waiting, self.used, self.rise = None, None, False, False, None

    @staticmethod
    def place(k, div, swing):
        return (k // 2 + (swing if k % 2 else 0)) * 2 / div

    def step(self, t, hit=False, clk=False, reset=False, swing=.5, div=2, width=100, drop=False):
        c = self.clock
        c.step(t, clk, reset)
        swing = min(max(swing, .5), .75)
        if reset:
            self.k, self.waiting, self.fired = None, False, None
        if not c.running:
            self.k = self.fired = None
            if hit or self.waiting:
                self.strike(t, width)
            self.waiting = False
            return self.read(t)
        x = c.phase
        if self.k is None or self.div != div:   # first line at or after this moment
            self.k = max(0, floor(x * div) - 2)
            while self.place(self.k, div, swing) < x - EPS:
                self.k += 1
            self.div = div
        passed = False
        while self.place(self.k, div, swing) <= x + EPS:
            self.k, passed = self.k + 1, True   # a line skipped by an early clock is not replayed
        gap = (self.place(self.k, div, swing) - x) * c.period
        if passed:
            self.fired, self.used, self.space = t, False, gap
            self.grid.fire(t, min(50, gap / 2))
        if hit and not self.waiting:
            late = t - self.fired if self.fired is not None else None
            if late is not None and late <= min(GRACE, self.space / 8):
                if not self.used:
                    self.strike(t, min(width, max(gap - 20, 10)))
            elif drop and late is not None and late < self.space / 4 - 1e-6:
                self.miss.fire(t, 50)
            else:
                self.waiting = True
        if passed and self.waiting:
            self.waiting = False
            self.strike(t, min(width, max(gap - 20, 10)))
        return self.read(t)

    def strike(self, t, width):
        start = t + 10 if self.out.high(t) else t
        self.rise, self.used = start, True
        self.out.fire(start, width)

    def read(self, t):
        return dict(OUT=self.out.high(t) and t >= self.rise, GRID=self.grid.high(t), MISS=self.miss.high(t))


# --- P163 ------------------------------------------------------------------------------------
def nearest(x):
    """Halfway goes to the later line."""
    return floor(x + .5)


def strength(line):
    """4 for the first sixteenth of a bar, then half, quarter, eighth, sixteenth."""
    line %= 16
    return 4 if line == 0 else 3 if line == 8 else 2 if line % 4 == 0 else 1 if line % 2 == 0 else 0


class TightLoop:
    """Positions in clocks, 16 clocks to a bar. The first hit after CLEAR opens one record pass."""
    LIMIT, PULSE, MERGE = 128, 100, 110

    def __init__(self):
        self.clock, self.play, self.down, self.lost = Clock(), Pulse(), Pulse(), Pulse()
        self.hits, self.pending, self.mode, self.stop = [], [], "empty", None
        self.base, self.size, self.away = 0, None, True

    def store(self, place):
        if len(self.hits) < self.LIMIT and all(abs(place - h["at"]) >= 1 / 8 for h in self.hits):
            self.hits.append(dict(at=place, lap=1))

    def weak(self, thin):
        """Weakest line first, then the hit farther from its line, then the later one."""
        inside = [h for h in self.hits if h["at"] < self.size]
        order = sorted(inside, key=lambda h: (strength(nearest(h["at"])), -abs(h["at"] - nearest(h["at"])), -h["at"]))
        return [id(h) for h in order[:floor(thin * max(len(inside) - 1, 0) + .5)]]

    def step(self, t, hit=False, clk=False, reset=False, clear=False, tight=0., bars=1, add=False, thin=0.):
        c, before = self.clock, self.clock.last
        old = c.count
        c.step(t, clk, reset)
        if c.gap and self.pending:              # the true period is known now
            for u in self.pending:
                self.store(old - self.base + (u - before) / c.gap)
            self.pending = []
        if clear:
            self.hits, self.pending, self.mode, self.stop = [], [], "empty", None
        if reset:
            self.base, self.pending = 0, []
            self.size = None
            for h in self.hits:
                h["lap"] = 0
            if self.mode == "record":
                self.mode = "loop"
        if not c.running or c.count < 0:
            if hit:
                self.strike(t)
            self.away = True
            return self.read(t)
        if self.size is None:
            self.size = 16 * bars
            self.base = c.count - c.count % self.size
            if c.count == self.base and (c.edge or c.restart):
                self.down.fire(t, 100)
        x = c.phase - self.base
        if self.away:                           # do not play a burst for the time without a clock
            for h in self.hits:
                if h["at"] < x - EPS:
                    h["lap"] = 1
            self.away = False
        silent = self.weak(thin) if thin and self.hits else ()
        for h in self.hits:
            goal = h["at"] + tight * (nearest(h["at"]) - h["at"])
            if h["at"] < self.size and h["lap"] == 0 and x + EPS >= goal:
                h["lap"] = 1
                self.lost.fire(t, 50) if id(h) in silent else self.strike(t)
        if x + EPS >= self.size:
            self.base += self.size
            if self.mode != "record":
                self.size = 16 * bars
            for h in self.hits:
                h["lap"] = 0
            x = c.phase - self.base
            self.down.fire(t, 100)
        if self.mode == "record" and c.phase + EPS >= self.stop:
            self.mode = "loop"
        if hit:
            if self.mode == "empty":
                self.mode, self.stop = "record", c.phase + self.size
            if self.mode == "record" or add:
                self.strike(t)
                self.pending.append(t)
        return self.read(t)

    def strike(self, t):
        if t - self.play.last >= self.MERGE:
            self.play.fire(t, self.PULSE)

    def read(self, t):
        return dict(PLAY=self.play.high(t), DOWN=self.down.high(t), LOST=self.lost.high(t))


# --- P164 ------------------------------------------------------------------------------------
class RatioLock:
    """A free phase that is held at p/q of the clock while its rate lies in a catch zone."""
    OUT_BAND = .01                              # octaves between catching and letting go
    PUSH = .25                                  # largest speed change while the phase closes up

    def __init__(self):
        self.clock, self.beat = Clock(), Pulse()
        self.theta, self.ratio, self.true, self.parked, self.volts, self.fresh = 0., None, False, False, 2., True
        self.speed, self.noted = 0., False

    def step(self, t, clk=False, reset=False, rate=2., cv=0., catch=.1, names=tuple(RATIOS)):
        c = self.clock
        c.step(t, clk, reset)
        free = min(max(rate * 2 ** cv, .2), 12.8)
        if reset:
            self.theta, self.parked, self.true = 0., c.running and not c.restart, False
            self.fresh = not self.parked
        if self.parked:
            if not (c.restart or not c.running):
                self.ratio = self.choose(free, catch, names)
                self.note(free)
                return self.read(t)
            self.parked, self.fresh = False, True
        step, self.ratio = free * TICK_MS / 1000, self.choose(free, catch, names)
        if self.ratio:
            p, q = RATIOS[self.ratio]
            error = (p * c.phase / q - self.theta + .5) % 1 - .5
            step = p / q / c.period * (1 + min(max(4 * error, -self.PUSH), self.PUSH))
            self.true = abs(error) < (.04 if self.true else .02)
        else:
            self.true = False
        self.note(free)
        self.speed = step
        if self.fresh:
            self.beat.fire(t, 50)
            self.fresh = False
            return self.read(t)
        self.theta += step
        if self.theta >= 1:
            self.theta -= 1
            self.beat.fire(t, 50)
        return self.read(t)

    def note(self, free):
        """RATIO is written 1 ms before the turn, while the speed is known, and then left alone."""
        near = self.parked or (1 - self.theta) / max(self.speed, EPS) <= 10
        if self.clock.running and near and not self.noted:
            p, q = RATIOS[self.ratio] if self.ratio else (free * self.clock.period * TICK_MS / 1000, 1)
            self.volts = min(max(2 + log2(p / q), 0), 4.6)
            self.noted = not self.parked
        if not near:
            self.noted = False

    def choose(self, free, catch, names):
        if not self.clock.running:
            return None
        x = log2(free * self.clock.period * TICK_MS / 1000)
        name = min(names, key=lambda n: abs(x - log2(RATIOS[n][0] / RATIOS[n][1])))
        away = abs(x - log2(RATIOS[name][0] / RATIOS[name][1]))
        reach = catch + (self.OUT_BAND if name == self.ratio and catch else 0)
        return name if catch and away < reach else None

    def read(self, t):
        return dict(BEAT=self.beat.high(t), RAMP=5 * self.theta, TRUE=self.true, RATIO=self.volts)


# --- P165 ------------------------------------------------------------------------------------
class LengthRuler:
    """The start is never moved. Only the end moves, and it can move later or stop at MAX."""
    SLACK = 1 / 16                              # a gate this little over a whole clock is left alone
    GAP = 20                                    # 2 ms low between two joined notes in CUT

    def __init__(self):
        self.clock, self.short = Clock(), Pulse()
        self.state, self.before, self.start, self.open, self.real = "idle", False, None, 0, 0.
        self.ended = -10**9

    def step(self, t, gate=False, clk=False, turn=1., least=0, most=None, tie=False):
        c = self.clock
        c.step(t, clk)
        rise, fall = gate and not self.before, self.before and not gate
        self.before = gate
        if rise:
            joined = self.state == "added"
            if not (joined and tie):
                self.start = c.phase if c.running else None
                self.open = t + self.GAP if joined else max(t, self.ended + self.GAP)
            self.state = "on"
        if c.gone:
            self.start = None
            if self.state == "added":
                self.state = "idle"
        length = c.phase - self.start if c.running and self.start is not None else None
        if self.state == "on" and fall:
            self.real, self.state = length, "added" if length is not None else "idle"
        if self.state == "on" and gate and most and length is not None and length + EPS >= most:
            self.state = "cut"
            self.short.fire(t, 50)
        if self.state == "cut" and not gate:
            self.state = "idle"
        if self.state == "added" and (length is None or length + EPS >= self.goal(turn, least, most)):
            self.state, self.ended = "idle", t
        out = self.state in ("on", "added") and t >= self.open
        return dict(OUT=out, EXTRA=out and self.state == "added", SHORT=self.short.high(t))

    def goal(self, turn, least, most):
        whole = floor(self.real + EPS)
        if self.real - whole > self.SLACK or whole == 0:
            whole += 1
        goal = max(self.real + min(max(turn, 0), 1) * max(whole - self.real, 0), least)
        return min(goal, most) if most else goal
