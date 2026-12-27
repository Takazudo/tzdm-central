"""Check the physical allocation, including signal names and timing dependencies."""
from collections import Counter
from itertools import permutations, product
from math import exp, log
import re
from unittest.mock import patch

from prototype.C01.parts import Build
from prototype.shared.contract import catalog
from .build import create


def allocated(row):
    pop = row["population"]
    parts = {i: l["order_code"] for l in pop["lines"] for i in l["instances"]}
    pins = {n["id"]: n["terminals"].split(" · screened")[0] for n in pop["needs"]}
    jobs = [(parts[p["instance"]], j["slot"], j["function"])
            for p in pop["channels"] for j in p["used"]]
    return parts, pins, jobs


def output_paths(row):
    parts, pins, jobs = allocated(row)
    drivers = [fn for code, _, fn in jobs if code == "C2057327" and "drive o" in fn]
    edges = row["diagram"]["edges"]
    outputs = [c for c in row["controls"] if c["role"] == "output"]
    assert len(drivers) == len(outputs), "one named amplifier per output"
    for c in outputs:
        key = c["id"]
        sig = {"oACC": "LIVE", "oRAW": "ENV"}.get(key, key[1:]) if row["key"] == "P007-B" else key[1:]
        assert drivers.count(f"drive {key} from + {sig} and − {key}FB") == 1, (key, sig)
        source = ("hands" if sig in ("LIVE", "ENV") else
                  "path" if sig in ("CV","OPP","ACC","XCV","YCV","SUM","SCORE") else "time")
        assert sum(e["source"] == source and e["destination"] == "send" and
                   e["signal"] == sig for e in edges) == 1
        assert pins[c["instance"]] == f"T {key} tip, S ground, TN isolated"
        for part, code, terminals in (
            ("Limit", "C4049550", f"drive {key} to {key} tip"),
            ("Sense", "C122538", f"{key} tip to {key}FB"),
            ("Fast", "C163508", f"drive {key} to {key}FB"),
        ):
            assert parts[key+part] == code and pins[key+part] == terminals
    return len(drivers)


def held_paths(row):
    parts, pins, jobs = allocated(row)
    switches = Counter(fn for code, _, fn in jobs if code == "C2673384")
    amps = [fn for code, _, fn in jobs if code == "C2057327"]
    expected = Counter()
    for n in "1234":
        src = "NOTE"+n
        if row["key"] == "P006-B":
            expected[f"NOTE{n} through switch high on FADERS to CHORD{n}"] += 1
            expected[f"CV{n} through switch high on JACKS to CHORD{n}"] += 1
            src = "CHORD"+n
        h = "HELD"+n
        assert parts[h+"cap"] == "C2167479" and pins[h+"cap"] == f"{h} node to GND"
        assert pins[h+"limit"] == f"{src} to {h} feed"
        expected[f"{h} feed through switch high on SAMPLE to {h} node"] += 1
        expected[f"{h} drain through switch high on STOP to {h} node"] += 1
        assert f"{h} from + {h} node and − {h} unity feedback" in amps
        assert pins[h+"hi"] == f"{h} to {h} GPIO"
        for bus in (["CV", "OPP"] if row["key"] == "P006-A" else ["CV"]):
            expected[f"{h} through switch high on {bus}{n}sel to {bus} bus"] += 1
            assert f"{bus} from + {bus} bus and − {bus} unity feedback" in amps
    assert switches == expected, (switches - expected, expected - switches)


def phase_chain(row, graph):
    parts, pins, jobs = allocated(row)
    regs, value = graph(row)
    timers = {}
    for code, _, fn in jobs:
        if code != "C133954":
            continue
        m = re.fullmatch(r"(\w+) on (\w+) rise at B, A low, /CLR (\w+), inverse not\1", fn)
        assert m, fn
        q, trigger, clear = m.groups()
        timers[q] = (trigger, clear)
        assert pins[q+"R"] == q+" RXCX to 5V" and pins[q+"C"] == q+" CX to RXCX"
        assert (parts[q+"R"], parts[q+"C"]) == (
            ("C98220","C163508") if q.endswith("wrap") else ("C122538","C14663"))
    previous = None
    for phase in ("START","COMMIT","OPEN","JUDGE","REPORT"):
        assert parts[phase+"R"] == "C122538" and parts[phase+"C"] == "C163508"
        assert pins[phase+"C"] == phase+"RC to GND"
        feed = pins[phase+"R"].removesuffix(" to "+phase+"RC")
        if previous:
            assert feed == previous
        else:
            inputs = [k for k in regs if k.endswith("req")]
            for bits in product((0,1), repeat=len(inputs)):
                assert value(feed, **dict(zip(inputs,bits))) == any(bits)
        for state in (0,1):
            assert value(phase, **{phase+"RC":state}) == state
        previous = phase
    return regs, value, timers


def fork_reset(row, graph):
    regs, value, timers = phase_chain(row, graph)
    assert timers["WINDOW"] == ("REPORT","RUN")
    assert regs["lo"][1:] == regs["hi"][1:] == ["COMMIT","RUN"]
    for pos in range(4):
        state = dict(lo=pos&1, hi=pos>>1, RUN=1, WINDOW=0)
        if "arrival" in regs:
            data, clk, clear = regs["arrival"]
            assert (clk,clear) == ("JUDGE","RUN")
            state["arrival"] = value(data, **state)
        assert not value("HOME", **state)
        state["WINDOW"] = 1
        assert value("HOME", **state) == (pos == 0)
        # At any skew, reset must not create a new 0→1 at HOME. Vary both
        # address bits, the report register and the timer independently.
        for order in permutations([q for q in state if q!="RUN"]):
            pins = dict(state, RUN=0)
            last = value("HOME", **state)
            for name in order:
                pins[name] = 0
                level = value("HOME", **pins)
                assert not (level and not last), ("phantom HOME", pos, order, name)
                last = level
            assert not last
            pins["RUN"] = 1
            assert not value("HOME", **pins)
    assert "arrival" in regs


def match_timing(row, graph):
    regs, value, timers = phase_chain(row, graph)
    parts, pins, jobs = allocated(row)
    assert regs["agreed"][1:] == ["JUDGE","RUN"]
    assert all(regs["Q"+str(i)][1:] == ["CLKClean","RUN"] for i in range(4))
    assert all(parts[f"weight{i}idle"] == "C105578" for i in range(4))
    # Move 1010 → 0101. Old active levels full, newly enabled levels at ground.
    old = dict(Q0=1,Q1=0,Q2=1,Q3=0,DATA=0,flip=0)
    new = {"Q"+str(i): value(regs["Q"+str(i)][0], **old) for i in range(4)}
    assert list(new.values()) == [0,1,0,1]
    agreed = value(regs["agreed"][0], **new, BIT0=0,BIT1=1,BIT2=0,BIT3=1)
    assert agreed and not value("MATCH", agreed=agreed, WINDOW=0)
    assert value("MATCH", agreed=agreed, WINDOW=1)
    assert not value("MATCH", agreed=0, WINDOW=1)
    assert not value("MATCH", agreed=0, WINDOW=0)
    for i in range(4):
        assert pins[f"weight{i}idle"] == f"weight{i} bus to ground"
        assert any(f"high on Q{i} to weight{i} bus" in fn for _,_,fn in jobs)
    first = 5*30
    if timers["WINDOW"] == ("REPORT","RUN"):
        assert 2.5*exp(-first/100) <= .040, "MATCH before CV settles at earliest REPORT"
    assert timers == {"SETTLE":("REPORT","5V"), "WINDOW":("ready","RUN")}
    data, clk, clear = regs["ready"]
    assert (data,clk) == ("5V","notSETTLE")
    for run, report in product((False,True),repeat=2):
        assert value(clear, RUN=run,REPORT=report) == (run and report)
    # Walk both shot outputs and B inputs. A pending delay continues even
    # after a clear, while the ready register must stay held low.
    for cancel in (False, True):
        history = []
        ready = window = False
        last_clock = True  # complement of the initially idle first shot
        for run,report,settle in [(1,0,0),(1,1,1),(not cancel,1,1),
                                  (not cancel,not cancel,0),(not cancel,0,0),(1,0,0)]:
            env = dict(RUN=run, REPORT=report, notSETTLE=not settle)
            prev = ready
            if not value(clear, **env):
                ready = False
            elif not last_clock and env[clk]:
                ready = value(data, **env)
            last_clock = env[clk]
            if not env[timers["WINDOW"][1]]:
                window = False
            elif ready and not prev:
                window = True
            history.append(value("MATCH", agreed=agreed, WINDOW=window))
        assert history == [False]*3+[not cancel]*3
    # Guard against changing a summing leg, bus or sense source independently.
    names = ["NOW","AGE1","AGE2","AGE3"]
    for i,name in enumerate(names):
        assert pins[f"weight{i}leg0"] == f"{name} to weight{i}leg0 protected source"
        assert pins[f"CV{i}"] == f"weight{i} to CV node"
        assert parts[f"CV{i}"] == "C122538"
        assert any(fn == f"weight{i} from + weight{i} bus and − weight{i} unity feedback" for _,_,fn in jobs)
    earliest = first + 3000
    assert .557 < 2.5*exp(-first/100) < .559
    assert 413 < 100*log(2.5/.040) < 414
    # 125 pF budget, Rmax 1.01 MΩ, four outputs dropping from 5.01 V.
    assert 50 + 126.25*log(5.01/.005) + 2000 < earliest
    assert 5*200 + 2*10000 < 25000
    assert parts["oCVSense"] == "C122538" and parts["oCVFast"] == "C163508"


def grid_counters(row, graph):
    regs, value, timers = phase_chain(row, graph)
    _, pins_by_id, jobs = allocated(row)
    counters = [(slot, fn) for code, slot, fn in jobs if code == "C11349"]
    assert len(counters) == 2
    for axis, (slot, fn) in zip("XY",counters):
        assert slot == "14/13/15/3/2/4"
        m = re.fullmatch(r"Clock (\w+), inhibit (\w+), reset (\w+)\. Q0…2 are (.)Q0…2\. Pin 7 \4Q3 triggers wrap, Q4…9 and carry open", fn)
        assert m and m[4] == axis, fn
        tick, inhibit, reset = m.groups()[:3]
        assert inhibit == "GND" and not value(inhibit)
        assert timers[axis+"wrap"] == (axis+"Q3","RUN")
        assert regs[axis+"armed"][1:] == ["START","RUN"]
        bank = "COL" if axis=="X" else "ROW"
        for i in range(3):
            leg = f"{axis}CVleg{i}"
            assert pins_by_id[leg] == f"{bank}{i+1} to {leg} protected source"
            select, = [fn.split("high on ")[1].split(" to ")[0] for code, _, fn in jobs
                       if code=="C2673384" and fn.startswith(leg+" protected source through")
                       and fn.endswith(f" to {axis}CV bus")]
            for position,run,start,opened in product(range(3),range(2),range(2),range(2)):
                decoded = {f"{axis}Q{j}": j==position for j in range(3)}
                actual = value(select,RUN=run,START=start,OPEN=opened,**decoded)
                assert actual == bool(run and (not start or opened) and i==position)
        for stop, xwrap, ywrap in product((0,1),repeat=3):
            assert value(reset,RUN=not stop, STOP=stop,notXwrap=not xwrap,notYwrap=not ywrap) == bool(stop or (xwrap if axis=="X" else ywrap))
        for x,y,diag in product((0,1), repeat=3):
            pins = dict(XCLKreq=x,YCLKreq=y,DIAGreq=diag)
            armed = {a+"armed":value(regs[a+"armed"][0],**pins) for a in "XY"}
            trace = [value(tick,COMMIT=i,**armed) for i in (0,1,1,0)]
            want = bool((x if axis=="X" else y) or (diag and row["key"]=="P010-A"))
            assert trace == [False,want,want,False], (axis,tick,trace)
            for old in range(3):
                step = old + sum(a<b for a,b in zip(trace,trace[1:]))
                inputs = dict(notXwrap=True,notYwrap=True,STOP=False,RUN=True)
                inputs["not"+axis+"wrap"] = step!=3
                assert (0 if value(reset,**inputs) else step) == (old+want)%3


def mutations(graph):
    # Perturb the generator before expansion. A fully regenerated, internally
    # consistent ledger must still fail its independent electrical assertions.
    ids = catalog()[1]
    mux, job = Build.mux, Build.job
    def swapped(self, src, enable, dest):
        mux(self,"HELD2" if src=="HELD1" and dest=="CV bus" else src,enable,dest)
    def grounded(self, family, desc, block="path"):
        job(self,family,re.sub(r"^Clock \w+,","Clock GND,",desc) if family=="count" else desc,block)
    for k, name, fn, verify in (
        ("P006-Core","mux",swapped,held_paths),
        ("P010-Core","job",grounded,lambda r: grid_counters(r,graph)),
    ):
        with patch.object(Build,name,fn):
            row,_ = create(ids[k])
        try:
            verify(row)
        except AssertionError:
            continue
        raise AssertionError("accepted generator mutation "+k)
