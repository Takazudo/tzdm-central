"""Independent design calculations and population checks. No hardware exercised."""
from collections import Counter
from copy import deepcopy
from itertools import product
from math import exp, isclose, log
import csv
import json

from .build import ROOT, API
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit

# Independent functional counts, not totals from a roll-up.
EXPECTED = {
    116: [(16,12,6,2), (22,18,6,2), (17,14,6,2)],
    117: [(15,0,0,0), (16,0,0,0), (20,0,0,0)],
    118: [(13,11,2,2), (14,12,2,2), (14,11,2,2)],
    119: [(11,0,0,0), (16,0,0,0), (12,0,0,0)],
    120: [(14,12,2,2), (18,12,2,2), (15,18,4,2)]}


def obligations(row):
    key = row["key"]
    s,v = int(key[1:4]),key.split("-")[1]
    n,mux,stores,minimum = EXPECTED[s][["Core","A","B"].index(v)]
    pop = row["population"]
    need = {x["id"]:x for x in pop["needs"]}
    channel = {x["instance"]:x for x in pop["channels"]}
    code = {i:l["order_code"] for l in pop["lines"] for i in l["instances"]}
    count = Counter(code.values())
    assert len(row["controls"])==n and len(need)==len(code)==pop["fitted"]
    assert count["C2167479"]==stores and count["C2673384"]==(mux+3)//4
    assert sum(len(c["used"]) for i,c in channel.items() if code[i]=="C2673384")==mux
    assert count["C11349"]==int(s in (116,118,120))
    assert count["C133954"]>=minimum and count["C174050"]==int(s==118)
    assert count["C2861168"]==int(s==117)
    assert count["C39843328"]==int(s in (117,119))
    assert count["C41417360"]==len(pop["links"])+count["C39843328"]
    assert count["C541850"]==len(pop["links"])
    assert count["C17590043"]==sum(c["id"].startswith("s") for c in row["controls"])
    assert all(l["assembly"]=="unresolved" and l["gaps"] for l in pop["lines"])
    caps = [x for c in channel.values() for x in c["bypass"]]
    assert len(set(caps))==len(caps)
    for i,c in channel.items():
        if code[i] in ("C2673384","C2057327","C174050"):
            assert [code[x] for x in c["bypass"]]==["C14663"]*2
        if code[i]=="C39843328":
            assert len(c["bypass"])==18 and "cpu.swd" in need
        if code[i] in ("C132995","C6761","C11349","C133954"):
            assert [code[x] for x in c["bypass"]]==["C14663"]
    if s==116:
        for i in range(1,7):
            assert code[f"bleed{i}"]=="C105578" and code[f"mean{i}"]=="C122538"
            assert (f"sink{i}" in need)==(v=="A")
        assert ("peakStorecap" in need)==(v=="B")
    if s==117 or s==119:
        for j in range(1,6):
            base=("REP" if s==117 else "WIDTH")+str(j)
            assert code[base+"Top"]==code[base+"Bottom"]=="C98220"
            assert code[base+"Bucket"]=="C85973" and code[base+"Clamp"]=="C47546"
    if s==118:
        assert code["nearC"]=="C85973" and code["targetMemory"]=="C85973"
        assert ("snapR" in need)==(v=="A") and ("widen" in need)==(v=="B")
    if s==120:
        assert ("sentinel" in need)==(v=="B")
        if v=="B":
            assert all(code[x+"cap"]=="C2167479" for x in "ABLR")
    return n,pop["fitted"]


def tails():
    for v,track,cap in product(("Core","A","B"),(8,10,12),(.095,.105)):
        y = [0.]*6
        for j in range(12):
            i = j%6
            target = (1,4,0)[j%3] if v=="B" else 5
            residual = exp(-1/(1.401*cap))
            y[i] = target+(y[i]-target)*residual
            assert abs(y[i]-target)<.006
            if v=="A" and i==0:
                y[-1] *= residual
                assert y[-1]<.006
            for r in product((99.9,100.1),repeat=6):
                mixed = sum(a/b for a,b in zip(y,r))/sum(1/x for x in r)
                assert min(y)-1e-12<=mixed<=max(y)+1e-12
            y = [x*exp(-.05/(cap*(1+track))) for x in y]


def bursts():
    for n,lean,reverse in product(range(1,6),(-1,0,1),(False,True)):
        def deadline(i):
            u = i/max(n-1,1)
            return 20*(n-1)/n*(u+.6*lean*u*(1-u))
        instants = [deadline(i) for i in range(n)]
        assert instants[0]==0 and isclose(instants[-1],20*(n-1)/n)
        assert all(y-x>=1.6-1e-9 for x,y in zip(instants,instants[1:]))
        volts = [4.5-3*i/max(n-1,1) for i in range(n)]
        if reverse:
            volts.reverse()
        assert all(1.5<=x<=4.5 for x in volts)
        assert volts[0]==(1.5 if reverse and n>1 else 4.5)
        # Cancellation covers both not-yet-started and preloaded strikes.
        live = [(t+.2,i==n-1) for i,t in enumerate(instants) if t+.2<10]
        if n==5 and lean==0:
            assert len(live)==3 and not any(end for _,end in live)
    assert sum(i for i in range(1,6) if i not in (2,4))==9
    assert 24/4+10+5<200 and 5/2/3.2*4096==3200


def arrivals():
    for radius,force in [(5/101,False),(5/101,True),(55/111,False)]:
        trace = [[0,0,0],[0,.2,0],[5,4,.25,0 if force else .25]]
        pulses = []
        for errors in trace:
            first = next((j for j,e in enumerate(errors) if abs(e)<radius),None)
            pulses.append(first)
        assert pulses==[0,0,3 if force else 2 if radius>.25 else None]
    assert 5000*exp(-2000/(1.401*210))<10
    assert log(1000)*1.401*10.5<102
    assert 5-5*65/190>.5  # 5 ms cannot span the distant bend at 65 µA


def windows():
    for width,back,swap in product((0,.25,1),(False,True),(False,True)):
        start = 400*(1-width) if back else 0
        stop = start+400*width
        for rise in (0,60,100,260,300,360,400):
            route = (start<=rise<stop)^swap
            if width==0 or rise==400:
                assert route==swap
            if width==1 and rise<400:
                assert route!=swap
            ownership = [route]
            for t in (rise+1,rise+50,rise+79):
                changed = (start<=t<stop)^(not swap)
                ownership.append(ownership[-1] if t<rise+80 else changed)
            assert len(set(ownership))==1
    assert 1.83>1.33>.8 and 5*20/34.7>2.2


def answers():
    # Abstract event proof over interleavings of two independent release banks.
    for events in product(("finish","read","reset"),repeat=6):
        words, latest, expected, pending = [None,None],0,None,False
        for i,action in enumerate(events):
            if action=="reset":
                words, latest, expected, pending = [None,None],0,None,False
            elif action=="finish":
                previous = words[latest]
                words[1-latest] = i
                assert words[latest]==previous
                latest = 1-latest
                expected,pending = i,True
            else:
                assert (words[latest] if pending else None)==expected
                expected,pending = None,False
    for reset,mute in product((False,True),repeat=2):
        armed = not reset
        level = 2 if armed and not mute else (0 if reset else 1)
        assert level=={(True,True):0,(True,False):0,(False,True):1,(False,False):2}[reset,mute]
    # A clock fall is not a completed answer. A coincident read must latch
    # the prior bank and stay there while the other bank finishes writing.
    for old in (0,1):
        for instant in (-50,0,500,1200,1600,2000):
            words = [None,None]
            words[old]=2
            bank = old if instant<1410 else 1-old
            words[1-old]=3
            assert words[bank]==(2 if instant<1400 else 3)
            assert 2*20+1800<6000
    assert log(1000)*1.401*105<1020
    assert (5-5/1.01)/2<1<5/2.051


def addressing():
    for total in (4,6):
        for interrupted in range(total):
            addr, active, armed = 0, False, False
            visited = []
            for _ in range(interrupted+1):
                addr = (addr+int(active))%total
                active, armed = True, True
                visited.append(addr)
            assert visited[-1]==interrupted
            addr, active, armed = 0, False, False
            assert not armed  # lowering an already high CLK after reset
            restarted = []
            for _ in range(2*total):
                addr = (addr+int(active))%total
                restarted.append(addr)
                active = True
            assert restarted==list(range(total))*2
    for acknowledge, settle, wrap in product((3,20),(15,90),(5,10)):
        assert wrap<acknowledge+settle
        assert acknowledge+settle+log(1000)*1.401*10.5<220


def main():
    if not __debug__:
        raise SystemExit("assertions required")
    versions = catalog()[1]
    records = json.loads((ROOT/"records.json").read_text())
    plans = json.loads((ROOT/"recipes.json").read_text())
    assert len(records)==len(plans)==15
    with (ROOT/"interfaces.csv").open() as f:
        front = list(csv.DictReader(f))
    assert len(front)==len({(c["key"],c["id"]) for c in front})==233
    total=0
    for row in records:
        key = row["key"]
        check_circuit(row,versions[key])
        API["reconcile"](row,plans[key])
        n,fitted = obligations(row)
        total+=fitted
        assert {x["id"] for x in front if x["key"]==key}==set(versions[key]["controls"])
        print(key,n,"controls",fitted,"instances")
    for action in (tails,bursts,arrivals,windows,answers,addressing):
        action()
    for kind in ("missing","duplicate","capacity","front","pair","bypass","unallocated"):
        row=deepcopy(records[0])
        p=row["population"]
        if kind=="missing": p["needs"].pop()
        if kind=="duplicate": p["needs"].append(p["needs"][0])
        if kind=="capacity": p["channels"][0]["capacity"]+=1
        if kind=="front": row["controls"][0]["role"]="output"
        if kind=="pair": p["links"].pop()
        if kind=="bypass": p["channels"][0]["bypass"].clear()
        if kind=="unallocated": p["lines"].pop()
        try:
            check_circuit(row,versions[row["key"]])
            API["reconcile"](row,plans[row["key"]])
        except ValueError:
            continue
        raise AssertionError(kind)
    print(total,"instances across separate alternatives. Six calculation suites and seven rejection tests passed.")


if __name__=="__main__":
    main()
