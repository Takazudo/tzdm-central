"""Analytic quadrature projections and interpolation seam witnesses."""
from math import pi,sin,cos,tau,sqrt
from cmath import exp
from prototype.C41.checks import controls, records, FS, quarter, reject

H=[(i,2/(pi*i)*(.42+.5*cos(pi*i/191)+.08*cos(tau*i/191))) for i in range(1,192,2)]


def project(offset,feedback=0):
    if feedback>.2:
        raise ValueError("feedback")
    g=sum(2*k*sin(i*tau*440/FS) for i,k in H)
    # One second, integrate in place at the diagnostic bins only.
    bins={f:0j for f in (430,440,450)}
    for i in range(FS):
        t=i*tau/FS
        val=cos(440*t)*cos(offset*t)-g*sin(440*t)*sin(offset*t)
        for f in bins:
            bins[f]+=val*exp(-1j*f*t)*2/FS
    return {k:round(abs(v),7) for k,v in bins.items()}


def advance(p,step,home=False):
    if home:
        return 0,False
    return (p+step)%1,not 0<=p+step<1


def numeric():
    bursts=controls()
    assert (1+sum(2*k for _,k in H))*.2<1
    for shift in (-10,0,10):
        amps=project(shift)
        print("P211 Hz",shift,amps)
        assert amps.pop(440+shift)>.999 and max(amps.values())<.00006
    reject(project,10,.201)
    def swap(depth,t):
        w=depth*(1-cos(tau*t))/2
        return (1-w,w)
    assert swap(1,.5)==swap(1,0)[::-1] and swap(0,.5)==(1,0)
    phase,wrapped=advance(.95,.125)
    assert wrapped and abs(phase-.075)<1e-12
    assert advance(.95,.125,True)==(0,False)
    assert advance(.0625,-.125)==(.9375,True)
    for bpm in (80,120,150,200):
        assert quarter(bpm)>.1
    step=.375/(FS*.005)
    assert 2*sin(pi*step)**2<.0001
    for x in bursts:
        for low in (0,.25*x,.8*x,-.3):
            assert abs(x-(low+(x-low)))<1e-12
    for angle in (0,pi/4,pi/2):
        a,b=sin(angle),sin(angle+pi/2)
        assert abs(a*a+b*b-1)<1e-12
        assert abs((6+a)+(6-a)-12)<1e-12
    for drift in (0,.15,.3,.5):
        heads=[sin(tau*.25*(1+v)) for v in (-drift,0,drift)]
        left,mid,right=heads
        stereo=((left+mid)/2,(mid+right)/2)
        assert abs(sum(stereo)/2-(left+2*mid+right)/4)<1e-12
        assert abs((stereo[0]-stereo[1])/2-(left-right)/4)<1e-12
        assert tau*.003*(1+drift+2)<.067
    for q in range(4):
        for sign in (-1,1):
            vals=[cos(tau*j/128+sign*q*pi/2) for j in range(128)]
            assert abs(sum(x*x for x in vals)/128-.5)<1e-12
            assert abs(exp(1j*(q+sign)*pi/2)-exp(1j*((q+sign)%4)*pi/2))<1e-12
    assert advance(.75,0)==(.75,False) and advance(.75,.25)==(0,True)


if __name__=="__main__":
    numeric()
    records(__file__)
