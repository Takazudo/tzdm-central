"""Accounting invariants and analytical screens only. No hardware or audio model."""
from collections import Counter
from copy import deepcopy
import csv
import json
from math import isclose, log, pi
from prototype.shared.circuits import check_circuit
from prototype.shared.contract import catalog
from .parts import API, ROOT
from .review import check_limits, regressions

TOTALS={
"P091":[266,281,285],"P092":[192,206,196],"P093":[222,228,230],
"P094":[201,208,210],"P095":[210,223,228]}
COUNTS={"P091":(4,2,0),"P092":(3,0,1),"P093":(1,0,0),"P094":(0,0,0),"P095":(0,0,0)}


def audit(row,manifest,expanded):
    key=row["key"]
    module,version=key.split("-")
    p=row["population"]
    by_id={n["id"]:n for n in p["needs"]}
    parts={i:l for l in p["lines"] for i in l["instances"]}
    assert Counter(r["instance"] for r in expanded)==Counter(by_id.keys())==Counter(parts.keys())
    assert len(parts)==p["fitted"]==TOTALS[module][["Core","A","B"].index(version)]
    assert sum(l["qty"] for l in p["lines"])==len(parts)
    pairs=[ln[k] for ln in p["links"] for k in ("first","second")]
    assert Counter(pairs)==Counter(i for i,n in by_id.items() if n["kind"]=="mate")
    assert all(len(ln["signals"])<=3 for ln in p["links"])
    slots=p["channels"]
    assert Counter(a["instance"] for a in slots)==Counter(i for i,n in by_id.items() if n["kind"]=="ic")
    caps=[i for a in slots for i in a["bypass"]]
    assert len(set(caps))==len(caps)
    for a in slots:
        used=a["used"]+a["unused"]
        assert len(used)==a["capacity"]==len(set(s["slot"] for s in used))
        assert all(by_id[i]["kind"]=="passive" for i in a["bypass"])
    controls={c["id"]:c for c in row["controls"]}
    assert len(manifest)==len(controls)==len({c["instance"] for c in manifest})
    links={r["control"]:r["instance"] for r in expanded if r["control"]}
    assert set(links)==set(controls)=={c["id"] for c in manifest}
    for c in manifest:
        ref=links[c["id"]]
        assert c==dict(**controls[c["id"]],mpn=parts[ref]["mpn"],code=parts[ref]["order_code"])
        assert c["instance"]==ref and c["id"] in parts[ref]["controls"]
    qty=Counter(l["mpn"] for l in parts.values())
    cells,delays,driver=COUNTS[module]
    assert sum(len(a["used"]) for a in slots if parts[a["instance"]]["mpn"]=="SSI2164S-TU")==cells
    assert qty["RC0603FR-07499RL"]==cells==qty["CC0603JRNPO9BN561"]-4*delays
    assert qty["PT2399S"]==delays and qty["OPA551UA"]==qty["OPA1652AIDR"]==driver
    assert qty["RP2354B"]==qty["PCM3060PWR"]==int(module>="P093")
    assert qty["PTL30-10R0-103B2"]==sum(c.startswith("s") for c in controls)
    assert qty["HYCW-PJ301CM-146B"]==sum(c[0] in "io" for c in controls)
    for name,variant,ref in [("P091","B","signSumfb"),("P092","A","kickAC"),("P093","B","endF"),
                           ("P094","B","ANCHORzero"),("P094","A","RETURNsrc"),("P095","B","tapAC")]:
        assert (ref in parts)==(name==module and variant==version)
    math={x["subject"]:x["result"] for x in row["calculations"]}
    assert max(math["Positive rail"],math["Negative rail"])<96 and math["Hot PTC margin"]>0
    assert math["Reference load"]<10
    if "SRAM use" in math:
        assert math["SRAM use"]<520*1024 and math["GPIO capacity"]>=1
        assert len(next(a for a in slots if a["instance"]=="cpu.processor")["bypass"])==18
        assert sum(parts["mode"+str(i)]["mpn"]=="RT0603BRD07100KL" for i in range(3))==2
    if driver:
        assert len([i for i in parts if i.startswith("ballast")])==6
        assert any(q["id"]=="tank" and q["qty"]==1 for q in p["extras"])


def reject(fn):
    try:
        fn()
    except (AssertionError,ValueError):
        return
    raise AssertionError("Injected error survived")


def screens():
    for i in range(101):
        for xcv in (-5,0,5):
            x=(10*i/20+(xcv+5)/2)/11
            gains=[10**(-.2*v/.66) for v in (x,5-x)]
            assert sum(gains)<1.10
            assert (20/51)*1.1*1.05*1.03*10**(.125)<.7
    assert 150<150+(10-9.2)*20/(11.74-9.2)<157
    assert 256<227+(20-16.76)*47/(22-16.76)<257
    assert 2.5/.033>75
    assert 24**2/1485<.4
    assert isclose(.02*(1+100/10)**2,2.42)
    assert 5e3*10e-9*log(8192)<.001
    fs=120_000_000//40//64
    assert fs==46875 and 256*fs==12_000_000
    assert (1024-256)/2>47 and 2048/fs<.05 and 3984/fs+1024/12e6<.1
    assert .014*fs+3<1024 and isclose(fs/96,2*(fs/192))
    assert isclose(12*5/10,6) and isclose(1-.9*.8,.28)
    matrix=((1,1,1,1),(1,-1,1,-1),(1,1,-1,-1),(1,-1,-1,1))
    for i,a in enumerate(matrix):
        for j,b in enumerate(matrix):
            assert sum(x*y/4 for x,y in zip(a,b))==int(i==j)
    assert 3511<4096 and 7331<8192 and 337<512
    assert (1+(2*pi*468750*1e-5)**2)**(-1.5)<10**(-45/20)


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    def load(name):
        return json.loads((ROOT/(name+".json")).read_text())
    rows,plans,manifest=map(load,("records","recipes","interfaces"))
    expected={k:i for k,i in catalog()[1].items() if i["circuit_group"]=="C19"}
    assert len(rows)==15 and {r["key"] for r in rows}==plans.keys()==manifest.keys()==expected.keys()
    assert sum(map(len,manifest.values()))==178
    for row in rows:
        key=row["key"]
        ident=expected[key]
        check_circuit(row,ident)
        API["reconcile"](row,plans[key])
        with (ROOT/(key+".csv")).open() as f:
            csv_rows=list(csv.DictReader(f))
        audit(row,manifest[key],csv_rows)
        check_limits(row,plans[key],csv_rows)
        wrong=deepcopy(manifest[key])
        x,y=[c for c in wrong if c["id"].startswith("s")][:2]
        x["instance"],y["instance"]=y["instance"],x["instance"]
        reject(lambda:audit(row,wrong,csv_rows))
        reject(lambda:audit(row,manifest[key],csv_rows[:-1]))
        for field in ("links","channels","needs","lines"):
            broken=deepcopy(row)
            broken["population"][field].pop()
            reject(lambda:check_circuit(broken,ident))
    screens()
    regressions()
    print("PASS",len(rows),"versions, 178 controls, 90 rejected mutations, independent analytical limits")
    print(sum(r["population"]["fitted"] for r in rows),"proposed instances across alternatives. Hardware tests NOT RUN.")


if __name__=="__main__":
    main()
