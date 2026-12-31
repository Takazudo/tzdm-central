from cmath import rect
from math import pi, exp, isclose
from prototype.C35.physics import check_body, radius, transfer


def bounces(e,stride,catch=float("inf")):
    if not .05<=e<=.8: raise ValueError("restitution")
    t,v,j=0,1,0
    result=[]
    while v>=.01 and t<catch:
        result.append((round(t,6),j%3))
        v*=e
        j+=stride
        t+=200*v
    return result


def shake(n,seed):
    if not 1<=n<=8: raise ValueError("bead count")
    hits=[]
    for k in range(4):
        for j in range(n):
            seed=(17*seed+43)%256
            hits.append(8*k+j+seed/512)
    return hits


def latch(state, hit=0, free=False, force=False, clear=False, bleed=0):
    a,b,held,armed=state
    if clear:
        return 0j,0j,None,True
    if free and held is not None:
        a,b=transfer(held,b,pi/4)
        held,armed=None,False
    if held is None:
        a+=1j*hit
        a/=max(1,abs(a))
        if not free and (force or armed and abs(a.real)>=.6):
            held,a,armed=a.real,0j,False
        elif abs(a.real)<.6 and not free:
            armed=True
    else:
        held*=exp(-bleed/48000)
    return (a*rect(radius(48000,2),2*pi*220/48000),
            b*rect(radius(48000,2),2*pi*352/48000),held,armed)


def energy(state):
    a,b,h,_=state
    return abs(a)**2+abs(b)**2+(h or 0)**2


def paper(x,state,clamp=False,gap=.5,k=.4):
    """One half frame. State holds the peak since separation and a clamp veto."""
    peak,blocked=state
    if not (-1<=x<=1 and 0<=gap<=1 and .1<=k<=.6 and 0<=peak<=1):
        raise ValueError("unsafe sheet contact")
    d=max(0,x-gap)
    if not d:
        return (0,False),0
    blocked=blocked or clamp
    return (max(d,peak),blocked),0 if blocked else k*max(0,d-peak)


def check_paper():
    from math import sin
    # Externally imposed displacement separates constitutive response from
    # the feedback of a moving sheet on the crest actually achieved.
    for rate in (93750,96000,192000):
        for amp,gap,k,target in ((.4,.5,.4,0),(.8,.5,.4,.12),(.4,.2,.4,.08),(.8,.5,.6,.18)):
            state=(0,False)
            angles=[0.,0.]
            cycles=[0,0]
            for j in range(2*rate//220):
                phase=j*220/rate
                n=int(phase)
                x=amp*sin(2*pi*phase)
                state,angle=paper(x,state,gap=gap,k=k)
                angles[n]+=angle
                cycles[n]+=angle>0
                if phase%1>.26:
                    assert not angle
            for total,steps in zip(angles,cycles):
                assert abs(total-target)<.0001 and (steps>1 if target else steps==0)
        # Release both while compression is still increasing and after the crest.
        for release in (.17,.30):
            state=(0,False)
            total=0
            for j in range(2*rate//220):
                phase=j*220/rate
                x=.8*sin(2*pi*phase)
                state,angle=paper(x,state,phase<release,k=.6)
                if phase<1:
                    assert angle==0
                total+=angle
            assert abs(total-.18)<.0001
    state=(0,False)
    for x,expected in ((.8,.12),(.8,0),(.7,0),(.75,0),(.9,.04),(.5,0),(.8,.12)):
        state,angle=paper(x,state)
        assert isclose(angle,expected)
    # Free coupled motion, including a second strike, clamp and separation.
    a=b=0j
    state=(0,False)
    for j in range(12000):
        if j in (80,4800):
            a-=.9j
            scale=max(1,(abs(a)**2+abs(b)**2)**.5)
            a,b=a/scale,b/scale
        old=abs(a)**2+abs(b)**2
        clamp=970<=j<1010
        state,angle=paper(a.real,state,clamp)
        a,b=transfer(a,0j if clamp else b,angle)
        a*=rect(radius(96000,1),2*pi*220/96000)
        b*=rect(radius(96000,.25),2*pi*660/96000)
        assert abs(a)**2+abs(b)**2<=old+1e-14
        if clamp or j<80:
            assert b==0
    for x,gap,k in ((float("nan"),.5,.4),(.8,-.5,.4),(.8,.5,1.1)):
        try:
            paper(x,(0,False),gap=gap,k=k)
        except ValueError:
            continue
        raise AssertionError("unsafe contact escaped")


def check():
    check_body([1,1.4,1.8,1.013,1.91,4,1.6])
    assert len(bounces(.5,1))==7 and bounces(.5,2)[:3]==[(0,0),(100,2),(150,1)]
    assert bounces(.4,1,90)==[(0,0),(80,1)] and len(bounces(.8,2))<=21
    for rate,threshold,duration,count in ((0,.125,1,0),(1,.125,1,8),(2,.125,1,16),(1,.2,.35,1)):
        assert int(rate*duration/threshold)==count
    assert len(shake(4,1))==16 and len(shake(8,1))==32
    assert shake(8,42)==shake(8,42)!=shake(8,43)
    check_paper()
    # LATCH at displacement .4 must discard velocity. HOLD also rejects new hits.
    stored=latch((.4+.6j,0j,None,True),force=True)
    assert stored==(0j,0j,.4,False) and latch(stored,hit=1)==stored
    released=latch(stored,free=True)
    assert isclose(energy(released),.16*radius(48000,2)**2)
    assert latch(released,free=True)[:3]==latch(released)[:3]
    both=latch(stored,hit=.5,free=True,force=True)
    assert both[2] is None and isclose(energy(both),.41*radius(48000,2)**2)
    assert latch(stored,free=True,hit=1,clear=True)==(0j,0j,None,True)
    for _ in range(24000):
        stored=latch(stored,bleed=2)
    assert isclose(stored[2]/.4,.36788,abs_tol=.00001)
    state=latch((0j,0j,None,True),hit=.9)
    for j in range(4800):
        old=energy(state)
        state=latch(state,free=j==120)
        assert energy(state)<=old+1e-14
        if j==119: assert abs(state[2])>=.6
        if j==120: assert state[2] is None and abs(state[1])>0
    for f,arg in ((shake,9),(bounces,1)):
        try:f(arg,1)
        except ValueError:continue
        raise AssertionError("unsafe event bound")
