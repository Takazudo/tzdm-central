"""Ideal transition and tolerance checks. No hardware or processor execution."""
from collections import Counter
from copy import deepcopy
from itertools import product
from math import log
import json
from prototype.shared.circuits import check_circuit, normalized_label
from prototype.shared.contract import catalog
from .parts import ROOT, API
from .revision_tests import revised


def dwell(ties=(),once=False):
    index=left=0
    events=[]
    for beat in range(1,10):
        if not left:
            if once and index==4:
                events.append((beat,"done"))
                break
            if index==4: events.append((beat,"wrap"))
            if index not in ties: events.append((beat,"enter"))
            index=index%4+1
            left=(1,2,1,4)[index-1]
        left-=1
    return events


def split(requests,lock=0):
    next_index={"A":0,"B":0}
    saved={}
    winner=None
    until=-1
    hits=[]
    lost=[]
    for stamp,lanes in requests:
        accepted=[]
        for lane in lanes:
            if stamp<until and lane!=winner:
                lost.append(stamp)
                continue
            saved[lane]=lane+str(next_index[lane]+1)
            next_index[lane]=(next_index[lane]+1)%3
            accepted.append(lane)
        if accepted:
            winner=min(accepted)
            until=stamp+lock
            hits.append(saved[winner])
    return hits,lost,saved


def canon(values,feedback=0,freeze=()):
    q=[0]*4
    history=[]
    for tick,x in enumerate(values):
        master=[min(5,x+feedback*q[-1])]+q[:3]
        if tick in freeze: master[2:]=q[2:]
        q=master
        history.append(q)
    return history


def stair(increments,rehome=False,depth=0):
    level=2
    out=[]
    for inc in increments:
        raw=level+inc+2*depth
        level=2 if rehome and not 0<raw<5 else min(5,max(0,raw))
        out.append(level)
    return out


def lands(values,mirror=False,clocks=None):
    previous=1
    word=[False]*4
    out=[]
    for i,x in enumerate(values):
        word=[x>k+1-.1275*bit for k,bit in enumerate(word)]
        if clocks is not None and i not in clocks: continue
        band=1+sum(word)
        if band!=previous:
            out.append(6-band if mirror and band<previous else band)
            previous=band
    return out


def transitions():
    assert dwell()==[(1,"enter"),(2,"enter"),(4,"enter"),(5,"enter"),(9,"wrap"),(9,"enter")]
    assert dwell([2,4])==[(1,"enter"),(2,"enter"),(5,"enter"),(9,"wrap")]
    assert dwell(once=True)[-1]==(9,"done") and len(dwell(once=True))==5
    hits,lost,saved=split(enumerate(["A","B","B","A","BA","B"]))
    assert hits==["A1","B1","B2","A2","A3","B1"] and not lost
    assert split([(0,"A"),(100,"B"),(251,"B")],250)[:2]==(["A1","B1"],[100])
    assert split([(1,"AB"),(3,"A")])[2]=={"A":"A2","B":"B1"}
    assert canon([4,0,0,0])==[[4*int(i==j) for j in range(4)] for i in range(4)]
    assert abs(canon([4]+[0]*8,.51)[-1][0]-1.0404)<1e-9
    assert canon([1,2,3,4,5,0,3],freeze=[4,5])[-1]==[3,0,5,2]
    assert stair([.5,-.25,0,.5,5,-.25])==[2.5,2.25,2.25,2.75,5,4.75]
    assert stair([4,-.25],True)==[2,1.75]
    assert stair([.5],depth=-.5)==[1.5]
    assert lands([0,1.5,2.5,3.5,5,3.5,2.5,1.5,0])==[2,3,4,5,4,3,2,1]
    assert lands([0,5])==[5]
    assert lands([1.5,4.5,1.5],True)==[2,5,4]
    assert lands([1.5,0,4.5,0],clocks=[0,2])==[2,5]
    # The hard bounds are assumptions to falsify on the bench.
    assert log(1000)*2702*10.5e-9<220e-6
    assert log(1000)*1360*105e-9<1.5e-3
    assert 5.005*51.051/990<.259
    assert 24**2/1485<.4
    for values in product([.99,1.01],repeat=3):
        a,b,c=values
        assert 2.2<4.75*20*a/(20*a+10*b+4.7*c)
        assert 5.25*20*a/(20*a+10*b+4.7*c)<3.1


def switch_legends(rows, manifest):
    expected = {("P001-A", f"tTIE{i}"): ("HIT", "TIE", "Strike next entry", "Suppress next entry")
                for i in range(1, 5)}
    expected.update({
        ("P001-B", "tONCE"): ("LOOP", "ONCE", "Loop", "Stop after fourth dwell"),
        ("P004-A", "tREHOME"): ("STAY", "HOME", "Stay at limit", "Reload HOME at limit"),
        ("P005-A", "tFALL"): ("NORM", "MIRROR", "Normal lookup", "Reverse descending lookup"),
    })
    for row in rows:
        key = row["key"]
        front = {c["id"]: c for c in manifest[key]}
        for c in row["controls"]:
            if c["role"] != "two-state toggle":
                continue
            ref = c["id"]
            first, second, opened, grounded = expected.pop((key, ref))
            assert c["states"] == front[ref]["states"] == [first, second]
            assert all(1 <= len(s) <= 7 for s in c["states"])
            assert normalized_label(first) != normalized_label(second)
            assert c["range"] == "Two maintained throws, first at open sense, second grounded"
            assert c["function"] == grounded + (f" from step {ref[-1]}" if ref.startswith("tTIE") else "")
            description = f"{first} → {second} ({opened} → {grounded})"
            assert description in (ROOT / f"{key}.md").read_text()
    assert not expected
    print("PASS · 7 open-to-grounded legend pairs with full meanings")


def proposals():
    rows=json.loads((ROOT/"records.json").read_text())
    plans=json.loads((ROOT/"recipes.json").read_text())
    manifest=json.loads((ROOT/"interfaces.json").read_text())
    assert len(rows)==len(plans)==len(manifest)==15
    expected=catalog()[1]
    assert sum(len(row['controls']) for row in rows)==199
    assert sum(row['population']['fitted'] for row in rows)==2960
    switch_legends(rows, manifest)
    revised(rows,plans)
    totals=[172,188,196,190,202,210,180,211,202,173,184,184,209,236,223]
    for row,total in zip(rows,totals,strict=True):
        key=row["key"]
        pop=row["population"]
        assert pop["fitted"]==total
        assert {c["id"] for c in manifest[key]}==set(expected[key]["controls"])
        for c in manifest[key]:
            line,=[l for l in pop["lines"] if c["instance"] in l["instances"]]
            assert c["mpn"]==line["mpn"] and c["code"]==line["order_code"]
        count=Counter({k:sum(l["qty"] for l in pop["lines"] if l["order_code"]==k)
                       for k in ["C17590043","C39843328","C11349","C174050","C2673384"]})
        assert count["C17590043"]==sum(c["id"].startswith("s") for c in row["controls"])
        assert count["C39843328"]==int(key[:4] in ("P001","P002"))
        assert count["C11349"]==int(key.startswith("P004"))
        assert count["C174050"]==int(key.startswith("P002"))
        assert count["C2673384"]>0
        # Mutate the real population so locally added obligations also have negative coverage.
        for target in ["need","mate","slot","role","front","duplicate"]:
            bad=deepcopy(row)
            p=bad["population"]
            if target=="need": p["needs"].pop()
            if target=="mate": p["links"].pop()
            if target=="slot": p["channels"][-1]["used"].pop()
            if target=="role": bad["controls"][0]["role"]="indicator"
            if target=="front": bad["controls"].pop()
            if target=="duplicate": p["needs"].append(p["needs"][0])
            try:
                check_circuit(bad,expected[key])
                API["reconcile"](bad,plans[key])
            except ValueError: continue
            raise AssertionError((key,target))
    print("PASS · 15 ideal transition cases, component screens, 199 interfaces and 90 rejected population mutations")


if __name__=="__main__":
    transitions()
    proposals()
