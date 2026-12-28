"""Independent arithmetic and ledger checks. Run from the root with -m."""
from collections import Counter
from cmath import phase
import csv
import re
from itertools import product
import json
from math import degrees, isclose, log, pi, exp
from .build import ROOT, main
from .headroom import admissible, cutoff, transient
from .engines import Mixer, queue

if not __debug__:
    raise SystemExit("Assertions required")
main(True)
rows={r["key"]:r for r in json.loads((ROOT/"records.json").read_text())}
manifest=json.loads((ROOT/"interfaces.json").read_text())
assert len(rows)==15 and sum(map(len,manifest.values()))==201
# Independent acceptance locks: quantity, packages, used sections, parked sections, pairs.
locks=[
    (158,12,36,9,10),(163,12,37,8,10),(175,15,40,14,11),
    (194,17,51,11,12),(201,17,52,10,13),(210,20,63,11,12),
    (206,26,86,12,9),(238,31,101,17,10),(250,29,98,12,9),
    (227,17,55,10,8),(232,17,56,9,8),(249,19,63,10,10),
    (263,32,103,11,12),(301,45,141,9,13),(279,33,106,12,12)]
total=Counter()
regulated=set()
states=0
orders={
    "C137714": ("component-yageo-rc-l-resistors","src-rc0603fr-07499rl-jlcpcb"),
    "C107054": ("component-yageo-cc0603-capacitors","src-cc0603jrnpo9bn561-jlcpcb"),
}
verified=0
for (key,row),lock in zip(rows.items(),locks):
    p=row["population"]
    slots=p["channels"]
    counts=(p["fitted"],len(slots),sum(len(c["used"]) for c in slots),
            sum(len(c["unused"]) for c in slots),len(p["links"]))
    assert counts==lock,(key,counts)
    unique={n["id"]:n for n in p["needs"]}
    assert len(unique)==len(p["needs"])==p["fitted"]
    assert sum(l["qty"] for l in p["lines"])==p["fitted"]
    for line in p["lines"]:
        assert line["qty"]==len(set(line["instances"]))==len(line["instances"])
    for f in (key+".md",key+"-bom.md","engineering.md","README.md"):
        for target in re.findall(r"\]\(([^)]+)\)",(ROOT/f).read_text()):
            if not target.startswith("https://"):assert (ROOT/target.split("#")[0]).is_file(),target
    lines={n:l for l in p["lines"] for n in l["instances"]}
    with (ROOT/(key+".csv")).open() as f:
        expanded=list(csv.DictReader(f))
        assert Counter(r["instance"] for r in expanded)==Counter(lines.keys())==Counter(unique.keys())
    assert {c["instance"] for c in manifest[key]}=={k for k,n in unique.items() if n["kind"]=="front"}
    assert {n["instance"] for n in slots}=={i for i,n in unique.items() if n["kind"]=="ic"}
    bypass=set()
    for c in slots:
        assert len({a["slot"] for a in c["used"]+c["unused"]})==c["capacity"]
        assert not bypass.intersection(c["bypass"])
        bypass.update(c["bypass"])
        line=lines[c["instance"]]
        if line["mpn"] in ("OPA4991IPWR","OPA4197IPWR","TMUX6112PWR","SSI2164S-TU"):
            assert [lines[j]["order_code"] for j in c["bypass"]]==["C14663"]*2
    assert sum(n["kind"]=="mate" for n in unique.values())==len(p["links"])*2
    assert all(l["assembly"]=="unresolved" and any(g["field"]=="assembly" for g in l["gaps"]) for l in p["lines"])
    assert all(t["result"]<96 for t in row["calculations"][-2:])
    assert max(t["result"] for t in row["calculations"] if t["subject"]=="Reference output")<10
    electrical={c["subject"]:c["result"] for c in row["calculations"]}
    preload={k:l["order_code"] for k,l in lines.items() if k.startswith("preload")}
    if any(l["mpn"]=="UA78L05ACDR" for l in lines.values()):
        regulated.add(key)
        assert preload=={"preloadMain":"C99782","preloadMargin":"C861458"}
        assert all(unique[k]["block"]=="rack" and "5V regulator output to GND" in unique[k]["terminals"]
                   for k in preload)
        # Even the lightest steady load must source 1 mA. Reproduce omission
        # of either shunt and the uncorrected all-open queue divider case.
        assert 4.75/(1.02*4.7)-.05 < 1 and 4.75/(1.02*51) < 1
        assert 4.75/(1.02*30) < 1
        pulls=[10 for c in row["controls"] if c["id"].startswith("t")]
        if key.startswith("P085"):
            assert all(lines[q+"pull"]["order_code"]=="C861458" for q in ("Avalid","Bvalid","Cvalid","slow"))
            gate=[k for k in lines if k.endswith(".pull") and k.startswith(("iKEY","iLOCK"))]
            assert len(gate)==(4 if key.endswith("-A") else 3)
            assert all(lines[k]["order_code"]=="C99782" for k in gate)
            pulls+=[4.7]*len(gate)+[51]*4
        # Enumerate even logically unreachable combinations as a superset.
        base=1/4.7+1/51
        assert isclose(electrical["Minimum regulator load"],4.75*base/1.02-.05,abs_tol=.00005)
        for active in product((0,1),repeat=len(pulls)):
            states+=1
            conductance=base+sum(a/r for a,r in zip(active,pulls))
            if key.startswith("P085"):conductance+=1/30
            minimum=(4.75-.55)*conductance/1.02-.05+.55*base/1.02
            maximum=5.25*conductance/.98+2
            assert 1<=minimum<=maximum<=electrical["Maximum regulator load"]<40
            assert 7<11.3-.102*(7+maximum)<=12
        assert electrical["Minimum regulator supply"]>=9.67
    else:
        assert not preload and "Minimum regulator load" not in electrical
    # 2164 current inputs, one stability branch per live cell only.
    live=sum(len(c["used"]) for c in slots if lines[c["instance"]]["mpn"]=="SSI2164S-TU")
    for code,(owner,source_id) in orders.items():
        sources=json.loads((ROOT.parents[1]/".claude/skills"/owner/"sources.json").read_text())["sources"]
        record,=(s for s in sources if s["source_id"]==source_id)
        order,=(s for s in row["sources"] if s["authority"]=="supplier" and "order_code="+code in s["conditions"])
        assert order["id"]==source_id and order["url"]==record["authoritative_url"]
        assert order["locator"]==record["locator"] and order["revision"]==record["revision"]
        assert order["date"]==record["retrieval_date"] and order["verdict"]=="CONFIRMED - distributor identity only"
        assert order["url"] in (ROOT/"engineering.md").read_text()
        fitted=[l for l in lines.values() if l["order_code"]==code]
        assert len(fitted)==live and all(l["supplier"]=="JLCPCB" and source_id in l["evidence"] for l in fitted)
        exported=[r for r in expanded if r["order_code"]==code]
        assert len(exported)==live and all(r["supplier"]=="JLCPCB" and source_id in r["evidence"] for r in exported)
        verified+=1
    assert live==[4,4,4,4,4,4,4,5,5,9,9,9,6,6,6][list(rows).index(key)]
    total.update(dict(instances=p["fitted"],packages=len(slots),used=counts[2],parked=counts[3],
                      pairs=counts[4],groups=len(p["lines"])))
assert regulated=={"P081-B"}|{"P0"+str(n)+"-"+v for n in (82,83,85) for v in ("Core","A","B")}
assert verified==30
print("PASS",verified,"selected supplier references with matching BOM and CSV entries")
assert total["instances"]==3346 and total["groups"]==2644
assert 4.75-.010*51*1.02 > 4.2  # 10 µA total high-state sink including feedback
assert 5.25/(51*.98)<.11
assert 95.708+1>96 and rows["P085-B"]["calculations"][-2]["result"]==95.268
print("PASS",len(regulated),"regulators,",states,"load combinations including simultaneous extinction")
print("Accounting across alternatives only",dict(total))

def witness(k,x,tol=.0001):
    assert isclose(rows[k]["calculations"][0]["result"],x,abs_tol=tol),k

def minus(x,ref=None,omit=False):
    avg=sum(x[:2])/2 if omit else sum(x)/3
    return avg,[v-(avg if ref is None else ref) for v in x]

assert minus([2]*3)==(2,[0]*3)
avg,d=minus([2.6,2,2])
assert abs(sum(d))<1e-12
witness("P081-Core",d[1])
assert minus([2]*3,0)==(2,[2]*3)
witness("P081-A",minus([2]*3,1)[1][0])
witness("P081-B",minus([3,3,0],omit=True)[1][2])

def gain(vc):
    return 10**(-vc/.66)
assert round(cutoff(0),2)==95.30 and round(cutoff(5),2)==3120.69
for suffix,maximum in [("Core",2.0052),("A",4.),("B",5.7437)]:
    key="P082-"+suffix
    limits={c["subject"]:c["result"] for c in rows[key]["calculations"]}
    assert all("±2 V peak" in c["range"] for c in rows[key]["controls"] if c["id"] in ("iL","iR","iSIDEIN"))
    old_error,old_band=transient(key,5)
    assert abs(old_error-9.69)<.01 and old_error>9
    if suffix=="A":assert old_band==10
    if suffix=="B":
        assert abs(old_band-14.36)<.01 and old_band>11.3
        assert abs(transient(key,3)[1]-8.616)<.001
    err,band=transient(key,2)
    assert abs(err-3.8758)<.001 and abs(band-maximum)<.001
    assert abs(band-limits["Peak band demand"])<.0001
    assert abs(err-limits["Peak error demand"])<.0001
    assert limits["SPLIT at 0 V"]==95.3012 and limits["SPLIT at 5 V"]==3120.6852
    assert max(abs(a-b) for a,b in zip((err,band),transient(key,2,5e-8)))<.002
    assert not admissible(5,0,0,0) and not admissible(3,0,0,0)
    assert admissible(2,0,0,1) and admissible(2,2,2,.55)
    assert not admissible(2,2,2,1)
    print(key,"rejected ±5 V demands",round(old_error,3),round(old_band,3),"working",round(err,3),round(band,3))
cut=1/(2*pi*51e3*1e-9)
for pole in (cut,cut*gain(1),1000):
    for freq in (20,100,1000,5000,10000):
        low=1/(1+1j*freq/pole)
        high=1-low
        assert abs(high+low-1)<1e-10 and abs(abs(low-high)-1)<1e-10
witness("P082-Core",abs(1-1/(1+100j/cut)))
witness("P082-A",abs(1/(1+100j/cut)))
witness("P082-B",degrees(phase(2/(1+1j)-1)))

def polarity(control, interface, needs, lane):
    name="INV"+lane
    assert control["id"]==interface["id"]=="t"+name
    assert control["label"]==interface["label"]==name
    assert control["states"]==interface["states"]==["NOR","INV"], "return legends"
    assert control["normal"]==interface["normal"]=="Maintained, open then grounded"
    assert needs[control["instance"]]["terminals"]==f"2 {name} sense, 1 ground, 3 open"
    # After the guard delay the low command passes the return and high selects its inverter.
    for arm,source in (("Lo","RET"+lane),("Hi",lane+"negative")):
        tap=lane+"selected"+arm
        assert needs[tap]["role"]==source+" to protected "+tap

for variant in ("Core","A","B"):
    key="P083-"+variant
    needs={n["id"]:n for n in rows[key]["population"]["needs"]}
    for lane in "AB":
        control,=(c for c in rows[key]["controls"] if c["id"]=="tINV"+lane)
        interface,=(c for c in manifest[key] if c["id"]==control["id"])
        polarity(control,interface,needs,lane)
        for wrong in (["INV","NOR"],["+","−"]):
            try:
                polarity(control,dict(interface,states=wrong),needs,lane)
            except AssertionError as error:
                assert str(error)=="return legends"
            else:
                raise AssertionError((key,lane,wrong))
print("PASS six return legend pairs and twelve rejected reversals or obsolete signs")

witness("P083-Core",2*2*20/51)
witness("P083-A",1*.5)
witness("P083-B",-(5-.65)*100/104.7/6/.033,.01)
assert gain(2.55*(1-exp(-3.4/1.2)))<.001
assert 4.7*100/(4.7+100)<5

def distances(t):
    a,b,c=[max(t-v,0) for v in [1.25,2.5,3.75]]
    x,y=t-2*a+2*c,t-2*b
    return [y,1.25-x,2.5-y,1.25+x]

for i in range(1001):
    t=i/200
    d=distances(t)
    assert all(isclose(z,min(abs(t-j*1.25),5-abs(t-j*1.25)),abs_tol=1e-12) for j,z in enumerate(d))
    if i%250==0:assert d.index(min(d))==(i//250)%4
assert distances(0)==distances(5)
witness("P084-Core",gain(distances(.625)[0]*.2))
witness("P084-A",.51*gain(distances(1.25)[1]*.2))
witness("P084-B",sum(gain(distances(3.75)[n]*.2) for n in (0,3))/2)

for a,b,c,rev in product([False,True],repeat=4):
    grants=(a and (not rev or not (b or c)),b and not ((a and not rev) or (c and rev)),c and (rev or not (a or b)))
    expected=next((i for i in ([2,1,0] if rev else [0,1,2]) if [a,b,c][i]),None)
    assert grants==tuple(i==expected for i in range(3))
witness("P085-Core",100*log(4.976/2.896),.01)
witness("P085-A",2*.51*log(2))
# Replay the allocated NAND and D logic including simultaneous capture at each edge.
def simulate(snapshot):
    regs={}
    for keys,order,lock,expect in snapshot:
        for _ in range(6):
            state=dict(regs,KEYA=0,KEYB=0,KEYC=0,ORDER=order,LOCK=lock,slow=0,RUN=1,tick=1,
                       **{"5V":1},**{c+"valid":int(c in keys) for c in "ABC"})
            for q in ff:
                state[q]=regs.get(q,0)
                state["not"+q]=not state[q]
            for name,l,r in gates:
                if name not in state:state[name]=not(state[l] and state[r])
            regs={q:state[src] for q,src in ff.items()}
        assert tuple(regs["stored"+n] for n in "ABC")==tuple(n in expect for n in "ABC")
        assert regs["storeddirection"]==("!" in expect)
m=Mixer()
queue(m,"A")
ff={j.split()[0]:j.split()[2] for j in m.jobs["time","ff"]}
gates=[re.fullmatch(r"(\w+) = NAND\((\w+), (\w+)\)",j).groups() for j in m.jobs["time","nand"]
       if not j.startswith(("STOP =","RUN =","tick =","notPOR =","notnotPOR ="))]
simulate([("AC",1,1,""),("B",0,0,"B"),("AC",1,1,"B"),("AC",1,0,"AC!")])
# A one-stage key path would let the key asserted with LOCK through.
prior=gates
gates=[(out,"Afirst" if l=="Async" else l,"Afirst" if r=="Async" else r) for out,l,r in prior]
try:
    simulate([("B",0,0,"B"),("A",0,1,"B")])
except AssertionError:
    pass
else:
    raise AssertionError("Failed to catch a premature key")
gates=prior
witness("P085-B",40/51)
print("PASS 15 numerical witnesses, 1001 positions, 16 key/order states and clocked LOCK sequence. Hardware NOT RUN.")
