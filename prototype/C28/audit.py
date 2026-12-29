"""Finite, dimensionless design checks. No audio, device, media, or implementation interface."""
from math import ceil, cos, exp, log, pi, sqrt, tanh

FS = 46875
LENGTHS = (2111, 2683, 3251, 3917)
F = (211, 307, 409, 541, 683, 863)


def bound(x, lo=0., hi=1.):
    return min(max(x, lo), hi)


def ratios(metal, spread, cv=0):
    return [440*(f/440)**(.7+.6*spread)*2**((14*metal-7+bound(cv,-5,5))/12) for f in F]


def event(ch, oh, kill):
    return "kill" if kill else "CH" if ch else "OH" if oh else "rest"


def addresses(size, start, end, phase, reverse=False):
    if size < 2:
        raise ValueError("short window")
    lo = min(size-2, round(938*bound(start)))
    hi = min(size, max(lo+2,round(size*(.25+.75*bound(end)))))
    if phase < 0 or phase >= hi-lo:
        return None
    p = bound(hi-1-phase if reverse else lo+phase,lo,hi-1)
    return lo, hi, int(p), min(int(p)+1,hi-1), p-int(p)


def vector(i):
    # Index witness only, no sample file.
    return ((37*i+11) % 251-125)/125


def pitch(rate, cv):
    return bound(.5+bound(rate)+.05*bound(cv,-5,5),.5,1.5)


def selection(key, ext, kick, sc, cv):
    return bound((kick if not key else (cv or 0)/5 if ext else sc) or 0)


def duck(depth,e):
    return 10**(-1.2*bound(depth)*bound(e))


def split(kick, texture, send):
    return kick, bound(kick+send*texture,-1,1), kick


def mix(dry,wet,m,g):
    return (1-m)*dry+m*wet*g


def division(x, zone):
    while zone < 2 and x > (zone+1)/3+.02:
        zone += 1
    while zone > 0 and x < zone/3-.02:
        zone -= 1
    return zone


class Clock:
    # Milliseconds. Adjacent timestamps may carry opposite one-tick errors.
    tolerance = 2 * .125

    def __init__(self):
        self.period, self.last, self.candidate = 400, None, None

    def missing(self, now):
        return self.last is not None and now-self.last > 1.5*self.period

    def edge(self, now):
        if self.last is None:
            self.last = now
            return
        dt = now-self.last
        if dt < 300-self.tolerance:
            return
        self.last = now
        if dt > 750+self.tolerance:
            self.candidate = None
            return
        if self.candidate and abs(dt-self.candidate) <= .04*self.candidate:
            # Preserve both raw intervals until averaging to avoid one-sided bias.
            target = (dt+self.candidate)/2
            if target <= 300+self.tolerance:
                target = 300
            elif target >= 750-self.tolerance:
                target = 750
            alpha = .125 if abs(target-self.period) < .05*self.period else 1
            self.period = bound(self.period + alpha*(target-self.period),300,750)
        self.candidate = dt

    def times(self):
        return [self.period*i/4 for i in (1,2,3)]


def crossfade(u):
    t = (1-cos(pi*bound(u)))/2
    return 1-t,t


def feedback(room):
    return [10**(-3*n/(FS*room)) for n in LENGTHS]


def residual(drive, fb=.32, room=.9, delay=9375):
    """Two unequal 32-step calibration loads. Monitor clamps separately from the null."""
    g = feedback(room)
    poles = [1-exp(-2*pi*f/FS) for f in (25,160)]
    hits = [0,0]

    def limit(x,i):
        if abs(x)>1:
            hits[i]+=1
        return bound(x,-1,1)

    def trial(which):
        history = [0.]*32768
        lines = [[0.]*n for n in LENGTHS]
        v = [0.]*4
        low = band = 0.

        def lag(x):
            y = history[(t-delay)%32768]
            history[t%32768] = limit((1-fb)*x+fb*y,which)
            return y

        def room4(x):
            a,b,c,d = y = [z[t%len(z)] for z in lines]
            for i,h in enumerate((a+b+c+d,a-b+c-d,a+b-c-d,a-b-c+d)):
                v[i] = .35*v[i]+.325*h
                lines[i][t%len(lines[i])] = limit(.5*x+g[i]*v[i],which)
            return sum(y)/4

        first, last = (lag,room4) if not which else (room4,lag)
        for t in range(2*FS):
            x = .92 if t<32 else .31 if 5183<=t<5215 else 0.
            z = first(x)
            w = last(tanh(drive*z)/tanh(drive) if drive else z)
            low += poles[0]*(w-low)
            band += poles[1]*(w-low-band)
            yield band

    a,b = list(trial(0)),list(trial(1))
    energy = sum(x*x for x in a)
    scale = sum(x*y for x,y in zip(a,b))/sum(y*y for y in b)
    diff = sqrt(sum((x-scale*y)**2 for x,y in zip(a,b))/energy)
    return scale,diff,hits


def footprint(lo,hi,k):
    """Index set for the proposed 32-tap interpolator, repeating the endpoint at either edge."""
    if not 0 <= lo <= k < hi:
        raise ValueError("address outside slice")
    return [int(bound(k+j,lo,hi-1)) for j in range(-15,17)]


def kernel(phase):
    from math import sin
    # Blackman-windowed fractional delay with a .36 cycle/word low-pass.
    h = []
    for j in range(-15,17):
        x = j-phase
        w = .42+.5*cos(pi*x/16)+.08*cos(2*pi*x/16)
        h.append(w*(sin(.72*pi*x)/(pi*x) if x else .72))
    return [v/sum(h) for v in h]


BLOCK_S = 16/FS
FADE_BLOCKS = ceil(.012/BLOCK_S)
SETTLE_BLOCKS = ceil(.006/BLOCK_S)


def transition(press=False):
    """Block work ledger. Only Press has the analog LOSS path."""
    plateau = [("settle",0)]*SETTLE_BLOCKS if press else []
    return ([("down",0)]*FADE_BLOCKS + plateau +
            [("clear",256)]*256 + [("up",0)]*FADE_BLOCKS)


def press_witness(ret, dry, m, tau=.00047):
    """Constant insert after DAC, initially unducked. Report SUM terms at block entry."""
    first = vc = 0.
    h = BLOCK_S/tau
    decay = exp(-h)
    step = 0
    for stage,_ in transition(press=True):
        yield stage, vc, (1-m)*dry, m*ret*10**(-vc/.66)
        if stage in ("down","up"):
            step += 1
            falling, rising = crossfade(step/FADE_BLOCKS)
            drive = 3.1*(rising if stage == "down" else falling)
        else:
            step = 0
            drive = 3.1
        # Exact equal-pole response for a held command over one block.
        vc = drive + (vc-drive+h*(first-drive))*decay
        first = drive + (first-drive)*decay


ADC_MHZ = 12*100/(5*5)
CONVERSION_US = 96/ADC_MHZ
RECOVERY_US = 16


def scan_us(direct, switched):
    """Two conversions per signal. The idle interval starts after the discard."""
    return (direct+switched)*(2*CONVERSION_US+RECOVERY_US) + switched*(2+80)


def memory_codes(gap_us, r_kohm, c_nf, step_v=2.5, sample_pf=1):
    """One adverse charge transfer. No claim about subsequent SAR switching."""
    kick_codes = 4096*step_v/3.208 * sample_pf/(1000*c_nf)
    return kick_codes*exp(-gap_us/(r_kohm*c_nf))
