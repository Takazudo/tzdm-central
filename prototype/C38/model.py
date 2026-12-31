from cmath import rect
from math import sin,cos,pi,isclose
from prototype.C35.physics import check_body,transfer,radius


def check():
    check_body([1,2.2,1.5,1.17,3])
    for j in range(101):
        theta=j*pi/50
        z=rect(.75,.123)
        a,b=[(z*rect(1,theta+offset)).real for offset in (0,pi/2)]
        assert isclose(a*a+b*b,abs(z)**2)
        l,r=transfer(.35,-.2,-theta)
        assert isclose(l*l+r*r,.35**2+.2**2)
    assert isclose(a,z.real) and isclose(30*(1-.36),19.2)
    assert sum((2*k)//48000>(2*(k-1))//48000 for k in range(1,48001))==2
    for m in (1,2,3):
        a,b=[sin(m*pi*x) for x in (.25,.75)]
        assert abs(.45*(a-b)-(0 if m%2 else .9))<1e-12
        assert isclose(.45*(a-1.1*a),-.045*a)
        assert isclose(.45*(a+1.1*a),.945*a)
    line=[0.]*192
    line.append(-.3*radius(48000,1,192))
    assert not any(line[:192]) and line[192]<0
    for t in (.25,.5,.75):
        def weight(x):
            u=x/t if x<t else (1-x)/(1-t)
            return cos(pi*(.2+.6*u))
        for pos in (t/2,(1+t)/2):
            assert abs(weight(pos))<1e-12 and weight(pos-.01)*weight(pos+.01)<0
