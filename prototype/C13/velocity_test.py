"""P061 envelope and event witnesses. Time in seconds, level in volts. No hardware claims."""
from itertools import product
from math import exp, log, isclose
import re


def detector(plan):
    """Read the actual component arms, including both copies of the half-wave term."""
    parts = {item["id"]:item for item in plan["local"]}
    def ohm(key):
        return parts[key]["limits"]["ohm"]
    def wire(key, terminals):
        assert parts[key]["need"]["terminals"] == terminals, key
    wire("risefeed0","slope to rise virtual earth")
    for j,src in enumerate(["slope","rise rectified bus","rise rectified bus"]):
        wire("minusMotionin"+str(j),src+" to minusMotion virtual ground")
    wire("motionin0","minusMotion to motion virtual ground")
    wire("tripTop","floor to trip")
    wire("tripFoot","trip to GND")
    wire("senseR","motion to active+")
    wire("sensePad","active+ to GND")
    wire("senseH","active collector to active+")
    assert parts["pathcmp1"]["allocation"]["used"][0]["function"].endswith("+ active+ and − trip")
    assert parts["diffC"]["selection"]["mpn"]=="CL10A105KB8NNNC"
    assert parts["diffPole"]["selection"]["mpn"]=="CC0603KRX7R9BB104"
    floor=5*ohm("guardReturn")/(ohm("guardReturn")+ohm("guardFeed"))
    trip=floor*ohm("tripFoot")/(ohm("tripFoot")+ohm("tripTop"))
    on=trip*(1+ohm("senseR")/ohm("sensePad")+ohm("senseR")/ohm("senseH"))
    off=on-5*ohm("senseR")/ohm("senseH")
    gain=(ohm("diffF")+ohm("diffF2"))*1e-6
    assert isclose(gain,.2) and isclose(ohm("diffR")*1e-6,.01)
    assert isclose(on,2.01*5/22) and isclose(off,on-.05)
    k=ohm("risefb")/ohm("risefeed0")
    a,b,c=[ohm("minusMotionfb")/ohm("minusMotionin"+str(j)) for j in range(3)]
    out=ohm("motionfb")/ohm("motionin0")
    def magnitude(slope):
        return out*(a*slope+(b+c)*max(0,-slope*k))
    for v in (-8,-1,0,1,8):
        assert isclose(magnitude(v),abs(v))
    return on,off,gain,floor,magnitude


def limits(plan):
    # Enumerate independent end values. Limits for offset, rails and capacitance
    # are conditional engineering screens, not inferred from a typical curve.
    parts={x["id"]:x for x in plan["local"]}
    def ends(name):
        r=parts[name]["limits"]
        return [r["ohm"]*(1+k*r["pct"]/100) for k in (-1,1)]
    def band(keys,fn):
        ranges=[ends(k) for k in keys.split()]
        bounds=[]
        for collector in [(0,.4),(4.7,5.25)]:
            vals=[fn(*args) for args in product(*ranges,(4.99,5.01),(-.005,.005),collector)]
            bounds.append((min(vals),max(vals)))
        return bounds
    def active(rg,rf,top,foot,feed,pad,h,ref,err,out):
        trip=ref*rf/(rg+rf)*foot/(top+foot)
        return (trip+err)*(1+feed/pad+feed/h)-out*feed/h
    on,off=band("guardFeed guardReturn tripTop tripFoot senseR sensePad senseH",active)
    assert on[1]<.49 and off[0]>.37
    # Even an arbitrary +/-5 mV disturbance is bounded by the two cascaded
    # RC sections. The first high-pass at most doubles the peak deviation.
    assert 2*.005*200200/9900*1.02+.03<off[0]
    print("Motion threshold corners (V), rising and falling",on,off)
    def higher(a,b,c,d,h,g,u,v,ref,err,out):
        def threshold(peak):
            minus=(peak/c+ref/u+ref/v)/(1/c+1/d+1/u+1/v)
            return a*((minus+err)*(1/a+1/b+1/h+1/g)-out/h)-peak
        return threshold
    keys="higherPlusin higherPluspad higherMinusin higherMinuspad higherH higherBalance higherRef1 higherRef2"
    for peak in (0,8):
        start,stop=band(keys,lambda *args:higher(*args)(peak))
        assert stop[0]>0 and start[1]<.14
        print("Peak comparison error bands (V) at",peak,start,stop)


def check_logic(plan,variant):
    """Evaluate the allocated NAND jobs against all controls, including reset."""
    gates=[]
    for part in plan["local"]:
        for slot in part.get("allocation",{}).get("used",[]):
            text=slot["function"]
            if part["id"].startswith("timenand"):
                gates.append(re.fullmatch(r"(\w+) = NAND\((\w+), (\w+)\)",text).groups())
            if text.startswith("STILL from"):
                still=text.split()[3]
        if part["id"]=="pathmux1":
            switches=[s["function"].split("high on ")[1].split()[0] for s in part["allocation"]["used"]]
    assert gates
    for por,clear,active,copy,erase,higher,elapsed in product((False,True),repeat=7):
        states=dict(POR=por,CLEAR=clear,active=active,copy=copy,notcopy=not copy,
                    erase=erase,noterase=not erase,higher=higher,elapsed=elapsed)
        states["5V"]=True
        for out,x,y in gates:
            states[out]=not(states[x] and states[y])
        enabled=[states[k] for k in switches]
        if variant=="A":
            run=por and not clear
            assert enabled==[run and active and higher and not copy and not erase,
                             not run or erase,run and copy,not run]
        else:
            assert enabled==[active or not por]
            assert states[still]==(por and elapsed and not active)


def exercise(plans):
    on,off,gain,floor,magnitude=detector(plans["P061-A"])
    detector(plans["P061-B"])
    limits(plans["P061-A"])
    for v in ("A","B"):
        check_logic(plans["P061-"+v],v)
    # Reproduce the rejected design after quiet, before testing its replacement.
    assert [gain*r-floor>2.01*floor for r in (5,6.5,7,20)]==[False,False,True,True]
    parts={x["id"]:x for x in plans["P061-A"]["local"]}
    assert "topD" not in parts and "higher" in parts["pathcmp1"]["allocation"]["used"][1]["function"]
    assert parts["topR"]["limits"]["ohm"]==1500
    assert parts["pathmux1"]["allocation"]["used"][0]["function"].endswith("to peak memory")
    # Drive the previous output from a different stroke. Both storage nodes
    # are distinct. Use adverse acquisition time and nominal decision levels.
    dt=20e-6
    tau=(1515+350)*105e-9
    step=1-exp(-dt/tau)
    copy=.7*37400*100e-9
    samples=0
    for sign,sense,duration,scale in product((-1,1),(0,1),(1,.25),(.8,1,1.2)):
        rate=5/duration
        def response(t):
            if t<=0:
                return 0
            return (1-exp(-t/(.02*scale)))**2
        previous=4 if duration==1 else 1
        last=previous
        peak=0
        active=higher=False
        edges=[]
        rest=5
        elapsed=True
        accents=[0,0]
        for k in range(round((duration+.12)/dt)):
            t=k*dt
            slope=-sign*gain*scale*rate*(response(t)-response(t-duration))
            for j,polarity in enumerate((1,-1)):
                accents[j]=max(accents[j],-polarity*slope*sense-floor)
            motion=magnitude(slope)
            decision=motion>(off if active else on)
            if decision!=active:
                edges.append(t)
                active=decision
            higher=motion-peak>(.05 if higher else .10)
            after=t-edges[1] if len(edges)>=2 else 10
            if active and higher and after>=2*copy:
                peak+=(motion-peak)*step
            if after<copy:
                last+=(peak-last)*step
            elif after<2*copy:
                peak*=1-step
            # Minimum DWELL is most likely to reassert while moving.
            if active:
                rest=.0093+(rest-.0093)*exp(-dt/.002052)
            else:
                rest=5+(rest-5)*exp(-dt)
            elapsed=rest>1.01*1.25-(.05 if elapsed else 0)
            still=elapsed and not active
            if .06<=t<=duration:
                assert active and not still and last==previous
            if t>=duration:
                assert not still
        assert not elapsed
        assert len(edges)==2 and edges[0]<.06 and duration<edges[1]<duration+.10
        assert peak<.0001 and gain*scale*rate-.12<last<=gain*scale*rate
        assert accents[int(sign==1)]==0
        if not sense:
            assert max(accents)==0
        if scale==1 and sense:
            print("Direction, V/s, detect ms, release lag ms, LAST V",
                  sign,rate,round(edges[0]*1000,2),round((edges[1]-duration)*1000,2),round(last,4))
        for dwell in (0,5):
            threshold=1.01*(1.25+.5*dwell)
            wait=log((5-.0093)/(5-threshold))
            assert (.19<wait<.41) if dwell==0 else (.95<wait<1.95)
        samples+=1
    # A second detection, even from a fully charged node, must restart dwell.
    for dwell in (0,5):
        target=1.01*(1.25+.5*dwell)
        wait=log((5-.0093)/(5-target))
        halfway=5-(5-.0093)*exp(-wait/2)
        reset=.0093+(halfway-.0093)*exp(-.020/.002052)
        assert abs(log((5-reset)/(5-target))-wait)<.0001
    # Stationary with alternating disturbances and both accent trims at extremes.
    for sense,bias in product((0,1),(-5,0,5)):
        prev=ac=slope=0
        for k in range(20000):
            voltage=.005 if (k//200)%2 else -.005
            ac=exp(-.0001/.01)*(ac+voltage-prev)
            prev=voltage
            slope+=(-20*ac-slope)*(1-exp(-.0001/.02))
            assert magnitude(slope)<off and abs(-sense*slope-.051*bias)<floor
    print("PASS",samples,"P061 stroke combinations and six 2 s stationary trials. Calculations only.")
