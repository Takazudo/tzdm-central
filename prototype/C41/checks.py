"""Bounded scalar witnesses and record mutations for the Effects studies."""
from copy import deepcopy
from math import isfinite, sqrt
from pathlib import Path
from prototype.shared.contract import catalog, decode, digest, require
from prototype.shared.circuits import check_circuit
from .hardware import API

FS = 46875


def clip(x):
    if not isfinite(x):
        raise ValueError("invalid numeric input")
    return max(-1,min(1,x))


def blend(dry,wet,mix):
    if not 0 <= mix <= 1:
        raise ValueError("mix position")
    return (1-mix)*clip(dry)+mix*clip(wet)


def reject(f,*args):
    try:
        f(*args)
    except ValueError:
        return
    raise AssertionError(f"accepted mutation {f.__name__}")


def quarter(bpm):
    if not 80 <= bpm <= 200:
        raise ValueError("outside capture band")
    return 60/bpm


# Numeric witnesses use integer nanoseconds. Resolve each absolute timestamp
# before subtraction so a decimal edge at the inclusive limit stays there.
# This is arithmetic precision, not a hardware timing claim.
NS = 1_000_000_000
MIN_QUARTER = 300_000_000
MAX_QUARTER = 750_000_000


def within_two_percent(error, reference):
    return 50 * abs(error) <= reference


def track(stamps):
    last, pending, period = None, None, .4
    for stamp in stamps:
        t = round(stamp * NS)
        if last is None:
            last = t
            continue
        dt = t - last
        if dt < MIN_QUARTER:
            continue
        last = t
        if dt > MAX_QUARTER:
            pending = None
            continue
        if pending is not None and within_two_percent(dt - pending, pending):
            # Both candidates are already inside the inclusive capture range.
            period = (dt + pending) / (2 * NS)
        pending = dt
    return period


def controls():
    for bpm in (80,120,150,200):
        t=quarter(bpm)
        assert abs(track([0,t,2*t,2*t+.008,4*t,5*t,6*t])-t)<1e-9
        assert abs(track([0,t,2*t,4*t])-t)<1e-9
        for d in (1,2,4):
            assert 3515 <= round(t*FS/d) <= 35157
    assert quarter(150)==.4
    assert abs(track([0,.4,.8,1.1,1.4])-.3)<1e-9
    reject(quarter,201)
    reject(blend,0,0,-.01)
    reject(clip,float("nan"))
    # Impulse, two unequal bursts, bipolar ramp, opposed pair, overload and silence.
    bursts=[.3 if 3<=i<7 else -.17 if 19<=i<26 else 0. for i in range(37)]
    for x in ([1]+[0]*36, bursts, [(i-18)/18 for i in range(37)],[0]*37,[2,-2]):
        for a in x:
            assert blend(a,0,0)==clip(a) and blend(0,a,1)==clip(a)
            assert blend(a,-a,.5)==0
            assert all(abs(blend(a,3*a,t/32))<=1 for t in range(33))
    return bursts


def unit(x):
    rms=sqrt(sum(v*v for v in x)/len(x))
    return [v/rms for v in x] if rms else list(x)


def output_contract(row):
    key = row["key"]
    taps = {202:"WET",203:"TAP",207:"LATE",210:"WALL",213:"TOP",
            216:"PRE",217:"GRIT",219:"DIFF",228:"BAND"}
    n = int(key[1:4])
    if key.endswith("-A") and n in taps:
        flow = next(b["behavior"] for b in row["diagram"]["blocks"] if b["id"]=="clock")
        edges = flow.split(" · ")
        main = [e.partition("MIX → ")[2] for e in edges if "→ MIX → " in e]
        require(main==["OUT DAC L → driver"],key+" MIX must feed only OUT")
        tap = taps[n]+" DAC R → driver before MIX"
        require(sum(e.endswith(tap) and "MIX →" not in e for e in edges)==1,
                key+" missing independent DAC R")
    for ctrl in row["controls"]:
        if ctrl["id"] in {"oRAIL","oOPEN","oPHASE"}:
            require(ctrl["normal"].startswith("5 V idle") and "zero during reset or fault" in ctrl["normal"],
                    key+" high idle after startup")


def records(file):
    root=Path(file).resolve().parent
    def read(stem):
        return decode((root/(stem+".json")).read_text())
    rows,plans,locks=read("records"),read("recipes"),read("digests")
    _,ids=catalog()
    assert len(rows)==15 and len(set(locks.values()))==15
    for row in rows:
        key=row["key"]
        expected=ids[key]
        check_circuit(row,expected)
        assert digest(row)==locks[key]
        output_contract(row)
        broken=deepcopy(row)
        clock=next(b for b in broken["diagram"]["blocks"] if b["id"]=="clock")
        if "DAC R → driver before MIX" in clock["behavior"]:
            tap=next(c["label"] for c in row["controls"] if c["role"]=="output" and c["id"]!="oOUT")
            clock["behavior"]=clock["behavior"].replace("OUT DAC L",f"OUT/{tap} DAC")
            reject(output_contract,broken)
        for ctrl in broken["controls"]:
            if ctrl["id"] in {"oRAIL","oOPEN","oPHASE"}:
                ctrl["normal"]="Zero idle, TN isolated"
                reject(output_contract,broken)
        cal={a["subject"]:a["result"] for a in row["calculations"]}
        assert min(cal[x] for x in ("Hot margin","Free SRAM","Frame scheduling reserve"))>0
        assert cal["External ADC reserve"]>=0
        assert row["hold"] and row["tests"]=="NOT RUN"
        damaged=deepcopy(row)
        damaged["population"]["needs"].pop()
        reject(check_circuit,damaged,expected)
        damaged=deepcopy(row)
        damaged["diagram"]["edges"]=[]
        reject(check_circuit,damaged,expected)
        if key.endswith("-A"):
            reject(check_circuit,row,dict(ids[key[:-1]+"B"],key=key))
        API["reconcile"](row,plans[key])
    print(root.name, "ledger, fault mutations, cadence and MIX passed")
