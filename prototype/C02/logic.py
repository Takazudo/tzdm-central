"""Event registers and combinational equations. Each expression consumes real sections."""
from functools import reduce
from prototype.C01.parts import Build


def xor_packages(b, jobs):
    f=dict(manufacturer="Texas Instruments",mpn="SN74HC86PWR",suffix="SN74HC86PWR",
           package="TSSOP-14 (PW)",supplier="DigiKey",order_code="296-8376-2-ND",
           value_spec="Four 2-input XOR gates",rating="2 to 6 V",tolerance="IC limits by parameter",
           assembly="unresolved",rationale="Compare four bits in parallel. Verify JLCPCB first, then Global Sourcing or consign the exact TI reel.",
           gaps=[dict(field="assembly",consequence="Cannot assume assembly from a distributor listing",
                      resolve="Check TI PW reel route and reject similarly named -TP")])
    def source(primary):
        fields="manufacturer mpn package "+("suffix value_spec tolerance rating" if primary else "supplier order_code")
        return dict(id="ti-hc86" if primary else "dk-hc86",date="2026-12-27",
            authority="manufacturer" if primary else "supplier",
            url="https://www.ti.com/lit/ds/symlink/sn74hc86.pdf" if primary else
                "https://www.digikey.com/en/products/detail/texas-instruments/SN74HC86PWR/377065",
            revision="SCLS100F April 2021" if primary else "Order listing 2026-12-27",
            locator="PDF index 2 p3 Pin Functions, index 3 p4 §6.2, PW addendum" if primary else "Manufacturer, package and tape and reel row",
            conditions=" · ".join(k+"="+f[k] for k in fields.split())+" · "+("5 V positive logic" if primary else "Reel identity only"),
            verdict="PASS - primary-source confirmed" if primary else "CONFIRMED - distributor identity only")
    pins=["1/2/3","4/5/6","9/10/8","12/13/11"]
    for i in range(0,len(jobs),4):
        key="xor"+str(1+i//4)
        cap=b.rc(key+"C","C100",key+" 5V to GND",block="time")
        used=[dict(slot=p,function=j) for p,j in zip(pins,jobs[i:i+4])]
        unused=[dict(slot=p,function="Inputs grounded, output open") for p in pins[len(used):]]
        b.plan["local"].append(dict(id=key,reason="Parallel mismatch and optional feedback polarity",
            test="Check all four binary pairs, then skew clocks relative to the strobe",
            need=dict(id=key,block="time",kind="ic",role="Bit parity",terminals="A/B/Y, 14 5V, 7 GND"),
            selection=f,sources=[source(True),source(False)],rails={"5V":cap},programming=None,
            allocation=dict(instance=key,capacity=4,used=used,unused=unused,bypass=[cap])))


def schmitt(b, src):
    # The allocator folds double logical negation. Explicitly request a second
    # gate here because edge slew is an electrical requirement.
    clean=src+"Clean"
    if not hasattr(b,"conditioned"): b.conditioned=set()
    if src not in b.conditioned:
        b.gate(b.neg(src),b.neg(src),clean)
        b.conditioned.add(src)
    return clean


def events(b, inputs, reset="RESET", *, settle=False):
    b.run(reset)
    arm=b.both("RUN","notWINDOW")
    req={key:b.reg(key+"req","5V",schmitt(b,key),arm) for key in inputs}
    event=reduce(b.either,req.values())
    b.delay(event,"START","R100")
    b.delay("START","COMMIT","R100")
    b.delay("COMMIT","OPEN","R100")
    b.delay("OPEN","JUDGE","R100")
    b.delay("JUDGE","REPORT","R100")
    trigger = "REPORT"
    if settle:
        # The delay must expire naturally. A falling clear on SETTLE would
        # also raise its complement, imitating a completed analog wait.
        b.job("time","SETTLE on REPORT rise at B, A low, /CLR 5V, inverse notSETTLE","time")
        b.rc("SETTLER","R100","SETTLE RXCX to 5V",block="time")
        b.rc("SETTLEC","C100","SETTLE CX to RXCX",block="time")
        trigger = b.reg("ready","5V","notSETTLE",b.both("RUN","REPORT"))
    b.timer("WINDOW",trigger,"R100","C100")
    return req


def name_gate(b, out, expr):
    b.gate(b.neg(expr),b.neg(expr),out)


def matrix(b, name, pairs):
    for i,(src,enable) in enumerate(pairs):
        leg=name+"leg"+str(i)
        b.rc(leg,"R15",src+" to "+leg+" protected source",12)
        b.mux(leg+" protected source",enable,name+" bus")
    b.rc(name+"idle","R1M",name+" bus to ground")
    return b.amp(name,name+" bus")


def mean(b, out, signals):
    for i,src in enumerate(signals):
        b.rc(out+str(i),"R100",src+" to "+out+" node",12)
    return b.amp(out,out+" node")


def fork(b: Build,v):
    req=events(b,["CLK","RETURN"] if v=="B" else ["CLK"])
    # Freeze the branch before any blanking. A RETURN-only event ignores this register.
    b.reg("decision",schmitt(b,"above"),schmitt(b,"CLK"))
    force=req.get("RETURN","GND")
    advance=b.neg(force)
    leap=b.both("decision",advance)
    b.reg("jump",leap,"COMMIT")
    # +1 toggles bit 0 and carries old bit 0. +2 holds bit 0 and toggles bit 1.
    def parity(x,y):
        z=b.gate(x,y)
        return b.gate(b.gate(x,z),b.gate(y,z))
    b.reg("lo",b.both(advance,parity("lo",b.neg(leap))),"COMMIT")
    b.reg("hi",b.both(advance,parity("hi",b.either("lo",leap))),"COMMIT")
    codes=[b.both(x,y) for x in ("nothi","hi") for y in ("notlo","lo")]
    enable=b.both("RUN",b.either(b.neg("START"),"OPEN"))
    sel=[b.both(x,enable) for x in codes]
    for family,out in (("V","CV"),("CUT","threshold")):
        matrix(b,out,[(family+str(j+1),pick) for j,pick in enumerate(sel)])
    if v=="A":
        mean(b,"selfSide",["CV","BIAS","+REF","+REF"])
        mean(b,"external",["PATH","GND","+REF","+REF"])
        mean(b,"trip",["threshold","GND","+REF","+REF"])
        matrix(b,"judgeInput",[("external",b.neg("SELF")),("selfSide","SELF")])
        # Match the decision-side switch attenuation.
        matrix(b,"judgeCut",[("trip","5V")])
        b.comparator("above","judgeInput","judgeCut")
    else:
        b.comparator("above","PATH","threshold")
    b.edge("path","time","above","open collector 5 V")
    b.edge("time","path",", ".join(sel)+(", SELF and complement" if v=="A" else ""),"one-hot selects")
    name_gate(b,"HIT","WINDOW")
    name_gate(b,"LEAP",b.both("jump","WINDOW"))
    if v=="B":
        arrival = b.reg("arrival",codes[0],"JUDGE")
        name_gate(b,"HOME",b.both(arrival,"WINDOW"))


def fingerprint(b: Build,v):
    events(b,["CLK"],"CLEAR",settle=True)
    sampled=schmitt(b,"DATA")
    jobs=[f"miss{i} = Q{i} XOR BIT{i}" for i in range(4)]
    good=[b.neg("miss"+str(i)) for i in range(4)]
    exact=reduce(b.both,good)
    if v=="A":
        # Store the age-3 comparison with the other three before that bit shifts out.
        token=b.reg("flip",b.both(exact,"INVERT"),"JUDGE")
        jobs.append("insert = "+sampled+" XOR "+token)
        sampled="insert"
    xor_packages(b,jobs)
    names=["NOW","AGE1","AGE2","AGE3"]
    for i,key in enumerate(names):
        q=b.reg("Q"+str(i),sampled if i==0 else "Q"+str(i-1),schmitt(b,"CLK"))
        matrix(b,"weight"+str(i),[(key,q)])
    mean(b,"CV",["weight"+str(i) for i in range(4)])
    b.reg("agreed",exact,"JUDGE")
    name_gate(b,"MATCH",b.both("agreed","WINDOW"))
    b.edge("time","path","Q0…3","weight enables")
    if v=="B":
        mean(b,"SCORE",good)
        b.comparator("enough","SCORE","MIN")
        b.edge("time","path",", ".join(good),"agreement levels")
        b.edge("path","time","enough","open collector 5 V")
        b.reg("NEAR",schmitt(b,"enough"),"JUDGE")


def grid(b: Build,v):
    inputs=["XCLK","YCLK"]+(["DIAG"] if v=="A" else [])
    req=events(b,inputs)
    enable=b.both("RUN",b.either(b.neg("START"),"OPEN"))
    picks=[]
    for axis,family in (("X","COL"),("Y","ROW")):
        step=req[axis+"CLK"]
        if v=="A": step=b.either(step,req["DIAG"])
        # Latched before COMMIT. Request fall cannot create another count.
        b.reg(axis+"armed",step,"START")
        tick=b.both(axis+"armed","COMMIT")
        roll=b.timer(axis+"wrap",axis+"Q3","R10","C1")
        reset=b.either("STOP",roll)
        b.job("count",f"Clock {tick}, inhibit GND, reset {reset}. Q0…2 are {axis}Q0…2. Pin 7 {axis}Q3 triggers wrap, Q4…9 and carry open","time")
        selected=[b.both(enable,axis+"Q"+str(i)) for i in range(3)]
        picks.extend(selected)
        matrix(b,axis+"CV",[(family+str(i+1),x) for i,x in enumerate(selected)])
    mean(b,"SUM",["XCV","YCV"])
    b.reg("origin",b.both("XQ0","YQ0"),"JUDGE")
    name_gate(b,"HOME",b.both("WINDOW","origin"))
    b.edge("time","path",", ".join(picks),"column then row selects")
    if v=="A":
        b.reg("diagonal",req["DIAG"],"START")
        name_gate(b,"MOVE",b.both("WINDOW","diagonal"))
    if v=="B":
        b.comparator("over","SUM","LIMIT")
        b.edge("path","time","over","open collector 5 V")
        b.reg("HIGH",schmitt(b,"over"),"JUDGE")
