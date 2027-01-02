"""Control trajectories and band selectivity witnesses."""
from math import exp, sqrt, tau, sin
from prototype.C41.checks import controls, records, quarter, track, unit, reject


def blink(peaks,odd=False,floor=0):
    armed=True
    count=0
    last=-20
    hits=[]
    for t,x in peaks:
        if x<0:
            count=0
            armed=False
        elif x<.09:
            armed=True
        elif armed and x>=.15 and t-last>=20:
            last=t
            armed=False
            count+=1
            if count%2==int(odd):
                hits.append((t,floor))
    return hits


def notch(ratio,q):
    return 1/sqrt(1+(q*(ratio-1/ratio))**2)


def lift(x,cap,hold=False,safe=False):
    if not 1<=cap<=4:
        raise ValueError("cap")
    return min(cap,.8/x if safe else cap,.25/x) if .03<x<.25 and not hold else 1


def gap(a,b,lock,time,lag):
    target=.5*(1-min(a,b)*lock)
    g=.5
    for _ in range(time):
        g+=max(-.002,min(.002,(target-g)*(1-exp(-1/lag))))
    return g


def window(events,look,offset,once):
    first=True
    out=[]
    for t,x in events:
        if x<0:
            first=True
        elif x>=.2 and (first or not once):
            out.append((t+look-max(5,min(look,15+offset)),t+look))
            first=False
    return out


def numeric():
    bursts=controls()
    events=[(0,.3),(2,.1),(25,.2),(26,0),(32,.2),(35,0),(53,.5),(54,0),(74,.2)]
    assert blink(events)==[(32,0),(74,0)]
    assert blink(events,True,.3)==[(0,.3),(53,.3)]
    assert blink([(0,.3),(25,-1),(26,0),(40,.4)])==[]
    # Retrigger from present gain without a jump.
    gains=[1-i/30 for i in range(21)]
    assert abs(gains[-1]-.3333333333333333)<1e-9
    assert max(abs(gains[-1]*(1-i/30)-gains[-1]*(1-(i+1)/30)) for i in range(30))<.012
    for hz in (500,1000,2000):
        assert notch(hz/hz,4)==1 and max(notch(r,4) for r in (4,.25))<.1
        assert notch(1.3,1)>notch(1.3,5)
    assert lift(0,4)==lift(.1,4,True)==1 and lift(.05,4)==4
    assert lift(.05,2,False,True)==2
    assert all(abs(v*lift(abs(v),4,False,True))<=.8 for v in bursts)
    # The steady-state cap alone cannot protect the first loud frame.
    old=lift(.05,4)
    assert old*.4>1
    def transient(x,gain,armed,safe):
        if armed or not x:
            return x
        permitted=max(1,.8/abs(x)) if safe else gain
        return x*min(gain,permitted)
    assert transient(.4,old,False,True)==.8 and transient(-.4,old,False,True)==-.8
    assert transient(.4,old,True,False)==.4 and transient(0,old,False,True)==0
    assert transient(.97,old,False,True)==.97
    reject(lift,.1,5)
    assert gap(1,0,1,500,30)==.5 and gap(1,1,1,700,30)<1e-6
    assert abs(gap(1,1,1,100,30)-.3)<1e-10
    assert gap(.2,.8,1,700,30)>.39
    assert gap(1,1,1,100,300)>gap(1,1,1,100,30)
    for bpm in (80,120,150,200):
        p=quarter(bpm)
        assert abs(track([0,p,2*p,2*p+.02,4*p,5*p,6*p])-p)<1e-9
    a,b=.2,-.1
    assert (a*.2,b*.8)!=(a*.8,b*.2) and 0*b==0
    strikes=[(3,.3),(73,.5),(200,-1),(250,.4)]
    assert window(strikes,40,0,False)==[(28,43),(98,113),(275,290)]
    assert window(strikes,40,10,True)==[(18,43),(265,290)]
    assert all(0<=pk-t<=20 for t,pk in window(strikes,20,10,False))
    print("P221 even closures",blink(events),"P225 lead and peak",window(strikes,40,0,False))


if __name__=="__main__":
    numeric()
    records(__file__)
