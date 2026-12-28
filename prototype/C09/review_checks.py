"""Regression screens for the connector handoff and two analog boundaries."""
from itertools import product
from math import exp
import re


def check_interface(row, manifest, csv_rows):
    """Join exact control IDs across the record, editable handoff, ledger and CSV."""
    expected = row["controls"]
    instances = {ref:line for line in row["population"]["lines"] for ref in line["instances"]}
    expected_rows = [dict(**c,mpn=instances[c["instance"]]["mpn"],
                          code=instances[c["instance"]]["order_code"]) for c in expected]
    pairs = [(c["id"], c["instance"]) for c in expected]
    front = [(r["control"],r["instance"]) for r in csv_rows if r["control"] or r["kind"]=="front"]
    if (len(set(c for c,_ in pairs))!=len(pairs) or len(set(i for _,i in pairs))!=len(pairs)
            or sorted(front)!=sorted(pairs) or manifest!=expected_rows):
        raise ValueError(row["key"]+" front assignment mismatch")
    for r in csv_rows:
        if r["control"] and (r["kind"]!="front" or r["key"]!=row["key"]
                or r["mpn"]!=instances[r["instance"]]["mpn"]
                or r["order_code"]!=instances[r["instance"]]["order_code"]):
            raise ValueError(row["key"]+" front identity mismatch")


def allocation(row):
    p = row["population"]
    parts = {i:line["order_code"] for line in p["lines"] for i in line["instances"]}
    ends = {n["id"]:n["terminals"].split(" · ")[0] for n in p["needs"]}
    jobs = {s["function"] for a in p["channels"] for s in a["used"]}
    gates = {}
    for f in jobs:
        m = re.fullmatch(r"(\w+) = NAND\((\w+), (\w+)\)", f)
        if m:
            gates[m[1]] = m.groups()[1:]
    def high(signal, **values):
        if signal=="5V":
            return True
        if signal in values:
            return values[signal]
        left,right=gates[signal]
        return not (high(left,**values) and high(right,**values))
    return parts,ends,jobs,high


def splice(row):
    parts,ends,jobs,high=allocation(row)
    assert "FRESH open collector, + deadline and − halfRamp" in jobs
    assert any(f.startswith("LOST samples 5V on notFRESH rise.") for f in jobs)
    assert any(f.startswith("ARMED samples 5V on READ rise.") for f in jobs)
    assert any(f.startswith("VALID samples ARMED on READ rise.") for f in jobs)
    assert any(f.startswith("deadline from + deadlinetap") for f in jobs)
    assert any(f.startswith("halfRamp from + halfRamptap") for f in jobs)
    assert "Asafe through switch high on notVALID to selected" in jobs
    assert "editedsafe through switch high on VALID to selected" in jobs
    assert "JOIN from + selected and − JOIN unity feedback" in jobs
    assert "sample through switch high on SAMPLE to memory" in jobs
    assert [parts[k] for k in ("deadlinetop","deadlinefoot","halfRamptop","halfRampfoot",
                              "rampC","rampFeed","Aisolate","editedisolate")] == [
        "C98220","C163425","C861458","C861458","C85973","C105578","C4049550","C4049550"]
    assert ends["deadlinetop"]=="+REF to deadlinetap" and ends["deadlinefoot"]=="deadlinetap to GND"
    clears={s.split()[0]:s.split("/CLR ")[1].split(",")[0] for s in jobs if "/CLR " in s}
    for run,zero,lost,read in product([False,True],repeat=4):
        assert high(clears["LOST"], RUN=run,notZERO=not zero)==(run and not zero)
        for q in ("ARMED","VALID"):
            assert high(clears[q], RUN=run,notLOST=not lost)==(run and not lost)
        assert high("SAMPLE", READ=read,notLOST=not lost)==(read and not lost)
    # Independent ±1% reference envelopes, divider tolerances, 10 mV comparison
    # error, up to 0.5 V residual after ZERO, and 0.2 ms total delay budget.
    low=(4.95*37.026/(37.026+10.1)-.010)/.5005
    top=(5.05*37.774/(37.774+9.9)+.010)/.4995
    early=(low-.5)/(.505/(.99*.95))
    late=.2+top/(.495/(1.01*1.05))
    assert 12.5 < early < late < 19 and top<9
    for hz,width,cv,soft in product([80,250],[0,.25,1],[-5,0,5],[0,5]):
        period=1000/hz
        assert period<early
        # No incoming READ. Expiry suppresses even a permanently asserted INSIDE.
        wide=width*5+cv>0
        inside=period*.5*(width*5+cv)/10 > 5.65
        if hz==80 and width==1 and cv==5:
            assert inside
        assert high("notFRESH",FRESH=False)
        lost=True
        armed=valid=high(clears["VALID"],RUN=True,notLOST=not lost)
        assert not high("WINDOW",VALID=valid,WIDE=wide,INSIDE=inside,notZERO=True)
        # A residual in the softening path must have no influence on idle JOIN.
        rate=(22*(5-soft)+5)/23
        tau_ms=.22/rate
        wet=5*exp(-.05/tau_ms)
        a,insert=2.,-3.
        edited=a+(insert-a)*wet/5
        join=(edited if valid else a)*1e6/(1e6+1515+350)
        assert not valid and abs(join-a)<.01*a
        # First returning READ performs reset only. Second arms, third is usable.
        for index in range(3):
            assert high("SAMPLE",READ=True,notLOST=not lost)==(index>0)
            enabled=high(clears["ARMED"],RUN=True,notLOST=not lost)
            valid,armed=enabled and armed,enabled
            lost=lost and high(clears["LOST"],RUN=True,notZERO=False)
            assert valid==(index==2)
            assert high("WINDOW",VALID=valid,WIDE=wide,INSIDE=False,notZERO=False)==(valid and wide)
    return early,late


def sense(vcc, level, voice, run=True):
    # Sweep independent 0.1% arms, 1% guard, 0…350 Ω switches and 25 nA input bias.
    vals=[]
    for a,b,c,d,r,i in product((-1,1),repeat=6):
        high=51*(1+a*.001)
        low=51*(1+b*.001)
        feed=100*(1+c*.001)+.175*(1+r)
        g=1/feed if run else 0
        guard=1/(3000*(1+d*.01)) if voice else 0
        vals.append((vcc/high+level*g+i*.000025)/(1/high+1/low+g+guard))
    return min(vals),max(vals)


def imprint(row):
    parts,ends,jobs,high=allocation(row)
    for t in "1234":
        assert f"rising{t} open collector, + voiceSense{t} and − followSense{t}" in jobs
        envelope=("live" if row["key"].endswith("-B") else "contour")+t
        assert envelope+" from + env"+t+" and − "+envelope+" unity feedback" in jobs
        for side,source in [("voice","VOICE"+t),("follow",envelope)]:
            node=side+"Sense"+t
            assert source+" through switch high on RUN to "+node+"in" in jobs
            for role,code,terminals in [("feed","C122538",node+"in to "+node),
                    ("high","C861458","VCC to "+node),("low","C861458",node+" to GND")]:
                assert parts[node+role]==code and ends[node+role]==terminals
        for j,(a,b) in enumerate(zip(["voiceSense"+t,"deadA"+t,"deadB"+t],["deadA"+t,"deadB"+t,"GND"])):
            assert parts["guard"+t+str(j)]=="C105578" and ends["guard"+t+str(j)]==a+" to "+b
        assert "reset"+t+" through switch high on STOP to env"+t in jobs
        assert parts["discharge"+t]=="C4049550"
        assert "peak"+t+" through switch high on allow"+t+" to charge"+t in jobs
        for run,above in product([False,True],repeat=2):
            assert high("allow"+t,RUN=run,**{"rising"+t:above})==(run and above)
        for vcc in (10.5,11.3,12):
            for run,level in product((False,True),(-12,-3,0,.3,3,12)):
                for voice in (True,False):
                    lo,hi=sense(vcc,level,voice,run)
                    assert 0<lo<=hi<vcc-2
            # Comparator offset on top of independent network errors.
            for env in (0,.3,3):
                bottom,top=sense(vcc,env,False)
                for voice in (-3,-.001,0,env):
                    assert sense(vcc,voice,True)[1]+.0025<bottom
                assert sense(vcc,env+.3,True)[0]-.0025>top
        # Reset from a charged store. Step through a positive burst, the zero
        # crossing and a negative half-cycle with both fast and slow release.
        assert parts["env"+t+"store"]=="C15849"
        assert parts["DECAY"+t+"slow"]=="C105578"
        assert parts["DECAY"+t+"fast"]=="C105575"
        for decay in (1000,1/(1/1000+1/20.35)):
            env=3*exp(-15/(1.865*1.1))
            assert env<.003
            charge=.35+1/(1/100+1/2.55)
            for voice in (3.,0.,-3.,0.):
                above=sense(11.3,voice,True)[0]>sense(11.3,env,False)[1]+.0025
                connected=high("allow"+t,RUN=True,**{"rising"+t:above})
                assert connected==(voice>0)
                prev=env
                tau=1/(1/decay+int(connected)/charge)
                target=voice*tau/charge if connected else 0
                env=target+(prev-target)*exp(-.5/tau)
                assert (env>prev if connected else 0<env<prev)
            assert env*exp(-5)<.01*env
