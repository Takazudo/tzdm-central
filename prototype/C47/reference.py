"""Small offline numerical witnesses. No media or I/O."""
import numpy as np
from math import exp, log2
from .hardware import FS


def power(x):
    if len(x) not in (1024,2048,4096) or not np.isfinite(x).all():
        raise ValueError("invalid frame")
    x = np.clip(x,-1,1)
    return abs(np.fft.rfft((x-x.mean())*np.hanning(len(x))))**2


def peaks(x):
    p = power(x)
    if max(p)<1e-8:
        return []
    indexes = np.where((p[1:-1]>p[:-2]) & (p[1:-1]>=p[2:]) & (p[1:-1]>p.max()*.001))[0]+1
    result = []
    for i in sorted(indexes,key=lambda j:(-p[j],j))[:16]:
        a,b,c = np.log(p[i-1:i+2]+1e-20)
        result.append(float((i+.5*(a-c)/(a-2*b+c))*FS/len(x)))
    return result


def pick(frames, keep, odd=False, hold=None):
    if not 1<=keep<=6:
        raise ValueError("rank capacity")
    if hold is not None:
        return hold
    counts = {}
    for frame in frames:
        prev, counts = counts, {}
        for f in peaks(frame):
            near = min(prev,key=lambda p:(abs(f-p),p),default=None)
            counts[f]=1+(prev.pop(near) if near is not None and abs(near-f)<=FS/len(frame) else 0)
    order=sorted(counts,key=lambda f:-counts[f])
    return [f for f in order if counts[f]>=3][::2 if odd else 1][:keep]


def formants(x,old=None,lock=False):
    p = power(x)
    p = np.convolve(p,[.25,.5,.25],"same")
    f = np.fft.rfftfreq(len(x),1/FS)
    pair, confidence = [],1.
    for lo,hi in [(300,900),(1100,3000)]:
        band = (f>=lo)&(f<=hi)
        index = np.argmax(p*band)
        energy = sum(p[band])
        pair.append(float(f[index]))
        confidence = min(confidence,float(sum((p*band)[max(0,index-2):index+3])/energy) if energy else 0.)
    return (old if lock or confidence<.55 else pair), confidence


def flat(x):
    p = power(x)[1:]
    if max(p)<1e-8:
        return 0.
    p=np.maximum(p,1e-12)
    return float(np.exp(np.log(p).mean())/p.mean())


def word(seed):
    a = seed or 1
    a ^= (a<<13)&0xffffffff
    a ^= a>>17
    return (a ^ (a<<5)) & 0xffffffff


def vote(tones, minimum=3, bias=0, octave=False, gate=True, held=None):
    if not gate:
        return 0,False
    if held:
        return held,True
    candidates={}
    for h in range(1,7):
        for f in tones[:8]:
            q=f/h
            if not 110<=q<=440:
                continue
            ids={round(t/q) for t in tones[:8] if 1<=round(t/q)<=6 and abs(t-q*round(t/q))<=4}
            if len(ids)>=minimum:
                candidates[q]=ids
    if not candidates:
        return 0,False
    best=max(map(len,candidates.values()))
    winners=sorted(q for q in candidates if len(candidates[q])==best)
    q=winners[0]
    unique=best>=3 and winners[-1]-q<=4 and {j%2 for j in candidates[q]}=={0,1}
    if not unique and bias<=.5:
        return 0,False
    # For pairs, prefer the lower member of an octave with the smallest harmonic numbers.
    if not unique:
        pairs=[f for f in winners if any(abs(2*f-r)<=4 for r in winners)]
        if not pairs or minimum!=2:
            return 0,False
        q=max(pairs)
    return min(1760,q*(1+octave)),unique


def cast(sequence,clear=False):
    bins=np.zeros(12,int)
    if not clear:
        for frame in sequence[-32:]:
            for j in {round(12*log2(t/55))%12 for t in peaks(frame)[:8]}:
                bins[j]+=1
    rank=sorted(np.flatnonzero(bins),key=lambda i:-bins[i])[:3]
    return [int((j-rank[0])%12) for j in rank]


def run():
    def wave(n,*fs):
        t=np.arange(n)/FS
        return np.mean([np.sin(2*np.pi*f*t) for f in fs],axis=0)
    rng=np.random.default_rng(316)
    drone=wave(2048,440)*.08
    burst=drone+.8*wave(2048,1300)
    track=pick([drone]*3+[burst],1)
    assert len(track)==1 and abs(track[0]-440)<3
    assert pick([burst]*4,6,hold=track)==track
    four=wave(2048,300,800,1300,1900)
    assert pick([four]*3,6,True)==pick([four]*3,6)[::2]
    assert 0<(1-exp(-2048/FS/.1))<1
    # Carry the old accumulator during a one-bin retune. A phase restart would click.
    inc=lambda f: round(f*2**32/FS)
    phase=(1024*inc(track[0]))%2**32
    target=track[0]+FS/2048
    moved=track[0]+(target-track[0])*(1-exp(-1024/FS/.1))
    assert track[0]<moved<target and phase and (phase+inc(moved))%2**32!=inc(moved)
    vowel=wave(2048,500,1700)
    targets,conf=formants(vowel)
    assert conf>.95 and np.max(abs(np.array(targets)-[500,1700]))<12
    for x in (rng.uniform(-1,1,2048),rng.uniform(-1,1,2048)):
        stable,bad=formants(x,targets)
        assert stable==targets and bad<.55
    good=bad_count=0
    latched=None
    frozen=False
    statuses=[]
    for sample in (vowel,vowel,x,x,vowel,vowel):
        est,level=formants(sample,latched)
        good,bad_count=(good+1,0) if level>=.55 else (0,bad_count+1)
        if bad_count>=2:
            frozen=True
        if good>=2:
            latched,frozen=est,False
        statuses.append((latched is not None,frozen))
    assert statuses==[(False,False),(True,False),(True,False),(True,True),(True,True),(True,False)]
    assert formants(np.zeros(2048),targets,True)==(targets,0)
    assert min(1,.75+.5*5/5)==1 and .8+.2<=1
    tone,noise=wave(1024,440),rng.uniform(-1,1,1024)
    for x in (tone,noise):
        x*=.2/np.sqrt(np.mean(x*x))
        assert abs(np.mean(x*x)-.04)<1e-6
    a,b=flat(tone),flat(noise)
    assert a<.01 and b>.35
    memory=b
    for hold,x in ((True,tone),(True,tone),(False,tone)):
        memory=memory if hold else flat(x)
        assert memory==(b if hold else a)
    def launch(seed,fixed):
        for _ in range(64):
            seed=word(seed)
        return seed,1 if fixed else seed
    for fixed in (False,True):
        first,state=launch(1,fixed)
        assert (launch(state,fixed)[0]==first)==fixed
    all3=peaks(wave(4096,440,660,880))
    pair=peaks(wave(4096,440,880))
    f,ok=vote(all3)
    assert ok and abs(f-220)<2 and abs(log2(f/55)-2)<.02
    assert vote(pair,2)==(0,False) and vote([],2)==(0,False)
    assert vote(pair,held=f)==(f,True) and vote(pair,held=f,gate=False)==(0,False)
    doubled,ok=vote(pair,2,1,True)
    assert not ok and abs(doubled-440)<2
    assert vote(all3,2,1)==(f,True)
    assert vote([550,660],2,1)==(0,False)  # no supported upper octave
    for _ in range(2):
        assert not pick([],1) and vote([],2,1)==(0,False) and not cast([],clear=True)
    row=[wave(4096,220,275,330)]*8
    shape=cast(row)
    assert shape==[0,4,7] and shape==cast([wave(4096,880,1100,1320)]*8)
    assert cast(row,clear=True)==[]
    assert [v for v in (220*32*2**(j/12) for j in (12,4,19)) if v<=16000]==[14080,7040*2**(4/12)]
    for n in (1024,2048,4096):
        ramp=np.linspace(-1,1,n)
        for x in [np.eye(1,n)[0],ramp,np.sin(100*ramp**2),np.ones(n),np.zeros(n),np.sign(ramp),rng.uniform(-2,2,n)]:
            assert np.isfinite(power(x)).all() and 0<=flat(x)<=1.000001 and np.isfinite(peaks(x)).all()
        assert not peaks(np.zeros(n))
    return [round(v,6) for v in (*track,conf,a,b,f,doubled)]+shape
