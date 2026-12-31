from cmath import rect
from math import cos, exp, pi, sin, isclose
from .physics import check_body


def pair(d,t):
    a,b = [rect(1,2*pi*(440+sign*d/2)*t) for sign in (-1,1)]
    return (a+b)/2,a


def sand(m,x,w=0,wash=False):
    return 0 if wash else 6*sum(sin(m*pi*p)**2 for p in (x,min(1,x+w)))


def check():
    check_body([1,1.59,2.14,2.76,1.46,3.1,.94,1.06])
    assert abs(pair(4,.125)[0])<1e-12 and isclose(abs(pair(4,.25)[0]),1)
    assert isclose(abs(pair(10,.1)[0]),1) and abs(pair(10,1/435)[1]-1)<1e-12
    assert [max(0,1-t/.020) for t in (.01,.021)]==[.5,0]
    assert [round(exp(-.25*sand(i,.5)),3) for i in (1,2,3)]==[.05,1,.05]
    assert isclose(sand(2,.25,.25),6) and sand(2,.25)==12 and sand(3,.5,wash=True)==0
    cents=lambda h,t,sag=0: 100*h*h*max(10**(-6*t),exp(-t/sag) if sag else 0)
    assert [round(cents(h,0)) for h in (.6,1,.2)]==[36,100,4]
    assert cents(1,.5)<1 and abs(cents(1,.1,.12)-43.46)<.01 and cents(0,.1,.12)==0
    wall=lambda f,t,tau: 330*(1-.2*f+.06*f*(1-exp(-t/tau)))
    assert isclose(wall(.5,.1,.1),303.258,abs_tol=.01)
    assert abs(wall(1,.1,.3)-269.6)<.1 and isclose(330*3.1,1023)
    for j,x in enumerate((-.06,-.02,.02,.06)):
        a=rect(10**(-.15),2*pi*220*.1)+.25
        t60=2 if j%2==0 else .5
        assert abs(abs(a*rect(10**(-.75/t60),2*pi*220*(1+x)*.25))/abs(a)-10**(-(7.5,30)[j%2]/20))<1e-12
    assert [round(220*(1+x),1) for x in (-.06,.02)]==[206.8,224.4]
    assert [round((1+cos(pi/2-j*pi/2))/2,5) if j%2==0 else 0 for j in range(4)]==[.5,0,.5,0]
