"""Offline population invariants and nominal math. No hardware or playback."""
import csv
import json
import math
from collections import Counter
from copy import deepcopy
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from .parts import API, ROOT

def read(name):
    return json.loads((ROOT/(name+".json")).read_text())

def reject(row,plan,identity):
    try:
        check_circuit(row,identity)
        API["reconcile"](row,plan)
    except ValueError:
        return
    raise AssertionError("mutation escaped")

def witnesses():
    for n,mask,duty in ((2,1,1),(3,1,1),(5,2,2),(7,4,3)):
        q=0
        highs=[]
        for _ in range(420):
            highs.append(bool(q&mask))
            terminal={2:q&1,3:q&2,5:q&4,7:(q&6)==6}[n]
            q=0 if terminal else q+1
        assert q==0 and sum(highs)==420*duty//n
        assert sum(x and not y for x,y in zip(highs,highs[-1:]+highs[:-1]))==420//n
    radius=[]
    for i in range(101):
        t=i/100
        radius.append(math.hypot(t,1-t)*(1+1.525*t*(1-t)))
    assert math.isclose(min(radius),.97669124,abs_tol=1e-7)
    assert math.isclose(max(radius),1.03138041,abs_tol=1e-7)
    assert 20*math.log10(max(radius)/min(radius))<1
    def duration(rc,u):
        return -rc*math.log1p(-(5+5*u)/35)
    assert abs(duration(100,2.5)-69.315)<.001
    assert abs(duration(5.1,2.5)+duration(10,2.5)-10.467)<.001
    # Dense edges do not queue. Only the first fresh edge after quiet can win.
    for pair in (False,True):
        ready=0
        accepted=[]
        for t in range(1000):
            if t<ready:
                continue
            accepted.append(t)
            ready=t+duration(5.1,2.5)+duration(100,2.5)+.070
            if pair:
                ready+=duration(10,2.5)+duration(5.1,2.5)
        assert accepted[1]==(84 if pair else 73)
    lp=lambda f:(1+(f/795.8)**2)**-1.5
    hp=lambda f:1/(1+(3386/f)**2)
    assert 20*math.log10(lp(8200)/lp(200)) < -60
    assert 20*math.log10(hp(8200)/hp(200)) > 47
    assert abs(2.5-(100/51)*2.55/2)<1e-12
    assert math.log(100)*1360*105e-9<.001
    return max(radius),min(radius)

def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    rows=read("records")
    plans=read("recipes")
    manifest=read("interfaces")
    ids=catalog()[1]
    assert {x["key"] for x in rows}==set(plans)==set(manifest)=={k for k,i in ids.items() if i["circuit_group"]=="C07"}
    assert len(rows)==15 and sum(len(x) for x in manifest.values())==159
    totals=Counter()
    for row in rows:
        key=row["key"]
        s,v=key.split("-")
        pop=row["population"]
        needs={n["id"]:n for n in pop["needs"]}
        fitted=Counter(i for line in pop["lines"] for i in line["instances"])
        assert fitted==Counter(needs.keys())
        with (ROOT/(key+".csv")).open(newline="") as f:
            expanded=list(csv.DictReader(f))
        assert Counter(x["instance"] for x in expanded)==fitted
        codes={i:line for line in pop["lines"] for i in line["instances"]}
        assert {c["id"] for c in manifest[key]}==set(ids[key]["controls"])
        for c in manifest[key]:
            line=codes[c["instance"]]
            assert c["id"] in line["controls"] and c["mpn"]==line["mpn"] and c["code"]==line["order_code"]
            assert c["role"]==needs[c["instance"]]["role"]
        assert len(pop["links"])*2==sum(n["kind"]=="mate" for n in needs.values())
        assert sum(n["kind"]=="ic" for n in needs.values())==len(pop["channels"])
        assert sum(n["kind"]=="socket" for n in needs.values())==(s=="P033")
        assert len({i for c in pop["channels"] for i in c["bypass"]})==sum(len(c["bypass"]) for c in pop["channels"])
        chips=Counter(l["mpn"] for l in codes.values())
        assert chips["SN74HC161PWR"]==4*(s=="P031")
        assert chips["LM13700MX/NOPB"]==2*(s=="P034")
        assert chips["NOISE2"]==(s=="P033")
        assert chips["SSI2130Q-RT"]==(s=="P035")
        assert chips["SSI2164S-TU"]==(s in ("P032","P033","P035"))
        assert chips["AD633ARZ-R7"]=={"P031":int(v=="B"),"P032":4+(v=="B"),"P033":1,"P034":3,"P035":2+(v=="A")}[s]
        assert ("modcap" in needs)==(key=="P035-B")
        assert ("secondramp" in needs)==(key=="P033-B")
        assert ("SUMseries" in needs)==(key=="P034-B")
        assert ("cutpull" in needs)==(key=="P031-B")
        assert ("HALFfilter" in needs)==(key=="P032-A")
        assert max(a["result"] for a in row["calculations"][-2:])<120
        for mutation in range(6):
            bad=deepcopy(row)
            p=bad["population"]
            if mutation==0:
                p["needs"].pop()
            elif mutation==1:
                p["needs"].append(p["needs"][0])
            elif mutation==2:
                p["channels"][0]["capacity"]+=1
            elif mutation==3:
                p["links"].pop()
            elif mutation==4:
                bad["controls"][0]["role"]="indicator"
            else:
                p["lines"][-1]["instances"].clear()
            reject(bad,plans[key],ids[key])
        totals.update(fitted=len(fitted),channels=len(pop["channels"]),pairs=len(pop["links"]),
                      used=sum(len(c["used"]) for c in pop["channels"]),
                      parked=sum(len(c["unused"]) for c in pop["channels"]))
    print("15 independent sets, 159 controls, 90 rejected mutations",dict(totals))
    print("Nominal witnesses passed, TURN max/min",witnesses())

if __name__=="__main__":
    main()
