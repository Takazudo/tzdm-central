"""Numerical control traces. No electrical test or real-time implementation."""
from collections import Counter, deque
import numpy as np


def row(bits,rule=90,wrap=False,reset=False):
    assert 0<=rule<=255 and 3<=len(bits)<=12
    if reset:
        return "0"*len(bits),False,False
    ext = (bits[-1] if wrap else "0")+bits+(bits[0] if wrap else "0")
    new = "".join(str((rule>>int(ext[j:j+3],2))&1) for j in range(len(bits)))
    births = sum((a,b)==("0","1") for a,b in zip(bits,new))
    return new,births==1,new[::len(bits)-1]!=bits[::len(bits)-1]


def ledger(pairs,capacity,hold=False,reset=False):
    assert 1<=capacity<=64
    counts = Counter()
    history = deque()
    for pair in pairs:
        if hold:
            continue
        if len(history)==capacity:
            counts[history.popleft()]-=1
        history.append(pair)
        counts[pair]+=1
        assert max(counts.values())<=64 and counts.total()==len(history)
    return Counter() if reset else counts


def walk(counts,j,seed=1,limit=15):
    choices = sorted((b,n) for (a,b),n in counts.items() if a==j and abs(b-j)<=limit and n)
    if not choices:
        return j
    seed ^= seed<<13 & 0xffffffff
    seed ^= seed>>17
    seed ^= seed<<5 & 0xffffffff
    u = seed/2**32*sum(n for _,n in choices)
    for k,n in choices:
        if u<n:
            return k
        u -= n
    raise AssertionError("out of cumulative range")


def distance(a,b,mirror=False,reset=False):
    if reset or not a or not b:
        return None,False,5.
    prev = list(range(len(b)+1))
    for j,x in enumerate(a,1):
        line = [j]
        for k,y in enumerate(b,1):
            line.append(min(prev[k]+1,line[-1]+1,prev[k-1]+(x!=(-y if mirror else y))))
        prev = line
    d = prev[-1]
    return d,3*d<=max(len(a),len(b)),5*d/max(len(a),len(b))


def phases(link,split=0.,seconds=2,kick=True):
    dt = 16/46875
    theta = np.array([np.pi/2 if kick else 0.,0.,0.,0.])
    base = 2*np.pi*(2+split*(np.arange(4)%2))
    trace = []
    for _ in range(round(seconds/dt)):
        u = np.exp(1j*theta)
        z = u.mean()
        trace.append(abs(z))
        theta += dt*(base+link*(z*u.conj()).imag)
    return np.array(trace),np.floor(theta/(2*np.pi)).astype(int)


def curve(points,q):
    values = dict(points)
    q = np.asarray(q,dtype=float)
    if not values:
        return np.zeros_like(q)
    if len(values)==1:
        return np.full_like(q,next(iter(values.values())))
    xs = sorted(values)
    y = np.array([values[x] for x in xs],float)
    s = np.diff(y)/np.diff(xs)
    m = np.zeros(len(y))
    for j,(a,b) in enumerate(zip(s,s[1:]),1):
        if a*b>0:
            m[j] = 2*a*b/(a+b)
    k = np.clip(np.searchsorted(xs,q)-1,0,len(xs)-2)
    h = np.diff(xs)[k]
    t = np.clip((q-np.array(xs)[k])/h,0,1)
    return ((1-3*t*t+2*t**3)*y[k]+t*(1-t)**2*h*m[k]
            +(3*t*t-2*t**3)*y[k+1]+t*t*(t-1)*h*m[k+1])


def plot():
    lines = []
    for k,color in [(0,"#98582a"),(6,"#006477")]:
        r = phases(k)[0]
        xy = " ".join(f"{60+480*j/(len(r)-1):.2f},{38+720*(1-v):.2f}" for j,v in enumerate(r) if j%25==0 or j==len(r)-1)
        lines.append(f'<polyline fill="none" stroke="{color}" stroke-width="2" points="{xy}"/>')
    return ("""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 260">
<rect width="600" height="260" fill="white"/>
<g font-family="sans-serif" font-size="14">
<text x="60" y="20">P254 · Coherence after a quarter-cycle advance</text>
<path stroke="black" fill="none" d="M60 38V218H540"/>
<text x="15" y="43">1.00</text><text x="15" y="222">0.75</text>
<text x="58" y="240">0</text><text x="274" y="240">1 second</text><text x="525" y="240">2 s</text>
<text fill="#006477" x="390" y="64">LINK 6/s</text>
<text fill="#98582a" x="390" y="174">LINK 0/s</text>
</g>
"""+"\n".join(lines)+"\n</svg>\n").encode()


def run():
    r = "00100"
    assert row(r)==("01010",False,False)
    assert row("01010")==("10001",False,True)
    for _ in range(2):
        assert row("01010",reset=True)==("00000",False,False)
    assert row("00001",wrap=True)[0]=="10010" and row("00001")[0]=="00010"
    pair = [(0,3)]*300
    counts = ledger(pair,64)
    assert counts[(0,3)]==64 and walk(counts,2)==2 and walk(counts,0)==3
    assert not ledger(pair,64,reset=True) and not ledger(pair,64,hold=True)
    assert walk(counts,0,limit=0)==0
    a = [1,0,-1]
    for b in [[1,0,0,-1],[1,-1]]:
        assert distance(a,b)[:2]==(1,True)
    assert distance(a,a,reset=True)==(None,False,5.)
    assert distance(a,a[::-1],True)[0]==0 and distance(a,a[::-1])[0]==2
    ref = phases(0)[0]
    linked = phases(6)[0]
    assert np.ptp(ref)<1e-9 and linked[-1]>.999
    # PULL contributes six per second. Dwell expires immediately on loss.
    assert np.array_equal(phases(min(12,6*5/5))[0],linked)
    dwell = 0
    for ms in [99,0,99,1]:
        dwell = dwell+ms if ms else 0
        assert (dwell>=100)==(ms==1)
    wraps = phases(0,.5,4.001,False)[1]
    assert wraps[3]-wraps[0]==2
    q = np.linspace(0,3,769)
    for points,level in [([],0.), ([(1,3.25)],3.25), ([(2,1),(2,4.75)],4.75)]:
        for grid in (q,q[::-1],[-1,0,2,4],2.,np.array([[0.,1.],[2.,3.]])):
            v=curve(points,grid)
            assert v.shape==np.shape(grid) and np.isfinite(v).all() and np.all(v==level)
        assert np.all(2.5+np.diff(curve(points,q))/2==2.5)
    y = curve([(0,0),(1,1),(1,3),(2,3),(3,1)],q)
    assert np.isfinite(y).all() and y.min()>=0 and y.max()<=3+1e-9
    assert np.max(np.abs(y[256:513]-3))<1e-9 and np.allclose(2.5+np.diff(y[256:513])/2,2.5)
    def read(phase,reset):
        return (0.,False) if reset else ((phase+.25)%1,phase>=.75)
    assert read(.75,False)==(0.,True) and read(.75,True)==read(0,True)==(0.,False)
    assert np.all(np.diff(1-(q/3)**3)<=0)
    rng = np.random.default_rng(255)
    t = np.arange(12)
    for values in [t/3,np.ones(12),np.eye(1,12)[0],np.zeros(12),2+np.sin(t*t),rng.uniform(0,5,12)]:
        y = curve(zip(t,values),np.linspace(0,11,1101))
        for i in range(11):
            lo,hi = sorted(values[i:i+2])
            assert np.all((y[i*100:i*100+101]>=lo-1e-9)&(y[i*100:i*100+101]<=hi+1e-9))
    return [int("10001",2),counts.total(),float(ref[0]),float(linked[-1]),int(wraps[3]-wraps[0])]


def invalid():
    row("10101",256)
