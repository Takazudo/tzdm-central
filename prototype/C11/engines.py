"""The individual physical obligations of the five contour engines."""
from math import exp,log


def control(b,purpose,behavior,topology,feedback,signals):
    b.block("time","engine","logic",purpose,behavior,topology)
    b.edge("time","path",signals,"5 V control")
    b.edge("path","time",feedback,"collector status")


def transfer(b):
    cue,gap=b.v=="A",b.v=="B"
    control(b,"Admit the first handoff","A falling key ends eligibility. Store the split for the tail.",
            "Synchronized event register and sticky crossing", "SHAPED"+(" READY" if gap else ""),
            "KEY START STOP"+(" DELAYED" if gap else ""))
    b.start()
    b.clock()
    key=b.sync("KEY","GATE")
    active=b.both("RUN",key)
    b.select("level",[("+REF",active),("GND",b.neg(active))])
    b.select("duration",[("RISE",active),("TAIL",b.neg(active))])
    b.ramp("E","level","duration")
    b.scale("onset","SHAPE",10,37)
    ready=b.sync("passed",b.compare("SHAPED","E","onset"))
    if cue:
        take=b.sync("cue","TAKE")
        edge=b.both(take,b.neg(b.reg("lastCue",take,"tick")))
        armed=b.reg("armed",b.both(key,b.either("armed",edge)),"tick")
        ready=b.both(ready,armed)
    b.reg("START",b.both(key,b.either("START",ready)),"tick")
    b.scale("movement","DEPTH",51,51)
    def split(tag,en):
        b.select(tag+"target",[("+REF",en),("GND",b.neg(en))])
        b.ramp(tag,tag+"target","HAND",b.neg(key),"movement")
        return b.hold(tag+"Held",tag,active,lane=True)
    b.number("Steering equilibrium","5 × 1000 / (1000 + 1.5 + 0.35) × 0.5 / 0.5",5/1.00185,"V",
             "Equal 10 kΩ input and feedback dividers, 350 Ω assumed switch. Ideal track and hold before leakage")
    first=split("X","START")
    second=first
    if gap:
        b.rc_time("elapsed",b.neg("START"))
        b.scale("wait","GAP",51,51)
        done=b.sync("expired",b.compare("READY","elapsed","wait"))
        b.reg("DELAYED",b.both("START",b.either("DELAYED",done)),"tick")
        second=split("Y","DELAYED")
        b.number("Bow delay","−1 s × ln(1 − 2/5)",-log(.6),"s","GAP 4 V before the half divider, plus sampling latency")
    b.linear("first","E",first,"negFirstsum")
    b.transimpedance("negFirst")
    b.invert("taken",[("negFirst","R51")],"R51")
    b.diff("HIT","E","taken")
    if gap:
        b.linear("second","E",second,"negSecondsum")
        b.transimpedance("negSecond")
        b.invert("BOW",[("negSecond","R51")],"R51")
    else:
        b.amp("BOW","taken")
    b.invert("negativeSum",[("HIT","R51"),("BOW","R51")],"R51")
    b.invert("BOTH",[("negativeSum","R51")],"R51")
    b.number("HIT","4 × (1 − 3/5)",1.6,"V","4 V shared level and 3 V first command")
    b.number("BOTH","1.6 + 4 × "+("0" if gap else "0.6"),1.6 if gap else 4,"V",
             "Bow still delayed" if gap else ("After accepted TAKE" if cue else "Common transfer"))
    b.number("Cell input","5 / 50.949",5/50.949,"mA","One input at full command, 0.1% feed minimum")
    b.number("Split drift","2 nA × 1 s / 95 nF",2/95*1000,"mV","Assumed total leakage, reject a ghost after the longest release")


def accent(b):
    sub,mark=b.v=="A",b.v=="B"
    control(b,"Count fixed packets","CLEAR dominates both edge paths. Two overlapping pulses cancel for their overlap.",
            "One non-retriggerable section per trigger input", "near above zero" + (" overMark" if mark else ""),
            "RUN STOP add LIMIT"+(" remove" if sub else "")+(" show" if mark else ""))
    b.start("CLEAR")
    b.timer("add","TRIG","R37","C100")
    plus="add"
    if sub:
        b.timer("remove","SUB","R37","C100")
        plus=b.both("add","notremove")
        down=b.both("remove","notadd")
    b.diff("error","CAP","ENV")
    b.scale("soft","error",100,4)
    b.scale("charge","KNEE",51,51)
    b.diff("stepInv","+REF","STEP")
    b.current("packet","stepInv")
    b.job("ota","packetI, diode open, + charge, − GND, I to source, buffer input grounded, output open")
    b.compare("above","ENV","CAP")
    b.compare("zero","floor","ENV")
    b.mix("floor",("+REF",100),("GND",1))
    b.mix("nearRef",("CAP",1),("GND",20))
    b.compare("near","ENV","nearRef")
    b.alias("LIMIT",b.both("RUN",b.both("near",b.neg("zero"))))
    def route(src,enable):
        b.resistor(src+"isolation",15,src,src+"limited",12)
        b.mux(src+"limited",enable,"bucket")
        b.mux(src,b.neg(enable),"GND")
    route("source",b.both("RUN",b.both(plus,b.neg("above"))))
    if sub:
        b.current("reverse","stepInv")
        b.job("ota","reverseI, diode open, + GND, − halfENV, I to sink, buffer input grounded, output open")
        b.scale("halfENV","ENV",51,51)
        route("sink",b.both("RUN",b.both(down,b.neg("zero"))))
        b.number("Coincident mismatch","25 µA × 2.618 ms × 0.30 / 200 nF",98.175,"mV",
                 "Opposite ±15% width errors exceed the proposed 80 mV limit. Qualification held")
        b.number("Subtraction","1.50 − 25 µA × 2.618 ms / 0.2 µF",1.17275,"V","One full negative packet away from ground, neglect bleed")
    b.storecap("bucket","bucket",2)
    b.amp("ENV","bucket")
    b.resistor("leakBase","1M","bucket","GND")
    # A driven return on the opposite side of the capacitor increases conductance.
    b.invert("negativeLeak",[("LEAK","R100")])
    b.resistor("bleed","1M","bucket","negativeLeak")
    b.drain("zeroStore","bucket","STOP")
    b.resistor("catch",15,"CAP","catchIn",12)
    b.mux("catchIn",b.both("RUN","above"),"bucket")
    if mark:
        b.diff("excess","ENV","MARK")
        b.compare("overMark","ENV","MARK")
        b.alias("show",b.both("RUN","overMark"))
        b.select("HIGH",[("excess","show"),("GND",b.neg("show"))])
        b.number("High register","1.50 − 1.00",.5,"V","Before selector loss, 1 V mark")
    for f in (2,10):
        r=exp(-1/(f*.1))
        b.number(f"Six taps at {f} Hz","0.32725 × Σ exp(−n / ("+str(f)+" × 0.1)), n=0…5",
                 .32725*sum(r**i for i in range(6)),"V","STEP 2.5 V, LEAK zero, CAP 5 V, hard knee. Instantaneous packet approximation")
    b.number("Clear residual","5 × exp(−5 ms / (1.865 kΩ × 210 nF))",5000*exp(-5/(1.865*.21)),"mV",
             "Assume 350 Ω closed switch, 1% resistor and 5% capacitor maxima, no injection")


def age(b):
    inv,last=b.v=="A",b.v=="B"
    control(b,"Remember elapsed key time","Sample the completed age before clearing the new measurement." if last else
            "A fresh key zeros the elapsed-time capacitor.",
            "Edge timer, gate-qualified integration and release ceiling selector","limited",
            "RUN STOP ZERO count GATE"+(" COPY LAST" if last else "")+(" INVERT" if inv else ""))
    b.start("RESET")
    key=b.both("RUN","GATE")
    trig=key
    if last:
        b.timer("COPY",key,"R37","C100")
        b.hold("old","AGE","COPY",lane=True)
        trig="notCOPY"
    b.timer("ZERO",trig,"R20","C1u")
    count=b.both(key,"notZERO")
    if last:
        count=b.both(count,"notCOPY")
    b.alias("count",count)
    b.storecap("age","ageStore",10)
    b.resistor("ageFeed","1M","+REF","ageInput")
    b.mux("ageInput","count","ageStore")
    b.drain("age","ageStore",b.either("STOP","ZERO"))
    b.amp("AGE","ageStore")
    if inv:
        b.diff("remaining","+REF","AGE")
        b.select("effectiveAge",[("remaining","INVERT"),("AGE",b.neg("INVERT"))])
    elif last:
        b.select("effectiveAge",[("old","LAST"),("AGE",b.neg("LAST"))])
    else:
        b.amp("effectiveAge","AGE")
    b.mix("total",("BASE",100),("EXTRA",100))
    b.compare("limited","total","LIMIT")
    b.select("release",[("LIMIT","limited"),("total",b.neg("limited"))])
    b.select("goal",[("+REF",key),("GND",b.neg(key))])
    b.select("speed",[("RISE",key),("release",b.neg(key))])
    b.ramp("ENV","goal","speed")
    b.resistor("fastFeed",20,"+REF","fastRise")
    b.mux("fastRise",key,"ENVE")
    for t in (.05,.5,5):
        a=5*(1-exp(-max(0,t-.014-(.002618 if last else 0))))
        u=5-a if inv else (5*(1-exp(-.483382)) if last else a)
        v=min(3,(2+u)/2)
        b.number(f"Tail after {t:g} s",f"0.5 / (5 − 10 × {v:.4f} / 12)",.5/(5-10*v/12),"s",
                 f"Full swing slope estimate, AGE {a:.3f} V, BASE 2 V, EXTRA full, LIMIT 3 V"+
                 (", INVERT active" if inv else ", LAST active after 500 ms" if last else ""))
    b.number("End of reset","5 × exp(−14 / (1.865 × 1.05))",5000*exp(-14/(1.865*1.05)),"mV",
             "Nominal 14 ms reset. Verify timer dielectric at 5 V and minimum pulse before accepting short notes")


def stages(b, names):
    # Two-bit ring. On a waiting state the corresponding advance is low.
    b.clock()
    b.inv.update(M="notM",N="notN",notM="M",notN="N")
    for stage,(m,n) in zip(names,[("notM","notN"),("notM","N"),("M","N"),("M","notN")]):
        b.alias(stage,b.both(m,n))


def breath(b):
    repeat,wait=b.v=="A",b.v=="B"
    control(b,"Track five envelope phases","A released key overrides the ring. A low-point visit lasts at least one tick.",
            "Synchronized comparators, two state bits and a low-point register",
            "peak below recovered separated","STOP climb descend returnMode sustain released LOW")
    b.start()
    stages(b,["attack","fall","recover","resting"])
    key=b.sync("held","GATE")
    b.diff("valley","REST","DIP")
    b.scale("tol","+REF",100,2)
    b.scale("top","+REF",2,100)
    b.diff("nearRest","REST","tol")
    b.invert("negLow",[("valley","R100"),("tol","R100")])
    b.invert("lowBound",[("negLow","R100")])
    peak=b.sync("crest",b.compare("peak","ENV","top"))
    low=b.sync("bottom",b.compare("below","lowBound","ENV"))
    back=b.sync("back",b.compare("recovered","ENV","nearRest"))
    sep=b.sync("distinct",b.compare("separated","DIP","tol"))
    # Status from the previous phase must age out before it can cause another transition.
    def settled(stage):
        return b.both(stage,b.reg(stage+"Old",b.reg(stage+"Prev",stage,"tick"),"tick"))
    falling=settled("fall")
    atlow=b.reg("atLow",b.both(falling,b.either("atLow",low)),"tick",key)
    b.alias("LOW",b.both(key,b.both("fall",atlow)))
    permit=atlow
    if wait:
        lift=b.sync("request","LIFT")
        fresh=b.both(lift,b.neg(b.reg("before",lift,"tick")))
        # Sample LOW alongside the asynchronous cue. A stale high must fall before it can rearm.
        eligible=b.sync("lowAtCue","LOW")
        permit=b.both("LOW",b.either(b.neg("WAIT"),b.both(fresh,eligible)))
    out=b.both("fall",permit)
    again=b.both(settled("resting"),b.both("REPEAT",sep)) if repeat else "GND"
    b.alias("setM",out)
    b.alias("keepM",b.both("resting",b.neg(again)))
    # recover always keeps M, but retains N only until the rest threshold.
    holdR=b.both("recover",b.neg(b.both(settled("recover"),back)))

    b.reg("M",b.either("setM",b.either("keepM","recover")),"tick",key)
    b.reg("N",b.either(b.either(b.both("attack",peak),"fall"),b.either(holdR,again)),"tick",key)
    b.alias("released",b.neg(key))
    for name,stage in zip(("climb","descend","returnMode","sustain"),("attack","fall","recover","resting")):
        b.alias(name,b.both(key,stage))
    b.select("target",[("+REF","climb"),("valley","descend"),("REST","returnMode"),("REST","sustain"),("GND","released")])
    b.select("slew",[("RISE","climb"),("FALL","descend"),("RETURN","returnMode"),("RETURN","sustain"),("TAIL","released")])
    b.product("bendTime","AMT","BEND")
    b.ramp("ENV","target","slew",mod="bendTime")
    b.number("Dip target","4 × (1 − 0.75)",1,"V","REST 4 V, DIP 75%, effective fall from crest 4 V")
    b.number("Fall slope time","4 × 0.1 / (5 − 25/12)",.4/(5-25/12),"s","FALL 2.5 V with no external bend, ignore endpoint curvature")
    b.number("Equal-target window","5 × 2.2 / 102.2",5*2.2/102.2,"V","Nonzero comparator allowance even at REST zero")
    if repeat:
        b.number("Return and second dip","6 × 0.1 / (5 − 25/12)",.6/(5-25/12),"s","Both speeds halfway, 3 V legs, plus settling and state latency")
    if wait:
        b.number("Wait and recover","0.5 + 0.3 / (5 − 25/12)",.5+.3/(5-25/12),"s","LIFT after 500 ms at the low point, RETURN halfway")


def dwell(b):
    next_input,dual=b.v=="A",b.v=="B"
    control(b,"Run a four-stage cycle","Only plateau states can accept a timed or manual advance.",
            "Two registered Gray bits with synchronized end decisions and one-step transition terms",
            "high low highDone lowDone","RUN STOP rising highRest falling lowRest FLAT")
    b.start("RESET")
    stages(b,["rising","highRest","falling","lowRest"])
    b.alias("FLAT",b.both("RUN",b.either("highRest","lowRest")))
    b.scale("topRef","+REF",2,100)
    b.scale("bottomRef","+REF",100,2)
    b.diff("slow","+REF","SPEED")
    # During reset the dump and the slew servo both drive toward ground.
    climb=b.both("RUN","notM")
    b.select("aim",[("+REF",climb),("GND",b.neg(climb))])
    b.select("rate",[("UP",climb),("DOWN",b.neg(climb))])
    b.number("Wave reset residual","5000 × exp(−20 / (1.865 × 1.05))",5000*exp(-20/(1.865*1.05)),"mV",
             "20 ms STOP from 5 V, ground target. Passive decay bound excluding offsets and injection")

    b.ramp("waveCore","aim","rate")
    # Lock the visible plateau to a fixed reference while the internal OTA settles.
    b.select("WAVE",[("waveCore",b.both("RUN",b.neg("FLAT"))),("+REF","highRest"),("GND","lowRest"),("GND","STOP")])
    hi=b.sync("atTop",b.compare("high","waveCore","topRef"))
    lo=b.sync("atFloor",b.compare("low","bottomRef","waveCore"))
    if next_input:
        request=b.sync("request","NEXT")
        fresh=b.both(request,b.neg(b.reg("previous",request,"tick")))
        # Match the two synchronizer delays with a sampled copy of the rest window.
        qualified=b.both(fresh,b.sync("eligible","FLAT"))
    if not dual:
        b.product("offset","AMT","PACE")
    def timer(prefix,knob,cv):
        mode=prefix+"Rest"
        b.rc_time(prefix+"Timer",b.either("STOP",b.neg(mode)))
        offset=b.product(prefix+"Mod","AMT",cv) if dual else "offset"
        # 3 equal knob legs and one each for slow, reference, modulation, ground.
        b.mix(prefix+"Threshold",(knob,100),(knob,100),(knob,100),("slow",100),("+REF",100),(offset,100),("GND",100))
        arrived=b.sync(prefix+"Elapsed",b.compare(prefix+"Done",prefix+"Timer",prefix+"Threshold"))
        return b.both(mode,b.either(arrived,qualified) if next_input else arrived)
    endHigh=timer("high","TOP","HI")
    endLow=timer("low","FLOOR","LO")
    b.reg("M",b.either(endHigh,b.either("falling",b.both("lowRest",b.neg(endLow)))),"tick")
    b.reg("N",b.either(b.both("rising",hi),b.either("highRest",b.both("falling",b.neg(lo)))),"tick")
    b.number("High dwell","−ln(1 − (3 × 2.5 + 2.5 + 5)/35)",-log(1-15/35),"s","TOP and SPEED halfway, no PACE or local offset")
    b.number("Slowest rest","−ln(1 − 27.5/35)",-log(1-27.5/35),"s","Maximum positive contribution at minimum SPEED, before multiplier errors")
    b.number("Low reset pedestal","5 × 1.865 / (990 + 1.865)",5000*1.865/991.865,"mV","Compare with minimum threshold 357 mV. Check switch and track tolerances")
    if next_input:
        b.number("Early release","100 + 3 / 1",103,"ms","NEXT at 100 ms, 1 kHz lower clock screen and three ticks to leave")
    if dual:
        b.number("HI only","−ln(1 − 17.5/35)",-log(.5),"s","HI +5 V, AMT full, TOP halfway. LO at zero keeps the other 559.6 ms dwell")
