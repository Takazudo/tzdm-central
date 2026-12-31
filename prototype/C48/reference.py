"""Deterministic checks on addresses and synthetic arrays only."""
import numpy as np
from prototype.C47.reference import word


def band(x):
    if not 128<=len(x)<=2048 or not np.isfinite(x).all():
        raise ValueError("grain")
    signs=np.sign(x)
    signs=signs[signs!=0]
    return min(7,8*sum(signs[1:]!=signs[:-1])//(len(x)-1))


def choose(cuts,target,shift=0,invert=False):
    k=min(7,target+shift)
    k=7-k if invert else k
    if not cuts:
        return None,False
    b=min(cuts,key=lambda x:(abs(x-k),x))
    return b,b==k


def readers(mark,count,pull,repel=False):
    """Return wrapped starts, including the one-head centre case."""
    assert 1 <= count <= 6 and 0 <= mark < 32768
    u = np.linspace(-1,1,count) if count>1 else np.zeros(1)
    strength = np.clip(pull,0,1)
    radius = 6825*(1+strength if repel else 1-strength)
    return (mark+np.rint(radius*u).astype(int)) % 32768


def displacement(mark,starts):
    return (starts-mark+16384)%32768-16384


def step(j,quota):
    return ((j+1)*quota)//13-(j*quota)//13


def walk(data,seed,once=False,skip=0,order=.75):
    rows={x:[] for x in data}
    for a,b in zip(data,data[1:]):
        rows[a].append(b)
    def uniform():
        nonlocal seed
        seed=word(seed)
        return seed/2**32
    if not data:
        return []
    seq=[data[0]]
    for _ in range(16):
        if uniform()<skip:
            continue
        successors=rows[seq[-1]]
        if not successors and once:
            break
        if not successors:
            seq.append(data[0])
            continue
        options=successors if uniform()<order else sorted(rows)
        seq.append(options[int(uniform()*len(options))])
    return seq


def cuts(blocks,gap):
    heads=[]
    on=False
    for i,b in enumerate(blocks):
        if b>.02:
            if not on:
                start=i
            on,last=True,i
        elif on and i-last>=gap:
            heads.append((start,last))
            on=False
    if on:
        heads.append((start,last))
    return heads


def paint(t,start,n,edge,src,bleed=0):
    out=t.copy()
    for j in range(n):
        i=(start+j)%len(t)
        a=min(1,j/edge,(n-1-j)/edge)*(1-bleed)
        out[i]+=(src[j]-t[i])*a
    return out


def run():
    x=np.arange(128)
    assert band(np.sin(.2*x))==band(.01*np.sin(.2*x))
    assert band((-1.)**x)==7 and band(x)==0
    assert choose([4,2],3)==(2,False) and choose([],4)==(None,False)
    assert choose([6],7,3)==(6,False) and choose([7],0,invert=True)==(7,True)
    taper=np.sin(.5*np.pi*np.clip(np.minimum(x,127-x)/32,0,1))**2
    assert taper[0]==taper[-1]==0 and taper[32]==1
    mask=[step(j,j//13+5) for j in range(26)]
    assert [sum(mask[:13]),sum(mask[13:])]==[5,6]
    a,b=0,0
    for j in range(10000):
        if step(j,5):
            b=(b-64)%32719
        else:
            a=(a+64)%32749
    count=10000*5//13
    assert (a,b)==((10000-count)*64%32749,-64*count%32719)
    assert (0-1)%32719==32718
    for reset in [True,True]:
        index=0 if reset else 1
        assert index==0 and step(index,5)==0
    u=np.linspace(-1,1,6)
    spread=lambda p:displacement(32767,readers(32767,6,p))
    assert abs(np.std(spread(.75))-.25*np.std(spread(0)))<1
    assert len(spread(1))==6 and not spread(1).any()
    for mark in (0,1,16383,16384,32767):
        assert readers(mark,1,1,True).tolist()==[mark]
        for count in range(2,7):
            for pull in np.linspace(0,1,33):
                starts=readers(mark,count,pull,True)
                assert np.all((0<=starts)&(starts<32768)) and len(set(starts))==count
        base=displacement(mark,readers(mark,6,0,True))
        starts=np.sort(readers(mark,6,1,True))
        gaps=np.diff(np.r_[starts,starts[0]+32768])
        assert sorted(gaps)==[5460]*5+[5468]
        full=displacement(mark,starts)
        assert np.ptp(full)==2*np.ptp(base)==27300
        assert np.allclose(sorted(full),2*np.sort(base),atol=0,rtol=0)
        assert np.all(readers(mark,6,1.5)==mark)
    assert np.allclose((1+u)/2+(1-u)/2,1.)
    assert np.all((1+u*0)/2==(1-u*0)/2)
    assert min(5,5*40000/32768)==5 and min(1,.5+.5)==1
    assert cuts([1]*20,8)==[(0,19)]
    assert cuts([1]+[0]*7+[1],8)==[(0,8)]
    assert cuts([1]+[0]*8+[1],8)==[(0,0),(9,9)]
    path=walk([0,1,0,2,0],7)
    assert path==walk([0,1,0,2,0],7)==walk([0,1,0,2,0],7)
    assert walk([],7)==[] and path!=walk([0,1,0,2,0],7,order=0)
    order_only=walk([0,1,0,2,0],7,order=1)
    assert all((a==0)!=(b==0) for a,b in zip(order_only,order_only[1:]))
    assert walk([0],7,True)==[0] and walk([0,1],7,skip=1)==[0]
    ramp=np.linspace(-1,1,256)
    original=paint(np.zeros(256),224,64,4,ramp)
    second=paint(original,224,64,4,-ramp)
    assert np.array_equal(second[31:225],original[31:225])
    assert second[228]==-original[228] and np.isclose(original[225],ramp[1]/4)
    assert np.array_equal(original,paint(original,0,64,4,ramp,1))
    history=[original.copy(),second]
    assert np.array_equal(history[-2],original)
    phase=0
    for home in (True,True,False):
        wrap=not home and phase+1>=256
        phase=0 if home else (phase+1)%256
        assert not wrap
    # Natural wrap and HOME at the last word have different pulse decisions.
    def lap(phase,home):
        return (0,False) if home else ((phase+1)%256,phase==255)
    assert lap(255,True)==(0,False) and lap(255,False)==(0,True)
    assert np.array_equal(paint(original,224,64,4,-ramp,.5),(original+second)/2)
    for signal in [np.zeros(256),np.ones(256),np.eye(1,256)[0],ramp,np.sin(150*ramp**2),
                   np.random.default_rng(48).normal(size=256),np.sign(ramp)]:
        assert 0<=band(signal)<=7 and np.isfinite(paint(original,251,256,8,signal)).all()
    return [a,b,float(np.std(spread(.75))),float(second[228]),*path[:8]]


def invalid():
    band(np.zeros(2049))
