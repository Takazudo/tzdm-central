"""Analytic witnesses and independent physical obligation checks. No hardware exercise."""
import csv
import json
import math
import re
from collections import Counter
from copy import deepcopy
from pathlib import Path
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from prototype.C01.parts import API

HERE=Path(__file__).resolve().parent
# Fitted, mates, quad, comparator, switch, NAND, D, timer, store.
LIMITS={
    "P016": [(178,7,5,2,2,0,0,0,2),(195,9,5,2,2,0,0,0,2),(188,9,5,2,2,0,0,0,2)],
    "P017": [(172,7,5,1,0,0,0,0,0),(179,9,5,1,0,0,0,0,0),(182,9,5,1,0,0,0,0,0)],
    "P018": [(164,7,5,3,2,9,2,2,1),(180,8,5,4,2,12,2,2,1),(191,8,6,4,2,12,2,2,1)],
    "P019": [(166,5,6,3,2,10,3,2,5),(224,7,7,4,3,14,4,3,9),(208,7,6,4,3,13,4,2,9)],
    "P020": [(158,7,4,2,0,0,0,0,0),(166,8,4,2,0,0,0,0,0),(173,8,4,2,0,0,0,0,0)]
}
CODES="C2057327 C2869777 C2673384 C132995 C6761 C133954 C2167479".split()


def ledger(r):
    p=r["population"]
    name,v=r["key"].split("-")
    n=Counter()
    source={i:l["order_code"] for l in p["lines"] for i in l["instances"]}
    for l in p["lines"]:
        n[l["order_code"]]+=l["qty"]
        assert l["gaps"] and l["assembly"]=="unresolved"
    expected=LIMITS[name][["Core","A","B"].index(v)]
    assert (len(source),len(p["links"]),*(n[c] for c in CODES))==expected
    controls={c["id"] for c in r["controls"]}
    cpu=name in ("P016","P017","P020")
    assert n["C39843328"]==int(cpu)
    assert n["C41417360"]==len(p["links"])+int(cpu)
    assert n["C541850"]==len(p["links"])
    assert n["C56407603"]==sum(c[0] in "io" for c in controls)
    assert n["C17590043"]==sum(c.startswith("s") for c in controls)
    assert n["C174050"]==int(not cpu)
    assert n["C105887"]==(1+(v!="Core") if name=="P019" else 0)
    assert n["C151161"]==2 and n["C7501626"]==1
    assert n["C2500"]==n["C17590043"]
    if cpu:
        adc={c[1:] for c in controls if c[0] in "sk" and c!="sLOSS" or c in ("iSTRCH","iBOOST")}
        pads=re.findall(r"GP(\d+) (\w+)",r["behavior"]["processing"])
        assert len(pads)==len(dict(pads))
        assert {x for pin,x in pads if int(pin)>=40}==adc
        for x in adc:
            assert [source[x+s] for s in ("upper","lower","filter","clamp")]==["C98220","C98220","C85973","C47546"]
        assert all(source[c[1:]+"idle"]=="C98220" for c in controls if c[0]=="o" and c!="oACC")
    elif name=="P018":
        assert all(source[x+"bias0"]=="C98220" and source[x+"bias1"]=="C105575" for x in "AB")
        assert ("guard to ground" in str(p["needs"]))==(v=="A")
        assert ("NEARReq" in str(p["channels"]))==(v=="B")
    else:
        assert all(source["silenceC"+str(j)]=="C2167479" for j in range(5))
        assert ("oscTrip" in str(p["channels"]))==(v=="A")
        assert ("STOPCUE" in str(p["channels"]))==(v=="B")
    logic=[]
    for a in p["channels"]:
        if source[a["instance"]] in ("C132995","C6761","C133954"):
            for job in a["used"]:
                desc=job["function"]
                logic.append(desc.split()[0])
                if "complement" in desc or "inverse" in desc:logic.append(desc.split()[-1])
        assert len(a["used"]+a["unused"])==a["capacity"]
    assert len(set(logic))==len(logic),Counter(logic).most_common(3)
    assert all(c["result"]<96 for c in r["calculations"][-2:])
    assert r["calculations"][3]["result"]<20


def expect_failure(fn):
    try:fn()
    except (AssertionError,ValueError,KeyError):return
    raise AssertionError("negative fixture accepted")


def verify():
    data=json.loads((HERE/"records.json").read_text())
    manifest=json.loads((HERE/"interfaces.json").read_text())
    plans=json.loads((HERE/"recipes.json").read_text())
    identities=catalog()[1]
    assert len(data)==len(plans)==len(manifest)==15
    assert sum(len(x["controls"]) for x in data)==159
    for r in data:
        key=r["key"]
        check_circuit(r,identities[key])
        API["reconcile"](r,plans[key])
        ledger(r)
        with (HERE/(key+".csv")).open() as f:
            rows=list(csv.DictReader(f))
        assert Counter(i["instance"] for i in rows)==Counter(i["id"] for i in r["population"]["needs"])
        assert {i["control"]:i["mpn"] for i in rows if i["control"]}=={c["id"]:c["mpn"] for c in manifest[key]}
        assert (HERE/(key+".csv")).read_text()==API["expanded_csv"](r)
        assert (HERE/(key+"-bom.md")).read_text()==API["table"](r)
    def damaged(key,change):
        r=deepcopy(next(x for x in data if x["key"]==key))
        change(r)
        expect_failure(lambda: (check_circuit(r,identities[key]),ledger(r),API["reconcile"](r,plans[key])))
    damaged("P016-A",lambda r:r["controls"].pop())
    damaged("P017-B",lambda r:r["population"]["links"].pop())
    damaged("P018-B",lambda r:r["population"]["channels"][0]["used"].clear())
    damaged("P019-A",lambda r:r["population"]["needs"].pop())
    damaged("P020-A",lambda r:r["controls"].append(r["controls"][0]))
    damaged("P020-B",lambda r:r["behavior"].update(processing="missing"))
    print("15 records, 159 front roles, 6 negative population and interface fixtures passed")


def witnesses():
    # Independent arithmetic examples. Input times in ms throughout.
    gaps=[160/2**i for i in range(5)]
    for floor,count in ((30,3),(15,4)):
        retained=[x for x in gaps if x>=floor]
        assert len(retained)==count and sum(retained)==(280 if count==3 else 300)
        assert ("TICK","ALT")[(count-1)%2]==("TICK" if count==3 else "ALT")
    assert math.isclose(5*.8**2,3.2)
    assert 3.6 < 5-2.5*math.exp(-.7/1.035)<3.9
    assert 6.91*1351*105e-6<1.2
    assert 500*.9**38<10<500*.9**37
    starts=[0,50,100,150]
    free=[t+300 for t in starts]
    assert [sum(t>=d for d in free) for t in (200,250,300)]==[0,0,1]
    assert min(range(4),key=lambda i:starts[i]+[350,100,200,200][i])==1
    assert [t+2 for t in (200,250)]==[202,252] and 12-10>=1
    assert 2-1-0.018>0
    assert .75*2<2.5<.75*2+1.25
    assert max(0,.75-1.25)+3*.75<2.5
    assert .75<2.5*.5<1.5
    ideal=9.9/30000*math.tanh((5/102)/.0517)
    assert ideal>1.25*105e-9/664e-6
    assert .625*95e-9/(2*330e-6)>89e-6
    assert 5*math.exp(-.005/(1351*105e-9))<.05
    # A held high at reset release has no new edge.
    levels=[0,1,1,1,0,1]
    assert [i for i in range(1,len(levels)) if i>=2 and levels[i]>levels[i-1]]==[5]
    assert 199<7+500*(3.43+5/3)/(3*4.4)<201
    assert [t for t in (100,100,450) if t>200]==[450]
    assert 450-200==250 and 349<200+150<360
    ramp_ms=400*1.023/4.4
    assert [round(200+ramp_ms+j*(7+ramp_ms)) for j in range(2)]==[293,393]
    assert 5*math.exp(-.005/(1351*525e-9))<.005
    assert .262-10*math.log(.25)<14.2<20
    t=[100,350,700]
    rev=[1000-x for x in reversed(t)]
    assert rev==[300,650,900] and [x for x in rev if x<750]==[300,650]
    assert [x for x in t if x<=600]==[100,350] and [x for x in rev if x<=600]==[300]
    assert [x*.75 for x in rev]==[225,487.5,675]
    assert [x*1.25 for x in rev]==[375,812.5,1125]
    assert 8000000*131072>2**32 and (8000000*131072)>>16==16000000
    capture=[2*j for j in range(65)]
    first64=capture[:64]
    assert capture[64:]==[128] and first64[-1]==126
    assert sum(1 for t in first64 if 1000-t<874)==0
    print("15 analytical witnesses and boundary calculations passed. Physical tests NOT RUN.")


if __name__=="__main__":
    verify()
    witnesses()
