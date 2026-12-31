"""Deterministic timing, amplitude and address examples. No audio output."""
from itertools import product
from math import cos, sin, pi, exp, isclose, isfinite
from prototype.C41.checks import (
    FS, NS, MIN_QUARTER, MAX_QUARTER, within_two_percent,
    controls, quarter, track, clip, blend, reject, records, unit,
)


def punch(block, incoming, gate, over, reset=False):
    if reset:
        return [0]*len(block),False
    return [blend(x,y,over) if g else x for x,y,g in zip(block,incoming,gate,strict=True)],True


def taper(i,length,seam):
    return .5-.5*cos(pi*min(1,i/seam,(length-1-i)/seam))


def travel(hold,down,up,stop,reverse=False,flutter=0):
    # Integrate positions at millisecond resolution, lengths in seconds.
    speed=1
    lag=peak=0
    parked=False
    for ms in range(hold):
        depth=min(1,(ms+1)/down)*stop
        speed=min(1,1-depth*(1.25 if reverse else 1)+flutter*depth*sin(8*pi*ms/1000))
        lag+=(1-speed)/1000
        if lag>=.94:
            parked=True
            break
    peak=lag
    still=parked or abs(speed)<1e-9
    if parked:
        return peak,10,still
    start=speed
    for ms in range(2500):
        speed=start+(1.5-start)*min(1,(ms+1)/up)
        lag=max(0,lag+(1-speed)/1000)
        peak=max(peak,lag)
        if lag>=.94 or lag<=.005:
            return peak,ms+11,still
    raise AssertionError("reader failed to rejoin")


def band(lo,hi,mid,frequency):
    low,high=sorted(max(50,min(12000,f*2**(mid/5))) for f in (lo,hi))
    def lp(f):
        pole=exp(-2*pi*f/FS)
        return (1-pole)/(1-pole*complex(cos(2*pi*frequency/FS),-sin(2*pi*frequency/FS)))
    return lp(high)-lp(low)


def field(seed,fb,cut=False):
    if not 0<=fb<=.7:
        raise ValueError("diffusion gain")
    return [seed]+[0 if cut else seed*fb**i for i in range(1,32)]


def walk(count,steps,change,stride=1,bounce=False,rst=-1):
    j=0
    for t in range(steps):
        span=2*(count-1) if bounce else count
        lap=j+stride>=span
        j=(j+stride)%span
        if t==rst:
            j,lap=0,False
        if lap:
            count=change
            j%=2*(count-1) if bounce else count
        pos=min(j,2*(count-1)-j) if bounce else j
        assert 0<=pos<count
        yield pos,lap


def capture(edges,period):
    # Keep the four deadlines on the locked grid, but debounce against the
    # most recent accepted edge. An ignored doublet cannot shift either.
    step = round(period * NS)
    if not MIN_QUARTER <= step <= MAX_QUARTER:
        return False
    previous = 0
    deadline = step
    for stamp in edges:
        t = round(stamp * NS)
        if t - previous < MIN_QUARTER:
            continue
        if not within_two_percent(t - deadline, step):
            return False
        if deadline == 4 * step:
            return True
        previous = t
        deadline += step
    return False


def capture_boundaries():
    # Oracle uses integer microseconds and all four required edges. With
    # exactly four inputs a dropped edge necessarily makes the bar incomplete.
    assert capture([.306,.606,.906,1.206],.3)
    assert not capture([.306001,.606001,.906001,1.206001],.3)
    valid = invalid = 0
    for us in (750000,500000,400000,300000):
        radius = us // 50
        offsets = (-radius-1,-radius,-radius+1,0,radius-1,radius,radius+1)
        for shifts in product(offsets, repeat=4):
            times = [i*us+shift for i,shift in enumerate(shifts,1)]
            on_grid = all(-radius<=shift<=radius for shift in shifts)
            spaced = all(t-prev>=300000 for t,prev in zip(times,[0]+times[:-1],strict=True))
            expected = on_grid and spaced
            actual = capture([t/1000000 for t in times], us/1000000)
            assert actual==expected, (us,shifts,expected,actual)
            valid += expected
            invalid += not expected
    assert (valid,invalid)==(1890,7714)
    print("P230 boundary sweep",valid,"accepted,",invalid,"rejected")


def ticket(program,ret,limit=.25,swap=False,trail=False,delay=0,fade=80,clock=True):
    # One scalar per ms, starting on the confirmed downbeat.
    if not 0<=limit<=.25 or not 0<=delay<=125 or not 5<=fade<=200:
        raise ValueError("unsafe insert")
    length=len(program)
    send=[.25*clip(x) for x in program]
    if ret is None:
        ret=[0]*length
    assert len(ret)==length and 1200<=length<=3000
    if (not clock or any(not isfinite(x) or abs(x)>.95 for x in ret)
            or max(map(abs,ret[-10:]))<.005):
        return send,program[:],False
    out=program[:]
    for t in range(delay,length):
        j=t-delay
        r=(j+length//2)%length if swap else j
        a=min(1,j/fade,(length-1-t)/(fade*(1+trail)))
        if swap:
            a=min(a,abs(j-length//2)/5)
        out[t]=blend(program[t],ret[r]*limit,a)
    return send,out,True


def numeric():
    capture_boundaries()
    x=controls()
    assert not capture([.305,.600,.900,1.200],.3)
    assert not capture([.305,.604999,.905,1.205],.3)
    assert capture([.305,.600,.605,.905,1.205],.3)
    assert capture([.300,.600,.900,1.200],.3)
    silence=[0]*len(x)
    first=[3<=i<7 for i in range(len(x))]
    second=[19<=i<26 for i in range(len(x))]
    a,end=punch(silence,x,first,1)
    b,wrapped=punch(a,x,second,.5)
    assert end and wrapped and b[3:7]==a[3:7]==[.3]*4 and b[19:26]==[-.085]*7
    assert punch(b,x,first,0)==(b,True) and punch(b,x,second,1,True)==(silence,False)
    for bpm in (80,120,150,200):
        q=quarter(bpm)
        t=track([0,q,2*q,2*q+.01,4*q,5*q,6*q])
        assert isclose(q,t)
        for beats in range(1,5):
            block=round(FS*t*beats)
            assert 14062<=block<=140625 and round(block/2)>=7031
            assert taper(0,block,47)==taper(block-1,block,469)==0
            assert taper(47,block,47)>taper(47,block,469)
        size=round(4000*t)
        program=[.1]*size
        ret=[.2]*(size//2)+[-.3]*(size//2)
        send,out,gate=ticket(program,ret)
        assert gate and out[80]==.05 and out[0]==out[-1]==.1
        assert ticket(program,ret,swap=True)[1][80]==-.075
        assert ticket(program,ret,delay=125)[1][124]==.1
        assert ticket(program,ret,.1,trail=True)[1][-81]>out[-81]
        for fault in (None,[0]*size,ret[:-10]+[0]*10,ret[:-1]+[1.5]):
            assert ticket(program,fault)==(send,program,False)
        valid=capture([q,2*q,2*q+.01,3*q,4*q],q)
        dropped=capture([q,2*q,4*q,5*q],q)
        assert valid and not dropped
        assert ticket(program,ret,clock=dropped)==(send,program,False)
        assert not capture([q,2*q,3*q],q)
        assert capture([q,2*q,3*q,4*q],track([0,q,3*q,4*q,5*q]))
        # Exercise both signs of the return through the longest release.
        for fade in (5,80,200):
            for amt in (0,.5,1):
                _,release,_=ticket(program,ret,fade=fade,trail=True)
                mixed=[blend(x,y,amt) for x,y in zip(program,release,strict=True)]
                assert mixed[0]==mixed[-1]==.1 and max(map(abs,mixed))<=.1
        assert ticket(program,[-v for v in ret])[0]==send
        assert ticket(program,ret,0)[1][80]==0
        reject(ticket,program,ret,.51)
        # Positive twofold bar-delayed external gain. No fresh energy.
        old=.4
        for _ in range(12):
            _,response,_=ticket([0]*size,[2*old]*size)
            assert max(map(abs,response))<=.5*old
            old=max(map(abs,response))
        assert old==0
        print(bpm,"BPM, bar ms",size,"unplugged dry, delayed feedback extinguished")
    for hold in (0,200,500,930,5000):
        for depth in (0,.5,1):
            for rev in (False,True):
                lag,rejoin,still=travel(hold,100,300,depth,rev,.05 if rev else 0)
                assert lag*FS+128<48000 and rejoin<=2500
    assert travel(150,100,200,1)[2] and not travel(150,200,200,1)[2]
    assert travel(500,100,200,1,True)[0]>travel(500,100,200,1)[0]
    assert travel(500,100,200,1,True,.05)[0]!=travel(500,100,200,1,True)[0]
    m=band(400,2000,0,900)
    assert m==band(2000,400,0,900) and band(500,500,0,900)==0
    assert abs(m)>abs(band(400,2000,0,40))*5
    assert abs(band(400,2000,5,1800))>abs(band(400,2000,0,1800))
    assert field(.2,.7)[-1]<1e-5 and sum(field(.2,.7,True))==.2
    reject(field,.2,1)
    assert [p for p,_ in walk(5,7,3)]==[1,2,3,4,0,1,2]
    assert list(walk(5,5,3,rst=4))[-1]==(0,False)
    assert [p for p,_ in walk(4,6,4,1,True)]==[1,2,3,2,1,0]
    for count in range(2,9):
        for j,_ in walk(count,16,count,3,True):
            for arc in (0,.5,1):
                theta=pi/4*(1+arc*(2*j/(count-1)-1))
                assert abs(cos(theta)**2+sin(theta)**2-1)<1e-12
    assert all(isclose(u,v) for u,v in zip(unit(x),unit([.25*v for v in x])))


if __name__=="__main__":
    numeric()
    records(__file__)
