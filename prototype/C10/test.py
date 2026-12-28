"""Independent counts, closed-form operating cases and negative controls."""
import csv
from copy import deepcopy
import json
from math import cosh, exp, isclose, log, pi, sqrt
from .build import build, totals
from .regression import regressions
from .parts import ROOT, API
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit


def audit(row,plan,panel):
    key=row["key"]
    n,v=int(key[1:4]),key.split("-")[1]
    index=["Core","A","B"].index(v)
    check_circuit(row,catalog()[1][key])
    pop=row["population"]
    home={i:line for line in pop["lines"] for i in line["instances"]}
    needs={a["id"]:a for a in pop["needs"]}
    devices={a["instance"]:a for a in pop["channels"]}
    expected={46:(10,10,10),47:(3,3,4),48:(8,8,8),49:(4,4,5),50:(8,8,8)}
    mux={46:(3,9,6),47:(1,3,1),48:(2,2,4),49:(0,2,0),50:(3,5,4)}
    control={c["id"]:c for c in row["controls"]}
    assert len(panel)==len(control)==[11,10,12,10,9][n-46]+(v!="Core")
    assert {p["source_key"] for p in panel}==control.keys()
    for c in panel:
        assert all(c[k]==value for k,value in control[c["source_key"]].items())
        assert c["mpn"]==home[c["instance"]]["mpn"]
        assert c["order_code"]==home[c["instance"]]["order_code"]
    assert len(pop["links"])*2==sum(x["kind"]=="mate" for x in needs.values())
    assert sum(x["kind"]=="socket" for x in needs.values())==int(n in (47,50) or key=="P049-B")
    assert sum(x["mpn"]=="BCM847BS,115" for x in home.values())==int(n==49)
    assert sum(x["mpn"]=="CD74HC221M96" for x in home.values())==int(n in (46,47,48))
    assert sum(x["mpn"]=="V3207D" for x in home.values())==int(n==47)
    assert sum(x["mpn"]=="V3102D" for x in home.values())==int(n==47)
    cells={}
    switches=[]
    for name,a in devices.items():
        part=home[name]["mpn"]
        if part in ("SSI2164S-TU","TMUX6112PWR","OPA4197IPWR","OPA4991IPWR"):
            assert len(a["bypass"])==2 and a["capacity"]==4
        if part=="TMUX6112PWR":
            switches.extend(x["function"] for x in a["used"])
        if part=="SSI2164S-TU":
            for x in a["used"]:
                tag=x["function"].split()[0]
                assert tag not in cells
                cells[tag]=name
                for suffix in ("feed","stable","z","return","pole"):
                    assert tag+suffix in needs
                assert home[tag+"stable"]["order_code"]=="C137714"
                assert home[tag+"z"]["order_code"]=="C107054"
    assert len(cells)==expected[n][index] and len(switches)==mux[n][index]
    prefixes={46:["lo","mid","hi"],47:[],48:["bridgeA","bridgeB"],49:["bow"],50:["base","over"]}[n]
    for prefix in prefixes:
        assert cells[prefix+"X"]==cells[prefix+"V"]
        for slot in ("X","V"):
            tag=prefix+slot
            assert home[tag+"return"]["order_code"]=="C114606"
            assert home[tag+"pole"]["order_code"]=="C85973"
            assert home[tag+"bound"]["order_code"]=="C2500"
    assert ("BRAKE" in str(switches))==(key=="P046-A")
    assert ("listen" in str(switches))==(key=="P046-B")
    assert ("touched" in cells)==(key=="P047-B")
    assert ("oppositefb" in needs)==(key=="P048-A")
    assert ("via down" in str(switches))==(key=="P048-B")
    assert ("rough" in cells)==(key=="P049-B")
    assert ("BORE" in str(switches))==(key=="P050-A")
    assert ("unblocked" in str(switches))==(key=="P050-B")
    assert all(x["control"] in control for x in plan["calls"] if "control" in x)
    with (ROOT/(key+".csv")).open() as f:
        lines=list(csv.DictReader(f))
    assert len(lines)==len(needs)==len(home)==pop["fitted"]
    assert {r["instance"] for r in lines}==needs.keys()
    for r in lines:
        assert r["mpn"]==home[r["instance"]]["mpn"]


def physics():
    # Injection switches can change during a strike but never gate state storage.
    for pos in (1,2.5,4.8):
        sample=5*pos/6
        mid=.255*(sample<5/3 or sample>10/3)
        assert (mid==0)==(pos==2.5)
    assert exp(-.002/(22350*10.5e-9))<.1
    # Clock sweep and tolerance corners. Include ±5% on the logic rail and limit H.
    clocks=[]
    for rail in (4.75,5,5.25):
        for cv in (-5,0,5):
            sweep=[]
            for i in range(101):
                h=(50+5*i/20+cv)/21
                t=9.4*log((rail-h/2)/(rail-h))+4.7*log(2)
                sweep.append(500/t)
            assert all(a>b for a,b in zip(sweep,sweep[1:]))
            clocks.extend(sweep)
    assert min(clocks)/1.061>10 and max(clocks)/.94<200
    assert isclose(1024/100000,.01024)
    assert 10**(4/20)*20/51*1.02**4<1
    assert 10**(-2.5/.66)<.01
    # Coupled energy derivative cancels for arbitrary unequal positive springs.
    for w in (0,.5,1):
        a,b=.047*10**(.2*w/.66),.047*10**(-.2*w/.66)
        assert isclose(a*b,.047**2)
        for x,y,u,v in [(.3,.1,-.4,.1),(-.5,.25,0,.8),(.2,.2,1,-1)]:
            work=u*a*(x-y)/a+v*b*(y-x)/b+(x-y)*(-u+v)
            assert abs(work)<1e-10
        assert sqrt(1+a+b)>1
    # Small signal friction can provide negative damping under the idealized knee.
    slope=lambda z:.484/.2964/cosh(z/.2964)**2-.51
    assert slope(0)>0 and slope(.45)<-.2
    assert -slope(.45)*10**(-.327/.66) > 20/51*10**(-.98/.66)+20/(2*pi*86.65)
    assert -slope(.45)*10**(-1.96/.66) < 20/(2*pi*86.65)
    # Pressure hysteresis on a unipolar breath ramp.
    reg=False
    events=[]
    for i in [*range(501),*range(499,-1,-1)]:
        air=(2+i/100)/2
        state=(10*air+5*reg)/11 > (2/3)*(355/151)
        if state!=reg:
            events.append(i/100)
        reg=state
    assert events==[1.45,.44],events
    assert 2.99<2+1e5/100350<3
    print("Conditional calculations passed • bar, clock, feedback, exchange, friction and register ramp",events)


def run():
    if not __debug__:
        raise RuntimeError("Run without -O")
    build(True)
    rows=json.loads((ROOT/"records.json").read_text())
    plans=json.loads((ROOT/"recipes.json").read_text())
    panels=json.loads((ROOT/"interfaces.json").read_text())
    assert len(rows)==len(plans)==len(panels)==15
    for row in rows:
        k=row["key"]
        audit(row,plans[k],panels[k])
    for field in ("missing","extra","capacity","mate","control","bias"):
        row=deepcopy(rows[0])
        pop=row["population"]
        if field=="missing":
            pop["needs"].pop()
        if field=="extra":
            pop["lines"].append(pop["lines"][0])
        if field=="capacity":
            pop["channels"][0]["capacity"]+=1
        if field=="mate":
            pop["links"].pop()
        if field=="control":
            row["controls"][0]["role"]="output"
        if field=="bias":
            next(l for l in pop["lines"] if "loXreturn" in l["instances"])["order_code"]="C105578"
        try:
            API["reconcile"](row,plans[row["key"]])
        except ValueError:
            continue
        raise AssertionError("Accepted bad "+field)
    regressions(rows)
    physics()
    print("C10 checks passed • 15 panels, six structural mutations,",
          sum(len(r["controls"]) for r in rows),"controls,",
          sum(totals(r)[-1]<0 for r in rows),"negative hot margins")


if __name__=="__main__":
    run()
