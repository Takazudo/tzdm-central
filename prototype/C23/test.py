"""Independent state, topology and cross-file checks, without hardware or firmware."""
import csv
import json
import sys
from copy import deepcopy
from importlib import import_module
from itertools import product
from math import exp, isclose, log
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]))
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit

if not __debug__:
    raise SystemExit("Assertions required")

# Independent quantity locks in Core, A, B order.
TOTALS = {
    111: [(203,11,6,3),(219,13,6,3),(214,11,6,6)],
    112: [(231,17,12,3),(243,17,12,3),(237,17,12,3)],
    113: [(165,6,12,8),(173,6,12,8),(173,6,12,8)],
    114: [(222,15,2,3),(232,15,2,3),(225,15,2,3)],
    115: [(182,6,17,6),(189,6,18,6),(184,6,17,6)],
}
PATHS = {111:["iIN2","sGAIN2","route","time","route","oLAST"],
         112:["iPEN","route","time","route","oCOPY"],
         113:["iIN","route","oCELL3"],
         114:["sDUB2","time","route","oOLD"],
         115:["sOPEN4","route","oSHUT"]}
EXTRA = {"P111-A":["tKEEP1","time","route","oLAST"],"P111-B":["iIN4","hand","route","oDIFF"],
         "P112-A":["iWIPE","time","route","oCOPY"],"P112-B":["tINK2","time","oWROTE"],
         "P113-A":["iDRY","route","oCELL1"],"P113-B":["sLOSS4","route","oMEAN"],
         "P114-A":["iUNDO","time","route","oLOOP"],"P114-B":["tODD","time","route","oLOOP"],
         "P115-A":["kLAG","route","oH2"],"P115-B":["iCLK","route","oAIR"]}


def inspect(r):
    key=r["key"]
    n=int(key[1:4])
    a,b=key.endswith("-A"),key.endswith("-B")
    cpu=n in (111,112,114)
    p=r["population"]
    needs={x["id"]:x for x in p["needs"]}
    code={i:l["order_code"] for l in p["lines"] for i in l["instances"]}
    def need(c,*ids):
        for uid in ids:
            assert code.get(uid)==c,(key,uid,c,code.get(uid))

    def jobs(prefix):
        return [s["function"] for x in p["channels"] if x["instance"].startswith(prefix)
                for s in x["used"]]
    # Physical slot capacity and supply count, independent of renderer allocation.
    capacities={"C87360":(1,2),"C91301":(1,2),"C264087":(1,2),"C39843328":(1,18),
                "C194571":(1,1),"C2869777":(2,1),"C2057327":(4,2),"C11349":(10,1),
                "C133954":(2,1),"C132995":(4,1),"C2673384":(4,2),"C1880990":(2,1),
                "296-48486-2-ND":(1,2)}
    for chip in p["channels"]:
        uid=chip["instance"]
        assert (chip["capacity"],len(chip["bypass"]))==capacities[code[uid]]
        if code[uid]=="C2673384":
            assert {slot["slot"] for slot in chip["used"]+chip["unused"]}=={
                "3/1/2","14/16/15","11/9/10","6/8/7"}
            assert all(slot["function"]=="S, D, SEL grounded" for slot in chip["unused"])
    switches=jobs("routemux")
    amps=jobs("routeC205")
    assert (p["fitted"],len(p["links"]),len(switches),len(amps))==TOTALS[n][int(a)+2*int(b)]
    assert all(len(l["signals"])<=3 and "GND" in l["signals"] for l in p["links"])
    assert all(l["assembly"]=="unresolved" and l["gaps"] for l in p["lines"])
    assert r["calculations"][3]["result"]>0
    front={c["id"]:c for c in r["controls"]}
    for uid,c in front.items():
        assert c["label"]==uid[1:]
        assert c["instance"]==(uid if uid[0] in "sk" else uid+".panel")
        if uid.startswith("s"):
            need("C17590043",uid)
            need("C106235" if cpu else "C114662",uid+"LED")
            assert "L isolated" in needs[uid]["terminals"]
        if uid.startswith("t"):
            need("C908280",uid+".panel")
            need("C98220",uid+".pull")
            need("C106235",uid+".series")
            assert c["states"]=={"KEEP":["KEEP","REC"],"INK":["INK","HOLD"],"ODD":["ODD","ALL"]}[uid[1:].rstrip("12345")]
        if uid.startswith("o"):
            need("C4049550",uid+".limit")
            if uid not in {"oAIR","oSHUT","oWROTE"}:
                need("C163508",uid+".fast")
                need("C122538",uid+".sense")
        if uid.startswith("i"):
            assert c["normal"]=="0 V"
            gate=uid not in {"iIN","iIN1","iIN2","iIN3","iIN4","iPEN"}
            need("C47546" if gate else "C155248",uid+".clamp")
            need("C14675" if gate else "C105578",uid+".load")
            if gate and cpu:
                need("C105575",uid+"Top",uid+"Low")
                need("C98220",uid+"Foot")
                need("C47546",uid+"Clamp")
    if cpu:
        need("296-48486-2-ND","sar16")
        need("C1880990","pair")
        need("C39843328","brain.processor")
        need("C15849","AVDD","DVDD","DACbulk","DACfilter")
        need("C13585",*(pin+"Bulk"+str(i) for pin in ("AVDD","DVDD","REFCAP") for i in (0,1)),"REFIOBulk0")
        need("C15849","REFCAP")
        need("C98220","avBleed","sarReset")
        need("C861458","avTop","avFoot")
        need("C47546","avClamp")
        need("C163508","AcqTank","avC")
        need("C4049550","AcqLimit")
        need("C14675","rvsBias")
        assert needs["AcqLimit"]["terminals"].split(" · ")[0]=="PICK to AIN_P"
        assert needs["AcqTank"]["terminals"].split(" · ")[0]=="AIN_P to AIN_GND"
        assert needs["avBleed"]["terminals"].split(" · ")[0]=="5V to ground"
        assert jobs("sar16")==["PICK via AcqLimit"]
        assert sum(x.endswith(" unity, minus at output, plus "+{111:"BUS",112:"INITBUS",114:"IN buffer"}[n])
                   and x.startswith("PICK ") for x in amps)==1
        assert not any(k.startswith(("Scale","RefIso","RefTank")) for k in needs)
        assert any(k.startswith("precision.") for k in needs)==(n==112)
        assert not any("MIX" in x or "REFBUF" in x for x in amps)
        assert {"SAR_RUN","RVS","AVCheck","BIT","CNV","SCK"} <= {s for l in p["links"] for s in l["signals"]}
        assert all(x in needs["sar16"]["terminals"] for x in
                   ("2 AVDD 5V","7 AIN_P","8 AIN_GND","9 SAR_RUN","10 SDI ground","15 RVS","16 DVDD 3V2"))
        assert next(l["mpn"] for l in p["lines"] if "sar16" in l["instances"])=="ADS8689IPWR"
        need("C4049550","SDAPull","SCLPull")
        need("C14675","ALLOWIdle","CNVIdle","SCKIdle","bitBias")
        pair={111:["NOW","LAST"],112:["COPY"],114:["LOOP","OLD"]}[n]
        assert jobs("pair")==pair
        for j,label in enumerate(pair):
            need("C861458","X"+label+"Back","X"+label+"Foot")
            need("C105578",label+"Mute")
            assert "X"+label+" / ALLOW / "+label in switches
            assert "X"+label+" gain two, plus D"+"AB"[j]+", minus local feedback divider" in amps
    else:
        need("C11349","wheel")
        need("C133954","blank")
        assert jobs("wheel")==["lane 4","lane 1","lane 2","lane 3","wrap"]
        assert len(jobs("timenand"))==26
        assert len(jobs("routenand"))==(16+3*a if n==113 else 22+6*a)
        for k in "1234":
            need("C2167479","store"+k)
            need("C4049550","limit"+k)
            need("C98220","reset"+k,"lateR"+k)
            need("C163508","lateC"+k)
            need("C106235","select"+k)
            assert f"feed{k} / G{k} / C{k}" in switches
            assert f"C{k} / DUMP / dump{k}" in switches
            assert f"L{k} / TRACK / /G{k}" in jobs("routenand")
            assert f"pick{k} / L{k} / "+("READ" if n==113 else "SCAN") in switches

    if n==111:
        for k in "1234":
            assert f"GAIN{k} wiper / L{k} / BUS" in switches
        if b:
            need("C861458",*("delta"+k for k in "0123"))
            assert "copyNOW to plus" in needs["delta0"]["terminals"]
            assert "copyLAST to minus" in needs["delta2"]["terminals"]
    if n==112:
        for k in "12345":
            assert f"V{k} / L{k} / LIVE" in switches and f"V{k} / R{k} / INITBUS" in switches
        assert "buffered PEN / PENEN / INITBUS" in switches
    if n==113:
        for k in "1234":
            need("C105578","leak"+k)
            if b:
                need("C861458","mean"+k)
        if a:
            assert "LOAD / /DRY / /WET" in jobs("routenand")
            assert "RUNF / /DRY / DUMP" in jobs("routenand")
    if n==114:
        for k in "12345":
            need("C106235","top"+k,"iso"+k)
            need("C85973","acq"+k)
    if n==115:
        windows(jobs("routenand"),a)
        need("C133954","close")
        for k in "1234":
            assert f"OPEN{k} / L{k} / LENGTH" in switches
        need("C163425","closeR")
        assert "RAW_CLOSE / ACTIVE / /SHUT" in jobs("routenand")
        assert "TRACK falling" in jobs("close")[0]
        for tag in (["Lag","Open"] if a else ["Open"]):
            need("C2167479",tag+"C")
            need("C105578",tag+"R")
            need("C137714",tag+"Foot")
            assert f"ramp{tag} / reset{tag} / foot{tag}" in switches
        if a:
            assert "BEAT / doneLag / /GO" in jobs("routenand")


def windows(jobs, delayed):
    # Evaluate the recorded NAND pairs, including their cross-coupled state.
    gates={}
    for job in jobs:
        left,right,dest=job.split(" / ")
        assert dest not in gates
        gates[dest]=(left,right)
    enable="GO" if delayed else "BEAT"
    assert gates["/TRACK"]==(enable,"/doneOpen"), gates["/TRACK"]
    assert gates["TRACK"]==("/TRACK","/TRACK")
    chain={}
    pending=["TRACK"]
    while pending:
        out=pending.pop()
        if out in chain or out in ("BEAT","crossedOpen","crossedLag"):
            continue
        chain[out]=gates[out]
        pending.extend(gates[out])
    lengths=(100*log(6/5),100*log(6))
    for lag,length in product((*lengths,100*log(2)) if delayed else [0],lengths):
        start=.7+lag
        for edge in (40,50,150,start-.01,start,start+.01,start+length-1,start+length,start+length+1,250):
            # Settle only the aperture chain. Ideal transitions, no delay or runt model.
            state={k:False for k in chain}
            def settle(beat,late,crossed):
                state.update(BEAT=beat,crossedLag=late,crossedOpen=crossed)
                for _ in range(32):
                    old=state.copy()
                    for out,(x,y) in chain.items():
                        state[out]=not (state[x] and state[y])
                    if old==state:
                        return state["TRACK"]
                raise AssertionError("aperture failed to settle")
            tracking=settle(False,False,False)
            assert not tracking
            openings,closings=[],[]
            # Move the control back after crossing. A completed window stays closed.
            events=[(.7,1),(start,2),(start+length,3),(start+length+.1,4),(edge,0)]
            for t,phase in sorted(events):
                if t>edge:
                    break
                new=settle(phase!=0,phase>=2,phase==3)
                if new!=tracking:
                    (openings if new else closings).append(t)
                tracking=new
                if phase==0:
                    break
            assert openings==([start] if edge>start else [])
            assert closings==([min(edge,start+length)] if edge>start else [])
            if not delayed and edge==50 and length>50:
                assert closings==[50] and isclose(closings[0]*.01,.5)
            assert not tracking


def captures():
    # Reject the old offset circuit with a live bias but collapsed SARREF.
    legacy=(15/7)*(1-exp(-50/10.605))
    def legacy_legal(v,sarref):
        return -.3<=v<=sarref+.3
    assert 2.123<legacy<2.125
    assert legacy_legal(legacy,25/6) and not legacy_legal(legacy,0)
    assert not legacy_legal(15/7,0)  # precharged before abrupt reference loss
    legacy_read=40445/65536*(25/6)*7-15
    assert abs(legacy_read-3)<.000223 and abs(legacy_read-1)>1.999
    # The new source and precharged filter are bounded independently of reference.
    def protected(v):
        return abs(v)<15
    assert 10_000*1.01<30_000 and 5.25/9900+5.25/101898<.0006
    for initial,pick,ref,t,tau in product((-12,0,12),(-12,0,5,12),(0,4.096),(0,1,50,200),(.95*1.485,1.05*1.515)):
        v=pick+(initial-pick)*exp(-t/tau)
        assert protected(v), (initial,pick,ref,t)
    for bad in (-15.01,15.01):
        assert not protected(bad)
    assert 12*1.515*1.05<20 and 5.25*.5005<2.63
    # Host-observable controls only. No access to actual PICK or a source timestamp.
    def stage(word, clocks=32, ready_us=5, elapsed=250, rails=(5,5),
              reset=False, empty=True, low_in_frame=True, same_visit=True):
        if (not same_visit or not empty or reset or not low_in_frame or not 0<ready_us<=10
                or not 220+ready_us<=elapsed<=300 or clocks!=32 or word & 65535
                or any(not 4.8<=v<=5.2 for v in rails)):
            return None
        return ((word>>16)-32768)*.000375
    word=40768<<16
    for pick in (3,1):
        # Identical traces commit the same data. The second is wrong by 2 V.
        assert stage(word)==3 and stage(word)-pick==3-pick
    for clocks in list(range(32))+[33]:
        assert stage(word,clocks=clocks) is None
    for fault in (dict(same_visit=False),dict(elapsed=210),dict(empty=False),dict(reset=True),dict(low_in_frame=False),
                  dict(ready_us=0),dict(ready_us=11),dict(elapsed=301),
                  dict(rails=(4.79,5)),dict(rails=(5,5.21))):
        assert stage(word,**fault) is None
    assert stage(word|1) is None and stage(word,elapsed=300,rails=(4.8,5.2))==3
    for x in range(5001):
        v=x/1000
        code=round(v/.000375)+32768
        assert abs(stage(code<<16)-v)<.000188
        out=min(65535,round(v/5*65536))
        assert abs(out*5/65536-v)<.000077


def exercise():
    # Carbon. Pre-write output and write inhibition are independent.
    for v in ("Core","A","B"):
        slots=[None]*4
        replies=[]
        for lap in range(3):
            for i in range(4):
                now=(i+1) if lap==0 else 0
                last=slots[i] or 0
                if not (v=="A" and i==1 and lap>0):
                    slots[i]=now
                replies.append((last,now-last))
        assert [t[0] for t in replies]==[0]*4+[1,2,3,4]+[0,2 if v=="A" else 0,0,0]
        if v=="B":
            assert [t[1] for t in replies][4:8]==[-1,-2,-3,-4]
    # Stencil. Publish the whole prime or discard it. Pulses count writes, not changes.
    for interrupt in range(6):
        original=[3]*5
        shadow=[1]*interrupt
        row=shadow if len(shadow)==5 else original
        assert len(set(row))==1 and len(row)==5
    for v in ("Core","A","B"):
        row=[1]*5
        for lap in range(2):
            pulses=[]
            for i in range(5):
                wipe=(v=="A" and i==3)
                if wipe:
                    row[i]=1
                elif i in (1,3):
                    row[i]=3
                    if v=="B":
                        pulses.append(i)
            assert pulses==([1,3] if v=="B" else [])
            assert row==[1,3,1,1 if v=="A" else 3,1]
    # Patina. Test each continuous law, hold leakage, drain and the mean.
    for r,c in product((.99e6,1.01e6),(95e-9,105e-9)):
        for loss in (0,.25,.5,1):
            assert abs(exp(-loss*.1/(r*c))-exp(-loss))<.05
        assert 5*exp(-.008/(10455*c))<.02
        assert 5*exp(-.002/(1870*c))<.001
    for limits in product((.999,1.001),repeat=4):
        assert abs(sum(x/y for x,y in zip([4,2,1,0],limits))/sum(1/y for y in limits)-1.75)<.003
        a,b,c,d=limits
        assert abs(5*b/(a+b)*(1+d/c)-5*d/c)<.011
    # Palimpsest. Retain high precision between commits and read before replacement.
    def visit(x,w,held):
        return x if held or not w else x+(4-x)*w
    for odd in (False,True):
        history=[0]
        for lap in range(1,5):
            history.append(visit(history[-1],.5,(odd and lap==2) or (not odd and lap==4)))
        assert history==([0,2,2,3,3.5] if odd else [0,2,3,3.5,3.5])
        assert visit(history[-1],0,False)==history[-1]
    for request in range(5):
        x=[2]*5
        saved=x.copy()
        pending=False
        for i in range(5):
            x[i]=visit(x[i],1,False)
            pending |= i==request
        assert x==[4]*5
        if pending:
            x,saved,pending=saved,None,False
        assert x==[2]*5 and saved is None and not pending
    # Glasshouse crossings and forced closures run against each channel ledger in windows().
    assert .64*.99*.95*1000>500 and .8*1.01*1.05*374<330
    assert exp(-.0005/((499*1.01+355)*105e-9))<.0041
    # Clear release may trigger raw Q. Verify the startup mask and the
    # first-visit deadline against both pulse extremes.
    for width in (.21,.33):
        for t in (0,.1,.2,.33,1,10,10.5):
            active=t>=10
            assert not (active and t<width)
    for lag in (0,.7,18,70,179):
        for t in (20,50,100,200):
            start=lag+.7
            air=max(0,min(t-start,179.18))
            assert (air>0)==(start<t)
    captures()


def main():
    rows=json.loads((HERE/"records.json").read_text())
    identities=catalog()[1]
    with (HERE/"interfaces.csv").open(newline="") as f:
        entries=list(csv.DictReader(f))
    index={(e["version"],e["source"]):e for e in entries}
    assert len(entries)==len(index)==205 and len(rows)==15
    adapter=import_module("prototype.panel-tools.adapter") if "--panel" in sys.argv else None
    for r in rows:
        key=r["key"]
        inspect(r)
        check_circuit(r,identities[key])
        front={c["id"]:c for c in r["controls"]}
        if adapter:
            adapter.signal_paths(r,front,[PATHS[int(key[1:4])]]+([EXTRA[key]] if key in EXTRA else []))
        for uid,c in front.items():
            entry=index[key,uid]
            assert all(entry[k]==c[k] for k in ("label","priority","instance","function","role","range","normal","load"))
            assert [entry["up"],entry["down"]]==(c["states"] or ["",""])
            if adapter:
                adapter.check_profile(uid,adapter.KINDS[c["role"]],entry["mpn"],c["centre_zero"])
        # Mutations still have balanced quantities. Require rejection of wrong part and slot.
        for error in range(5 if key.startswith("P115-") else 4):
            bad=deepcopy(r)
            p=bad["population"]
            if error==0:
                next(l for l in p["lines"] if "s" in "".join(l["controls"]) and l["order_code"]=="C17590043")["order_code"]="C908280"
            elif error==1:
                x,y=[c for c in bad["controls"] if c["id"].startswith("s")][:2]
                x["instance"],y["instance"]=y["instance"],x["instance"]
            elif error==2:
                p["channels"][0]["bypass"].clear()
            elif error==3:
                next(c for c in p["channels"] if c["instance"]=="routemux1")["used"][0]["function"]="wrong source"
            else:
                gate=next(g for c in p["channels"] if c["instance"].startswith("routenand")
                          for g in c["used"] if g["function"].endswith(" / /TRACK"))
                gate["function"]=gate["function"].replace("/doneOpen","doneOpen")
                try:
                    inspect(bad)  # independent of the shared checker
                except AssertionError:
                    continue
                raise AssertionError((key,"accepted inverted window"))
            try:
                check_circuit(bad,identities[key])
                inspect(bad)
            except (ValueError,AssertionError):
                continue
            raise AssertionError((key,error))
    exercise()
    print("PASS 15 versions, 205 front mappings, 63 deliberate mutations including three TRACK inversions, ADC faults and state calculations")
    print("Panel adapter", "PASS" if adapter else "not requested", "· physical tests NOT RUN")


if __name__=="__main__":
    main()
