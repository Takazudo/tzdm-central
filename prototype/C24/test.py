"""Independent design calculations and population checks. No hardware exercised."""
from collections import Counter
from copy import deepcopy
from itertools import product
from math import exp, isclose, log
import csv
import json

from .build import ROOT, API
from .studies import window_us
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit

# Independent functional counts, not totals from a roll-up.
EXPECTED = {
    116: [(16,12,6,2), (22,18,6,2), (17,14,6,2)],
    117: [(15,0,0,0), (16,0,0,0), (20,0,0,0)],
    118: [(13,11,2,2), (14,12,2,2), (14,11,2,2)],
    119: [(11,0,0,0), (16,0,0,0), (12,0,0,0)],
    120: [(14,12,2,2), (18,12,2,2), (15,18,4,2)]}


def rejects(check, *args):
    try:
        check(*args)
    except AssertionError:
        return
    raise AssertionError(f"{check.__name__} accepted {args!r}")


def control_names(version, text):
    assert ("CUT" in text)==(version=="A")
    assert ("PEAK" in text)==(version=="B")


def check_chain(gates, registers, signal, request):
    assert gates.count(f"{signal}Inv = NAND({signal}, 5V)")==1
    assert gates.count(f"{signal}Edge = NAND({signal}Inv, 5V)")==1
    assert sum(x.startswith(request+signal+"Edge ") for x in registers)==1
    assert not any(f"on {signal} rise" in x for x in registers)


def regulator_evidence(row):
    lines = row["population"]["lines"]
    parts = {i:l["order_code"] for l in lines for i in l["instances"]}
    assert parts["logic.ic"]=="C87360"
    assert parts["threshold.top"]=="C105575" and parts["threshold.foot"]=="C98220"
    assert row["hold"] and row["tests"]=="NOT RUN"
    failure = row["behavior"]["failure"]
    assert "C87360 minimum load HOLD" in failure and "1…40 mA output" in failure
    gates = {x[1:-5] for x in parts if x.startswith("i") and x.endswith(".pull")}
    dividers = {name for name in gates if name+"Top" in parts}
    expected = {"CLK","RST"} if row["key"].startswith(("P117","P119")) else set()
    if row["key"].startswith("P119"):
        expected.add("TEXT")
    if row["key"]=="P119-B":
        expected.add("SWAP")
    assert dividers==expected
    for name in dividers:
        assert parts["i"+name+".pull"]=="C99782"
        assert parts[name+"Top"]=="C98220" and parts[name+"Bottom"]=="C105575"
    entries = [x for x in row["calculations"] if x["subject"]=="C87360 static subtotal"]
    assert len(entries)==1
    entry = entries[0]
    assert all(gate in entry["assumptions"] for gate in gates)
    assert "Minimum load HOLD" in entry["assumptions"]
    # Independent nominal subtotal and adverse high-current corner, both partial.
    conductance = 1/30000+len(dividers)/34700
    assert entry["units"]=="mA" and isclose(entry["result"],5000*conductance,abs_tol=5e-7)
    assert 5250*conductance/.99<1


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
    values = {x["subject"]:x["result"] for x in row["calculations"]}
    if s==116:
        ties = row["behavior"]["simultaneous"]
        control_names(v,ties)
        control_names(v,(ROOT/row["analysis"]).read_text())
        control_names(v,json.dumps(row))
        for absent in ({"PEAK","CUT"}-{"A":{"CUT"},"B":{"PEAK"}}.get(v,set())):
            rejects(control_names,v,ties+" "+absent)
        assert 10.9<values["Loaded overwrite error"]<11.1
        for i in range(1,7):
            assert code[f"bleed{i}"]=="C105578" and code[f"mean{i}"]=="C122538"
            assert (f"sink{i}" in need)==(v=="A")
        assert ("peakStorecap" in need)==(v=="B")
    if s==117:
        assert values["Latest commit"]==24 and values["Lead remaining"]==26
        assert isclose(values["Loaded ACC"],4.5/1.015,abs_tol=1e-6)
    if s==119:
        assert values["First interior opening"]==values["Last interior closure"]==50
        assert values["Settled GATE margin"]==29.6
    if key in ("P118-A","P120-B"):
        def functions(order):
            return [x["function"] for i,c in channel.items() if code[i]==order for x in c["used"]]
        gates, registers = functions("C132995"), functions("C6761")
        assert count["C132995"]==(14 if s==118 else 21)
        chains = [("SNAP","snapPulseReq samples 5V on ")] if s==118 else [
            ("deferHigh","take samples pending on "),("present","patched samples ")]
        for signal,request in chains:
            check_chain(gates,registers,signal,request)
            direct = [x.replace(signal+"Edge",signal) for x in registers]
            rejects(check_chain,gates,direct,signal,request)
            rejects(check_chain,[x for x in gates if not x.startswith(signal+"Inv =")],registers,signal,request)
        if s==120:
            assert any("NAND(RUN, presentEdge)" in x for x in gates)
        pull = 4700 if s==118 else 10000
        assert isclose(values["Collector rise before Schmitt"],pull*1.01*1e-4*log(9),abs_tol=1e-6)
        assert values["Logic feed"]<20 and values["Positive rail"]<96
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
            scale = 990/(990+1.401)
            residual = exp(-1.05/(1.401*scale*cap))
            y[i] = target*scale+(y[i]-target*scale)*residual
            assert abs(y[i]-target)<.0111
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
    assert 5/2/3.2*4096==3200


def serial_contract(edge, old_end, start, stop, settled, hit, event="enabled", command=4.5):
    # Nanoseconds. All assertions apply at the captured edge, including mute.
    assert start>=max(edge,old_end+2000)
    assert stop-start==6000 and stop-edge<=24000
    assert settled-stop<=150000 and settled<=edge+174000
    assert (hit is None)==(event in ("muted","reset"))
    assert command==0 if hit is None else command in (1.5,4.5)
    if hit is not None:
        assert edge+200000<=hit<=edge+210000 and settled<hit


def cancellation():
    base = 80000000
    falls = [base+125+i*250 for i in range(24)]
    assert falls[0]-base>=13 and base+6000-falls[-1]>=10
    assert 2000>=max(160,1000)
    # Include the samples just before and after each falling edge and SYNC rise.
    offsets = [1000,6000]+[t-base+d for t in falls for d in (-1,0,1)]
    for offset,service,event in product(offsets,(0,10000),("enabled","muted","reset")):
        edge = base+offset
        old_end = base+6000
        start = max(edge+service,old_end+2000)
        stop = start+6000
        command = 4.5 if event=="enabled" else 0
        hit = edge+200000 if command else None
        serial_contract(edge,old_end,start,stop,stop+150000,hit,event,command)
        if offset==1000 and service==0:
            assert (start,stop)==(80008000,80014000)
            assert hit==(80201000 if event=="enabled" else None)
    # A competing write already running at the end of the service allowance.
    serial_contract(0,16000,18000,24000,174000,200000)
    rejects(serial_contract,1000,6000,1000,7000,157000,201000)  # overlap
    rejects(serial_contract,1000,6000,8000,14000,164000,200000)  # stale hit
    rejects(serial_contract,0,16000,18000,24000,174001,200000)
    rejects(serial_contract,0,16000,18000,23875,173875,200000)  # no hold
    for reason in ("muted","reset"):
        rejects(serial_contract,0,16000,18000,24000,174000,200000,reason,0)
        rejects(serial_contract,0,16000,18000,24000,174000,None,reason,4.5)
    serial_contract(0,16000,18000,24000,174000,200000,"enabled",1.5)
    assert .078<4.5-4.488/1.01515<.080


def clock_budget(collector_pf, inputs, stray_pf, transition_ns):
    assert collector_pf<=100 and 10*inputs+stray_pf<=50
    assert transition_ns<=100<400<=500


def conditioning():
    assert log(9)*10.1*22.5<500<log(9)*10.1*23
    clock_budget(100,1,40,19)
    clock_budget(100,2,30,100)
    rejects(clock_budget,101,1,40,19)
    rejects(clock_budget,100,2,31,19)
    rejects(clock_budget,100,1,40,101)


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


def interior(duration,period):
    assert min(duration,period-duration)>=50
    assert min(duration,period-duration)-10-10.4>=29.6


def windows():
    for period in (20000,20001,400000,4000000):
        spans = [window_us(code,period) for code in range(3201)]
        assert spans==sorted(spans)
        assert spans.count(0)==spans.count(period)==81
        for code in range(81,3120):
            interior(spans[code],period)
            ideal = period*(code-80)/3040
            assert abs(spans[code]-min(period-50,max(50,ideal)))<=.5
    assert window_us(1600,20001)==10001
    assert window_us(88,20000)==53 and window_us(3112,20000)==19947
    rejects(interior,7,20000)
    rejects(interior,19993,20000)
    # Each test uses its own 200 µs TEXT pulse. BACK and SWAP are separate options.
    for code,(back,swap) in product((81,3119),((False,False),(True,False),(False,True))):
        duration = window_us(code,20000)
        start = 20000-duration if back else 0
        stop = start+duration
        short_open = code==81
        first = 0 if short_open!=back else 19950
        for offset in (0,1,40,49):
            rise = first+offset
            route = (start<=rise<stop)^swap
            assert route==(short_open^swap)
            # Service can occur on the other side of the boundary.
            if offset==49:
                delayed = ((rise+10)%20000)
                assert route!=((start<=delayed<stop)^swap)
            # The same input held across the boundary retains its route.
            owner = route
            for tick in (rise+1,rise+10,rise+199,rise+200):
                if tick==rise+200:
                    owner = None
                assert owner==((short_open^swap) if tick<rise+200 else None)
        boundary = (first+50)%20000
        assert (start<=boundary<stop)!=short_open
    for width,(back,swap) in product((0,.25,1),((False,False),(True,False),(False,True))):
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
    for old,closure,delay in product((0,1),(1050,1400,1800),(3,20)):
        commit = closure+delay
        assert 953<=commit-100<commit+100<=1920
        for instant in (-50,0,500,commit-101,commit+101,2000):
            words = [None,None]
            words[old]=2
            bank = old if instant+20<commit else 1-old
            words[1-old]=3
            assert words[bank]==(2 if instant<commit else 3)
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
        regulator_evidence(row)
        rejects(regulator_evidence,dict(row,behavior=dict(row["behavior"],failure="")))
        wrong = deepcopy(row["calculations"])
        subtotal = next(x for x in wrong if x["subject"]=="C87360 static subtotal")
        subtotal["result"] += 7  # counting regulator overhead toward output load
        rejects(regulator_evidence,dict(row,calculations=wrong))
        n,fitted = obligations(row)
        total+=fitted
        assert {x["id"] for x in front if x["key"]==key}==set(versions[key]["controls"])
        print(key,n,"controls",fitted,"instances")
    for action in (tails,bursts,cancellation,conditioning,arrivals,windows,answers,addressing):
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
    print(total,"instances across separate alternatives. Eight calculation suites, 15 minimum-load checks with 30 rejections and seven population rejection tests passed.")


if __name__=="__main__":
    main()
