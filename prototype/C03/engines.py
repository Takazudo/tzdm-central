"""Independent analog and mixed-signal functional plans. No executable device code."""
from functools import reduce


def elastic(b, v):
    b.run("RESET")
    b.invert("slope", [("RATE","R100"), ("+REF","R1M")], "R51")
    start = b.both("RUN",b.delay("RUN","start","R100","C100"))
    height = "+REF"
    if v == "B":
        # An independent oscillator feeds only the normal. It cannot steer external time.
        b.comparator("full","localRamp","+REF")
        tick = b.shot("tick","full","R22","C100")
        b.integrator("localRamp","slope",["R1M"],b.both(start,b.neg(tick)),b.either("STOP",tick))
        b.rc("normalLimit","R15","tick to SYNC TN",12,block="time")
        b.cross("time","hands","protected internal clock",["tick via normalLimit"])
        first = b.reg("seenSync","5V","SYNC",start)
        down = b.shot("DOWN","SYNC","R22","C100",clear=start)
        read_complete = b.delay(b.neg(down),"peakIsolated")
        blank = b.shot("erase",read_complete,"R22","C100",clear=start)
        busy = b.either(b.either(down,blank),b.delay(down,"boundaryGuard","R100","C1"))
        history = b.reg("history","5V",b.neg(blank),start)
        run = reduce(b.both,["RUN",start,first,history,b.neg(busy)])
        b.split("fixedDrive","-REF",top="R100",foot="R10")
        b.amp("fixed","fixedDrive")
        b.comparator("timeout","elapsed","+REF")
        # Expiry belongs to the interval, even when leakage drops the live
        # comparator. Clear only after erase falls, never during the read.
        trail = b.both(b.neg(blank),b.delay(blank,"eraseTrail"))
        expired = b.reg("expired","5V","timeout",b.both(start,b.neg(trail)))
        b.integrator("elapsed","fixed",["R1M","R1M"],b.both(run,b.neg("timeout")),b.either("STOP",blank))
        b.comparator("longEnough","elapsed","floor")
        sample = reduce(b.both,[down,history,"longEnough",b.neg("timeout"),b.neg(expired)])
        b.split("initial","+REF",top="R100",foot="R22")
        b.amp("initialHeight","initial")
        b.bank("height","elapsed",sample,"initialHeight",count=5)
        b.comparator("safeU","height","floor")
        b.select("denominator","safeU","height","initialHeight")
        b.comparator("pastPeak","elapsed","denominator")
        b.select("X","pastPeak","denominator","elapsed")
        b.ratio()
        b.select("RAMP",run,"quotient","GND")
        b.edge("time","path","tick, sample, history, expired, run and denominator guards","5 V phases")
        b.edge("path","time","timeout, longEnough, safeU, pastPeak","period limits")
    else:
        b.comparator("full","RAMP","+REF")
        init = b.shot("init",start,"R37","C10")
        pulse = b.shot("cycle","full","R37","C10")
        down = b.alias("DOWN",b.either(pulse,init))
        blank = b.shot("erase",down,"R22","C100")
        run = reduce(b.both,["RUN",start,b.neg(b.either(down,blank))])
        b.integrator("RAMP","slope",["R1M"],b.both(run,b.neg("full")),b.either("STOP",blank))
    choice, depth = "LATE", "DEPTH"
    if v == "A":
        # Flip at the end of the aperture so the old parity controls acquisition.
        b.reg("even", "noteven", b.delay(b.neg(blank),"parityHold"))
        b.invert("opposite", [("DEPTH","R100")])
        choice = b.select("position","even","EVEN","LATE")
        depth = b.select("modulation","even","opposite","DEPTH")
        b.edge("time","path","even and complement","5 V parity")
    b.invert("sum", [(choice,"R100"),(depth,"R100")])
    b.invert("target", [("sum","R100")])
    b.bank("held","target",blank)
    # Shift both comparator pins above ground, including negative modulation.
    b.split("at", "RAMP", "+REF")
    b.split("want", "held", "+REF")
    b.comparator("passed", "at","want")
    b.split("floor",height,top="R100",foot="R4")
    b.split("ceiling",height,top="R4",foot="R100")
    b.comparator("lateEnough","RAMP","floor")
    b.comparator("latest","RAMP","ceiling")
    qualified = b.both(run,b.both("lateEnough",b.either("passed","latest")))
    fired = b.reg("fired","5V",qualified,run)
    b.shot("UP",fired,"R100","C10")
    b.alias("PAIR",b.either("DOWN","UP"))
    b.edge("path","time","full, passed, lateEnough, latest","pulled collectors")
    b.edge("time","path","erase, STOP, enabled slope","5 V gates")


def flywheel(b, v):
    b.run("RESET")
    b.pll()
    b.rc("vcoR","R100","11 R1 to ground",block="time")
    b.rc("vcoC","C10","6 to 7",block="time")
    b.alias("clean REF","REF")
    prev = "VCO"
    for n in ("d2","d4","d8","d16","d32","LOCAL","HALF"):
        prev = b.reg(n,"not"+n,prev)
    fb = "LOCAL"
    if v == "A":
        fb = b.either(b.both("LOCAL", b.neg("DOUBLE")), b.both("HALF","DOUBLE"))
    b.alias("feedback",fb)
    b.rc("pcFeed","R4","PC2 to INERT low end",block="time")
    b.cross("time","hands","correction current",["pcFeed"])
    b.cross("hands","path","variable resistance return",["INERT return"])
    b.mux("INERT return", b.both("RUN",b.neg("COAST")), "sense")
    b.rc("lead","R4","sense to loop")
    b.rc("preset","R2","RATE to preset source")
    b.mux("preset source","STOP","loop")
    for j in range(4):
        b.part("loop"+str(j),"path","C13585","passive","Loop memory",
               "loop to GND",limits={"V":50},stress=5.3)
    b.amp("tune","sense")
    b.difference("ERROR","tune","RATE")
    b.edge("time","path","STOP, tracking enable","5 V gates")
    b.edge("path","time","tune","VCO control")
    if v == "B":
        err = b.neg("phaseOK")
        b.rc("errR","R1M","notphaseOK to elapsed")
        b.store_cap("errC","elapsed to GND")
        b.rc("discharge","R1","elapsed to drain")
        # Delay the discharge to preserve the decision through the rising edge.
        b.mux("drain", b.delay("phaseOK","lateOK","R100","C1"),"GND")
        b.split("tolLimit","TOL",top="R100",foot="R10")
        b.comparator("good","tolLimit","elapsed")
        clear = reduce(b.both,["RUN","good",b.neg("COAST")])
        q = "5V"
        for n in ("ok1","ok2","LOCK"):
            q = b.reg(n,q,"phaseOK",clear)
        b.edge("time","path",err+", lateOK","phase width")
        b.edge("path","time","good","overrun clears history")


def value_selection(b, flags, after):
    """Two fixed pairs, then a final between the two selected voices."""
    def pair(i,j):
        first = b.both(flags[i],b.either(b.neg(flags[j]),after[i,j]))
        return first,b.both(flags[j],b.neg(first))

    left = pair(0,1)
    right = pair(2,3)
    # The comparison latches can form a cycle. Compare only the two
    # finalists, which have a single shared order bit between them.
    advances = []
    for i,selected in enumerate(left):
        beats = [b.either(b.neg(other),after[i,j]) for j,other in enumerate(right,2)]
        advances.append(reduce(b.both,[selected]+beats))
    take_left = b.either(*advances)
    return ([b.both(q,take_left) for q in left]+
            [b.both(q,b.neg(take_left)) for q in right])


def completion(b, play, flags):
    # Only a new fourth flag can start the delay. Reload clears both timers.
    all_done = reduce(b.both,flags)
    delay = b.shot("finishDelay",all_done,"R10","C10",clear=play)
    b.shot("END",b.neg(delay),"R100","C10",clear=b.both(play,all_done))


def retired(b, flags, extra=()):
    stale = flags+list(extra)+["finishDelayReq","finishDelay","ENDReq","END"]
    return b.neg(reduce(b.either,stale))


def fan(b, v):
    b.run("KILL")
    b.shot("reload","STRIKE","R22","C10")
    # First inhibit play, then retire flags after the last possible VALUE
    # sample. At reload release fail silent unless the old stroke is gone.
    retiring = b.delay("reload","retire","R51","C1")
    inhibit = b.both("reload",b.neg(retiring))
    armed = b.reg("active","quiescent","notreload",b.both("RUN",b.neg(inhibit)))
    play = b.both(armed,b.neg("reload"))
    b.difference("reverseRate","RANGE","+REF")
    # More RANGE lowers the magnitude of the negative drive.
    b.invert("rateP",[("reverseRate","R100"),("-REF","R1M")])
    b.invert("rateN",[("rateP","R100")])
    b.comparator("atTop","sweep","+REF")
    b.integrator("sweep","rateN",["R1M"],b.both(play,b.neg("atTop")),b.neg(play),small=True)
    if v == "B":
        b.reg("back","MIRROR","STRIKE")
        b.edge("time","path","back and complement","5 V direction")
    retire = b.both("reload",retiring)
    flag_run = b.both("RUN",b.neg(retire))
    flags = []
    voices = ["ONE","TWO","THREE","FOUR"]
    for j,name in enumerate(voices,1):
        n = str(j)
        level = "DLY"+n
        if v == "B":
            rev = b.difference("rev"+n,"+REF",level)
            level = b.select("pick"+n,"back",rev,level)
        # Three arms give an interior crossing even at either mechanical stop.
        for tag,src,r in [("pot",level,"R10"),("bias","+REF","R1M"),("low","GND","R1M")]:
            b.rc(tag+n,r,src+" to trip"+n)
        past = b.comparator("past"+n,"sweep","trip"+n)
        fresh = b.both(play,past)
        flags.append(b.reg("done"+n,"5V",fresh,flag_run))
        b.shot(name,flags[-1],"R100","C10",clear=play)
    completion(b,play,flags)
    if v!="A":
        b.alias("quiescent",retired(b,flags))
    b.edge("time","path","sweep enable and discharge","5 V ramp controls")
    b.edge("path","time","past1…4 and atTop","5 V crossings")
    if v == "A":
        # Every pair records whether the higher index had already fired at
        # the lower index's rise. A trailing sample can resolve overlapping requests.
        after = {}
        early = {i:b.delay(flags[i],"early"+str(i+1),"R4","C22p") for i in range(1,4)}
        for i in range(4):
            for j in range(i+1,4):
                q = b.reg(f"before{i+1}{j+1}",early[j],flags[i],flag_run)
                after[i,j] = q
        old = [b.delay(x,x+"Old","R4","C1") for x in flags]
        windows = [b.both(x,b.neg(y)) for x,y in zip(flags,old)]
        pending = reduce(b.either,windows)
        # Sample on the falling edge, after the pairwise decisions settle.
        # Keep selection across reload, clear it asynchronously only on KILL.
        freeze = b.delay(pending,"freeze","R1","C1")
        clk = b.neg(freeze)
        # Winner registers intentionally survive a reload.
        extra = old+list(early.values())+[pending,freeze]
        b.alias("quiescent",retired(b,flags,extra))
        for i,winner in enumerate(value_selection(b,flags,after)):
            q = b.reg("winner"+str(i+1),winner,clk)
            b.rc("guard"+str(i+1),"R2","CV"+str(i+1)+" to select"+str(i+1))
            b.mux("select"+str(i+1),q,"VALUEbus")
        b.rc("idle","R1M","VALUEbus to ground")
        b.amp("VALUE","VALUEbus")
        b.edge("time","path","winner1…4","latched one-hot")


def tailor(b,v):
    b.run("RESET")
    attack = b.shot("attack","GATE","R22","C100")
    seen = b.reg("seen","5V","GATE")
    opened = b.both(seen,"GATE")
    # Accept a release only if an attack arrived out of reset.
    release = b.neg(opened)
    if v == "B":
        priorRead = b.shot("priorRead",release)
        release = b.delay(b.neg(priorRead),"priorIsolated")
    save = b.shot("save",release)
    retaining = b.either(opened,save)
    if v == "B":
        retaining = b.either(retaining,priorRead)
    # Span the trigger-to-shot propagation intervals before allowing zeroing.
    retaining = b.either(retaining,b.delay(retaining,"recordGuard","R100","C1"))
    valid = b.reg("valid","5V","notsave")
    b.split("limit","CEIL","+REF","R4","R100")
    b.comparator("within","limit","record")
    capped = b.reg("capped","5V",b.neg("within"),opened)
    charge = reduce(b.both,[opened,"within",b.neg(capped)])
    b.integrator("record","-REF",["R1M","R1M"],charge,
                 b.neg(retaining))
    b.hold("LEN","record",save,lane=True)
    b.select("basis",valid,"LEN","FIRST")
    b.cross("path","hands","buffered scale endpoint",["basis"])
    b.split("half","basis")
    b.amp("baseHalf","half")
    b.invert("negative",[("baseHalf","R100"),("SCALE","R100")])
    b.invert("goal",[("negative","R100")])
    # A separate store isolates playback if LEN changes on the same note.
    b.hold("width","goal",attack,lane=True)
    b.split("minimum","+REF",top="R100",foot="R2")
    b.comparator("finished","playback","width")
    b.comparator("aboveMin","playback","minimum")
    expire = b.both("finished","aboveMin")
    # Capture the prior playing state before clearing it. No combinational retrigger.
    b.reg("wasBusy","busy","GATE")
    b.shot("CUT",b.both("wasBusy",b.delay(attack,"checkOld")),"R100","C10")
    cut = b.both(attack,b.neg(b.delay(attack,"stopAfter","R100","C1")))
    b.reg("busy","5V","notattack",reduce(b.both,["RUN",b.neg(expire),b.neg(cut)]))
    b.integrator("playback","-REF",["R1M","R1M"],"busy",b.either("STOP",attack))
    out = "busy"
    if v == "A":
        rest = b.reg("restMode","REST","stopAfter")
        ended = b.reg("ended","5V",expire,b.both("RUN",b.neg(attack)))
        tail = b.shot("tail",b.both(ended,rest),"R100","C10")
        out = b.either(b.both("busy",b.neg(rest)),tail)
        # No tail at zeroing or reset. The mode is set for a complete copy.
    if v == "B":
        b.hold("prior","LEN",priorRead,lane=True)
        b.difference("CHANGE","LEN","prior")
    b.alias("COPY",out)
    b.edge("time","path","STOP, save, attack, busy, valid, charge and zero windows"+(", priorRead" if v=="B" else ""),"5 V gates")
    b.edge("path","time","within, aboveMin, finished","collector states")


def chords(b,v):
    b.call("processor","time","counter")
    for name in ["CLK","RESET"]+(["SHIFT"] if v=="A" else []):
        b.rc(name+"feed","R10",name+" collector to GPIO",block="time")
        b.rc(name+"load","R20",name+" GPIO to GND",block="time")
        b.part(name+"limit","time","C47546","discrete","GPIO receiver",
               "1 ground, 2 3V2, 3 "+name+" GPIO")
    for name in ["HIT","BASE"]+(["SOFT"] if v=="B" else []):
        b.rc(name+"safe","R10",name+" GPIO to ground",block="time")
    for n in "2357":
        b.rc("safe"+n,"R10","SEL"+n+" to ground",block="time")
        b.mux("DIV"+n,"SEL"+n,"term"+n)
        b.rc("weight"+n,"R100","term"+n+" to summer")
    # Equal parallel feedback legs are independent 100k resistors.
    for i in range(4):
        b.rc("gain"+str(i),"R100","summer to minusACC")
    b.rc("stable","C22p","summer to minusACC")
    b.amp("minusACC","GND","summer")
    b.invert("ACC",[("minusACC","R100")])
    for name in ["THRESH"]+(["LOW"] if v=="B" else []):
        b.split("a"+name,"ACC","+REF")
        b.split("t"+name,name,"+REF")
        b.job("cmp",name+"OK open collector, + a"+name+" and − t"+name)
        b.rc(name+"up","R10","3V2 to "+name+"OK")
    b.edge("time","path","3V2, SEL2, SEL3, SEL5, SEL7","synchronous flags and collector supply")
    b.edge("path","time","THRESHOK"+(", LOWOK" if v=="B" else ""),"sampled 3V2")


ENGINES = {11:elastic,12:flywheel,13:fan,14:tailor,15:chords}
