"""Physical ledger mutation tests and ideal state exercises. Run as a module."""
import csv
import json
import re
from itertools import product
from copy import deepcopy
from math import exp, log
from collections import Counter
from prototype.shared.circuits import check_circuit
from prototype.shared.contract import catalog
from .parts import API,ROOT


def read(name):
    return json.loads((ROOT/(name+".json")).read_text())


def expect_failure(call):
    try:
        call()
    except ValueError:
        return
    raise AssertionError("mutation escaped validation")


def audit(row,identity,manifest,plan):
    key=row["key"]
    p=row["population"]
    check_circuit(row,identity)
    API["reconcile"](row,plan)
    needs={n["id"]:n for n in p["needs"]}
    ledger={i:l for l in p["lines"] for i in l["instances"]}
    assert set(ledger)==set(needs)
    with (ROOT/(key+".csv")).open() as f:
        lines=list(csv.DictReader(f))
    assert len(lines)==len(ledger)==p["fitted"]
    assert {r["instance"] for r in lines}==set(needs)
    assert all(r["mpn"]==ledger[r["instance"]]["mpn"] for r in lines)
    assert manifest==[dict(**c,mpn=ledger[c["instance"]]["mpn"],code=ledger[c["instance"]]["order_code"]) for c in row["controls"]]
    assert len(p["links"])*2==sum(n["kind"]=="mate" for n in needs.values())
    assert [c["id"] for c in row["controls"]]==identity["controls"]
    for c in manifest:
        assert c["id"] in ledger[c["instance"]]["controls"]
        assert next(r["control"] for r in lines if r["instance"]==c["instance"])==c["id"]
        assert c["label"]==c["id"][1:]
        if c["id"].startswith("i"):
            assert c["normal"]=="0 V"
        if c["id"].startswith("t"):
            assert len(set(c["states"]))==2
    counts=Counter(l["mpn"] for l in ledger.values())
    for prefix,mpn in [("s","PTL30-10R0-103B2"),("k","PTV09A-4025F-B104"),("b","PTV09A-4225F-B103"),
                       ("t","2MS1T1B1M2QES-5"),("io","HYCW-PJ301CM-146B")]:
        assert counts[mpn]==sum(c[0] in prefix for c in identity["controls"])
    assert counts["BCM857BS,115"]==counts["LM13700MX/NOPB"]
    assert counts["AD633ARZ"]==int(key.startswith(("P054","P055")))+int(key=="P055-B")
    assert counts["CGA5L2C0G1H104J160AA"]=={
        "P051":[21,21,42],"P052":[3,4,3],"P053":[30,30,32],"P054":[10]*3,"P055":[30]*3
    }[key[:4]][["Core","A","B"].index(key[5:])]
    for a in p["channels"]:
        assert len(a["bypass"])==(2 if ledger[a["instance"]]["mpn"].startswith(("OPA","LM13700","AD633","SSI","TMUX","UA78")) else 1)
    for kind in ("lost","repeat","channel","link","role","quantity","swap"):
        bad=deepcopy(row)
        q=bad["population"]
        if kind=="lost": q["needs"].pop()
        if kind=="repeat": q["needs"].append(q["needs"][0])
        if kind=="channel": q["channels"][-1]["capacity"]+=1
        if kind=="link": q["links"].pop()
        if kind=="role": bad["controls"][0]["role"]="input"
        if kind=="quantity": q["lines"][0]["qty"]+=1
        if kind=="swap":
            a,b=bad["controls"][:2]
            a["instance"],b["instance"]=b["instance"],a["instance"]
        expect_failure(lambda: (check_circuit(bad,identity),API["reconcile"](bad,plan)))


class State:
    """Evaluate the actual NAND equations and simultaneous register updates in the package ledger."""
    def __init__(self,row):
        self.logic={}
        self.reg={}
        self.state={}
        self.switches={}
        names=set()
        for a in row["population"]["channels"]:
            for s in a["used"]:
                f=s["function"]
                switch=re.fullmatch(r"(.+) through switch high on (\w+) to (.+)",f)
                if switch:
                    src,enable,dest=switch.groups()
                    assert (src,dest) not in self.switches
                    self.switches[src,dest]=enable
                gate=re.fullmatch(r"(\w+) = NAND\((\w+), (\w+)\)",f)
                ff=re.fullmatch(r"(\w+) samples (\w+) on tick rise. /CLR (\w+), /PRE high, complement (\w+)",f)
                if gate:
                    n,x,y=gate.groups()
                    assert n not in names
                    names.add(n)
                    self.logic[n]=(x,y)
                elif ff:
                    n,d,clr,inv=ff.groups()
                    assert n not in names and inv not in names
                    names.update([n,inv])
                    self.reg[n]=(d,clr)
                    self.state[n]=False
        self.inputs={x:False for x in "GATE RESET CLEAR SHAPED READY TAKE LIFT WAIT REPEAT peak below recovered separated high low highDone lowDone NEXT".split()}
        self.inputs.update({"GND":False,"5V":True,"POR":True,"tickRC":False})

    def value(self,n):
        if n in self.inputs:return self.inputs[n]
        if n in self.state:return self.state[n]
        if n.startswith("not") and n[3:] in self.state:return not self.state[n[3:]]
        a,b=self.logic[n]
        return not (self.value(a) and self.value(b))

    def closed(self,src,dest):
        return self.value(self.switches[src,dest])

    def step(self,num=6,**values):
        self.inputs.update(values)
        for _ in range(num):
            self.state={n:self.value(clr) and self.value(d) for n,(d,clr) in self.reg.items()}


def exercise(row):
    k=row["key"]
    m=State(row)
    if k.startswith("P051"):
        m.step(GATE=True,SHAPED=True)
        if k.endswith("-A"):
            assert not m.value("START")
            m.step(TAKE=True)
            m.step(TAKE=False)
        assert m.value("START")
        if k.endswith("-B"):
            assert not m.value("DELAYED")
            m.step(READY=True)
            assert m.value("DELAYED")
        m.step(GATE=False)
        assert not m.value("START")
    if k.startswith("P052"):
        # Vary the actual shot levels independently of their unqualified RC widths.
        for add,remove,clear,above,zero in product([False,True],repeat=5):
            sub=remove and k.endswith("-A")
            m.inputs.update(add=add,notadd=not add,remove=sub,notremove=not sub,
                            CLEAR=clear,above=above,zero=zero,near=True,overMark=True)
            positive=add and not (above or clear or sub)
            assert m.closed("sourcelimited","bucket")==positive
            assert m.closed("source","GND")!=positive
            assert m.closed("catchIn","bucket")== (above and not clear)
            assert m.value("LIMIT")== (not zero and not clear)
            if k.endswith("-A"):
                negative=sub and not (add or zero or clear)
                assert m.closed("sinklimited","bucket")==negative
                assert m.closed("sink","GND")!=negative
            if k.endswith("-B"):
                assert m.value("show")!=clear
    if k.startswith("P053"):
        for key,reset,zero,copy,mode in product([False,True],repeat=5):
            copy=copy and k.endswith("-B")
            m.inputs.update(GATE=key,RESET=reset,ZERO=zero,notZERO=not zero,
                            COPY=copy,notCOPY=not copy,LAST=mode,INVERT=mode)
            assert m.closed("ageInput","ageStore")== (key and not (reset or zero or copy))
            assert m.closed("agedump","GND")== (zero or reset)
            assert m.closed("fastRise","ENVE")== (key and not reset)
            if k[-1] in "AB":
                assert m.closed("effectiveAgeleg0","effectiveAgetap")==mode
                assert m.closed("effectiveAgeleg1","effectiveAgetap")!=mode
    if k.startswith("P054"):
        m.step(GATE=True,peak=True,WAIT=True,REPEAT=True,separated=True)
        assert m.value("fall")
        m.step(peak=False,below=True)
        if k.endswith("-B"):
            assert m.value("LOW")
            m.step(LIFT=True)
        assert m.value("recover")
        m.step(recovered=True,below=False)
        assert m.value("fall" if k.endswith("-A") else "resting")
        m.step(12,separated=False,below=True)
        assert m.value("resting")
        m.step(GATE=False)
        assert m.value("released") and not m.value("LOW")
    if k.startswith("P055"):
        m.step(NEXT=True)
        assert m.value("rising") and not m.value("FLAT")
        m.step(high=True)
        assert m.value("FLAT") and m.value("highRest")
        m.step(NEXT=False)
        m.step(high=False,NEXT=True)
        if not k.endswith("-A"):
            assert m.value("highRest")
            m.step(highDone=True)
        assert m.value("falling") and not m.value("FLAT")
        m.step(low=True)
        assert m.value("lowRest") and m.value("FLAT")
        m.step(low=False,lowDone=True)
        assert m.value("rising")
        m.step(RESET=True)
        assert not m.value("FLAT")


def limits():
    assert 6.91*1350*105e-9<.001
    assert 5*exp(-.014/(1865*1.05e-6))<.005
    assert 5*exp(-.005/(1865*210e-9))<.00002
    for f in (2,10):
        crest=sum(.32725*exp(-n/(.1*f)) for n in range(6))
        if f==2: slow=crest
        else: assert crest>1.2*slow
    def tail(t,inv=False):
        age=5*(1-exp(-max(0,t-.014)))
        v=min(3,(2+(5-age if inv else age))/2)
        return .5/(5-10*v/12)
    assert tail(.05)<tail(.5)<tail(5)==tail(10)
    assert tail(.05,True)>tail(5,True)
    assert .10<log(20/17.5)<.17
    assert 24**2/1485<.4
    assert 5/(100e3*.999)+5/(20e3*.99)<.00031


def main():
    plans=read("recipes")
    manifest=read("interfaces")
    rows=read("records")
    identities=catalog()[1]
    assert len(rows)==len(plans)==len(manifest)==15
    assert sum(map(len,manifest.values()))==153
    for row in rows:
        k=row["key"]
        audit(row,identities[k],manifest[k],plans[k])
        exercise(row)
    limits()
    print("PASS 15 populations, 153 controls, 105 rejected mutations, 192 charge and age cases, clocked paths and calculated limits. Hardware NOT RUN.")


if __name__=="__main__":
    main()
