"""Finite arithmetic, no sound or device interface."""
from math import cos, exp, pi, sin
from .checks import FS, clip, controls, records, reject, track, unit


def responses(count, g, skip=0., fill=0., late=False, reset=None):
    if not 0 <= g <= .70:
        raise ValueError("unsafe feedback")
    a,b=1.,0.
    for i in range(count):
        if i==reset:
            a=b=0.
        yield (a+(1-skip*(1-fill))*b, b, 25 if late and b else 0)
        a,b=g*b,g*a


def side(turn, cut=False):
    angle=pi/2*max(0,min(1,turn))
    lines=[1.,0.,0.]
    trace=[]
    for t in (.2,.2,.2,.25,.25,.25):
        a,b,c=lines
        trace.append((t,a+b+(not cut)*c*cos(angle),(not cut)*c*sin(angle),c>.02))
        lines=[.5*c,.5*a,.5*b]
    return trace


def brake(depth, drag, slip=False):
    target=round(.08*FS)
    gap=target
    slow=min(.75,max(0,depth))
    rate=1
    low=target
    for i in range(4000):
        want=1-slow if i<1000 else 1 if slip else 1.25 if gap<target else 1
        rate+=max(-1/drag,min(1/drag,want-rate))
        # Look ahead one slew interval. A hard guard is independent of prediction.
        coast=min(1,rate+max(0,gap-64)/(FS/1000*drag))
        gap+=max(64-gap,min(target-gap,(rate-coast)*FS/1000))
        low=min(low,gap)
        assert 64<=gap<=target<32000-64
    return low,gap


def permission(t,width,shift,edge,invert):
    pos=min(t-shift,shift+width-t)
    hole=(1-cos(pi*max(0,min(1,pos/min(edge,width/2)))))/2
    return hole if invert else 1-hole


def expiry(life,cv,time):
    return max(1,min(6,life+round(cv)))*time+80


def interval_boundaries():
    # Independent oracle in microseconds, with both sides of each tolerance.
    assert track([0,.5,1.01]) == .505
    assert track([0,.750001,1.490001]) == .4
    assert track([0,.75,1.485]) == .7425
    assert track([0,.300,.606]) == .303
    assert track([0,.299999,.300,.600]) == .300
    # An overlong interval breaks the pending pair without erasing prior lock.
    assert track([0,.5,1.,1.750001,2.49]) == .5
    assert track([0,.5,1.,1.750001,2.49,3.23]) == .7399995
    for first in (300000,300001,400000,500000,749999,750000,750001):
        low = max(300000,(98*first+99)//100)
        high = min(750000,102*first//100)
        for limit in (low,high):
            for second in range(limit-1,limit+2):
                expected = (first+second)/2000000 if first<=750000 and low<=second<=high else .4
                actual = track([0,first/1000000,(first+second)/1000000])
                assert actual==expected, (first,second,actual,expected)


def numeric():
    interval_boundaries()
    burst=controls()
    assert [i+1 for i,(_,l,r,_) in enumerate(side(1)) if r>l]==[3,6]
    assert side(0)[2][3] and side(0)[2][2]==0
    assert side(1,True)[2][2]==0 and side(1,True)[3][1]==.125
    assert abs(track([0,.4,.8,1.3,1.8])-.5)<1e-8
    assert brake(0,5)==(3750,3750)
    assert brake(.75,80)[1]==3750 and brake(.75,80,True)[1]<3750
    assert brake(.2,80)[0]>brake(.75,80)[0]
    assert brake(.75,5)[0]<brake(.75,80)[0]
    r=list(responses(3,.5,1))
    assert r==[(1.,0.,0),(0.,.5,0),(.25,0.,0)]
    assert list(responses(3,.5,1,reset=1))[2][0]==0
    assert list(responses(3,.5,1,.5,True))[1]==(.25,.5,25)
    reject(responses_list,.71)
    for gain in (0,.5,.7):
        for v in burst:
            assert all(abs(w*v)<=abs(v) for w,_,_ in responses(64,gain,1))
    assert unit([v*.25 for v in burst])==unit(burst)
    # Prior history passes even through a complete write hole.
    assert permission(30,60,0,2,False)*.6+.5*.4==.2
    assert permission(30,60,100,2,False)==1 and permission(130,60,100,2,False)==0
    assert 0<permission(10,60,0,40,True)<1
    assert permission(90,60,0,2,True)==0
    assert expiry(3,0,120)==440 and expiry(3,5,120)==800 and expiry(3,-5,120)==200
    for cutoff in [1000,6500,12000]:
        a=exp(-2*pi*cutoff/FS)
        def response(f):
            return (1-a)/abs(1-a*complex(cos(2*pi*f/FS),sin(2*pi*f/FS)))
        ratio=response(10000)/response(100)
        assert 0 < ratio**6 < ratio**3 < ratio < 1
    for tail in (True,False):
        expiry_ms=expiry(3,0,120)
        earliest=expiry_ms if tail else 100+40
        assert (earliest==440)==tail
        events=[0,100,200,450]
        accepted=[t for t in events if t>=earliest]
        assert accepted[0]==(450 if tail else 200)
        def train(t):
            return sum(.7**n * (1 if t-n*120<75 else (1+cos(pi*(t-n*120-75)/5))/2)
                       for n in range(1,4) if 0<=t-n*120<80)
        assert train(439)>0 and max(train(t) for t in range(440,1000))==0
    print("P203 at 150 BPM, ½ beat, 200/400/600 ms",r)


def responses_list(g):
    return list(responses(1,g))


if __name__=="__main__":
    numeric()
    records(__file__)
