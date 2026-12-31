from cmath import rect
from math import cos,exp,isclose,pi,sin,sqrt
from prototype.C35.physics import check_body, radius, transfer


def check():
    check_body([1,1.1,2,2.5,3,4.12])
    for fs in (46875,48000):
        for f in (55,220,1100):
            T=fs/f
            last=(float("inf"),0)
            for j in range(301):
                x=.55+j/1000
                L,S=x*T,T-x*T
                assert abs(L+S-T)<1e-9 and min(L,S)>6.39
                pitches=(fs/L,fs/S)
                assert pitches[0]<last[0] and pitches[1]>last[1]
                last=pitches
                assert isclose(radius(fs,2,L)*radius(fs,2,S),radius(fs,2,T))
    for level,gap,lift in ((.4,.5,False),(.8,.5,False),(.4,.2,False),(.8,.5,True)):
        a,b=complex(level),0j
        for j in range(512):
            excess=0 if lift else max(0,a.real-gap)
            old=abs(a)**2+abs(b)**2
            before=b
            a,b=transfer(a,b,.15*excess,sqrt(1-.05*excess)*radius(96000,1))
            if j==0:
                assert (b!=before)==(level>gap and not lift)
            a*=rect(1,2*pi*220*(1.5 if excess else 1)/96000)
            b*=rect(1,2*pi*660/96000)
            assert abs(a)**2+abs(b)**2<=old+1e-14
    assert isclose(exp(-10*.1),.368,abs_tol=.001)
    assert max(0,.4-.5)==0 and .4>.5-.3 and isclose(1-.05*(.8-.5),.985)
    for n in range(1,5):
        for B in (0,.002,.004):
            mode=110*n*sqrt((1+B*n*n)/(1+B))
            if n==1: assert mode==110
            if n==4 and B==.004: assert abs(mode-452.96)<.2
        if n%2==0: assert abs(sin(pi*n/2))<1e-12
    assert [j for j in range(1,7) if j%2 and (j-1)*50>75]==[3,5]
    assert list(range(0,151,30))[-1]==150
    assert [6-j for j in range(6) if j*50<110]==[6,5,4]
    a,b=1+0j,0j
    for j in range(9600):
        e=max(0,a.real-.5)
        f=220/(1-.25*e**2)
        old=abs(a)**2+abs(b)**2
        angle=pi*f/48000
        a,b=transfer(a*rect(1,angle),b*rect(1,2*pi*550/96000),.15*e,sqrt(1-.05*e)*radius(96000,1))
        assert abs(a)**2+abs(b)**2<=old+1e-14
    assert isclose(1-.2*.4**2,.968) and isclose(1-.25*.4**2,.96)
    assert isclose(.1*(.45-.25),.02)
