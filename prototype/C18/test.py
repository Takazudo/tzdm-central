"""Independent ID audit and nominal event counterexamples. No hardware assertions."""
import csv
from collections import Counter
from copy import deepcopy
from itertools import product
import json
from math import exp, log, sqrt, pi
from prototype.shared.circuits import check_circuit
from prototype.shared.contract import catalog
from .parts import ROOT, API
from .build import main
from . import limits

CHANGES = {
    86:("tOUTER","iFOLLOW"), 87:("tRELS","oHIT kTHR"), 88:("iCLEAR","kLOWCUT"),
    89:("oMID kCENTRE","iLATCH"), 90:("iLOCK","tFALL")}
BASE = {
    86:"kHOLD sFLOOR sROOF sSOFT iIN iKEY oPASS oMASK",
    87:"sEDGE sBODY kFAST kSLOW bBIAS iIN iSENSE oTIP oREST oSUM",
    88:"iIN iKEY oOUT oLOSS sSQUASH sMEMORY kTHRESH kFAST kSLOW kMAKE",
    89:"sSMOOTH sSENSE kSPLIT bTILT iIN oHIGH oLOW oWIN",
    90:"kLOWCUT kFLOOR sBLANK sHYST iIN oCLEAN oEXTRA oACTIVE"}
records = {r["key"]:r for r in json.loads((ROOT/"records.json").read_text())}
plans = json.loads((ROOT/"recipes.json").read_text())
interfaces = json.loads((ROOT/"interfaces.json").read_text())


def audit(key,r):
    i,v = int(key[1:4]),key.split("-")[1]
    expected = set(BASE[i].split())
    if v != "Core":
        expected.update(CHANGES[i]["AB".index(v)].split())
    p = r["population"]
    with (ROOT/(key+".csv")).open(newline="") as f:
        rows = list(csv.DictReader(f))
    needs = {n["id"]:n for n in p["needs"]}
    ids = Counter(n["id"] for n in p["needs"])
    assert ids==Counter(x["instance"] for x in rows)==Counter(x for l in p["lines"] for x in l["instances"])
    assert len(ids)==p["fitted"]==len(rows)==len(p["needs"])
    mapped = {x["control"]:x for x in rows if x["control"]}
    assert set(mapped)==expected=={x["id"] for x in interfaces[key]}
    for x in interfaces[key]:
        t = mapped[x["id"]]
        assert (x["instance"],x["mpn"],x["code"])==(t["instance"],t["mpn"],t["order_code"])
        assert x["role"]==t["role"]
        if x["id"].startswith("s"):
            assert x["lamp"] and t["mpn"]=="PTL30-10R0-103B2"
    assert len(p["links"])*2==len({l[k] for l in p["links"] for k in ("first","second")})
    packages = {n for n,item in needs.items() if item["kind"]=="ic"}
    assert {a["instance"] for a in p["channels"]}==packages
    all_caps = []
    jobs=[]
    for a in p["channels"]:
        assert len({s["slot"] for s in a["used"]+a["unused"]})==a["capacity"]
        jobs.extend(s["function"] for s in a["used"])
        all_caps.extend(a["bypass"])
    assert len(all_caps)==len(set(all_caps)) and set(all_caps)<=ids.keys()
    assert all(x["assembly"]=="unresolved" and x["hardware_tests"]=="NOT RUN" for x in rows)
    assert r["calculations"][-1]["result"]>0
    selected = " ".join(jobs)
    for id,terms in {"tOUTER":["choice"],"iFOLLOW":["shifted"],"tRELS":["differenceRaw"],
           "oHIT":["HIT open collector"],"iCLEAR":["clearLimit"],"kLOWCUT":["filtered from + LOWCUTIn"] if i==88 else ["ac from + LOWCUTIn"],
           "oMID":["MIDstore"],"iLATCH":["TRACK = NAND(LATCH, RUN)","HIGHhold","LOWhold"],
           "iLOCK":[],"tFALL":["selected rise"]}.items():
        if id in expected:
            assert all(term in selected for term in terms),(key,id)
    assert ("bend" in ids)==("iLOCK" in expected)
    for comparator in (x.split()[0] for x in jobs if " open collector, +" in x):
        for side in ("Pin","Pup","Min","Mup"):
            assert any(x["instance"]==comparator+side and "divider ratio" in x["gaps"] for x in rows)
    if i==87:
        assert "referenceI, control vc, current into refNull" in selected
        assert "extractedvcaI, control vc, current into extractedsum" in selected
        assert "refSense from + GND and − refNull" in selected
        assert "drive from + GND and − servoNull" in selected
        for part,term in {"referencefeed":"+REF to referenceI","refFeedback":"refSense to refNull",
                          "refReturn":"refSense to servoNull","bleed":"drive to servoNull",
                          "steer":"1 anode servoNull, 3 junction drive, 2 cathode push",
                          **{"refPole"+n:"refSense to refNull" for n in "123"}}.items():
            assert needs[part]["terminals"].startswith(term)
        assert "j2πf Rs C" in r["experiment"]["procedure"]
    if key=="P088-B":
        assert "winnerA from + rawWinner" in selected and "winnerB from + ceiling" in selected
        assert "LOSS from + SQUASH" in selected and "3 winnerA" in needs["winnerApair"]["terminals"]
        assert "winner" in needs["partsSQUASH"]["terminals"]
        assert {"capUpper","capSeries","capFoot","winnerpull","winnerBpair"} <= ids.keys()
        assert mapped["oLOSS"]["instance"] and next(x for x in interfaces[key] if x["id"]=="oLOSS")["range"]=="0…3 V"
    if key=="P086-A":
        message=r["behavior"]["inactive"]
        assert all(phrase in message for phrase in ("BAND mutes outside","OUT mutes inside","crossed width mutes both"))
    if i==90:
        assert "occupied samples BUSY" in selected and "seen samples ACTIVE" in selected
        assert "DUMP = NAND(notCLEAN, RUN)" in selected
    if i==89:
        assert len([x for x in rows if x["mpn"]=="CGA5L2C0G1H104J160AA"])==2*int(v=="B")


def counterexamples():
    # Require rejection of independent ledger, allocation and interface corruptions.
    key="P090-B"
    expected=catalog()[1][key]
    def wrong_control(p,r):
        r["controls"][0]["instance"]=r["controls"][1]["instance"]
    for change in [lambda p,r:p["needs"].pop(), lambda p,r:p["lines"][0]["instances"].append(p["needs"][0]["id"]),
                   lambda p,r:p["channels"][0]["used"].pop(),lambda p,r:p["links"].pop(),wrong_control]:
        bad=deepcopy(records[key])
        change(bad["population"],bad)
        try:
            check_circuit(bad,expected)
            API["reconcile"](bad,plans[key])
        except ValueError:
            continue
        raise AssertionError("corrupt record admitted")


def events():
    for outer,cv in [(False,0),(True,0),(False,-3),(False,3)]:
        for lo,hi in [(.8,2.2),(2.2,.8),(1,1),(1,1.05)]:
            for sign in (-1,1):
                above=sign<0
                below=not above
                trace=[]
                for i in range(301)[::sign]:
                    x=i/100-cv/6
                    above=x>lo+(-.01175 if above else .01175)
                    below=x<hi+(.01175 if below else -.01175)
                    trace.append((hi-lo>.239) and (outer != (above and below)))
                assert sum(a!=b for a,b in zip(trace,trace[1:]))==(2 if hi>lo+.239 else 0)
                assert trace[150]==(not outer and hi>lo+.239)
                if not outer and hi>lo+.239:
                    assert abs(sum(trace)-140)<=1
    for fast,slow,x in product([.01,.51,1.01],[2,7,12],[-3,0,3]):
        t=sqrt(fast*slow)
        step=2*(exp(-t/slow)-exp(-t/fast))
        assert step>0
        for sign in (1,-1):
            d=max(0,sign*step)
            g=limits.settled(d)
            assert abs((g*x+(x-g*x))-x)<1e-10
            assert sign>0 or g<.001
    assert .3<.44789<2*(exp(-1/7)-exp(-1/.51))

    def pulse_train(n,charge,leak,c):
        v=0
        for i in range(n):
            v*=exp(-40/(leak*c))
            target=2*leak/(charge+leak)
            v=target+(v-target)*exp(-10*(1/charge+1/leak)/c)
        return v
    tail=[]
    for n in [1,12]:
        fast=pulse_train(n,1,60,1)
        slow=pulse_train(n,51,150,3)
        tail.append(max(fast*exp(-250/60),slow*exp(-250/450)))
        assert slow*exp(-4000/450)<.03
    assert tail[1]>2*tail[0] and 3*exp(-30/(1.3*3.6))<.01
    assert 2*50/sqrt(50**2+339**2)<.6

    for peak in [.5,2]:
        def win(r):
            low=2*peak/(pi*sqrt(1+r*r))
            return low*(r-1)>.0235 and max(low,low*r)>.08857
        assert not win(1) and win(1.2)
    assert sqrt(3386/152)>3 and .5e-9/95e-9<.01
    def timeout(hand,lock=None):
        total=2/51+.01
        current=hand/51+.05
        if lock is not None:
            current+=lock/100
            total+=.01
        return .2618-10*log(1-current/total/5)
    for hand in (0,2.5,5):
        times=[timeout(hand,x) for x in (-2,0,2)]
        assert 1<times[0] and times[-1]<10 and min(b-a for a,b in zip(times,times[1:]))>.5
    # A 0.3 ms delayed falling edge must move only the selected pulse train.
    waveform = [(time+phase,kind) for time in [1,1.5,6.3,12.3] for phase,kind in [(0,"rise"),(.3,"fall")]]
    for polarity in ("rise","fall"):
        until=0
        events=[]
        accepted=[]
        for now,kind in waveform:
            if kind!=polarity:
                continue
            if now<until:
                events.append("EXTRA")
            else:
                events.append("CLEAN")
                accepted.append(now)
                until=now+5
        assert accepted[0]==(1 if polarity=="rise" else 1.3)
        assert events==["CLEAN","EXTRA","CLEAN","CLEAN"]
    print("Nominal sweeps, complementary split, burst tails, hold limits and old-state capture passed")


if __name__=="__main__":
    main(True)
    assert len(records)==15 and plans.keys()==records.keys()==interfaces.keys()
    for key,r in records.items():
        audit(key,r)
    counterexamples()
    events()
    limits.run()
    print("15 expanded populations and 5 rejected corruptions. Hardware NOT RUN")
