"""Desk calculations only. No waveform renderer, firmware or hardware test."""
from collections import Counter
from itertools import product
from math import acos, cos, exp, log, pi, sin, sqrt
from .front import SIGNED_CV

FS = 46875
K = 51/61
SHUNT = 1/(1/2200 + 1/37400)


def poles(c1, c2, rb, conductance, regen):
    # y = amplifier output, m = T junction. See engineering.md for KCL.
    alpha = ((1/c1 + 1/c2)/rb - regen/c1)/2
    omega2 = conductance/(rb*c1*c2)
    if alpha <= 0 or omega2 <= alpha**2:
        raise ValueError("unstable or non-ringing tank")
    return sqrt(omega2-alpha**2)/(2*pi), 1/alpha


def duty(freq, c, tail, ron=120):
    # Compensate for the damping shift in the observed frequency.
    alpha = (1-K*tail)/(1e6*c)
    return (1e6*c*c*((2*pi*freq)**2+alpha**2) - 1/51000 - tail/500000)*(SHUNT+ron)


def duty_limits(low, high, c):
    # Independent worst bounds. Drop the positive alpha² term at minimum,
    # use maximum unregenerated damping at maximum. Allow ±0.005 timing error.
    small = .99e6*(.95*c)**2*(2*pi*low)**2 - 1/50949 - 1/495000
    large = 1.01e6*(1.05*c)**2*((2*pi*high)**2+(1/(.99e6*.95*c))**2) - 1/51051
    return small*.99*SHUNT-.005, large*(1.01*SHUNT+250)+.005


def corners(freq, c, tail):
    d = duty(freq, c, tail)
    if not 0.04 <= d <= .95 or not 0 <= tail <= 1:
        raise ValueError("duty outside calibrated window")
    values = []
    for u, v, r, load, mult, leg, on, delay in product((-1, 1), repeat=8):
        rb = 1e6*(1+.01*r)
        g = 1/(51000*(1+.001*load)) + tail/(500000*(1+.01*leg))
        g += (d+.005*delay)/(SHUNT*(1+.01*leg)+125*(1+on))
        # Bound all gain-setting errors by ±0.4%, including 10 kΩ at 1%.
        regen = K*(1+.004*mult)*tail/(500000*(1+.01*leg))
        values.append(poles(c*(1+.05*u), c*(1+.05*v), rb, g, regen))
    return values


def switched_pole(freq, c, tail):
    """Compose exact 2×2 homogeneous transitions over one ideal PWM period."""
    if not 0 <= tail <= 1 or not .04 <= duty(freq, c, tail) <= .95:
        raise ValueError("invalid PWM duty")
    d = round(3840*duty(freq, c, tail))/3840
    t = round(3840*tail)/3840
    points = sorted({0, d, t, 1})
    a, b, e, h = 1, 0, 0, 1
    for start, end in zip(points, points[1:]):
        dt = (end-start)/31250
        g = 1/51000 + (start < t)/500000 + (start < d)/(SHUNT+120)
        alpha = (1-K*(start < t))/(1e6*c)
        omega = sqrt(g/(1e6*c*c)-alpha**2)
        u = cos(omega*dt)*exp(-alpha*dt)
        v = sin(omega*dt)*exp(-alpha*dt)/omega
        # exp(A dt) = u I + v (A + alpha I)
        x, y, z, w = u-alpha*v, v*g/c, -v/(1e6*c), u+alpha*v
        a, b, e, h = x*a+y*e, x*b+y*h, z*a+w*e, z*b+w*h
    radius = sqrt(a*h-b*e)
    if not 0 < radius < 1 or abs(a+h) >= 2*radius:
        raise ValueError("nondecaying or real switched pole")
    return 31250*acos((a+h)/(2*radius))/(2*pi), radius


def bend(base, depth, fall, elapsed):
    return base*2**(depth*exp(-elapsed/fall)/12)


def signed_budget(add):
    # Resistances in kΩ. Every arm, including the extra parallel bias, varies independently.
    spans, shifts = [], []
    samples = {-5: [], 0: [], 5: []}
    for ri, ro, rb, rg, ref in product((19.8, 20.2), (19.8, 20.2), (99.9, 100.1),
                                       (9.9, 10.1), (4.99, 5.01)):
        bias = ri*(1/ro + 1/rb)
        divisor = 1 + bias + ri/rg
        for x in samples:
            samples[x].append((x + bias*ref)/divisor)
        shifts.append(.004*bias)
        spans.append(10/divisor)
    for x, nodes in samples.items():
        add(f"Signed CV at {x} V", "(Vin + b × REF) / (1 + b + Ri/Rg)", min(nodes), "V min",
            f"Maximum {max(nodes):.5f} V. b = Ri × (1/Roffset + 1/Rbias). All 32 independent corners.")
    lsb = 3.35/4096
    error = 1000*(10*lsb+max(shifts)*min(spans))/(min(spans)-lsb)
    add("Signed CV span", "min 10 / (1 + b + Ri/Rg)", min(spans), "V", "Fixed arms, full ±5 V sweep.")
    add("Signed CV calibration", "1000 × (10 LSB + max(b) × .004 × span) / (span − LSB)",
        error, "mV input", "Minimum span, ideal 12-bit ADC ≤3.35 V, ±4 mV reference change. Allow 11 mV additional error.")
    if min(samples[-5]) < .2 or max(samples[5]) > 2.65 or error+11 > 20:
        raise ValueError("signed CV headroom or calibration budget")


def check_math(b):
    n, v, add = b.idx, b.v, b.number
    if SIGNED_CV.intersection(b.scan):
        signed_budget(add)
    if n in (131, 133):
        kick = n == 131
        c = 30e-9 if kick else 10e-9
        times = [0, .9] if kick else [1.]
        endpoints = [40, 65, 65*1.45] if kick else [135, 180, 180*(1.70 if v == "A" else 1.5)]
        low, high = duty_limits(min(endpoints), max(endpoints), c)
        if low < .04 or high > .95:
            raise ValueError("calibrated shunt range")
        add("Required shunt minimum", "Gmin × .99 Rs − .005", low, "duty",
            "Gmin uses minimum Rb and C, maximum feed and feedback conductance, zero damping credit.")
        add("Required shunt maximum", "Gmax × (1.01 Rs + 250) + .005", high, "duty",
            "Gmax uses maximum Rb and C, upper bound on unregenerated damping and no feedback load credit.")
        screen = []
        for tail in times:
            for f in endpoints:
                d = duty(f, c, tail)
                grid = corners(f, c, tail)
                screen += grid
                lo, hi = min(x for x, _ in grid), max(x for x, _ in grid)
                add(f"Shunt at {f:g} Hz, return {tail:g}",
                    "(Rb C² ((2πf)² + α²) − 1/51000 − t/500000) × ((2200 ∥ 37400) + 120)",
                    d, "duty", f"Nominal 120 Ω switch. Raw corner grid {lo:.2f}…{hi:.2f} Hz. Calibrate per bridge.")
            add(f"Decay at return {tail:g}", "1000 Rb C / (1 − 51t/61)",
                1e9*c/(1-K*tail), "ms", "Amplitude 1/e. Separate from the short frequency change.")
        modes = [(f, *switched_pole(f, c, t)) for t in times for f in endpoints]
        add("PWM pole error", "max |switched frequency / target − 1| × 100",
            100*max(abs(actual/f-1) for f, actual, _ in modes), "%",
            "Ideal same-edge PWM, 3840 ticks, endpoint grid. No analog delay or charge injection.")
        add("PWM decay", "max √det(period transition)", max(r for _, _, r in modes),
            "ratio/period", "Require complex pair strictly inside unit circle. Check switching artefacts on bench.")
        add("Slowest corner", "1000 / min(α)", 1000*max(t for _, t in screen), "ms",
            "Sampled component extremes under the stated averaged model. Check switching residue independently.")
        width = .00072 if kick else .00021
        add("Single pulse scale", f"3.208 × {width} / (51000 × {c})", 3.208*width/(51000*c),
            "V", "Initial slope times duration at full accent from rest. Accumulated energy can exceed this.")
        add("Tank capture", "5 × (10 ∥ 10) / (20 + (10 ∥ 10))", 1, "V peak",
            "Reject above 5 V tank peak. Nominal 1.5 V peak ADC leaves 0.5 V. Check impedance and bias.")
        if kick:
            add("PUNCH window", "125 × 3840 / 120000", 4, "ms", "125 whole 31.25 kHz periods")
            if v == "A":
                add("CV at half span", "48 × 2^(5 × .05)", 48*2**.25, "Hz", "Before 40…65 Hz clamp.")
            if v == "B":
                add("Bridge brake", "30 nF × (1 MΩ ∥ 100120 Ω)", 30e-6/(1e-6+1/100120), "ms",
                    "Return disabled. Check pitch chirp during damping.")
                add("Envelope output", "3.208 × (1 + 10/20)", 3.208*1.5, "V", "PWM high, before cable.")
        elif v == "A":
            add("Maximum upper mode", "180 × 1.70", 306, "Hz", "Check after individual calibration.")
        elif v == "B":
            add("Noise antialias", "(1 + (2π × 46875 × 20 µs)²)^(−3/2)",
                (1+(2*pi*FS*20e-6)**2)**-1.5, "ratio", "Three buffered poles at the 93.75 kS/s Nyquist limit.")
            add("Auxiliary ADC", "4 × 93750", 375000, "conversions/s",
                "One discard and one retained conversion each for NOISE and one rotating control.")
    elif n == 132:
        add("Initial ceiling", "88 × 2^(24/12)", 352, "Hz", "CV included before depth clamp.")
        for fall in (8, 90):
            add(f"Residual at 900 ms, FALL {fall}", f"2400 exp(−900/{fall})",
                2400*exp(-900/fall), "cents", "BEND maximum, same BASE. Use phase telemetry late in decay.")
        if v == "A":
            add("Body knee", "1/4", .25, "triangle fraction", "Maximum drive before unit shaper knee.")
        if v == "B":
            add("Depth trim", "12 + 2.4 × (−5)", 0, "semitones", "Negative CV can flatten only the sweep.")
    elif n == 134:
        add("Upper reset frequency", "240 × 1.47 × 2^(9/12)", 240*1.47*2**.75, "Hz",
            "Both phases reset together. Both pitches bend.")
        if v == "A":
            add("Wide band separation", "6500/900", 6500/900, "ratio", "Cutoffs, not an ideal brick-wall split.")
        if v == "B":
            add("Normalled accent", "5 × 1000 / (1000 + 10)", 5*1000/1010, "V", "Account for 1 MΩ load. Calibrate or allow 1% loss.")
            add("Fastest step", "46875/30000", FS/30000, "frames", "Held bit transitions need fractional scheduling.")
    else:
        ratio = 1.85 if v == "A" else 1.65
        add("Upper square", f"640 × {ratio}", 640*ratio, "Hz", "Maximum including allowed modulation.")
        add("Highest retained partial", f"15 × 640 × {ratio}", 15*640*ratio, "Hz", "Before modulation. Verify spectral images.")
        if v == "A":
            add("Interval error", ".40 × .0025 + .04 × .020 + .0002", .40*.0025+.04*.020+.0002,
                "ratio", "RATIO travel, calibrated CV and residual allowance. Reject larger errors at any settled setting.")
            add("PAIR peak", ".35 × (1 + 1)", .35*2, "FS", "Coincident normalized peaks before gates. Opposite peaks cancel.")
            add("PAIR margin", ".80 − .35 × 2", .80-.35*2, "FS", "No limiter action allowed on PAIR.")
            add("PAIR loaded", ".70 × 2 × 22/10 × 100/101.5", .70*2*2.2*100/101.5,
                "V peak", "Nominal passband scaling at 100 kΩ. Verify reconstruction peaks separately.")
        if v == "B":
            add("Upper first drop", "24 × 1.5", 36, "ms", "Maximum, independent of 380 ms long decay.")
            add("Choke ramp", "1000 × 48/46875", 48000/FS, "ms", "Then clear both envelopes and filter.")


def budget(b, pop):
    q = Counter()
    for line in pop["lines"]:
        q[line["mpn"]] += line["qty"]
    add = b.number
    add("Trip up", "5/3 × 1.1", 5/3*1.1, "V", "Nominal zero collector low.")
    add("Trip down", "5/3 × 1.1 − .1 × 3.208", 5/3*1.1-.3208, "V", "Unloaded pull-up approximation.")
    add("ADC settling", "1.01 × 1.05 × 5000 × 10 nF × ln(8192)",
        1.01*1.05*50*log(8192), "µs", "Worst passive full-scale step to ½ LSB, neglect aperture and cable.")
    add("ADC spare", f"8 − {len(b.scan)}", 8-len(b.scan), "inputs", "GPIO40 onward in order "+", ".join(b.scan)+".")
    if SIGNED_CV.intersection(b.scan):
        add("Signed CV quantization", "3.208 / 4096 × 4.2", 3.208/4096*4.2, "V/code",
            "Nominal jack scale. Unipolar travel still uses 2.5 V full stroke.")
    else:
        add("Pitch quantization", "3.208 / 4096 / 2.5", 3.208/4096/2.5, "travel/code", "Ideal calibrated full stroke, excludes noise.")
    add("Output ceiling", ".8 × 2 × 22/10 × 100/101.5", .8*2*2.2*100/101.5, "V peak",
        "Nominal 100 kΩ load, 1.5 kΩ series. AC passband only.")
    add("Ballast fault", "24² / (1500 × .99)", 24**2/1485, "W", "Opposed rails. Verify thermal and driver SOA before any forced fault.")
    add("Block deadline", "120e6 × 16/46875", 40960, "cycles", "One core. Reserve 10240 for IO, arbitration and schedule jitter.")
    cycles = {131: 1320, 132: 1440, 133: 1640, 134: 1780, 135: 1820}[b.idx]
    add("Compute slack", f"30720 − 16 × {cycles}", 30720-16*cycles, "cycles/block",
        "Target allocation including variant, no benchmark. See engineering notes.")
    add("Conversion and buffers", "1000 × (17.4 + 20 + 32)/46875", 69400/FS, "ms",
        "Full duplex estimate. Excludes edge qualification, analog filters and PWM scheduling.")
    ref = .63 + .063*q["PTV09A-4025F-B104"] + 1.3
    dual = sum(q[m]*cost for m, cost in [("OPA4197IPWR", 6), ("OPA4191IPWR", 1),
                                         ("LM393BIPWR", 1), ("TMUX6112PWR", .1)])
    converted = (5.30*38+4.75*58)/(.8*11.3)
    add("Converted load", "(5.30 × 38 + 4.75 × 58)/(.8 × 11.3)", converted, "mA",
        "Conditional ceilings, 80% efficiency on each buck. Recheck light load and heat.")
    add("Reference", f".63 + .063 × {q['PTV09A-4025F-B104']} + 1.3", ref, "mA",
        "Track minima plus threshold, bias legs and inverter reserve.")
    add("Positive rail", f"{dual} + {converted:.5f} + {ref:.4f} + 2.31 + 1.2 + 7",
        dual+converted+ref+2.31+1.2+7, "mA", "ICs, converters, reference load, light, reference IQ and drive.")
    add("Negative rail", f"{dual} + 7 + 1", dual+8, "mA", "IC allocation, drive and bias reserve, magnitude.")
    larger = max(m["result"] for m in b.math[-2:])
    add("PTC margin", f"96 − {larger}", 96-larger, "mA", "Provisional continuous screen at 50 °C. Check startup separately.")
    if larger >= 96 or ref >= 10:
        raise ValueError("rail allocation exceeded")
