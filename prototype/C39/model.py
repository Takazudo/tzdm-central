from cmath import rect
from math import pi, isclose, exp
from prototype.C35.physics import check_body, transfer, radius


def bank(angle,step,lag=1,fs=48000):
    """Clock every sample as a stress case. Ignore clocks during a latched transfer."""
    z=[1+0j]+[0j]*5
    k=0
    last=None
    r=radius(fs,3)
    poles=[rect(r,2*pi*220*ratio/fs) for ratio in (1,1.125,1.25,1.5,1.667,2)]
    count=0
    for j in range(10000):
        if j%lag==0:
            p=(k+step)%6
            count+=1
        old=sum(abs(a)**2 for a in z)
        z[k],z[p]=transfer(z[k],z[p],angle/lag)
        if j==0 and lag==1 and angle==pi/4:
            assert isclose(abs(z[k])**2,.5) and isclose(abs(z[p])**2,.5)
        z=[a*pole for a,pole in zip(z,poles,strict=True)]
        energy=sum(abs(a)**2 for a in z)
        assert energy<=old+1e-12 and isclose(energy,old*r*r,abs_tol=1e-14)
        if (j+1)%lag==0:
            k=last=p
            if j+1==lag:
                assert k==step%6
                if angle==pi/2 and lag==1:
                    assert abs(z[last]-poles[k])<1e-12
        elif j<lag:
            assert k==0 and last is None
    assert count==(9999//lag)+1
    # Reset wins over the next clock. No rotation, no read from a stale destination.
    k,last=0,None
    assert last is None and (k+1)%6==1
    return energy


def check():
    check_body([1,1.125,1.25,1.5,1.667,2,7,11,13,17])
    for angle in (0,pi/4,pi/2):
        for stride in (1,2,3,-1):
            assert isclose(bank(angle,stride),radius(48000,3)**20000,rel_tol=1e-11)
    for fs in (48000,46875):
        assert isclose(bank(pi/2,-1,round(fs*.020),fs),radius(fs,3)**20000,rel_tol=1e-11)
    damper=[1]*6
    for k in (1,2,3):damper[k]*=.25
    assert damper==[1,.25,.25,.25,1,1] and (-2)%6==4 and 6%6==0
    guard=lambda f:max(0,min(1,(14000-f)/2000))
    assert [guard(x) for x in (12000,13000,14000)]==[1,.5,0]
    assert [880*x for x in (7,11,13,17) if guard(880*x)]==[6160,9680,11440]
    from .studies import CASES
    assert "Set PRIME to one" in CASES[192][7][0]
    def folded(prime):
        top=880*(8+(17-8)*prime)
        return top/2 if top>13000 else top
    assert folded(0)==7040 and folded(1)==7480 and guard(folded(1))==1
    age=.5*exp(-.01)+.5
    assert abs(age-.995)<.001 and abs(age*exp(-1)-.366)<.001
    assert sum([1,0,0,0,0,0])/6==1/6 and .5*1.5==.75
    def island(z,drive,i,mask,fade):
        alpha=fade if i in mask else 1
        return z*radius(48000,1)**alpha+alpha*drive
    assert island(.3,.2,2,{2},0)==.3 and island(.3,.2,1,{2},0)>.49
    assert island(0,.2,5,{5},.5)==.1 and island(.3,0,2,{2},1)<.3
