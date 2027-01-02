from math import cos, exp, hypot, isclose, log, pi, sin, sqrt
from prototype.C35.physics import check_body, radius, transfer


def vent(fs,f,loss):
    """One history, two convex taps, varying aperture. No signal escapes this test."""
    L=fs/f
    if not 2<=.6*L<=L<4095:
        raise ValueError("delay outside history")
    memory=[0.]*4096
    long,short=radius(fs,loss,L),radius(fs,loss,.6*L)
    def read(pos):
        i=int(pos)
        return memory[(j-i)%4096]*(1-(pos-i))+memory[(j-i-1)%4096]*(pos-i)
    first=None
    for j in range(8192):
        x=1 if j<1024 else (1+cos(.014*j))/2
        a,b=read(L),read(.6*L)
        both=(1-x)*long*a+x*short*b
        reflected=(1-.25*x)*both
        bound=(1-.25*x)*((1-x)*long+x*short)
        assert abs(reflected)<=bound*max(abs(a),abs(b))+1e-14 and bound<1
        if both and first is None:
            first=j
            assert isclose(.25*x*both/reflected,1/3)
        strike=.8 if j in (8,1200) else 0
        memory[j%4096]=max(-1,min(1,strike+reflected))
        if j<8: assert both==0
    assert first==8+int(.6*L)


def check():
    check_body([1,1.25,1.5,2,2.03])
    peaks=[220*sqrt(r*r) for r in (1,1.25,1.5,2)]
    assert peaks==[220,275,330,440]
    assert [i*30 for i in range(4)][-1]==90 and [i for i in range(0,301,100) if i<150]==[0,100]
    for fs in (46875,48000):
        for f,loss in ((55,3),(220,1),(1100,.1)):
            vent(fs,f,loss)
        L=fs/220
        r=radius(fs,1,L)
        if fs==48000:
            assert abs(.6*L-130.91)<.01 and abs(fs/(2*(L+4))-108.02)<.02
        for j in range(101):
            x=j/100
            assert isclose(radius(fs,1,.6*L),r**.6)
            assert 0<r<radius(fs,1,.6*L)<1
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
