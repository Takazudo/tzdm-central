"""Electrical checks against populated rows, independent of the generators."""
from copy import deepcopy
from math import isclose, log
import re


def index(row):
    pop=row["population"]
    return ({i:l for l in pop["lines"] for i in l["instances"]},
            {x["id"]:x["terminals"] for x in pop["needs"]},
            {x["instance"]:x for x in pop["channels"]},
            {x["subject"]:x["result"] for x in row["calculations"]})


def brake_trace(events,*,old=False):
    # Integer microseconds. Model comparator outputs, RC crossings and ideal
    # NANDs. Evaluate clear-release triggering as well as the rising B edge.
    sensed=guard=lock=damp=False
    rearm=True
    expiry=0
    queue={t:dict(strike=s,damp=d) for t,s,d in events}
    starts=[]
    while queue:
        t=min(queue)
        edges=queue.pop(t)
        was_high=damp
        damp=edges.get("damp",damp)
        if "strike" in edges:
            strike=edges["strike"]
            if old:
                edges["sensed"]=strike
            else:
                # 70% rising, 20% falling, R and C at high corner.
                tau=(6.9 if strike else 2.2)*1.01*1.05
                delay=round(-tau*log(.3 if strike else .2))
                queue.setdefault(t+delay,{})["sensed"]=strike
        sensed=edges.get("sensed",sensed)
        quiet=not sensed
        keep=not (lock and damp)
        new_lock=not (quiet and keep)
        if new_lock!=lock:
            lock=new_lock
            delay=round(-2.2*1.01*1.05*log(.3 if lock else .2))
            queue.setdefault(t+delay,{})["guard"]=lock
        guard=edges.get("guard",guard)
        prev_clear=rearm
        rearm=not sensed if old else not guard
        if not rearm:
            expiry=t
        elif damp and (not was_high or not prev_clear) and expiry<=t:
            starts.append(t)
            expiry=t+26180
        yield t, t<expiry, tuple(starts)


def brake_cases():
    # Each tuple is (µs, STRIKE, DAMP). Edges of each jack are ≥1 ms apart.
    overlap=[(0,0,1),(5000,1,1),(6000,0,1),(9000,1,1),(10000,0,1),
             (40000,0,0),(42000,0,1)]
    assert list(brake_trace(overlap,old=True))[-1][2]==(0,6000,10000,42000)
    assert list(brake_trace(overlap))[-1][2]==(0,42000)
    # Both rise. A propagation-width pulse is allowed only at the attack.
    for skew in (-100,-10,-1,0,1,10,100):
        times=sorted({1000,1000+skew,3000,35000,37000})
        events=[(t,1000<=t<3000,1000+skew<=t<35000 or t==37000) for t in times]
        trace=list(brake_trace(events))
        assert all(not on for t,on,_ in trace if 1020<=t<37000)
        assert all(t<1020 or t==37000 for t in trace[-1][2])
        assert trace[-1][2][-1]==37000
    # Either falls first, or they fall together. Test a pulse contained
    # within STRIKE and DAMP rising exactly when STRIKE is released.
    for events in (
        [(0,1,1),(2000,1,0),(4000,0,0)],
        [(0,1,1),(2000,0,0)],
        [(0,1,0),(2000,1,1),(4000,1,0),(5000,0,0)],
        [(0,1,0),(2000,0,1),(4000,0,0)],
    ):
        trace=list(brake_trace(events+[(8000,0,1)]))
        assert all(t in (0,8000) for t in trace[-1][2])
        assert trace[-1][2][-1]==8000
    trace=list(brake_trace([(0,0,1),(1000,0,0),(2000,0,1),(30000,0,1),(32000,0,0),(34000,0,1)]))
    assert trace[-1][2]==(0,34000) and not dict((t,on) for t,on,_ in trace)[30000]


def brake_population(row):
    parts,ends,ic,calc=index(row)
    assert parts["interlock"]["mpn"]=="SN74HC132PWR"
    assert ic["interlock"]["bypass"]==["interlock5V"]
    assert {x["slot"]:x["function"] for x in ic["interlock"]["used"]}=={
        "1/2/3":"quiet = NAND(sensed,sensed)", "4/5/6":"LOCK = NAND(quiet,keep)",
        "9/10/8":"keep = NAND(LOCK,DAMP)", "12/13/11":"rearm = NAND(guard,guard)"}
    for key,src,dst in (("sense","STRIKE","sensed"),("guard","LOCK","guard")):
        assert parts[key+"R"]["order_code"]=="C114662"
        assert parts[key+"C"]["order_code"]=="C163508"
        assert ends[key+"R"].startswith(src+" to "+dst+" ·")
        assert ends[key+"C"].startswith(dst+" to GND ·")
    assert "1 low, 2 DAMP, 3 rearm, 13 BRAKE" in ends["damper"]
    assert "9 low, 10 STRIKE, 11 high, 5 strikePulse Q" in ends["damper"]
    assert calc["Clear assertion RC estimate"]<20


def line_population(row):
    parts,ends,ic,calc=index(row)
    version=row["key"].split("-")[1]
    # Decode the actual supplier codes. Reconstruct each gain without using
    # the design's resistor dictionary, formulas or proposed target fields.
    def ohm(i):
        return {"C122538":100000,"C98220":10000,"C861458":51000,
                "C105575":20000,"C105578":1000000,"C105588":100}[parts[i]["order_code"]]
    paths={slot["function"] for device in ic.values() for slot in device["used"]}
    for stage in ("pluck","picked","send"):
        assert stage+" from + GND and − "+stage+" virtual earth" in paths
    assert "pluck via on high to burst" in paths
    assert "picked Iin via pickGain to picked virtual earth" in paths
    assert ends["pickedfeed"].startswith("burst to picked Iin ·")
    assert ends["quiet"].startswith("burst to ground ·")
    ret={"Core":"feedback","A":"select","B":"restore"}[version]
    assert ends["sendin1r0"].startswith(ret+" to send virtual earth ·")
    assert ends["sendin0r0"].startswith("picked to send virtual earth ·")
    assert -ohm("sendfb")/ohm("sendin1r0")==-.5
    for i,src in enumerate(("noiseAC","EXC")):
        leg=f"pluckin{i}r0"
        assert ends[leg].startswith(src+" to pluck virtual earth ·")
        pluck=-ohm("pluckfb")/ohm(leg)
        picked=-ohm("pickedreturn")/ohm("pickedfeed")
        send=-ohm("sendfb")/ohm("sendin0r0")
        gain=pluck*picked*send
        assert (pluck,picked,send)==(-.1,-1,-.5)
        assert gain==calc["Open injection"]==-.05
        assert -2500*gain==calc["Noise alone"]==125
        load=1/ohm("quiet")+1/ohm("pickedfeed")
        assert isclose(calc["Loaded injection"],-2500*gain/(1+350*load),abs_tol=1e-6)
    repeat=10**(.2)*20/51
    overlap=-7500*gain/(1-repeat)
    reduced=overlap*10**(-40/51/.66)
    assert isclose(calc["Coherent overlap"],overlap,abs_tol=1e-6) and overlap>200
    assert isclose(calc["Reduced overlap"],reduced,abs_tol=1e-6) and reduced<200
    # Recount physical collector pulls including the two distinct A/B changes.
    pulls=[i for i in parts if i.endswith("pull") and "collector" in ends[i]]
    expected={"PLUCKpull","onpull"}|{"Core":set(),"A":{"straightpull"},"B":{"TOUCHpull"}}[version]
    assert set(pulls)==expected and all(parts[i]["order_code"]=="C99782" for i in pulls)
    assert ic["lineReg"]["bypass"]==["regInput","regOutput"]
    assert [parts[i]["order_code"] for i in ic["lineReg"]["bypass"]]==["C15849","C13585"]
    assert sum(p["mpn"]=="UA78L05ACDR" for p in parts.values())==1
    assert ohm("logicFilter")==100 and "logic.filter" not in parts
    current={"Core":20.76,"A":22.39,"B":21.89}[version]
    assert calc["Regulator input"]==current
    drop=current*101/1000
    watts=(current/1000)**2*101
    assert round(drop,4)==calc["Regulator feed drop"]
    assert round(watts*1000,4)==calc["Regulator feed loss"]
    terminal=ends["logicFilter"]
    assert f"{current} mA, {1000*watts:.4f} mW" in terminal
    match=re.search(r"screened at ([0-9.]+) V, ([0-9.]+) W at Rmin",terminal)
    assert match and isclose(float(match[1]),drop)
    assert isclose(float(match[2]),drop**2/99,rel_tol=2e-6)
    assert watts<drop**2/99<.08 and 11.3-drop>7


def regressions(rows):
    brake_cases()
    count=0
    for row in rows:
        key=row["key"]
        if key=="P046-A":
            check=brake_population
            cases=("lock","guard")
        elif key.startswith("P047-"):
            check=line_population
            cases=("old ratio","exc","return","sign","headroom","feed","allocation")
        else:
            continue
        check(row)
        for case in cases:
            bad=deepcopy(row)
            parts,_,ic,_=index(bad)
            if case=="lock":
                ic["interlock"]["used"][2]["function"]="keep = NAND(LOCK,STRIKE)"
            elif case=="guard":
                parts["guardC"]["order_code"]="C105620"
            elif case in ("old ratio","exc","return"):
                name={"old ratio":"sendin0r0","exc":"pluckin1r0","return":"sendin1r0"}[case]
                parts[name]["order_code"]="C105575" if case=="exc" else "C122538"
            elif case=="feed":
                next(x for x in bad["population"]["needs"] if x["id"]=="logicFilter")["terminals"]="VCC to regulator input · screened at 2 V, 0.040404 W at Rmin"
            else:
                field,value={"sign":("Open injection",.05),"headroom":("Reduced overlap",24),
                             "allocation":("Regulator input",22.39 if key=="P047-Core" else 20.76)}[case]
                next(x for x in bad["calculations"] if x["subject"]==field)["result"]=value
            try:
                check(bad)
            except AssertionError:
                count+=1
                continue
            raise AssertionError(key+" accepted "+case)
    assert count==23
    print("Brake overlap, coincidence and timeout plus three populated gain and feed paths passed,",count,"mutations rejected")
