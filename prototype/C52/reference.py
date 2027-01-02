"""Finite numerical probes. No recording, audio library or target code."""
import numpy as np

N = 256


def partition(x,h):
    assert 0<len(h)<=4*N
    out = np.zeros(len(x)+len(h)-1)
    def spectra(z):
        return [np.fft.rfft(z[i:i+N],2*N) for i in range(0,len(z),N)]
    X,H = spectra(x),spectra(h)
    tail = np.zeros(N)
    for k,start in enumerate(range(0,len(out),N)):
        Y = np.zeros(N+1,complex)
        for p,v in enumerate(H):
            if 0<=k-p<len(X):
                Y += X[k-p]*v
        u = np.fft.irfft(Y)
        m = min(N,len(out)-start)
        out[start:start+m] = u[:m]+tail[:m]
        tail = u[N:]
    return out


def normalize(h):
    v = np.where(abs(h)>=.1*max(abs(h)),h,0.)
    return v/max(1e-12,sum(abs(v)))


def capture(events):
    slot,busy = 0,0
    seen = set()
    changes = []
    for toggle,take in events:
        if busy:
            busy -= 1
            if not busy:
                seen.add(slot)
            continue
        slot ^= toggle
        if take:
            changes.append(slot)
            seen.discard(slot)
            busy = 4
    return changes,len(seen)==2


def predict(x,order=8,hold=None):
    x = x-x.mean()
    if hold is not None:
        return hold
    if np.mean(x*x)<1e-4:
        return np.ones(1),[]
    r = np.array([x[j:]@x[:len(x)-j] for j in range(order+1)])
    e = 1.001*r[0]
    a = np.ones(1)
    reflection = []
    for k in range(1,order+1):
        q = np.clip(-(a@r[k:0:-1])/e,-.92,.92)
        a = np.append(a,0)+q*np.append(0,a[::-1])
        reflection.append(q)
        e *= 1-q*q
        assert e>0
    return a,reflection


def impulse_guard(a,x):
    if not np.isfinite(a).all() or any(abs(p)>=1 for p in np.roots(a)):
        raise ValueError("unstable prediction")
    v = np.zeros(len(a)-1)
    y = []
    for f in x:
        q = f-a[1:]@v
        if not np.isfinite(q) or abs(q)>8:
            return np.zeros(len(x))
        y.append(q)
        v = np.append(q,v)[:len(v)]
    return np.array(y)


def ages(span,cursor,tile,seed=0):
    assert 1<=span<=16
    return [(cursor+round(tile*((g+seed)%3)*(span//3)))%span for g in range(3)]


def mosaic(x,age):
    assert len(age)==3 and min(age)>=0 and max(age)<16
    w = np.sin(np.pi*np.arange(2*N)/(2*N))
    pad = np.pad(x,(N,2*N+max(age)*N))
    out = np.zeros_like(pad)
    bank = [np.zeros(N+1,complex) for _ in range(16)]
    for j in range(0,len(pad)-2*N+1,N):
        bank = [np.fft.rfft(pad[j:j+2*N]*w)]+bank[:15]
        v = np.r_[bank[age[0]][:11],bank[age[1]][11:55],bank[age[2]][55:]]
        out[j:j+2*N] += w*np.fft.irfft(v)
    return out[N:]


def shape(x):
    if max(abs(x))<=.02:
        return None
    v = np.interp(np.arange(128)*len(x)/128,np.arange(len(x)+1),np.r_[x,x[0]])
    v -= v.mean()
    return v/np.linalg.norm(v) if np.linalg.norm(v)>1e-10 else None


def select(codes,y,clear=False):
    if clear or y is None or not codes:
        return None,0.
    j = int(np.argmax([v@y for v in codes]))
    return j,5*j/7


def replace(times,active):
    return min((i for i in range(len(times)) if i!=active),key=lambda i:times[i],default=None)


def calibrate(a,b):
    fits = []
    for d in range(-4,5):
        x,y = a[4:-4],b[4+d:len(b)-4+d]
        u,v = x-x.mean(),y-y.mean()
        if v@v<1e-8:
            continue
        gain = (u@v)/(v@v)
        if .5<gain<2:
            fits.append((np.linalg.norm(u-gain*v),d,gain,x.mean()-gain*y.mean()))
    if not fits:
        raise ValueError("unobservable calibration")
    return min(fits)[1:]


def atlas(a,b,floor=0.,sign=1,hold=False,previous=None):
    if hold:
        return previous
    def mag(x):
        w = np.hanning(512)
        return np.mean(abs(np.fft.rfft(x.reshape(-1,512)*w)),axis=0)*2/sum(w)
    x,y = mag(a),mag(b)
    d = x-y
    d[abs(d)<max(1e-7,floor*max(max(x),max(y)))] = 0
    total = sum(x+y)+1e-12
    ranked = np.argsort(-abs(d[:175]),kind="stable")[:8]
    return sign*d[ranked]/total,5*sum(abs(d))/total


def run():
    rng = np.random.default_rng(260)
    x = rng.normal(0,.1,1301)
    h = [rng.uniform(-.01,.01,513),np.r_[.5,np.zeros(511),-.25]]
    err = 0.
    for v in [np.ones(1),x,np.r_[np.zeros(255),1.]]:
        A,B = [partition(v,k) for k in h]
        for mix in [0.,.35,1.]:
            y = (1-mix)*A+mix*B
            direct = np.convolve(v,(1-mix)*h[0]+mix*h[1])
            err = max(err,float(max(abs(y-direct))))
            assert len(y)==len(v)+512 and abs(y[-1]-direct[-1])<1e-10
    assert err<1e-10
    assert capture([(1,1)]*2)==([1],False)
    assert capture(([(1,1)]+[(0,0)]*4)*2)==([1,0],True)
    assert not normalize(np.zeros(32)).any()
    assert np.array_equal(normalize(np.array([2.,.01,-.1])),[1.,0.,0.])
    t = np.arange(1024)/46875
    first,second = [np.sin(2*np.pi*f*t) for f in [450,1450]]
    zero = np.zeros(1024)
    for signal in (first,second,np.r_[first[:512],second[512:]],zero,np.ones(1024)):
        a,q = predict(signal)
        assert all(abs(k)<=.92 for k in q) and all(abs(p)<1 for p in np.roots(a))
        assert np.isfinite(impulse_guard(a,np.r_[1.,zero])).all()
    old = predict(first)
    assert predict(zero,hold=old) is old and not np.convolve(old[0],zero).any()
    try:
        impulse_guard(np.array([1.,-1.01]),[1.,0.])
    except ValueError:
        pass
    else:
        raise AssertionError("accepted positive feedback outside unit circle")
    assert impulse_guard(old[0],[1.,0])[0]==1 and not impulse_guard(old[0],[9.,0]).any()
    ola = 0.
    for v in (x,first,zero,np.linspace(-1,1,1024),np.sin(2e5*t*t),np.sign(first),np.r_[1.,zero,1.]):
        for j in (0,3,15):
            y = mosaic(v,[j]*3)
            ola = max(ola,float(max(abs(y[j*N:j*N+len(v)]-v))))
    assert ola<1e-10
    def advance(j,reset):
        return (0,False) if reset else ((j+1)%8,j==7)
    assert advance(7,False)==(0,True) and all(advance(j,True)==(0,False) for j in (7,0))
    assert ages(1,-1,1)==[0]*3 and ages(8,-1,1,2)==[3,7,1]
    assert np.isfinite(mosaic(x,ages(8,-1,1,2))).all()
    cycle = np.sin(2*np.pi*np.arange(96)/96)
    v = shape(cycle)
    assert max(abs(v-shape(.2*cycle)))<1e-10 and shape(zero) is None
    assert select([v,v],v)==(0,0.) and select([v,v],None)==(None,0.)
    assert select([-v,v],v,clear=True)==(None,0.)
    assert replace([1],0) is None and replace([0,2,1],0)==2
    occupied=[0,2,5]
    assert [occupied[(occupied.index(j)+1)%len(occupied)] for j in occupied]==[2,5,0]
    for lag in (1,100):
        fade=np.linspace(0,1,round(46875*lag/1000))
        old_copy=v.copy()
        transition=np.outer(1-fade,v)+np.outer(fade,-v)
        assert np.array_equal(old_copy,v) and np.allclose(transition[[0,-1]],[v,-v])
    test = rng.uniform(-.6,.6,4104)
    raw = .83*np.roll(test,3)+.012
    d,g,bias = calibrate(test,raw)
    assert d==3 and abs(g-1/.83)<1e-12
    # Validate on another probe, with a fresh alignment region at either end.
    test = rng.uniform(-.6,.6,4104)
    raw = .83*np.roll(test,3)+.012
    u = test[4:-4]
    w = g*raw[4+d:len(raw)-4+d]+bias
    weights,cv = atlas(u,w)
    assert sum(abs(weights))<1e-7 and cv<1e-6
    assert atlas(zero,zero)[1]==0 and atlas(u,w,hold=True) is None
    mismatch = w+.01*np.sin(2*np.pi*20*np.arange(len(w))/512)
    changed = atlas(u,mismatch)
    assert changed[1]>0 and atlas(u,w,hold=True,previous=changed) is changed
    neg = atlas(u,mismatch,sign=-1)
    assert np.array_equal(neg[0],-changed[0]) and neg[1]==changed[1]
    assert atlas(u,mismatch,.2)[1]<changed[1]
    return [err,ola,d,float(g),float(sum(abs(weights))),float(cv),float(changed[1])]


def invalid():
    ages(17,0,0)
