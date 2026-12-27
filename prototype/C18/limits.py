"""Block-level rejection cases. Units are SI except where named otherwise."""
from math import exp, pi, sqrt


def settled(edge):
    """Solve node balance with the one-sided drive and resistive bleed."""
    low,high=-.60,6.
    for _ in range(60):
        drive=(low+high)/2
        gain=10**(-max(0.,drive-.60)*5000/9700/.66)
        if gain*5/51000 + 5e-6 > edge/10000 + drive/1e6:
            low=drive
        else:
            high=drive
    return gain


def servo(command, dt=5e-9, bandwidth=10e6, feedback=66e-12, stray=20e-12):
    # Single dominant pole approximation for refSense. Positive cell current
    # enters refNull. Integrate both node charge and the negative TIA output.
    # Servo amplifier and unidirectional control driver are ideal apart from
    # the explicit compensation, bleed, two fixed diode drops and VC loading.
    w = 2*pi*bandwidth
    ref_null = sense = 0.
    drive = 5.
    peak = sink = ceiling = 0.
    dwell = int(round(.010/dt))
    for i in range(dwell+int(round(.001/dt))):
        edge = command if i < dwell else 0.
        vc = max(0.,drive-.60)*5000/9700
        gain = 10**(-vc/.66)
        current = gain*5/51000
        speed = -w*ref_null
        slope = (current - (ref_null-sense)/10000 + feedback*speed)/(feedback+stray)
        # Excess enters the drive output through the first half of steer.
        excess = (edge+sense)/10000 - 5e-6 + drive/1e6
        if drive<=-.60 and excess>0:
            sink = max(sink,excess)
        drive = max(-.60,drive-dt*excess/1e-9)
        ref_null += dt*slope
        sense += dt*speed
        peak = max(peak,abs(ref_null))
        ceiling = max(ceiling,vc)
        if i==dwell-1:
            plateau = gain
            assert abs(sense+current*10000)<1e-5
            assert abs(drive)<6
    return peak,plateau,sink,gain,ceiling


def ramp(dt):
    # Exact high-pass response to 20 V/ms for 0.2 ms, then a constant key.
    # Integrate the steered FAST store using midpoint excitation.
    tau=.01047
    duration=.0002
    filtered=20000*tau*(1-exp(-duration/tau))
    store=peak=when=0.
    for i in range(round(.010/dt)):
        t=(i+.5)*dt
        x=20000*tau*(1-exp(-t/tau)) if t<duration else filtered*exp(-(t-duration)/tau)
        if x>store:
            target=x*60/61
            store=target+(store-target)*exp(-dt*61/.060)
        else:
            store*=exp(-dt/.060)
        if store>peak:
            peak,when=store,t+dt*.5
    return filtered,peak,when


def run():
    # Falsify the old circuit at its adopted positive compliance boundary.
    for t in (1,2):
        edge=2*(exp(-t/7)-exp(-t/.51))
        surplus=(edge-.1)/10000-5/51000-5.1/1e6
        assert surplus>32e-6 and surplus*.001/1e-9>30
    print(f"Old reference excess at 2 ms {surplus*1e6:.3f} µA")
    for cmd in (1.45226,3.5,.54):
        peak,g,sink,released,vc=servo(cmd)
        assert peak<.1 and vc<3.3 and released<.01
        if cmd>.54:
            assert g>.99 and abs(sink-(cmd/10000-5/51000-5.6e-6))<1e-7
        else:
            assert .509<g<.511 and abs(g-settled(cmd))<1e-4
        print(f"{cmd} V for 10 ms: |refNull| peak {peak*1e3:.3f} mV, gain {g:.5f}, "
              f"sink {sink*1e6:.3f} µA, gain after 1 ms release {released:.6f}, peak VC {vc:.4f} V")
    # Smaller step, slower amplifier, low capacitance and extra source capacitance.
    peak,g,sink,released,vc=servo(3.5,2.5e-9,5e6,62.7e-12,50e-12)
    assert peak<.1 and g>.99 and sink>.00024 and released<.01 and vc<3.3
    print(f"Reduced-bandwidth screen: {peak*1000:.3f} mV")
    filtered,peak,when=ramp(1e-6)
    assert 3.96<filtered<4 and 3.078<peak<3.080 and .00265<when<.00269
    assert abs(ramp(.5e-6)[1]-peak)<1e-5
    limited=min(peak,500/171)
    assert 2.92<limited<2.93
    upper=5.01*100.1/(100.1+50.949+19.8)
    assert upper+.05<3 and (upper+.05)*22/122<.54
    print(f"KEY ramp: filtered {filtered:.4f} V, raw {peak:.4f} V at {when*1000:.3f} ms, limited {limited:.4f} V")
    # Simultaneously sampled complex amplitudes. Correct each separately.
    for f in (0,100,1000,5000):
        for c in (0,1e-9):
            def h(rs):
                return 1/(1+rs/100000+2j*pi*f*rs*c)
            if f==5000 and c:
                residual=abs(h(1500)*1.015-1)
                assert .046<residual<.047
                print(f"DC-only 5 kHz residual {100*residual:.4f}%")
            tip,rest,total=.8*h(1485),.2*h(1515),h(1500)
            corrected=tip/h(1485)+rest/h(1515)
            assert abs(corrected-1)<1e-12 and abs(total/h(1500)-1)<1e-12
            assert abs(corrected+.03-1)>.02
