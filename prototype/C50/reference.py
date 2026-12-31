"""Time and spectral feature oracles. Voltages are command values before PWM."""
from collections import Counter
import numpy as np

FS = 46875


def beat(edges, lo=75):
    hist = Counter(b-a for j,a in enumerate(edges) for b in edges[j+1:]
                   if 60*FS/(256*2*lo) <= b-a <= 60*FS/(256*lo))
    return max(hist,key=lambda t:(hist[t],t)) if hist and max(hist.values()) >= 3 else None


def accent(row,j,x,hold=False,clear=False):
    if clear:
        return np.zeros_like(row),False
    result = row.copy()
    if not hold:
        result[j] = (row[j]+x)/2 if x>=.05 else .75*row[j]
    return result,j==0


def pitch(y):
    assert np.isfinite(y).all() and len(y)==2110
    f = 3900/FS
    h = np.kaiser(63,5.65)*np.sinc(2*f*np.arange(-31,32))
    h /= h.sum()
    stop = np.abs(np.fft.rfft(h,16384))[2048:]
    assert stop.max()<10**(-55/20)
    x = np.convolve(y,h,'valid')[::4]
    x -= np.mean(x)
    if np.mean(x*x)<1e-4:
        return None
    corr = np.array([1.]+[np.dot(x[k:],x[:-k])/max(1e-12,np.linalg.norm(x[k:])*np.linalg.norm(x[:-k]))
                           for k in range(1,109)])
    for k in range(10,108):
        a,b,c = corr[k-1:k+2]
        if min(corr[:k])<0 and b>=.9 and a<b>=c:
            return k+0.5*(a-c)/(a-2*b+c)
    return None


def compare(a,b,held=None):
    if held is not None:
        return held
    if None in (a,b):
        return 2.5,False,False
    c = 1200*np.log2(b/a)
    return float(2.5+2.5*np.clip(c/1500,-1,1)),True,bool(c>0)


def latch(value,was_on,threshold,hyst):
    """Equality enters at the upper boundary and keeps the lower boundary on."""
    return bool(value >= (threshold-hyst if was_on else threshold+hyst))


def texture_step(y,previous,state=(False,False),*,edge=.45,hyst=.05,stack=False,reset=False):
    """State is (bright, rising), independent of which gates win arbitration."""
    assert .1<=edge<=.9 and 0<=hyst<=.09
    if reset or np.mean(y*y)<.0001:
        return (False,False,False),0.,(False,False)
    mag = np.abs(np.fft.rfft(np.hanning(512)*y))
    level = max(1e-12,sum(mag))
    centroid = min(1.,np.dot(mag,np.fft.rfftfreq(512,1/FS))/level/10000)
    flux = min(1.,sum(np.maximum(0,mag-previous))/level)
    bright = latch(centroid,state[0],.4,hyst)
    hit = latch(flux,state[1],edge,hyst)
    audible = stack or not hit
    return (audible and bright,audible and not bright,hit),flux,(bright,hit)


def texture(y,previous,was_hit=False,stack=False,reset=False,was_air=False,edge=.45,hyst=.05):
    """Single decision. Use texture_step to retain even masked brightness."""
    return texture_step(y,previous,(was_air,was_hit),edge=edge,hyst=hyst,
                        stack=stack,reset=reset)[:2]


def brightness_sweep():
    t=np.arange(512)/FS
    state=(False,False)
    previous=None
    crossings=[]
    for f in [*range(3200,4801,25),*range(4775,3199,-25)]:
        y=np.sin(2*np.pi*f*t)
        mag=abs(np.fft.rfft(y*np.hanning(512)))
        if previous is None:
            previous=mag
        gates,flux,next_state=texture_step(y,previous,state)
        assert flux<.4 and not gates[2] and sum(gates)==1
        hz=np.average(np.arange(len(mag))*FS/512,weights=mag)
        assert gates[0]==(hz >= (3500 if state[0] else 4500))
        if next_state[0]!=state[0]:
            crossings.append(f)
        if f==4000:
            assert gates[0]==bool(crossings)
        previous,state=mag,next_state
    assert 4475<=crossings[0]<=4525 and 3475<=crossings[1]<=3525 and len(crossings)==2
    for threshold in (.4,.45):
        for h in (0.,.05,.09):
            for on in (True,False):
                boundary=threshold-h if on else threshold+h
                assert latch(boundary,on,threshold,h)
                assert not latch(np.nextafter(boundary,0.),on,threshold,h)
    # A bright onset can be hidden by HIT. It still sets the raw latch.
    y=np.sin(2*np.pi*4525*t)
    gates,_,state=texture_step(y,0)
    assert gates==(False,False,True) and state==(True,True)
    z=np.sin(2*np.pi*4000*t)
    spec=abs(np.fft.rfft(z*np.hanning(512)))
    assert texture_step(z,spec,state)[0]==(True,False,False)
    for _ in range(2):
        gates,_,state=texture_step(z,spec,state,reset=True)
        assert not any(gates) and not any(state)
    assert texture_step(z,spec,state)[0]==(False,True,False)
    return crossings


def slot(p,fit=0,bias=0,clear=False):
    assert 0<=fit<=1
    if clear:
        return []
    j = np.floor(p+.5)
    return [float((j+np.clip((p-j)*(1-fit)+bias,-.49,.49))%8)]


def run():
    p = 92
    grid = list(range(0,8*p,p))
    ghost = sorted(grid+[p//2])
    assert beat(ghost)==p and beat(grid[:-1])==p and beat([]) is None
    conf = np.mean([t in grid[:-1] for t in grid[-4:]])
    assert conf==.75
    # Slot confidence must fall even when there is no new onset to histogram.
    history = [True]*4
    drop = []
    for hit in (False,False,False):
        history=history[1:]+[hit]
        drop.append(sum(history)/4)
    assert drop==[.75,.5,.25] and sum(q<.55 for q in drop)==2
    def bars(ticks):
        count = 0
        for reset in ticks:
            count = 0 if reset else count+1
            yield bool(count and count%4==0)
    assert list(bars([0]*3+[1,1]+[0]*4))==[False]*8+[True]
    assert np.allclose(np.diff([0,2*1.3*p,4*p]),[2.6*p,1.4*p])
    row = np.ones(4)
    assert np.array_equal(accent(row,1,0)[0],[1,.75,1,1])
    cleared = accent(row,0,1,clear=True)
    assert not cleared[0].any() and not cleared[1]
    assert sum(accent(row,j,1)[1] for j in range(4))==1
    assert np.array_equal(accent(row,1,0,hold=True)[0],row)
    def delayed_events(clocks,delay):
        events=[]
        for j,start in enumerate(clocks):
            due=start+(delay*(start-clocks[j-1]) if j%2 else 0)
            if j+1==len(clocks) or due<clocks[j+1]:
                events.append(due)
        return events
    assert delayed_events([0,1,1.25],.4)==[0,1.25]
    assert delayed_events([0,1,2],.4)==[0,1.4,2]
    t = np.arange(2110)/FS
    lag = [pitch(.4*np.sin(2*np.pi*f*t)) for f in (440,220)]
    cents = 1200*np.log2(lag[1]/lag[0])
    a,b = compare(*lag),compare(*lag[::-1])
    assert abs(cents-1200)<2 and abs(a[0]-4.5)<.004 and abs(b[0]-.5)<.004
    assert a[2] and not b[2] and a[0]+b[0]==5
    for c in (0,.3):
        missing = pitch(np.full(len(t),c))
        assert compare(lag[0],missing)==(2.5,False,False)
        assert compare(None,None,a)==a
    assert (1200-600+600)%1200-600==-600
    bright = np.sin(2*np.pi*6000*t[:512])
    spec = np.abs(np.fft.rfft(np.hanning(512)*bright))
    assert texture(bright,0)[0]==(False,False,True)
    assert texture(bright,0,stack=True)[0]==(True,False,True)
    assert not any(texture(np.zeros(512),spec,stack=True)[0])
    assert texture(bright,spec,reset=True)==((False,)*3,0)
    assert all(texture(bright,spec*(1-x),True)[0][-1] for x in (.44,.46,.44))
    for x in [np.linspace(-.3,.3,512),np.eye(1,512)[0],np.sign(bright),
              np.sin(1e5*t[:512]**2),np.random.default_rng(249).normal(size=512)]:
        gates,flux = texture(x,spec)
        assert sum(gates)==1 and np.isfinite(flux)
    assert slot(7.9)==[7.9] and slot(7.9,1)==[0.]
    assert not slot(8,clear=True) and not slot(16,clear=True)
    assert np.isclose(slot(.45,bias=.2),.49).all()
    def replay(phase,fit):
        local=slot(phase,fit)[0]
        return [j*8+local for j in range(3)]
    for fit in [0.,.5,1.]:
        times=replay(7.9,fit)
        assert len(set(times))==3 and np.allclose(np.diff(times),8.)
    assert slot(7.9,bias=-.2)[0]<slot(7.9)[0]
    return [p,float(conf),float(cents),a[0],b[0],slot(7.9)[0],*brightness_sweep()]


def invalid():
    slot(0,1.01)
