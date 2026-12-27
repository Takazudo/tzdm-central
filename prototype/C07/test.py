"""Offline population invariants and nominal math. No hardware or playback."""
import csv
import json
import math
from collections import Counter
from copy import deepcopy
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from .parts import API, ROOT
from .build import summary
from .review import check as check_sensitivity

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

def carrier_audit(variant,parts,jobs,rails):
    """Check independent electrical roles even if a changed BOM still reconciles."""
    assert rails==(118.526,111.08)
    r100="RT0603BRD07100KL"
    r499="RC0603FR-07499KL"
    c22="CC0603JRNPO9BN220"

    def leg(key,code,ends):
        assert parts[key]==(code,ends),key

    leg("driveLefttop",r100,"BASE to driveLeft tap")
    leg("driveLeftfoot",r100,"driveLeft tap to B-CV")
    for name,source,code in (("base","driveLeft",r100),("gap","GAP",r499),
                             ("cv","G-CV",r499),("trim","TRIM","RC0603FR-071ML")):
        leg(name+"weight",code,source+" to right plus")
        leg(name+"ratio",code,("driveRight" if name=="base" else "GND")+" to right minus")
    leg("baseLead",c22,"driveLeft to right plus")
    leg("baseComp",c22,"driveRight to right minus")
    assert "driveRight from + right plus and − right minus" in jobs
    assert "driveLeft from + driveLeft tap and − driveLeft unity feedback" in jobs
    if variant=="A":
        assert "rightNormal from + rightI and − rightNormal unity feedback" in jobs
        assert "hands/iALT sense follower, local feedback" in jobs
        leg("normalLimit","RT0603BRD071KL","rightNormal to RIGHT normal")
    for name,src in (("left","leftI"),("right","ALT" if variant=="A" else "rightI"),
                     ("scaled","scaled")):
        ac=name+"AC"
        out=name+"Feed"
        leg(name+"block","CC0603KRX7R9BB104",src+" to "+ac)
        leg(name+"return","RT0603BRD0751KL",ac+" to GND")
        # Only the block, the return and the follower input may touch this node.
        assert {k for k,(_,ends) in parts.items() if ac in ends}=={name+"block",name+"return"}
        assert [j for j in jobs if ac in j]==[out+" from + "+ac+" and − "+out+" unity feedback"]
    leg("spilltop",r100,"leftFeed to spill tap")
    leg("spillfoot",r100,"spill tap to rightFeed")
    assert "scaled = (rightFeed − GND) × (DRIVE − GND) / 10 V + GND" in jobs
    assert "RAW = (leftFeed − GND) × (scaledFeed − GND) / 10 V + GND" in jobs


def carrier_mutations(variant,needs,codes,jobs,rails):
    parts={k:(codes[k]["mpn"],n["terminals"].split(" · ")[0]) for k,n in needs.items()}
    carrier_audit(variant,parts,jobs,rails)
    cases=[]
    for name in ("left","right","scaled"):
        key=name+"return"
        cases.append((dict(parts,**{key:(codes["spilltop"]["mpn"],parts[key][1])}),jobs,rails))
        cases.append((parts,[j for j in jobs if not j.startswith(name+"Feed from")],rails))
        cases.append((parts,[j.replace(name+"Feed",name+"AC") if " × " in j else j for j in jobs],rails))
    for key,bad in (("spillfoot","spill tap to rightAC"),("spilltop","leftAC to spill tap"),
                    ("rightblock","rightI to rightAC" if variant=="A" else "ALT to rightAC"),
                    ("gapratio","driveRight to right minus")):
        cases.append((dict(parts,**{key:(parts[key][0],bad)}),jobs,rails))
    cases.append((parts,jobs,(118.527,111.08)))
    cases.append((parts,jobs,(118.526,111.081)))
    for case in cases:
        try:
            carrier_audit(variant,*case)
        except AssertionError:
            continue
        raise AssertionError("P034 isolation or budget change escaped")
    return len(cases)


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
    rejected=0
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
        # Keep the mathematical models tied to their actual channel and part choices.
        used=[slot["function"] for c in pop["channels"] for slot in c["used"]]
        counts,open_parts=summary(row)
        expected={line["mpn"] for line in pop["lines"] for g in line["gaps"]
                  if g["field"] in ("manufacturer evidence","supplier suffix","suffix")}
        assert counts[7]==len(expected) and set(open_parts)==expected
        if s=="P031" or key=="P035-B":
            assert "BAT54S,215" in open_parts
        if s=="P031":
            assert {"fall = NAND(EXT, 5V)","countClock = NAND(fall, 5V)",
                    "dryClock = NAND(fall, 5V)"}.issubset(used)
            assert sum("CLK=countClock " in job for job in used)==4
            assert sum("on fall rise" in job for job in used)==2
            assert not any("CLK=EXT " in job or "high on EXT " in job for job in used)
        if s=="P032":
            for axis in (("X","Y") if v=="A" else ("SIN","COS")):
                for tail in ("pump0","pump1","pump2","start"):
                    assert codes[axis+tail]["mpn"]=="RC0603FR-071ML"
                assert codes[axis+"loss"]["mpn"]=="RT0603BRD0751KL"
        if s=="P033":
            assert codes["densityseries"]["mpn"]=="RC0603FR-0720KL"
            assert codes["densityreturn"]["mpn"]=="GRM1885C1H103JA01D"
            assert all(codes[n]["mpn"]=="RC0603FR-071ML" for n in ("amountSeries","offsetHalf"))
            assert "density to " in needs["whiteFeed" if v=="A" else "peakstop"]["terminals"]
            assert "fresh = NAND(notEvent, 5V)" in used
        if s=="P034":
            assert chips["TC33X-2-203E"]==4
            assert chips["OPA4197IPWR"]==11 and len(pop["channels"])==17
            assert pop["fitted"]=={"Core":193,"A":202,"B":201}[v]
            rails=tuple(a["result"] for a in row["calculations"][-2:])
            rejected+=carrier_mutations(v,needs,codes,used,rails)
            for side in ("left","right"):
                for axis in "IQ":
                    assert codes[side+axis+"range"]["mpn"]=="RT0603BRD07100KL"
                    assert codes[side+axis+"null"]["mpn"]=="TC33X-2-203E"
                    assert codes[side+axis+"inject"]["mpn"]==codes[side+axis+"att"]["mpn"]
        if s=="P035":
            assert {"SIGN = NAND(directionOC, 5V)", "forward = NAND(SIGN, 5V)"}.issubset(used)
            assert "forward to sign sense" in needs["signHyst"]["terminals"]
        if s in ("P033","P035"):
            source="mute" if s=="P033" else "forward"
            assert "+REF through switch high on "+source+" to muteReference" in used
            assert "muteReference to muteV tap" in needs["muteVtop"]["terminals"]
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
    assert rejected==45
    print("P034 additional rejected coupling, summer and rail mutations",rejected)
    print("Nominal witnesses passed, TURN max/min",witnesses())
    check_sensitivity()

if __name__=="__main__":
    main()
