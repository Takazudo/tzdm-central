"""Independent time-law examples and ledger checks, no hardware execution."""
from copy import deepcopy
import csv
from importlib import import_module
import json
from math import isclose, log, exp
import sys

from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from .build import ROOT, API
from . import review

# Core, A, B in that order. Retain discrete expectations across regeneration.
# Fitted, pairs, front, package count, allocated, parked, bypass.
EXPECTED = [
    (187,8,9,31,91,11,40), (209,9,10,34,103,11,45), (265,9,10,45,139,10,60),
    (118,9,8,16,34,11,22), (128,10,9,18,42,11,24), (140,9,10,21,48,13,28),
    (207,7,12,37,104,12,45), (299,9,17,64,200,14,75), (251,7,13,42,122,12,54),
    (186,7,8,33,95,13,43), (206,8,9,38,113,11,48), (212,7,9,37,111,11,48),
    (173,7,10,13,27,6,39), (184,7,11,14,28,7,40), (185,7,12,14,30,7,41)
]


def clocks():
    # Independent estimates in ms. Check each reported witness.
    d = 0.7*22*.1
    late = [d + p*(500-d) for p in (.25,.5,.75)]
    assert all(abs(x-y)<2 for x,y in zip(late,[125,250,375]))
    assert [(2.5+sign)/5 for sign in (1,-1)] == [.7,.3]
    dead = 2*d+.007
    peak = 5*(300.77175-dead)/(400-dead)
    assert abs(peak-3.75)<1e-6
    # The slow maximum storage corner sets the aperture requirement.
    assert log(1000)*(1515+350)*105e-6 < d*.99*.95
    assert log(1000)*(1001+350)*105e-6 < 1.4*.99*.95
    assert 1.18/95*1000 < 12.43 and 16.4/95*1000 > 170
    one, two = (5*2**i for i in (6,7))
    assert (one,two) == (320,640)
    fast, slow = (1-exp(-20/(r*40)) for r in (9.75,19.75))
    assert .049<fast<.051 and .024<slow<.026
    assert 1e-6/40e-6 < .026
    tol = -100*log(1-1/22)
    streak = 0
    lock = []
    for interval in (2,2,8,2,2,2):
        streak = streak+1 if interval<tol else 0
        lock.append(streak>=3)
    assert lock == [False]*5+[True]
    settings = [.0904,.3964,.1924,.6004]
    offsets = [0.154+100*(p+.01)/1.02 for p in settings]
    events = sorted((round(t),i+1) for i,t in enumerate(offsets))
    assert events == [(10,1),(20,3),(40,2),(60,4)]
    replay = [e for e in events if e[0]<30]+[(t+30,j) for t,j in events]
    assert replay == [(10,1),(20,3),(40,1),(50,3),(70,2),(90,4)]
    value = 4e6/(1e6+2200+350)
    assert round(value,2)==3.99 and max([3,4])==4
    mirror = .154+100*(.75+.01)/1.02
    assert abs(mirror+(.154+100*.26/1.02)-100.308)<.001
    widths = [40,120,80]
    stored = [t*5/(2e6*100e-9*1000) for t in widths]
    assert [60]+[round(u*40) for u in stored[:-1]] == [60,40,120]
    rest = 1.5*stored[1]*40
    assert 90<rest and round(rest)==180 and 30<120
    for ceiling,want in [(5,[1,2,-1]),(2.5,[1,1.5,-.5])]:
        seq = [0]+[min(ceiling,u) for u in stored]
        assert [round(b-a,3) for a,b in zip(seq,seq[1:])] == want
    def accent(n,shift=False):
        return 1.25*sum((n+int(shift and div>3))%div==0 for div in (2,3,5,7))
    assert [i for i in range(1,16) if accent(i)>1.875]==[6,10,12,14,15]
    assert [i for i in range(1,16) if .625<accent(i)<1.875]==[2,3,4,5,7,8,9]
    assert accent(4,True)==2.5 and accent(6,True)==3.75
    assert [i for i in range(1,421) if accent(i)==5]==[210,420]
    return [late[1],30,peak,one,two,tol,replay[-1][0],value,mirror,stored[1],
            rest/40,stored[2]-stored[1],accent(6),accent(6,True),accent(7)-.625]


def validate(row, plan, ident):
    check_circuit(row,ident)
    API["reconcile"](row,plan)


def audit(panel=False):
    if not __debug__:
        raise RuntimeError("Assertions required")
    read = lambda name: json.loads((ROOT/(name+".json")).read_text())
    rows, plans, interface = map(read,("records","recipes","interfaces"))
    review.audit(rows)
    ids = {k:i for k,i in catalog()[1].items() if i["circuit_group"]=="C03"}
    assert list(ids)==[r["key"] for r in rows]==list(plans)==list(interface)
    if panel:
        adapter = import_module("prototype.panel-tools.adapter")
    for row,expect,result in zip(rows,EXPECTED,clocks(),strict=True):
        k = row["key"]
        validate(row,plans[k],ids[k])
        pop = row["population"]
        channels = pop["channels"]
        assert tuple([pop["fitted"],len(pop["links"]),len(row["controls"]),len(channels)]+
                     [sum(len(ch[f]) for ch in channels) for f in ("used","unused","bypass")])==expect,k
        assert isclose(row["calculations"][0]["result"],result,abs_tol=.001),k
        for calc,limit in zip(row["calculations"][-4:],(10,20,96,96)):
            assert 0<calc["result"]<limit
        with (ROOT/pop["csv"]).open(newline="") as f:
            entries = list(csv.DictReader(f))
        parts = {e["instance"]:e for e in entries}
        assert len(entries)==len(parts)==pop["fitted"]
        assert set(parts)=={n["id"] for n in pop["needs"]}
        assert all(e["mpn"] and e["order_code"] and json.loads(e["gaps"]) for e in entries)
        controls = {c["id"]:c for c in row["controls"]}
        for c in interface[k]:
            assert {a:c[a] for a in controls[c["id"]]}==controls[c["id"]]
            e = parts[c["instance"]]
            assert (c["mpn"],c["code"],c["id"])==(e["mpn"],e["order_code"],e["control"])
            assert all(len(t)<=7 for t in c["states"])
            if panel:
                adapter.check_profile(c["id"],adapter.KINDS[c["role"]],c["mpn"],c["centre_zero"])
            if c["role"]=="output":
                assert parts[c["id"]+".limit"]["order_code"]=="C4049550"
        for x in channels:
            if parts[x["instance"]]["order_code"] in ("C2673384","C2057327"):
                assert len(x["bypass"])==2
            for cap in x["bypass"]:
                assert parts[cap]["kind"]=="passive"
        # Separate required obligations derived from playing roles.
        if k.startswith("P011"):
            assert {"heldcap","elapsedzero" if k.endswith("B") else "RAMPzero","floorfoot","ceilingtop","UPR","eraseC"}<=parts.keys()
            assert ("heightcap" in parts)==k.endswith("B")
            assert ("boundaryGuardC" in parts)==k.endswith("B")
            assert ("peakIsolatedC" in parts)==k.endswith("B")
            assert ("missed clock" in controls["oRAMP"]["normal"])==k.endswith("B")
            assert ("parityHoldC" in parts)==k.endswith("A")
        if k.startswith("P012"):
            assert parts["pll"]["mpn"]=="CD4046BPWR"
            assert sum(p.startswith("loop") for p in parts)==4
            assert ("errC" in parts)==k.endswith("B")
        if k.startswith("P013"):
            assert {"reloadC","sweepC","ENDC","ONEC","TWOC","THREEC","FOURC"}<=parts.keys()
            assert sum(p.startswith("guard") for p in parts)==4*k.endswith("A")
            assert sum(f"rev{i}fb" in parts for i in range(1,5))==4*k.endswith("B")
        if k.startswith("P014"):
            assert {"recordC","playbackC","LENcap","widthcap","CUTR"}<=parts.keys()
            assert "recordGuardC" in parts
            assert ("priorcap" in parts)==k.endswith("B")
            assert ("priorIsolatedC" in parts)==k.endswith("B")
            assert ("tailC" in parts)==k.endswith("A")
        if k.startswith("P015"):
            assert {"counter.swd","counter.clock","counter.processor","counter.pull"}<=parts.keys()
            assert sum(p.startswith("weight") for p in parts)==4
            assert ("LOWup" in parts)==k.endswith("B")
        for error in ("missing","duplicate","unused","mate","role"):
            bad = deepcopy(row)
            p = bad["population"]
            if error=="missing": p["needs"].pop()
            if error=="duplicate": p["lines"].append(p["lines"][0])
            if error=="unused": p["channels"][0]["used"].pop()
            if error=="mate": p["links"].pop()
            if error=="role": bad["controls"][0]["role"]="output"
            try: validate(bad,plans[k],ids[k])
            except ValueError: continue
            raise AssertionError((k,error))
    print("PASS · 15 numerical examples, 75 rejected corruptions,",
          sum(len(r["controls"]) for r in rows),"controls,",
          sum(r["population"]["fitted"] for r in rows),"instance rows. Panel profiles:",panel)


if __name__=="__main__":
    audit("--panel" in sys.argv)
