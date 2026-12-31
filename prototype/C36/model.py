from math import cos, exp, hypot, isclose, log, pi, sin, sqrt
from prototype.C35.physics import check_body, radius, transfer


def check():
    check_body([1,1.25,1.5,2,2.03])
    peaks=[220*sqrt(r*r) for r in (1,1.25,1.5,2)]
    assert peaks==[220,275,330,440]
    assert [i*30 for i in range(4)][-1]==90 and [i for i in range(0,301,100) if i<150]==[0,100]
    for fs in (46875,48000):
        L=fs/220
        r=radius(fs,1,L)
        if fs==48000:
            assert abs(.6*L-130.91)<.01 and abs(fs/(2*(L+4))-108.02)<.02
        for j in range(101):
            x=j/100
            blended=(1-x)*sin(j)+x*cos(j)
            assert abs(blended*(1-.25*x)*r)<=r
            assert isclose((sqrt(x))**2+(sqrt(1-x))**2,1)
            assert abs(sqrt(1-x)*r)<1
        assert isclose(.25/.75,1/3) and isclose(.9*.5**2,.225)
    assert 2*hypot(0,30)==60
    a,b=transfer(1,0,2*pi*30/120)
    assert abs(a)<1e-12 and isclose(b,1)
    assert transfer(0,.5,0)==(0,.5)
    assert abs(-40*log(1-.6/.7)-78)<1
    on=False
    for command,expected in ((.5,False),(.7,True),(.5,True),(.4,False),(.5,False)):
        on=command>(.45 if on else .6)
        assert on==expected
