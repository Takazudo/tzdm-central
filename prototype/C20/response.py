"""Reduced-order time and frequency checks, using populated values. No bench claims."""
import re
from math import exp, pi, sin, sqrt


def check(ok, message):
    if not ok:
        raise ValueError(message)


def value(parts, ref):
    spec = parts[ref]["value_spec"]
    match = re.match(r"([0-9.]+)\s*([kMn])", spec)
    if not match:
        raise ValueError(f"{ref} unrecognized value {spec}")
    return float(match[1]) * {"k": 1000, "M": 1e6, "n": 1e-9}[match[2]]


def endpoints(parts, span):
    floor, track, cap, sense, feedback = (
        value(parts, ref) for ref in ("tonefloor","partkFREQ","toneint","tonesense","tonefeedback"))
    # Threshold separation = supply span × sense/feedback.
    # Each half-ramp uses half supply as the voltage across the timing resistance.
    scale = 4 * cap * sense / feedback
    low, high = 1 / (scale * (floor + track)), 1 / (scale * floor)
    poles = [value(parts, tag+"feed") * value(parts, tag+"int") for tag in ("band","low")]
    centre = 1 / (2*pi*sqrt(poles[0]*poles[1]))
    fraction = 1 - (1 / (scale * centre) - floor) / track
    check(49 < low < 49.5 and 3330 < high < 3335, "tone endpoints")
    check(795 < centre < 797 and .95 < fraction < .96, "detector tuning")
    label = f"{low:.1f} Hz…{high/1000:.2f} kHz nominal, {centre:.0f} Hz near clockwise end"
    check(label == span, "FREQ manifest disagrees with parts")
    return low, high, centre, fraction


def supply_check(plan):
    local = {item["id"]:item for item in plan["local"]}
    for ref, item in local.items():
        if "allocation" not in item:
            continue
        # Read supply tokens independently of the packer's family mapping.
        terminals = item["need"]["terminals"]
        expected = set(re.findall(r"\b(?:VCC|VEE|5V|3V2)\b", terminals))
        check(expected and expected == set(item["rails"]), ref+" terminal/bypass rails")
        if item["selection"]["mpn"] == "SN74HC74PWR":
            check("14 5V 7 GND" in terminals and expected == {"5V"}, "flip-flop supply pins")
        for rail, name in item["rails"].items():
            cap = local[name]
            check(cap["need"]["terminals"] == ref+" "+rail+" to ground"
                  and cap["selection"]["order_code"] == "C14663"
                  and cap["stress"] >= {"5V":5.25, "3V2":3.4}.get(rail,12),
                  ref+" bypass value, destination or stress")


def old_response(step):
    """Counterexample. Original 10 µs integrating feedback, ideal full-wave source."""
    wave = [.1*sin(pi*i*step/500) for i in range(round(500/step))]
    h = z = first = 0.
    low, high = 1., 0.
    for cycle in range(2000):
        for x in wave:
            h, z = (h + step*(max(0.,x+z-.35)/150 - h/100000),
                    max(-.35,z+step*(x-h)/10))
            if cycle == 0:
                first = max(first,h)
            if cycle >= 1800:
                low, high = min(low,h), max(high,h)
    return first, low, high


def capture(parts, step, *, charge=.35, standby=.35, gbw=10, leak=0,
            rect=(1.,1.), offset=0, tail=0, stray=0, corner=0, amplitude=.1):
    """Volts and microseconds. Piecewise-linear diode, finite bandwidth, isolated memory."""
    check("peakComp" not in parts and parts["catch"]["mpn"] == "BAV199-7-F"
          and parts["standby"]["mpn"] == "BAV99,215", "peak topology")
    def scaled(ref, sign):
        pct = float(parts[ref]["tolerance"].strip("±%"))
        return value(parts,ref) * (1+sign*corner*pct/100)
    rf = scaled("peakGain",1)+scaled("peakSeries",1)
    gain = 1 + rf/scaled("peakReturn",-1)
    cap = scaled("memory",1)
    attack = scaled("attack",-1)*cap*1e6
    load = scaled("release",1)
    release = load*cap*1e6
    # Single dominant pole plus a lumped delay allowance for stray feedback pF.
    tau = gain/(2*pi*gbw) + rf*stray*1e-6
    n = round(500/step)
    wave = [amplitude*scale*sin(pi*i/n)+offset for scale in rect for i in range(n)]
    h = drive = first = reverse = 0.
    # Stop on a repeated 1 ms boundary state. The same cycle then repeats to 1 second.
    for cycle in range(1000):
        previous = h,drive
        low, high = 1.,0.
        for i,x in enumerate(wave):
            target = min(9.,max(x-standby,h+gain*(x-h)))
            next_drive = drive+min(10*step,max(-10*step,(target-drive)*step/tau))
            over = drive-h-charge
            if over>0:
                reverse = tail
            current_term = over/attack if over>0 or reverse>0 else 0.
            if over<=0:
                reverse = max(0.,reverse-step)
            h += step*(current_term-h/release-leak*1e-15/cap)
            drive = next_drive
            if cycle==0 and i<n:
                first = max(first,h)
            low, high = min(low,h), max(high,h)
        if max(abs(h-previous[0]),abs(drive-previous[1])) < 1e-12 and not reverse:
            break
    check(cycle<100 and drive<h+charge,"no settled trace or catch still on")
    # With no further drive, the constant leakage term discharges the memory too.
    drop = leak*1e-9*load
    quiet = (h+drop)*exp(-100000/release)-drop
    return first, low, high, quiet


def accepted(values):
    return all(.080 <= v <= .110 for v in values[:3]) and .025 <= values[3] <= .050


def transient_checks(parts):
    old = old_response(.25)
    check(old[0]>.11 and old[2]<.08, "old integrator must miss acquisition")
    print("Rejected 10 µs integrator, mV", [round(v*1000,3) for v in old])
    cases = {
        "nominal": {},
        "low": dict(charge=.90,standby=.90,gbw=6,leak=5,rect=(.975,.94),
                    offset=-.001,tail=3,stray=3,corner=-1),
        "high": dict(charge=.20,standby=.20,gbw=12,rect=(1.025,1.06),
                     offset=.001,corner=1),
    }
    for name,conditions in cases.items():
        a,b = [capture(parts,step,**conditions) for step in (.125,.0625)]
        check(accepted(a) and accepted(b),name+" acquisition or release")
        check(max(abs(x-y) for x,y in zip(a,b)) < .00005, "step convergence")
        print(name,"mV, first / settled min / max / 100 ms quiet", [round(v*1000,3) for v in b])
    check(not accepted(capture(parts,.125,leak=30)), "excess leakage must fail")
    check(capture(parts,.125,amplitude=.001)[2]==0, "the 1 mV floor must remain visible as a limitation")
