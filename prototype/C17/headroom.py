"""Unsaturated demand in the Hinge side path. Arithmetic study only."""
from math import exp, pi


def cutoff(split_v):
    return 10**(-.2*(5-split_v)/.66)/(2*pi*51e3*1e-9)


def transient(key,peak,dt=1e-7):
    """Reverse an opposed pair from -peak to +peak, with both band gains at unity."""
    gain=1e6/(1e6+1500+120) if key=="P082-B" else 1.
    low=negative_r=-peak
    error=high=0.
    # A starts with a coherent steady-state sum. Its constant external
    # contribution remains in place while the internal error still runs.
    external=-peak if key=="P082-A" else 0.
    receiver=low+external
    max_error,max_receiver=0.,abs(receiver)
    alpha=1-exp(-dt/(51e3*22e-12))
    step=dt*2*pi*cutoff(0)
    for i in range(1,round(.0006/dt)+1):
        left=peak*(2*min(1.,i*dt/.0001)-1)
        negative_r+=alpha*(left-negative_r)
        side=(left+negative_r)/2
        error+=alpha*(low-side-error)
        low-=step*error
        high+=alpha*(-error-high)
        upper=external if key=="P082-A" else gain*error if key=="P082-B" else high
        receiver+=alpha*(low+upper-receiver)
        max_error=max(max_error,abs(error))
        max_receiver=max(max_receiver,abs(receiver))
    return max_error,max_receiver


def admissible(peak,mid,lean,trim):
    """Peak magnitudes including any insert. The internal limit precedes TRIM."""
    return (0<=peak<=2 and 0<=mid<=peak and 0<=lean<=mid and 0<=trim<=1
            and 1.05*(mid+lean+7.2*trim)+.1<=9)
