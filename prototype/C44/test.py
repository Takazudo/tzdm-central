"""Slope, residual, independent bleed and rate-conversion arithmetic."""
from math import copysign,exp,pi,sin,cos,tanh
from cmath import exp as phasor
from prototype.C41.checks import FS,controls,records,unit


def knees(x,stage,bias=0,even=False):
    def transfer(y):
        for j,t in enumerate((.75,.5,.25)):
            y-=copysign(max(0,abs(y)-t)*.5*max(0,min(stage-j,1)),y)
        return y+.15*y*y if even else y
    return transfer(x+bias)-transfer(bias)


def shadow(x,t,soft=0,rect=False):
    if abs(x)<=t:
        return 0.
    z=abs(x)-t
    y=t+z*(1-soft)+soft*z*z/(z+.1)
    delta=copysign(1,x)*(t-abs((y+t)%(4*t)-2*t)-y)
    return abs(delta) if rect else delta


def mark(cells,i,span,wear,wash):
    for j in range(-span,span+1):
        p=(i+j)%len(cells)
        cells[p]=min(.8,cells[p]+(0 if wash else wear))


def sag(l,r,link=True,bias=1,amount=.6):
    env=max(abs(l)*bias,abs(r)) if link else abs(r)
    rail=1-amount*min(1,env)
    return rail*tanh(2*r),5*rail


def image_test():
    # Blackman halfband. Skip the analytically zero even taps except centre.
    h=[(.5 if k==0 else sin(pi*k/2)/(pi*k))*(.42+.5*cos(pi*k/23)+.08*cos(2*pi*k/23))
       for k in range(-23,24)]
    def gain(f):
        return abs(sum(x*phasor(2j*pi*f*i) for i,x in enumerate(h))/sum(h))
    stop=max(gain(.34+i*.001) for i in range(161))
    print("47-tap halfband peak sampled stop",stop)
    assert stop<.001 and gain(.16)>.999


def numeric():
    bursts=controls()
    image_test()
    ramp=[i/100 for i in range(-100,101)]
    for stages in (0,1,2,3):
        trace=[knees(x,stages) for x in ramp]
        slopes=[round((knees(x+.01,stages)-knees(x,stages))*100,5) for x in (.1,.3,.55,.8)]
        assert min(slopes)==.5**stages and abs(sum(trace))<1e-12
        print(stages,slopes)
    assert knees(0,3,.5)==0 and knees(.4,3,.5)!=knees(.4,3)
    assert knees(.4,3,even=True)+knees(-.4,3,even=True)>0
    for x in bursts+ramp:
        low=.4*x
        high=x-low
        for depth in (0,.5,1):
            grit=depth*(tanh(3*high)-high)
            if not depth:
                assert grit==0 and abs(low+high+grit-x)<1e-12
            assert abs((low+grit)-grit-low)<1e-10
    cells=[0.]*512
    mark(cells,0,0,.3,False)
    assert cells[512%512]==.3 and cells[511]==0
    mark(cells,0,8,.2,False)
    assert sum(x>0 for x in cells)==17
    before=cells[:]
    mark(cells,0,8,.2,True)
    assert before==cells
    assert cells[0]*exp(-1/.25)<cells[0]*exp(-1/2)
    assert all(0*(1-x)==0 for x in cells)
    assert all(shadow(x,.5)==0 for x in ramp if abs(x)<=.5)
    assert shadow(.75,.5)==-.5 and shadow(.75,.5,rect=True)==.5
    assert abs(shadow(.75,.5,1))<.5
    assert unit([shadow(x,.5) for x in ramp])!=unit(ramp)
    assert sag(1,0)[0]==0 and sag(1,.1)[0]<sag(0,.1)[0]
    assert sag(1,.1,False)==sag(0,.1,False)
    assert sag(.3,.1,bias=2)[1]<sag(.3,.1)[1]
    assert sag(1,.1)[1]==2 and sag(1,.1,amount=0)[1]==5


if __name__=="__main__":
    numeric()
    records(__file__)
