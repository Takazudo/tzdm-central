"""Run from the root. Engineering arithmetic, model invariants and independent part floors."""
import csv
import json
from importlib import import_module
import math
from collections import Counter
from copy import deepcopy
from .build import ROOT, API, catalog, check_circuit
from . import regressions


def quadrature(rate, reverse=False):
    # One turn sampled at 2000 points. Piecewise diode drop in the servo,
    # ideal transconductance, no device mismatch or output shaping.
    k=(2.6+rate*100/51)*1.92
    dt=2*math.pi/k/2000
    x,y=5.,0.
    def f(a):
        return a/0.8-math.copysign(max(0,abs(a)/6-.55)/.02,a)
    def slope(a,b):
        return f(a)-k*b, f(b)+k*a
    peaks=[]
    for n in range(24000):
        if reverse and n==16000:
            k=-k
        dx,dy=slope(x,y)
        dx,dy=slope(x+dx*dt/2,y+dy*dt/2)
        x,y=x+dx*dt,y+dy*dt
        if n>=20000:
            peaks.append(math.hypot(x,y))
    return min(peaks),max(peaks)


def exchange(first,over):
    # Piecewise event model. Count each cycle to the next target and
    # debit the outgoing flight time once, even when the ramps differ.
    speed=[12.48,59.54]
    distance=[4.8]*2
    owner=first
    for event in range(100):
        duration=distance[owner]/speed[owner]
        assert duration>.007 and owner==(first+event)%2
        distance[owner]=9.6-speed[owner]*over
        owner=1-owner


def contour(x,k,p):
    t=min(x,5-x)
    return (2*t*k+(x-t)*p)/5


def math_tests():
    for rate in (0,2.5,5):
        for rev in (False,True):
            low,high=quadrature(rate,rev)
            print("orbit",rate,rev,round(low,4),round(high,4))
            assert 3<low<=high<6
    assert abs(math.hypot(2,2)/2-math.sqrt(2))<1e-8
    assert abs(5*math.exp(-10/1.05))<.001
    assert 0.2<math.exp(-math.pi*.35/math.sqrt(1-.175**2))<.5
    assert abs(-2+4*math.exp(-7/1.05)+2)<.01
    for first in (0,1):
        for dial in (0,.5,1):
            exchange(first,-.01*math.log(1-dial/2))
    assert math.isclose(5-.1,4.9)
    for knob in (0,2.5,5):
        span=.2*4.9/(5-knob*5/6)
        assert .19<span<1.18 and 2*span<2.36
    assert math.isclose(5/(5-5*5/6),6)
    for peak in (0,2.5,5):
        for knee in (0,1,4,5):
            forward=[contour(i/20,knee,peak) for i in range(101)]
            reverse=[contour(i/20,knee,peak) for i in reversed(range(101))]
            assert forward==reverse[::-1]
            assert (forward[0],forward[50],forward[-1])==(0,knee,peak)
    assert math.isclose(2*4.8*.2,1.92)


# These counts are derived from the signal equations and playing features.
# They protect against losing a whole obligation before the shared expansion.
# Per row: front, OTA sections, products, VCA cells, pulse sections,
# C0G stores, edge registers (DFF), and switched jack outputs.
FLOORS={
    56:[(9,2,5,0,0,4,0,2),(10,2,5,0,0,4,0,2),(10,2,5,0,0,4,0,3)],
    57:[(9,2,3,0,1,4,0,2),(10,2,3,0,1,4,0,2),(11,2,3,0,2,5,0,3)],
    58:[(9,2,2,0,2,8,2,3),(10,2,2,0,2,8,2,3),(10,2,2,0,2,8,2,3)],
    59:[(10,1,2,1,0,4,0,2),(12,1,2,1,0,8,2,2),(11,1,2,1,0,6,0,2)],
    60:[(10,0,3,0,0,2,0,3),(11,0,3,0,0,2,0,3),(11,0,3,0,0,2,0,3)]
}


def audit():
    adapter=import_module("prototype.panel-tools.adapter")
    manifest=json.loads((ROOT/"interfaces.json").read_text())
    plans=json.loads((ROOT/"recipes.json").read_text())
    rows=json.loads((ROOT/"records.json").read_text())
    identities={k:i for k,i in catalog()[1].items() if i["circuit_group"]=="C12"}
    assert len(rows)==15 and set(identities)==set(plans)==set(manifest)=={r["key"] for r in rows}
    assert sum(len(group) for group in manifest.values())==153
    for r in rows:
        k=r["key"]
        s=int(k[1:4])
        v=("Core","A","B").index(k.split("-")[1])
        pop=r["population"]
        check_circuit(r,identities[k])
        API["reconcile"](r,plans[k])
        regressions.check(k,plans[k],pop)
        items={i:l for l in pop["lines"] for i in l["instances"]}
        counts=Counter(l["order_code"] for l in items.values())
        uses=Counter()
        for pkg in pop["channels"]:
            c=items[pkg["instance"]]["order_code"]
            uses[c]+=len(pkg["used"])
            if c in ("C2865003","C2057327","C2673384","C77810","C174050","41019303"):
                assert len(pkg["bypass"])==2
                assert all(items[i]["order_code"]=="C14663" for i in pkg["bypass"])
        producers=[]
        for pkg in pop["channels"]:
            name=pkg["instance"]
            if name.startswith("time"):
                for slot in pkg["used"]:
                    output=slot["function"].split()[0]
                    producers.append(output)
                    if name.startswith(("timeff","timetime")):
                        producers.append("not"+output)
        assert len(producers)==len(set(producers)),k
        controls=manifest[k]
        seen=Counter(c["id"][0] for c in controls)
        actual=(len(controls),uses["C174050"],uses["C77810"],uses["41019303"],
                uses["C133954"],counts["C2167479"],uses["C6761"],seen["o"])
        assert actual==FLOORS[s][v],(k,actual)
        assert counts["C720648"]==uses["C174050"]
        assert counts["C47460"]==2+(s==59)
        assert counts["C41417360"]==counts["C541850"]==len(pop["links"])
        assert counts["C56407603"]==seen["i"]+seen["o"]
        for c in controls:
            assert items[c["instance"]]["mpn"]==c["mpn"]
            adapter.check_profile(c["id"],adapter.KINDS[c["role"]],c["mpn"],c["centre_zero"])
            assert all(len(t)<=7 for t in c["states"])
            if c["id"][0]=="s":
                name=c["label"]
                assert items[name+"meter"]["order_code"]=="C114662"
                assert items[name+"return"]["order_code"]=="C2500"
        assert max(c["result"] for c in r["calculations"][-2:])<96
        assert r["calculations"][-4]["result"]<20
        with (ROOT/(k+".csv")).open() as f:
            assert Counter(x["instance"] for x in csv.DictReader(f))==Counter(items.keys())
    regressions.reject_faults(plans,rows)
    for field in ("needs","channels","links","lines"):
        wrong=deepcopy(rows[0])
        wrong["population"][field].pop()
        try:
            check_circuit(wrong,identities[wrong["key"]])
        except ValueError:
            continue
        raise AssertionError(field+" omission accepted")
    print("15 populations and 153 controls, four omissions rejected, physical tests NOT RUN")


if __name__=="__main__":
    math_tests()
    audit()
