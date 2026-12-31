"""Synthetic pitch, trajectory, event and phase diagnostics."""
import itertools
import numpy as np


def assignment(src,dst):
    cost=lambda p:sum(abs(f-dst[j]) for f,j in zip(src,p))
    return sorted((cost(p),p) for p in itertools.permutations(range(len(src))))


def curve(e,skew):
    t=np.linspace(0,2*np.pi,257)
    y=(1-min(e,.8))*np.sin(t)
    xy=np.stack([np.cos(t)+.2*np.cos(3*t)+skew*y,y],axis=1)
    xy/=np.linalg.norm(xy,axis=1).max()
    length=np.r_[0,np.cumsum(np.linalg.norm(np.diff(xy,axis=0),axis=1))]
    s=np.linspace(0,length[-1],257)
    return np.stack([np.interp(s,length,a) for a in xy.T],axis=1),s


def advance(n,bits,gray=True):
    if not 2<=bits<=8:
        raise ValueError("counter width")
    q=(n+1)%(1<<bits)
    encode=lambda i:i^(i>>1) if gray else i
    return q,encode(n)^encode(q)


def phase(a,b,w,limit=.1):
    if a is None and b is None:
        return 0.
    z=sum(weight*np.exp(1j*value) for value,weight in [(a,1-w if b is not None else 1),(b,w if a is not None else 1)] if value is not None)
    return float(np.clip(np.angle(z),-limit,limit)) if abs(z)>.05 else 0.


def run():
    src=(0,4,7)
    costs=assignment(src,(7,0,5))
    assert costs[0][0]==1 and dict((p,x) for x,p in costs)[(0,1,2)]==13
    assert assignment((0,0,0),src)[0][1]==(0,1,2)
    assert min(src)==0 and costs[-1][0]>=13
    assert np.all(4+(np.array(src)-4)*(1-1)==4)
    def chord(index,home=False):
        nxt=0 if home else (index+1)%3
        triad=[src,(7,0,5),(9,5,0)][nxt]
        return nxt,110*2**(min(triad)/12)
    assert chord(1,True)==chord(0,True)==(0,110)
    a,s=curve(.6,0)
    assert np.linalg.norm(a[0]-a[-1])<1e-9 and np.ptp(np.diff(s))<1e-9
    speed=np.linalg.norm(np.diff(a,axis=0),axis=1)
    assert min(speed)>0.9*max(speed)
    b,_=curve(1.2,.5)
    assert np.allclose(b,curve(.8,.5)[0])
    area=lambda r:sum(r[:-1,0]*r[1:,1]-r[:-1,1]*r[1:,0])
    assert abs(area(b)+area(b[::-1]))<1e-10
    assert np.linalg.det([[1,.5],[0,1]])==1
    def orbit_tick(p,sync):
        return (0,False) if sync else ((p+1)%256,p==255)
    assert orbit_tick(255,True)==(0,False) and orbit_tick(255,False)==(0,True)
    for bits in range(2,9):
        n=0
        for j in range(1<<bits):
            n,x=advance(n,bits)
            assert x.bit_count()==1 and (n==0)==(j==(1<<bits)-1)
    assert advance(255,8,False)==(0,255)
    counter=7
    for pulse in (False,False,True):
        counter=advance(counter,3)[0] if pulse else counter
        assert counter==(0 if pulse else 7)
    assert phase(0,np.pi,.5)==0 and phase(None,None,.2)==0
    assert phase(None,.3,.0)==.1 and phase(None,.3,.5,0)==0
    # Two periods old is the final valid extrapolation. HOLD must still obey PULL.
    def loop(age,previous,cap,hold=False,reset=False):
        if reset:
            return 0.,0.
        valid=age<=2
        error=.3 if valid else 0.
        target=previous if hold else phase(None,error,.5,cap)
        return np.clip(target,-cap,cap),abs(error)
    assert loop(2,0,.1)==(.1,.3) and loop(2.01,.1,.1)==(0.,0.)
    assert loop(1,.1,0,True)==(0.,.3)
    for _ in range(2):
        assert loop(0,.1,.1,True,True)==(0.,0.)
    t=np.linspace(0,2*np.pi,4097)
    for e in (0,.3,.8):
        for r in range(1,5):
            orbit=lambda u:np.sin(u+e*np.sin(u))
            m=orbit(t*r)
            pair=(m+orbit(t*r+np.pi))/2
            if not e:
                assert max(abs(pair))<1e-12
            for v in (m,pair):
                p=t+min(3,.8/(r*(1+e)))*v
                ratio=np.diff(p)/(t[1]-t[0])
                assert min(ratio)>.14999 and max(ratio)<1.85001 and abs(np.mean(ratio)-1)<1e-9
    for seq in (t,np.zeros_like(t),np.ones_like(t),np.sin(t*t),np.eye(1,len(t))[0],
                np.sign(np.sin(t)),np.random.default_rng(49).normal(size=len(t))):
        vals=[phase(0,x,.5) for x in seq[::32]]
        assert np.isfinite(vals).all() and max(map(abs,vals))<=.1
    return [costs[0][0],float(min(speed)/max(speed)),float(max(ratio)),float(min(ratio))]


def invalid():
    advance(0,9)
