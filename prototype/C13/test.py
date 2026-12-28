"""Independent nominal witnesses and corrupted accounting examples. No bench claims."""
import csv
import json
import math
from collections import Counter
from copy import deepcopy
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from .build import API, ROOT
from .velocity_test import exercise

COUNTS={
    61:[131,213,185],62:[116,120,136],63:[181,195,192],
    64:[105,113,118],65:[93,127,111]
}


def verify_math():
    # Unit ramp through two real poles. Compare equal travel at two speeds.
    def rate(t):
        return .2*5/t*(1-2*math.exp(-t/.02)+math.exp(-t/.01))
    assert rate(.25)-rate(1)>2.99 and .051*5<5/11
    # Reverse steps: the stored peak at the next completion must be allowed to fall.
    copy=.7*37400*100e-9
    tau=(1515+350)*105e-9
    assert 8*math.exp(-copy/tau)<.00002
    assert .25*15e-9/95e-9<.05
    short,long=[-math.log1p(-1.01*f) for f in (.25,.75)]
    assert .28<short<.30 and 1.41<long<1.42
    assert 5*math.exp(-.020/((1515+350)*1.1e-6))<.001
    # Sweep in both directions with memory inside the band.
    lead=False
    flips=[]
    for step in [*range(601),*range(600,-1,-1)]:
        right=1+step/200
        left=5-right
        diff=right-left
        assert (left+right)/2==2.5
        assert abs(diff)==diff+2*max(0,-diff)
        if (diff>.01*(2.5-5*lead))!=lead:
            lead=not lead
            flips.append(round(diff,2))
    assert flips==[.03,-.03]
    assert [(3+2+amt*2)/2 for amt in (-1,0,1)]==[1.5,2.5,3.5]
    def windows(x,over):
        return [max(0,5*22/122+.51*over-abs(x-5*n/3)) for n in range(4)]
    low=[windows(i/600,0) for i in range(3001)]
    assert [max(range(len(low)),key=lambda j:low[j][n]) for n in range(4)]==[0,1000,2000,3000]
    assert min(map(max,low))>.068
    assert [sum(y>.05 for y in windows(2.5,u)) for u in [0,5]]==[2,4]
    assert windows(5,0)[0]==0 and windows(5,0)[3]>.90
    assert 1.30<windows(2.5,5)[1]/2<1.32
    for x in (-3,3):
        for y in (-3,3):
            p=x*y/10
            assert abs(p)==.9 and (p<0)==((x<0)!=(y<0))
            assert abs(x*x/10-.9)<1e-12
    assert .5*(-2)+(-2)*0/10==-1
    for p in [0,.25,1,2]:
        for root in [-1,0,.5,1]:
            for n in range(25):
                up=n/12+root
                mirror=2*p-n/12+root
                parallel=2*p+n/12+root
                assert math.isclose(up+mirror,2*p+2*root,abs_tol=1e-12)
                assert math.isclose(parallel-up,2*p,abs_tol=1e-12)
    assert 2*.25*.633e-9/95e-9*1200<4
    assert 2*.25*1e-9/95e-9*1200>4
    return [4-5/11,2.618,long,25,-1.5/1.0015,7,5*22/122-5/6,
            5*22/122/1.0015,windows(2.5,5)[1]/2,-.9,.9/1.0015,6.08025,.75,95*4/1200/.5,600]


def main():
    assert __debug__
    def read(name):
        return json.loads((ROOT/(name+".json")).read_text())
    rows=read("records")
    plans=read("recipes")
    exercise(plans)
    manifest=read("interfaces")
    identities=catalog()[1]
    keys=[f"P0{s}-{v}" for s in COUNTS for v in ("Core","A","B")]
    assert [r["key"] for r in rows]==keys and set(plans)==set(manifest)==set(keys)
    instances=0
    for row,witness in zip(rows,verify_math(),strict=True):
        key=row["key"]
        check_circuit(row,identities[key])
        API["reconcile"](row,plans[key])
        assert abs(row["calculations"][0]["result"]-witness)<1e-5,key
        pop=row["population"]
        assert pop["fitted"]==COUNTS[int(key[1:4])][keys.index(key)%3]
        parts={c:l for l in pop["lines"] for c in l["controls"]}
        assert manifest[key]==[dict(**c,mpn=parts[c["id"]]["mpn"],code=parts[c["id"]]["order_code"])
                               for c in row["controls"]]
        with (ROOT/pop["csv"]).open() as stream:
            assert Counter(x["instance"] for x in csv.DictReader(stream))==Counter(n["id"] for n in pop["needs"])
        instances+=pop["fitted"]
        assert all(l["assembly"]=="unresolved" for l in pop["lines"])
        assert all(x["result"]<96 for x in row["calculations"][-2:])
        assert all(len(link["signals"])<=3 for link in pop["links"])
    for error in ("missing","duplicate","channel","mate","role","count","rail","source"):
        r=deepcopy(rows[1])
        p=r["population"]
        if error=="missing": p["needs"].pop()
        if error=="duplicate": p["needs"].append(p["needs"][0])
        if error=="channel": p["channels"][0]["capacity"]+=1
        if error=="mate": p["links"].pop()
        if error=="role": r["controls"][0]["role"]="output"
        if error=="count": p["lines"][0]["qty"]+=1
        if error=="rail": p["channels"][0]["bypass"].clear()
        if error=="source": p["lines"][0]["order_code"]="unverified"
        try:
            check_circuit(r,identities[r["key"]])
            API["reconcile"](r,plans[r["key"]])
        except ValueError:
            continue
        raise AssertionError(error)
    print("PASS 15 nominal witnesses, 8 rejected accounting mutations,",instances,
          "independent instance rows. Physical tests NOT RUN.")


if __name__=="__main__":
    main()
