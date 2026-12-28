"""Event-history, level and output-ownership checks for the repaired strikes."""
import re
from itertools import product
from math import exp, isclose


def drivers(channels):
    """Parse the expanded package assignments, including physical inverse outputs."""
    outputs={}
    for ic in channels:
        name=ic["instance"]
        for used in ic["used"]:
            desc=used["function"]
            if name.startswith(("timetime","timeff")):
                bar=re.search(r"(?:complement|inverse) (\w+)",desc)
                assert bar and bar[1]=="not"+desc.split()[0]
                signals=[desc.split()[0],bar[1]]
            elif name.startswith("timenand"):
                assert " = NAND(" in desc
                signals=[desc.split()[0]]
            elif " from + " in desc or " open collector, +" in desc:
                signals=[desc.split()[0]]
            else:
                continue
            for signal in signals:
                if signal in outputs:
                    raise ValueError("duplicate driver "+signal)
                outputs[signal]=name
    return outputs


def package_test(channels,number):
    outputs=drivers(channels)
    if number not in (76,79):
        return
    q="reply" if number==76 else "second"
    assert all(", /Q open" not in u["function"] for c in channels for u in c["used"]
               if u["function"].startswith(q+" on "))
    assert outputs[q]==outputs["not"+q]==("timetime1" if number==76 else "timetime2")
    # Reintroduce the old NAND independently in every affected version.
    wrong=dict(instance="timenandExtra",used=[dict(function=f"not{q} = NAND({q}, {q})")])
    try:
        drivers(channels+[wrong])
    except ValueError as error:
        assert str(error)=="duplicate driver not"+q
    else:
        raise AssertionError("accepted parallel push-pull outputs")


def history(r,events,reset=7,cap=1,track=1.54,tau=.185):
    # ms, kΩ, µF. Age runs through the low interval. Hold tracks the moving ramp.
    age=stored=0.
    slope=.005/cap
    for event in events:
        bias=.005*r
        after=bias+(age-bias)*exp(-reset/(cap*r))
        edge=min(5,after+slope*(event-reset))
        moving=min(track,(5-edge)/slope)
        stored=edge+slope*(moving-tau)+(stored-edge+slope*tau)*exp(-moving/tau)
        stored=5+(stored-5)*exp(-(track-moving)/tau)
        age=min(5,edge+20*slope)
        yield edge,stored


def release(functions,parts):
    assert "agedischarge" not in parts
    controls=set()
    for branch in "ABC":
        assert parts["ageDump"+branch]["value_spec"]=="1k 0.1%"
        assert parts["ageDump"+branch]["terminals"].startswith("age clear "+branch+" to ground")
        path=next(f for f in functions if f.endswith(" to age clear "+branch))
        assert path.startswith("age node through switch high on ")
        controls.add(path.split()[6])
    assert len(controls)==1 and controls.pop()+" = NAND(RUN, notheel)" in functions
    assert "stored charge through switch high on reply to stored node" in functions
    assert [parts[n]["value_spec"].split()[0] for n in
            ("ageC","heelR","heelC","replyR","replyC","storedfeed","storedC")]==[
            "1u","100k","100n","22k","100n","1.5k","100"]
    sequence=[1500,20,30,100,500,1000,1200,1500]
    old=list(history(1.85,sequence))
    assert old[1][0]>old[2][0] and old[1][1]>old[2][1]
    assert 5.25*exp(-6/((1.001+.5)*1.1/3))<.0001
    assert 5.25*exp(-1.35/((1.515+.5)*.105))<.009
    for r,reset,cap,track,tau in product((.999/3,.45,1.501/3),(6,7,8),(.9,1,1.1),
                                         (1.35,1.54,1.7),(.1485,.185,.211575)):
        samples=list(history(r,sequence,reset,cap,track,tau))
        assert .05<samples[1][0]<.09 and .09<samples[2][0]<.15
        assert samples[1][1]<samples[2][1]
        pitch=[159.155*10**(-(.47-.047*(2.5+.982*v))/.66) for _,v in samples]
        assert all(x<y for x,y in zip(pitch[1:5],pitch[2:6]))
        assert abs(pitch[-1]/pitch[-2]-1)<.001


def wire(functions,parts,version):
    src="SKIN" if version=="A" else "SHELL"
    assert "rectifier from + "+src+" and − sense" in functions
    assert "SHELL from + body and − SHELL feedback divider" in functions
    assert "detected from + crest and − detected unity feedback" in functions
    assert "above open collector, + wirePlus and − wireMinus" in functions
    for node,source in (("wirePlus","detected"),("wireMinus","wireTrip")):
        assert parts[node+"Signal"]["terminals"].startswith(source+" to "+node)
        assert parts[node+"Signal"]["value_spec"]=="100k 0.1%"
        for i in ("1","2"):
            assert parts[node+"Bias"+i]["value_spec"]=="51k 0.1%"
            assert parts[node+"Bias"+i]["terminals"].startswith("+REF to "+node)
    assert all(parts[n]["value_spec"]=="22k 1%" for n in ("senseR","loadR"))
    assert {a["instance"] for a in parts.values() if "crest" in a["terminals"]}=={"steer","senseR","loadR"}
    assert parts["hystA"]["terminals"].startswith("above to wireFeedback")
    assert parts["hystB"]["terminals"].startswith("wireFeedback to wirePlus")
    assert all(parts[n]["value_spec"]=="1M 1%" for n in ("hystA","hystB"))
    assert not any("above to crest" in x["terminals"] for x in parts.values())
    # The old unshifted input failed on both permitted negative levels.
    assert all(v/2.022<-.3 for v in (-1,-3))
    k=(200*.999/(51*1.001),200*1.001/(51*.999))
    h=(.05*.999/1.01,.05*1.001/.99)
    # Bound T across divider tolerances, allow 7 mV differential pin error.
    for a,b,f,ref,lo,hi,error in product(k,k,h,(4.99,5.01),(0,.55),(4.65,5.25),(-.007,.007)):
        for t in (.238,2.64):
            minus=(t+b*ref)/(1+b)
            assert 0<minus<9.3
            trip=(minus+error)*(1+a+f)-a*ref
            assert 0<trip-f*hi<trip-f*lo<3
            assert .20<f*(hi-lo)<.27
            for source,collector in product((-5,-3,-1,0,1,3,5),(lo,hi)):
                crest=source if source>=0 else .505*source
                plus=(crest+a*ref+f*collector)/(1+a+f)
                assert 3.3<plus<5.2
                if source<=0:
                    assert plus<minus+error
    crests=[2*exp(-n/7) for n in range(80)]
    counts=[]
    for i in range(11):
        t=(250*i+255)/1051
        rise=t+.05*(t+5*200/51)/(1+200/51)
        assert rise-.25>0
        counts.append(sum(x>rise for x in crests))
    assert counts==sorted(counts,reverse=True) and counts[0]>counts[-1]==0


def insert(functions,parts):
    assert "plugSense open collector, + plugPlus and − plugMinus" in functions
    assert "insert low branch through switch high on notplugged to insert tap" in functions
    assert "insert high branch through switch high on plugged to insert tap" in functions
    assert "LATE from + insert and − LATE unity feedback" in functions
    assert parts["insertlo"]["terminals"].startswith("bodyMix to insert low branch")
    assert parts["inserthi"]["terminals"].startswith("externalAudio to insert high branch")
    assert parts["externalin"]["terminals"].startswith("RETURN to external current input")
    assert parts["windowShapeseries"]["terminals"].startswith("notwindow to windowShape tap")
    assert [parts[n]["value_spec"].split()[0] for n in
            ("returnSense","iRETURN.load","returnBiasA","returnBiasB","returnTop","returnFoot",
             "windowShapeseries","windowShapereturn","windowR","windowC")]==[
            "1M","1M","100k","100k","4.7k","100k","10k","100n","100k","100n"]
    qualifier=next(f.split()[0] for f in functions if f.endswith("= NAND(RUN, plugged)"))
    assert any(f.startswith("window on second ") and "/CLR not"+qualifier+"," in f for f in functions)
    # Allow 20 mV for comparator offset, bias and contact leakage after settling.
    assert 5*2020/(2020+199.8)+.020<5*99.9/(99.9+4.747)
    assert 5*100.1/(100.1+4.653)+.020<5
    k=100/104.7-10/51*10**(-5/6/.66)
    tau=1/(2*(1-k))
    assert .45<exp(-7/tau)<.47
    for t in (0,6.999,7,7.001,9,18,27):
        core=exp(-t/tau)
        selected=core*1000/1001.85
        assert isclose(core,selected,rel_tol=.002)
        if t>=7:
            assert not isclose(core,0,rel_tol=.05)  # old gated normal
    def gain(ms):
        control=exp(-ms) if ms<=7 else 1-(1-exp(-7))*exp(-(ms-7))
        return 10**(-2.5*control/.66)
    assert gain(7)>.99 and gain(8)<.01
    assert 0<gain(7)-gain(7.001)<.010
    assert gain(7)-0>.010  # old hard cutoff on a 1 V plateau

def reject_bypass(key,functions,parts):
    """Corrupt a single path while keeping the population counts unchanged."""
    variant=key.split("-")[1]
    if key.startswith("P076"):
        check=release
        part,ends="ageDumpC","age clear B to ground"
    elif key.startswith("P077"):
        def check(jobs,ledger):
            wire(jobs,ledger,variant)
        part,ends="wirePlusSignal","crest to wirePlus"
    elif key=="P079-B":
        check=insert
        part,ends="insertlo","externalAudio to insert low branch"
    else:
        return
    broken={**parts,part:dict(parts[part],terminals=ends)}
    try:
        check(functions,broken)
    except AssertionError:
        return
    raise AssertionError(key+" accepted a bypassed signal path")
