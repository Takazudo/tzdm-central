"""Numerical witnesses only. No stream, file or playback interface."""
from math import isfinite, pi, sin
from cmath import rect


def radius(fs, t60, length=1):
    if not all(isfinite(x) and x>0 for x in (fs,t60,length)):
        raise ValueError("invalid time or distance")
    return 10**(-3*length/(fs*t60))


def advance(z, hz, t60, drive=0, fs=46875):
    if not 0<hz<.5*fs or not isfinite(abs(z)+abs(drive)):
        raise ValueError("invalid pole or drive")
    z += drive
    return z/max(1,abs(z))*rect(radius(fs,t60),2*pi*hz/fs)


def transfer(a,b,angle,gain=1):
    if not 0<=gain<=1 or not isfinite(abs(a)+abs(b)+abs(angle)):
        raise ValueError("unsafe coupling")
    c,s = rect(gain,angle).real,rect(gain,angle).imag
    return c*a-s*b,s*a+c*b


def contact(x,gap,restitution):
    if not all(map(isfinite,(x,gap,restitution))) or gap<0 or not 0<=restitution<=1:
        raise ValueError("invalid collision")
    return max(0,abs(x)-gap)*(1-restitution)


def check_body(ratios):
    for fs in (46875,48000):
        assert abs(radius(fs,1)**fs-.001)<1e-12
        assert abs(radius(fs,1,120)**(fs/120)-.001)<1e-12
        for ratio in ratios:
            z = 0j
            for j in range(1536):
                f = min(.319*fs,(55 if j%2 else 1100)*ratio)
                old = abs(z)
                z = advance(z,f,.1 if j%3 else 3,.7 if j in (8,768) else 0,fs)
                assert isfinite(abs(z)) and abs(z)<1
                if j<8:
                    assert z==0
                if j not in (8,768):
                    assert abs(z)<=old
    for fn,args in ((radius,(48000,0)),(radius,(0,1)),(radius,(1,1,-1)),
                    (advance,(0,24000,1)),(transfer,(0,1,1,1.001)),
                    (contact,(1,-1,1)),(contact,(float("inf"),1,.1))):
        try:
            fn(*args)
        except ValueError:
            continue
        raise AssertionError(args)
