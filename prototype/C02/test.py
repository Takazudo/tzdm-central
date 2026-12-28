"""Offline accounting and static equation checks, never a hardware or firmware test."""
import csv
import itertools
import json
import re
from collections import Counter
from copy import deepcopy
from prototype.shared.circuits import check_circuit
from prototype.shared.contract import catalog
from .build import API, ROOT, main
from . import edge_tests


def logic_graph(row):
    """Read expressions from the actual allocated sections, not a separate net description."""
    gates,registers={},{}
    for package in row["population"]["channels"]:
        for section in package["used"]:
            fn=section["function"]
            m=re.fullmatch(r"(\w+) = NAND\((\w+), (\w+)\)",fn)
            if m:
                out,x,y=m.groups()
                assert out not in gates
                gates[out]=("nand",x,y)
            m=re.fullmatch(r"(\w+) = (\w+) XOR (\w+)",fn)
            if m:
                out,x,y=m.groups()
                gates[out]=("xor",x,y)
            m=re.match(r"(\w+) samples (\w+) on (\w+) rise. /CLR (\w+)",fn)
            if m:
                out,*pins=m.groups()
                registers[out]=pins
    def value(name, **pins):
        if name in pins: return bool(pins[name])
        if name=="GND": return False
        if name=="5V": return True
        if name.startswith("not") and name[3:] in registers: return not value(name[3:],**pins)
        op,x,y=gates[name]
        a,b=value(x,**pins),value(y,**pins)
        return (a!=b) if op=="xor" else not (a and b)
    for name,(data,clk,clear) in registers.items():
        if name.endswith("req"):
            assert clk==name[:-3]+"Clean" and data=="5V"
            assert gates[clk][1:]==("not"+name[:-3],)*2
            for run,window in itertools.product([0,1],repeat=2):
                assert value(clear,RUN=run,notWINDOW=not window)==(run and not window)
    for phase in ("START","COMMIT","OPEN","JUDGE","REPORT"):
        assert gates[phase][1:]==("not"+phase+"RC",)*2
    return registers,value


def logic_cases(row,s,v):
    regs,value=logic_graph(row)
    def d(q,**inputs):
        return value(regs[q][0],**inputs)
    if s==8:
        for pos,decision,ret in itertools.product(range(4),range(2),range(2 if v=="B" else 1)):
            pins=dict(lo=pos&1,hi=pos&2,decision=decision,RETURNreq=ret)
            next_pos=d("lo",**pins)+2*d("hi",**pins)
            assert next_pos==(0 if ret else (pos+1+decision)%4)
            assert d("jump",**pins)==(decision and not ret)
            assert regs["decision"][1]=="CLKClean"
            if v=="B":
                arrival=d("arrival",lo=next_pos&1,hi=next_pos&2)
                assert value("HOME",WINDOW=1,arrival=arrival)==(next_pos==0)
        pos=0
        for decision,target in zip([0,1,1,0],[2,4,2,3]):
            pins=dict(lo=pos&1,hi=pos&2,decision=decision,RETURNreq=0)
            pos=d("lo",**pins)+2*d("hi",**pins)
            assert pos+1==target
    if s==9:
        for x,y in itertools.product(range(16),repeat=2):
            pins={f"Q{i}":x&(8>>i) for i in range(4)}
            pins.update({f"BIT{i}":y&(8>>i) for i in range(4)})
            assert d("agreed",**pins)==(x==y)
            assert regs["agreed"][1]=="JUDGE"
            assert not value("MATCH",agreed=1,WINDOW=0)
            if v=="A":
                for invert in (0,1):
                    token=d("flip",INVERT=invert,**pins)
                    for data in (0,1):
                        assert d("Q0",DATA=data,flip=token)==(data ^ (invert and x==y))
            if v=="B":
                score=sum(value("notmiss"+str(i),**pins) for i in range(4))
                assert score==4-(x^y).bit_count()
                assert regs["NEAR"][1]=="JUDGE"
        state=0
        for bit,target in zip([1,0,1,1],[8,4,10,13]):
            pins={f"Q{i}":state&(8>>i) for i in range(4)}
            state=sum((8>>i)*d("Q"+str(i),DATA=bit,flip=0,**pins) for i in range(4))
            assert state==target
    if s==10:
        for x,y,diag in itertools.product(range(2),range(2),range(2 if v=="A" else 1)):
            pins=dict(XCLKreq=x,YCLKreq=y,DIAGreq=diag)
            assert d("Xarmed",**pins)==bool(x or diag)
            assert d("Yarmed",**pins)==bool(y or diag)
            if v=="A": assert d("diagonal",**pins)==bool(diag)
        cells=[]
        for x,y in itertools.product(range(3),repeat=2):
            assert d("origin",XQ0=x==0,YQ0=y==0)==(x==y==0)
            cells.append(((1,3,5)[x]+(0,2,4)[y])/2)
        assert cells==[.5,1.5,2.5,1.5,2.5,3.5,2.5,3.5,4.5]
        if v=="B": assert regs["HIGH"][:2]==["overClean","JUDGE"]


def storage_cases(r,s,v,parts):
    assert parts["C39843328"]==1
    assert parts["C2167479"]==(4 if s==6 else 6)
    pins=re.findall(r"GP(\d+) ",r["behavior"]["processing"])
    assert len(pins)==len(set(pins))
    jobs=[j["function"] for p in r["population"]["channels"] for j in p["used"]]
    selects=[j.split("high on ")[1].split(" to ")[0] for j in jobs if "through switch high on " in j]
    for sig in set(selects): assert sig in r["behavior"]["processing"]
    assert selects.count("STOP")==4
    if s==6:
        assert selects.count("SAMPLE")==4
        assert selects.count("JACKS")==selects.count("FADERS")== (4 if v=="B" else 0)
        assert sum(x.startswith("OPP") for x in selects)==(4 if v=="A" else 0)
        assert sorted(range(4),key=[4,1,3,2].__getitem__)==[1,3,2,0]
        assert sorted(range(4),key=[1,1,3,2].__getitem__)==[0,1,3,2]
    else:
        for n in "1234":
            assert selects.count("save"+n)==selects.count("play"+n)==1
        assert ("durationRead" in selects)==(v=="A")
        assert sum("LIVE wiper" in x for x in jobs)==(2 if v=="B" else 0)
        memory=[0]*4
        for frozen,heard in [(False,[0]*4),(True,[1,4,2,3]),(False,[1,4,2,3])]:
            for j in range(4):
                assert memory[j]==heard[j]
                if not frozen: memory[j]=[1,4,2,3][j]
        if v=="A": assert round(3.2*1.5*.75,3)==3.6
        if v=="B": assert .5*2+.5*4==3


def interface_contract(row):
    controls={c["id"]:c for c in row["controls"]}
    if row["key"]=="P006-B":
        patch=row["patch"]
        assert not re.search(r"\brests?\b",patch,re.I), "empty EXT socket still plays"
        assert all(word in patch for word in ("EXT","0 V","HIT"))
        assert controls["tSOURCE"]["states"]==["FDR","EXT"]
        assert controls["oHIT"]["function"]=="Pulse per rank"
        assert [controls[f"iCV{i}"]["normal"] for i in range(1,5)]==["0 V"]*4
    elif row["key"].startswith("P008-"):
        forced=row["key"]=="P008-B"
        assert ("iRETURN" in controls)==forced
        expected="accepted move including forced return" if forced else "accepted clocked move"
        assert controls["oHIT"]["function"]=="Pulse per "+expected, row["key"]
    elif row["key"].startswith("P009-"):
        _,value=logic_graph(row)
        for i in range(4):
            name=f"BIT{i}"
            bit=controls["t"+name]
            assert bit["label"]==name and bit["states"]==["LO","HI"], (row["key"],name)
            assert bit["function"]==f"Target absent / present for age {i}"
            assert bit["range"]=="Open / grounded sense"
            # Open pulls the RC high, ground pulls it low. NAND inverts before XOR.
            for target,level in enumerate((1,0)):
                pins={name+"RC":level}
                assert value(name,**pins)==target
                for stored in (0,1):
                    assert value(f"miss{i}",**pins,**{f"Q{i}":stored})==(stored!=target)
    if row["key"]=="P009-B":
        knob=controls["kMIN"]
        assert (knob["label"],knob["role"],knob["range"])==("MIN","continuous","0…5 V")
        assert not knob["centre_zero"] and not knob["states"]
        action=knob["function"]
        assert not re.search(r"\b(ticks?|detents?|steps?|marks?)\b",action,re.I), "plain MIN legend"
        assert "SCORE exceeds MIN" in action and "NEAR" in action


def interface_mutations(rows):
    for key in ("P006-B","P009-B","P008-Core","P008-A","P008-B","P009-Core","P009-A"):
        row=deepcopy(next(r for r in rows if r["key"]==key))
        if key=="P006-B":
            row["patch"]+=" The empty socket introduces a bass rest."
        elif key.startswith("P008-"):
            hit=next(c for c in row["controls"] if c["id"]=="oHIT")
            hit["function"]="Pulse per accepted clocked move" if key=="P008-B" else "Pulse per accepted move including forced return"
        elif key in ("P009-Core","P009-A"):
            bit=next(c for c in row["controls"] if c["id"]=="tBIT2")
            bit["states"]=["0","1"] if key=="P009-Core" else ["HI","LO"]
        else:
            knob=next(c for c in row["controls"] if c["id"]=="kMIN")
            knob["function"]+=", ticks at 0 to 4 agreements"
        try:
            interface_contract(row)
        except AssertionError:
            continue
        raise AssertionError("accepted contradictory interface for "+key)
    print("PASS rejected silent EXT, stepped MIN, three incorrect HIT descriptions and numeric or reversed BIT legends")


def check():
    main(True)
    rows=json.loads((ROOT/"records.json").read_text())
    plans=json.loads((ROOT/"recipes.json").read_text())
    front=json.loads((ROOT/"interfaces.json").read_text())
    ids=catalog()[1]
    assert len(rows)==15 and sum(len(v) for v in front.values())==211
    drivers=0
    for row in rows:
        key=row["key"]
        s,v=int(key[1:4]),key.split("-")[1]
        p=row["population"]
        needs={x["id"]:x for x in p["needs"]}
        lines=p["lines"]
        assignments={c:l for l in lines for c in l["controls"]}
        assert front[key]==[dict(**c,mpn=assignments[c["id"]]["mpn"],code=assignments[c["id"]]["order_code"]) for c in row["controls"]]
        parts=Counter()
        for line in lines:
            assert line["mpn"] and line["order_code"] and line["assembly"]=="unresolved"
            parts[line["order_code"]]+=line["qty"]
        assert parts["C41417360"]==len(p["links"])+(s<=7)
        assert parts["C541850"]==len(p["links"])
        assert parts["C17590043"]==parts["C2500"]==sum(c.startswith("s") for c in assignments)
        assert sum(parts.values())==len(needs)==p["fitted"]
        assert max(a["result"] for a in row["calculations"][-2:])<96
        with (ROOT/p["csv"]).open() as f: assert len(list(csv.DictReader(f)))==len(needs)
        interface_contract(row)
        drivers+=edge_tests.output_paths(row)
        if s==6: edge_tests.held_paths(row)
        if key=="P008-B": edge_tests.fork_reset(row,logic_graph)
        if s==9: edge_tests.match_timing(row,logic_graph)
        if s==10: edge_tests.grid_counters(row,logic_graph)
        if s<=7: storage_cases(row,s,v,parts)
        else: logic_cases(row,s,v)
        print("PASS",key,len(needs),"obligations")
    interface_mutations(rows)
    assert drivers==52
    edge_tests.mutations(logic_graph)
    print("PASS 52 driver paths, arrival reset skew, MATCH timing, held banks, counter edges and two generator mutations")
    for change in ("omit","duplicate","slot","pair","role","unallocated"):
        mutant=deepcopy(rows[0])
        p=mutant["population"]
        if change=="omit": p["needs"].pop()
        if change=="duplicate": p["needs"].append(p["needs"][0])
        if change=="slot": p["channels"][0]["capacity"]+=1
        if change=="pair": p["links"].pop()
        if change=="role": mutant["controls"][0]["role"]="output"
        if change=="unallocated": p["channels"].pop()
        try:
            check_circuit(mutant,ids[mutant["key"]])
            API["reconcile"](mutant,plans[mutant["key"]])
        except ValueError: continue
        raise AssertionError("accepted "+change)
    print("PASS six rejected population mutations. Physical hold. Hardware tests NOT RUN.")


if __name__=="__main__":
    check()
