"""Design-stage sensitivity checks. No device model, playback or measured data."""
from math import atan2, ceil, copysign, cos, degrees, exp, expm1, hypot, log, pi, sin, sqrt
from random import Random


def oscillator(pitch,sections=1,loss=1e4,vf=.55,k=1):
    omega=10**(-(.2*(5-pitch))/.66)/51e-6
    dt=2*pi/omega/128
    def feedback(x):
        return x*1000/sections-copysign(max(0,abs(x)/6-vf),x)*1e9/loss
    def f(x,y):
        return omega*y+feedback(x),-omega*k*x+feedback(y)
    x,y=.0001,0
    crossings=[]
    samples=[]
    for i in range(int(.1/dt)+128*10):
        a,b=f(x,y)
        j,l=f(x+a*dt/2,y+b*dt/2)
        m,n=f(x+j*dt/2,y+l*dt/2)
        u,v=f(x+m*dt,y+n*dt)
        prev=x
        x+=dt*(a+2*j+2*m+u)/6
        y+=dt*(b+2*l+2*n+v)/6
        if i*dt>.1:
            if prev<0<=x:crossings.append(len(samples)-x/(x-prev))
            samples.append((x,y))
    assert len(crossings)>=2, "stalled"
    t0,t1=crossings[-2:]
    def metrics(axis):
        w=256
        p=[]
        for i in range(w):
            t=t0+(t1-t0)*i/w
            ix=int(t)
            p.append(samples[ix][axis]*(1+ix-t)+samples[ix+1][axis]*(t-ix))
        dc=sum(p)/w
        a=sum(x*cos(2*pi*i/w) for i,x in enumerate(p))*2/w
        b=sum(x*sin(2*pi*i/w) for i,x in enumerate(p))*2/w
        h=hypot(a,b)
        return max(p),100*sqrt(max(0,2*sum((x-dc)**2 for x in p)/w/h**2-1)),degrees(atan2(a,b))
    p,t,a=metrics(0)
    q,r,b=metrics(1)
    return [round(x,4) for x in (1/dt/(t1-t0),p,t,r,(b-a)%360)]


def coupling(fast,slow):
    # Cascade transfer s*slow/[(1+s*fast)(1+s*slow)] in parallel LP form.
    return slow/(slow-fast)


def density(seed,hz=100000,v=5,tau=200e-6,error=0,seconds=20):
    """Exact RC samples at bit ends, two comparator rails and nonqueued starts."""
    rng=Random(seed)
    a,c=4.7e-6,.1
    alpha,beta,gamma=(-expm1(-1/(hz*t)) for t in (a,c,tau))
    scale=coupling(a,c)
    # Convolve each low-pass term with the additional detector pole.
    fast=a/(a-tau)
    slow=c/(c-tau)
    thresholds=[]
    for original in (True,False):
        for u in (0,2.5,5):
            t=3.5-100*u/499 if original else 3.25-100*u/1499+error
            thresholds.append(tuple(2*(1.01*t-.01*oc)-5 for oc in (.11,4.98)))
    # Old Core, revised Core, A normal (1k into 1M) and B. Same stimulus.
    dead=[ceil(hz*(.1051*log(2)+70e-6))]*3+[ceil(hz*(.1202*log(2)+70e-6))]
    thresholds+=thresholds[3:]
    active=[False]*9
    ready=[-hz]*12
    hits=[0]*12
    band=dc=detector=0
    for i in range(-hz,hz*seconds):
        x=v*(rng.getrandbits(1)-.5)
        band+=alpha*(x-band)
        dc+=beta*(x-dc)
        detector+=gamma*(x-detector)
        ac=scale*(band-dc)
        y=scale*(fast*(band-detector)-slow*(dc-detector))
        for j,(high,low) in enumerate(thresholds):
            value=ac if j<3 else y if j<6 else y/1.001
            if active[j]:
                active[j]=value>low
            elif value>=high:
                active[j]=True
                for k in ((j,j+6) if 3<=j<6 else (j,)):
                    if i>=ready[k]:
                        ready[k]=i+dead[k//3]
                        hits[k]+=i>=0
    return [tuple(round(n/seconds,2) for n in hits[i:i+3]) for i in range(0,12,3)]


def clocks():
    old=log(9)*4700*60e-12
    collector=log(9)*4747*30e-12
    assert old>500e-9 and collector<314e-9
    # pF per input + total stray budget, worst case at the 4.5 V test point
    assert all(n*10+10<=50 for n in (2+2,4,4))
    assert 19<500 and 20_000-2*31-44-1000>18_000
    print("P031 old / Schmitt input ns and logic transition limit ns",old*1e9,collector*1e9,19)


def offsets():
    for rin in (26000,10000):
        denominator=500*(1+1996/rin)
        shift=denominator*(.0005 if rin==26000 else .0046)
        drives=[f*2*pi*1e-9*denominator*20000/19.2-9.9 for f in (4000,4200)]
        corrected=[(drive+9.9)/1.2-9.9 for drive in drives]
        upper=5000*2*pi*1e-9*denominator*20000/1.2/19.2-9.9
        assert 0<corrected[0]<corrected[1]<5
        assert (upper<5)==(rin==26000)
        assert 17.41*(1/19800+1/99900)<.0011
        print("P034 Rin, V per V, DC scale V, former / revised drives, 5 kHz V",
              rin,denominator,shift,drives,corrected,upper)
        assert .26<shift<2.77
        assert (drives[0]<5)==(rin==26000)
    # Low rail, high injection resistance, low shunt, differential loading.
    trim=4.99*999/(503990+999)*10000/12010
    assert trim>.008 and .0001*denominator<.061
    # Example ideal product, each blocking capacitor has settled.
    assert abs(.05*4*.01-.002)<1e-9 and .05*4*4<1.25


def feed_error(ib=15e-9, leakage=25e-9, offset=.00025, resistance=10,
               load=55e-6, return_r=51051):
    # Absolute bounds. Worst signs include the downstream bias flowing back
    # into the follower output, even though its DC direction is unspecified.
    return (ib+leakage)*return_r + offset + resistance*load


def coupling_limits():
    # Before isolation: equal bias currents through both returns cancel the
    # spill link current. A's ALT follower anchors the far end of the link.
    for ib in (.8e-6,2e-6):
        common=ib/(1/100e3+1/10e6)
        opposite=ib/(1/100e3+1/10e6+2/200e3)
        alt=ib/(1/100e3+1/10e6+1/200e3)
        assert min(common,opposite,alt)>.010
        print("P034 former common / opposite / A left, mV",common*1e3,opposite*1e3,alt*1e3)
    # Magnitude of a single-pole high pass, including up to 10 ohms source.
    lo,hi=51000*.999,51000*1.001
    tau_min,tau_max=lo*90e-9,(hi+10)*110e-9
    gain=lo/hypot(lo+10,1/(2*pi*3500*90e-9))
    assert gain**2>.9994 and 1/(2*pi*tau_min)<35
    # After 100 ms, a 10 V step plus a second simultaneous step, allowing
    # unequal poles. Convolution integral <= t/tau_min * exp(-t/tau_max).
    t=.1
    tail=10*(2+t/tau_min)*exp(-t/tau_max)
    assert tail<.00001
    load=2e-6+5/10e6+10/199800+15e-9
    assert load<55e-6
    feed=feed_error()+tail
    spill=feed+15e-9*50050+.00025+10*3e-6
    assert feed<.00286 and spill<.004 and feed<.010
    print("P034 minimum two-stage gain, tail V, feed / spill bounds V",gain**2,tail,feed,spill)
    # Conditional planning screen at measured 4 V peaks. A multiplier error
    # budget here must include internal offset, feedthrough and nonlinearity.
    scaled=4*.5+.2
    raw=4*scaled/10+.2
    diff=raw*51051/19800+scaled*51051/99900
    assert raw<1.25 and diff<4.5
    # Three RC returns, three loaded followers, and summer arms. Add this
    # gross contribution inside the existing signal allowance, not to the rail.
    load_ma=1e3*(3*5/lo+3*55e-6+2*10/99900+4*10/494010+2*10/990000)
    assert load_ma<.8
    # Vary leakage, input bias and load impedance separately. Losing isolation
    # must break the electrical target, not just the exact part-number checks.
    for fault in (dict(ib=.8e-6),dict(leakage=200e-9),dict(resistance=200)):
        assert feed_error(**fault)>.010
    assert .8+4*.45+.4+.55+.25+.6+.6<=5.001
    assert 5<8 and 118.526+1.474<=120.0001
    print("P034 RAW / DIFF V and local mA",raw,diff,load_ma)
    # Bound the new right driver at resistor corners and all control extremes.
    from itertools import product
    nominal=(100000,499000,499000,1000000)
    limits=(.001,.01,.01,.01)
    def right(values,errors):
        g=[1/(r*(1+a*b)) for r,a,b in zip(nominal*2,limits*2,errors)]
        return sum(v*w for v,w in zip(values,g))/sum(g[:4])*sum(g[4:])/g[4]
    corners=list(product((-1,1),repeat=8))
    drift=0
    for inputs in product((0,5),(0,5),(0,5),(-5,5)):
        left,gap,cv,trim=inputs
        target=left+100/499*(gap+cv)+trim/10
        assert abs(right(inputs,[0]*8)-target)<1e-12
        drift=max(drift,max(abs(right(inputs,e)-target) for e in corners))
    print("P034 right drive maximum resistor error V",drift)
    assert drift<.06
    # Reserve 10 mV for driver offset and bias beyond the resistor sweep.
    assert (7.505+drift+.010+9.9)*(1/19800+1/99900)<.0011


def direction():
    # Regenerated output drives feedback. Independent loading of collector.
    high=4.5-10100*1.05e-6
    assert high>3.15 and .55<.9 and 5.25/9900<.004
    width=2*.999/1.01*1e-3*(3.7-.4)/1.001
    assert width>.0065
    # Both signs at the ends of the assumed control and gain ranges.
    mute=4.99*19.8/(19.8+10.1+.36)-.0004
    off=10e-9*20200+.0004
    assert mute>3.26 and off<.00061
    peaks=[]
    for side in (-1,1):
        fine=(1+side*.001)/(1-side*.001)
        full=1.25*51/20*(1+side*.001)/(1-side*.01)
        gain=10**(side*(.3+off/.033)/20)
        back=(5+side*.01)/10
        restore=2*(1+side*.01)/(1-side*.01)
        nominal=full*fine*gain*back*restore
        peaks.append((full,nominal,nominal+side*.2*restore))
    print("P035 OC high, min width, mute, |pass VC| V",high,width,mute,off)
    print("P035 peak bounds V before driver (FULL, REV, REV with multiplier allowance)",peaks)
    assert 2.9<peaks[0][1]<3.19<peaks[1][1]<3.5
    assert peaks[1][2]-peaks[1][1]>.1  # Residual still needs independent screening.


def check():
    clocks()
    offsets()
    coupling_limits()
    direction()
    before=oscillator(2)
    assert before[2]>9
    print("P032 former 2V and revised 2..5V: Hz, peak V, THD X/Y %, phase deg",before)
    for vf,k in ((.55,1),(.45,.995),(.65,1.005)):
        sweep=[oscillator(p,4,51000,vf,k) for p in range(2,6)]
        assert all(max(t,r)<5 and abs(phase-90)<5 for f,x,t,r,phase in sweep)
        print(vf,k,sweep)
    for args in [(31,), (71,98000,4.9,212e-6,.015), (107,102000,5.1,188e-6,-.015)]:
        rates=density(*args)
        print("P033 former/Core/A/B groups per s",args,rates)
        assert min(rates[0])>13
        for low,mid,high in rates[1:]:
            assert mid-low>1 and high-mid>1


if __name__=="__main__":
    check()
