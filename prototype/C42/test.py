"""Energy, arrival and lookahead calculations. Times in milliseconds."""
from math import cos, exp, pi, sqrt
from itertools import product
from prototype.C41.checks import controls, records, quarter, reject, unit


def exchange(x,y,c,a,b):
    if not (0<=c<=.5 and 0<=a<=.8 and 0<=b<=.85):
        raise ValueError("non-contractive room")
    return a*((1-c)*x+c*y),b*(c*x+(1-c)*y)


def splice(last,advance,t,width):
    phase=max(0,min(1,.5+(t-last*(1.25-.6*advance))/width))
    return (1-cos(pi*phase))/2


def roof(size,lift,offset):
    floor=10+20*size
    return floor, floor+8+72*lift+offset,floor+11+72*lift-offset


def prefix(wait,rise,armed,reset,wet):
    if rise>wait-20:
        raise ValueError("future read")
    return wait-rise if armed and not reset else None,wait,wet


def numeric():
    bursts=controls()
    for c,a,b,x in product((0,.25,.5),(0,.3,.8),(0,.7,.85),bursts):
        y=-.5*x
        r=exchange(x,y,c,a,b)
        assert sum(t*t for t in r)<=.85**2*(x*x+y*y)+1e-10
    reject(exchange,1,1,.6,.8,.85)
    assert exchange(1,0,0,.3,.7)[1]==0 and exchange(1,0,.5,.3,.7)[1]==.35
    locked=max(.1,.5*.6)
    assert exchange(1,0,locked,.3,.7)[1] > exchange(1,0,.10,.3,.7)[1] > 0
    for bpm in [80,120,150,200]:
        for base in (quarter(bpm)*1000,100):
            last=.175*base
            for w in (1,5,8):
                assert splice(last,0,last,w)==0 and splice(last,1,last,w)==1
                for t in range(201):
                    q=splice(last,.5,t,w)
                    assert abs((1-q)*.63+q*.63-.63)<1e-12
            assert splice(last,.5,.95*last+1,8)<splice(last,.5,.95*last+1,1)
    lifts=[roof(.5,x,0) for x in (0,.5,1)]
    assert lifts==[(20,28,31),(20,64,67),(20,100,103)]
    assert all(min(roof(0,0,k)[1:])>10 for k in (-3,3))
    assert sum(roof(.5,.5,-3)[1:])==sum(roof(.5,.5,3)[1:])
    assert all(abs(a-b)<1e-10 for a,b in zip(unit(bursts),unit([v*.4 for v in bursts])))
    assert prefix(200,80,True,False,1)==(120,200,1)
    assert prefix(200,80,False,False,1)==prefix(200,80,True,True,1)==(None,200,1)
    assert prefix(200,80,True,False,0)==(120,200,0)
    reject(prefix,100,81,True,False,1)
    for air in (20,70,120):
        assert abs(exp(-air/air)-1/exp(1))<1e-10
        assert .8**4>(.6*.8)**4
        assert exp(-100/air)<.5
    for hz in (40,4000):
        high=hz/sqrt(800**2+hz**2)
        assert (high>.1)==(hz==4000)
        for por in (0,.5,1):
            assert abs(high*por+high*(1-por)-high)<1e-12
    print("P208 floor and ceiling ms",lifts)


if __name__=="__main__":
    numeric()
    records(__file__)
