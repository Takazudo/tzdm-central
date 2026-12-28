"""Independent design-envelope checks. No sample processing or firmware."""
from collections import Counter
from itertools import product
from math import exp, hypot, isclose, log10, pi, sin


def va_limits(nominal, retention=.60, slope=6, indirect=.65, fs=.45, L=3.3):
    low = 50*.90*.85*retention
    high = nominal*1.10*1.15
    assert 20 <= low <= nominal <= high <= 68
    assert 3.3 <= L <= 4.7
    ripple = 3/(fs*L)
    dc = high*slope/1000+indirect
    peak, rms = dc+ripple/2, hypot(dc,ripple/12**.5)
    assert peak <= 2.1 <= .8*2.9 and rms <= 1.2 <= .8*2
    return high, peak, rms


def check_limits(row, plan, expanded):
    key = row["key"]
    stats = {x["subject"]:x["result"] for x in row["calculations"]}
    parts = {r["instance"]:r for r in expanded}
    if key.startswith("P092"):
        assert parts["strikeGuard"]["order_code"]=="C98220"
        assert parts["strikeClamp"]["order_code"]=="C47546"
        assert "3 boundedStrike" in parts["driver"]["terminals"]
        for name in ("upper","lower"):
            assert [parts[name+x]["order_code"] for x in ("top","a","b")]==["C861458","C163425","C163425"]
        assert isclose(stats["Ballast limit"],3650/247.5,abs_tol=1e-5)
        return
    # Include every direct reservoir and bypass at both ends of the VA link.
    direct = Counter(r["order_code"] for r in expanded if r["kind"]=="passive"
                     and any(t in r["terminals"] for t in ("VA to GND","VA to ground")))
    assert direct == {"C13585":5, "C14663":2 if key.startswith("P091") else 1}
    nominal = 10*direct["C13585"]+.1*direct["C14663"]
    assert stats["VA nominal"]==nominal and isclose(stats["Audio rail"],.768*6.57)
    high,peak,rms=va_limits(nominal)
    assert next(p for p in plan["local"] if p["id"]=="vaenergy")["stress"]==[1.2,2.1]
    for label,expected in [("VA upper screen",high),("Start peak",peak),("Start RMS",rms)]:
        assert isclose(stats[label],expected,abs_tol=1e-5)
    if key.startswith("P093"):
        assert stats["Read safety horizon"]==530 and stats["Relocation reserve"]==110
    if key=="P094-B":
        assert stats["Null residual"]<.0095 and stats["Raw crossing error"]>90


def strike(sign, kick_sign, offset, limited=True):
    # Worst full-HIT ramp at 110 kΩ, aggregate the simultaneous edges.
    peak=sign*6*(1-exp(-50/1100))*1100/50
    if kick_sign:
        peak=peak/2+kick_sign*5*10/37.4*exp(-offset/1000)
    if limited:
        peak=max(-3.65,min(peak,3.65))
    return abs(peak)


def seam(clearance):
    # A seam may jump a full span. Test both head pairs and both neighbor
    # addresses across an in-flight fade, including REV at maximum speed.
    size=32768
    for span,side in product((1024,16384),(-1,1)):
        first=clearance if side==1 else size-clearance-span+1
        new=1024
        for frame in range(16+32+64+64+1):
            for start in (first,new):
                for offset in (0,1,span-2,span-1):
                    # Worst possible closure in either direction relative to W.
                    age=start+offset-3*frame*side
                    assert 2 < age < size-2


def reverse_at_join(guard):
    # Address trace only. The oldest index is next to be overwritten.
    # In the overlap, the two readers are a (span − fade) distance apart.
    for span,overlap,rev_at in product((1024,16384),(16,256),(-1,0,1)):
        for t in range(16+32+64+64+1):
            # A forward pair turns around inside its seam. Include
            # both the old and replacement windows through the entire fade.
            turn=2+rev_at
            phase=2*min(t,turn)-2*max(t-turn,0)
            for window in (guard,1024):
                for initial in (3*overlap//4,span-overlap+3*overlap//4):
                    cursor=(initial+phase)%span
                    for neighbor in (cursor,(cursor+1)%span):
                        ahead=window+neighbor-t
                        assert 2 < ahead < 32768-2


def anchor(v,rin,rref,rsh):
    return (v/rin + 5/rref)/(1/rin+1/rref+1/rsh)


def crossing():
    corner=(20.2,19.8,10.1)
    delta=(anchor(0,*corner)-1.25)*.0048
    assert 90.4 < delta*1e6 < 90.5 and 4.23 < delta*46875 < 4.25
    assert 10 < -20*log10(abs(sin(pi*1000*delta))) < 12
    assert abs(sin(pi*1000*.0048*3.208/4096)) > .01
    for r in product((19.8,20.2),(19.8,20.2),(9.9,10.1)):
        def code(v):
            return round(anchor(v,*r)*4096/3.208)
        lo,zero,hi=map(code,(-5,0,5))
        assert min(hi-zero,zero-lo)>1400
        def offset(c):
            error=c-zero
            if abs(error)<=2:
                return 0
            span=(hi-zero if error>0 else zero-lo)-2
            return (1 if error>0 else -1)*6*(abs(error)-2)/span
        assert offset(lo)==-6 and offset(hi)==6
        assert offset(code(-.05))<0<offset(code(.05))
        for stimulus in (-.0005,0,.0005):
            assert all(offset(code(stimulus)+noise)==0 for noise in (-1,0,1))
        assert all(offset(zero+n)==0 for n in range(-2,3))
    assert (pi*1000*.075/46875+.002+.001)/.95<.01


def regressions():
    for s in (-1,1):
        assert 22.55<strike(s,0,0,False)/.260<22.57
        assert 16.16<strike(s,s,50,False)/.260<16.18
        for k,t in product((-1,0,1),(0,50,700,2000)):
            assert strike(s,k,t)/247.5<.015
    assert 5.05*74.8*1.01/(74.8*1.01+51*.999)<3.02
    assert (3.05+.5+.10)/247.5<.015
    assert (3.05+.6+.10)/247.5>.015
    for a,b,c,f,i in product((-1,1),repeat=5):
        top=51*(1+.001*a)+4.7*(1+.01*b)
        v=(.768+.019*f)*(1+top/(10*(1+.01*c)))+i*.0001*top
        assert 4.866<v<5.229
    assert .2862*5.04576>1.44
    assert .062+2*66*1.2*1.15*.003 < .65
    # Old designs and out-of-envelope assumptions must fail.
    for fn in (lambda:va_limits(286.2),lambda:va_limits(76.1),
               lambda:va_limits(50.2,retention=.50),lambda:va_limits(50.2,slope=10),
               lambda:va_limits(50.2,indirect=.8),lambda:va_limits(50.1,fs=.35),
               lambda:seam(64),lambda:seam(512),lambda:reverse_at_join(64)):
        try:
            fn()
        except AssertionError:
            continue
        raise AssertionError("unsafe envelope accepted")
    seam(640)
    reverse_at_join(640)
    crossing()
    print("PASS VA and startup, bipolar drive, predictive seam, calibrated null and 9 envelope rejections")
