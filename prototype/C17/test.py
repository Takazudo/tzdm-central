"""Independent arithmetic and ledger checks. Run from the root with -m."""
from collections import Counter
from cmath import phase
import csv
import re
from itertools import product
import json
from math import degrees, isclose, log, pi, exp
from .build import ROOT, main
from .engines import Mixer, queue

if not __debug__:
    raise SystemExit("Assertions required")
main(True)
rows={r["key"]:r for r in json.loads((ROOT/"records.json").read_text())}
manifest=json.loads((ROOT/"interfaces.json").read_text())
assert len(rows)==15 and sum(map(len,manifest.values()))==201
# Independent acceptance locks: quantity, packages, used sections, parked sections, pairs.
locks=[
    (158,12,36,9,10),(163,12,37,8,10),(173,15,40,14,11),
    (192,17,51,11,12),(199,17,52,10,13),(208,20,63,11,12),
    (204,26,86,12,9),(236,31,101,17,10),(248,29,98,12,9),
    (227,17,55,10,8),(232,17,56,9,8),(249,19,63,10,10),
    (261,32,103,11,12),(299,45,141,9,13),(277,33,106,12,12)]
total=Counter()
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
        assert Counter(r["instance"] for r in csv.DictReader(f))==Counter(lines.keys())==Counter(unique.keys())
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
    # 2164 current inputs, one stability branch per live cell only.
    live=sum(len(c["used"]) for c in slots if lines[c["instance"]]["mpn"]=="SSI2164S-TU")
    for code in ("C137714","C107054"):
        assert sum(l["order_code"]==code for l in lines.values())==live
    assert live==[4,4,4,4,4,4,4,5,5,9,9,9,6,6,6][list(rows).index(key)]
    total.update(dict(instances=p["fitted"],packages=len(slots),used=counts[2],parked=counts[3],
                      pairs=counts[4],groups=len(p["lines"])))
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
cut=1/(2*pi*51e3*1e-9)
for pole in (cut,cut*gain(1),1000):
    for freq in (20,100,1000,5000,10000):
        low=1/(1+1j*freq/pole)
        high=1-low
        assert abs(high+low-1)<1e-10 and abs(abs(low-high)-1)<1e-10
witness("P082-Core",abs(1-1/(1+100j/cut)))
witness("P082-A",abs(1/(1+100j/cut)))
witness("P082-B",degrees(phase(2/(1+1j)-1)))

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
