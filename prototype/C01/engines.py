"""Functional obligations beyond the shared interface recipes."""


def controller(b, study, v, controls):
    b.call("processor","time","cpu")
    if study==2: b.rc("failHigh","R10","3V2 to STOP during processor reset",block="time")
    # A resistive receiver including the existing 4.7k collector pull-up.
    for c in controls:
        key=c[1:]
        if c.startswith("i"):
            b.rc(key+"in","R10",key+" collector to GPIO",block="time")
            b.rc(key+"down","R20",key+" GPIO to ground",block="time")
            b.part(key+"cl","time","C47546","discrete","Receiver clamp","1 ground, 2 3V2, 3 "+key+" GPIO")
        if key.startswith("LEN") or key=="LOCK":
            b.rc(key+"hi","R10",key+" to ADC",block="time")
            b.rc(key+"lo","R10",key+" ADC to ground",block="time")
            b.rc(key+"c","C10",key+" ADC to ground",block="time")
            b.part(key+"cl","time","C47546","discrete","ADC clamp","1 ground, 2 3V2, 3 "+key+" ADC")
        if c.startswith("o") and not key.startswith("CV"):
            b.rc(key+"idle","R10",key+" GPIO to ground",block="time")
    if study==1:
        for n in "1234":
            b.mux("LV"+n,"SEL"+n,"CV")
        b.rc("mute","R1M","CV to ground when idle")
        b.edge("time","path","SEL1…4 one-hot","3V2")
        return
    for lane in "AB":
        for i in "123":
            b.mux(lane+i,"SEL"+lane+i,lane+"bus")
        b.rc(lane+"idle","R1M",lane+"bus to ground")
        b.amp(lane+"live",lane+"bus")
        if v=="B":
            b.hold("CV"+lane,lane+"live","SAVE"+lane,lane=True)
        b.mux(lane+"live","WIN"+lane,"target")
    b.rc("idle","R1M","target to ground")
    b.amp("steer","target","MOVE")
    b.rc("steerIn","R100","steer to OTA+",12)
    b.rc("steerDiv","R1","OTA+ to GND",1)
    b.rc("balance","R1","OTA− to GND",1)
    b.rc("bias","R20","GLIDE rheostat to Iabc",12)
    b.job("ota","Iabc from GLIDE via bias, diode open, OTA+ and OTA− to current output MOVE, buffers open")
    b.rc("zero","R2","MOVE to ramp",6)
    b.rc("integrate","C1u","ramp to GND",8)
    b.amp("CV","ramp")
    b.mux("reset source","STOP","ramp")
    b.rc("resetDrain","R1","reset source to GND",6)
    b.edge("time","path","SELA1…B3, WINA/B, STOP"+(", SAVEA/B" if v=="B" else ""),"3V2")


def two_phase(b,reset):
    b.run(reset)
    # A low, B high also fires a 221 when clear rises. Keep every B low
    # through release. Copy clears the requests, without clearing the shots.
    b.gate("CLK","CLK","clkLow")
    b.gate("clkLow","clkLow","freshCLK")
    # Do not shorten B to a propagation-delay pulse when copy first rises.
    b.rc("ackR","R10","copy to ackRC",block="time")
    b.rc("ackC","C1","ackRC to GND",block="time")
    b.gate("RUN",b.neg("ackRC"),"blockRequests")
    b.gate("blockRequests","blockRequests","arm")
    for phase, clock in [("read","freshCLK"),("gap","notread"),("copy","notgap")]:
        b.reg(phase+"Request","5V",clock,clear="arm")
        b.timer(phase,phase+"Request","R10" if phase=="gap" else "R37",
                "C1" if phase=="gap" else "C10")
    b.edge("time","path","read, copy, STOP","5 V phases")


def bounds(b, raw, rehome=False):
    # Offset both comparator inputs so zero and modest negative sums are legal on a single supply.
    for ref,val in (("raw",raw),("bottom","GND"),("top","+REF")):
        for n,src in enumerate([val,"+REF","+REF"]):
            b.rc(ref+str(n),"R51",src+" to "+ref+"Bias",12)
    b.comparator("low","bottomBias","rawBias")
    b.comparator("high","rawBias","topBias")
    b.edge("path","time","low, high","5 V limit flags")
    hit=b.either("low","high")
    b.rc("rawGuard","R1",raw+" to protected candidate",8)
    b.mux("protected candidate",b.neg(hit),"bounded")
    for flag,rail in [("low","GND"),("high","+REF")]:
        b.rc(flag+"Guard","R1",rail+" to "+flag+" source",6)
        b.mux(flag+" source",b.both(flag,"notREHOME") if rehome else flag,"bounded")
    if rehome:
        b.rc("homeGuard","R1","HOME to guarded home",6)
        b.mux("guarded home",b.both(hit,"REHOME"),"bounded")
    b.edge("time","path","window"+(", home override" if rehome else ""),"5 V limit selection")
    return hit


def canon(b,v):
    two_phase(b,"CLEAR")
    if v=="A":
        b.invert("negative",[("IN","R51"),("RETURN","R100")],"R51")
        b.invert("write",[("negative","R100")])
        bounds(b,"write")
    phase="copy"
    if v=="B":
        b.reg("ice","FREEZE","read")
        b.reg("lastIce","ice","notcopy")
        phase=b.both("copy","notice")
        b.timer("THAW",b.both(phase,"lastIce"),"R100","C10")
        b.edge("time","path",phase+" late pair enable","5 V")
    for i in range(1,5):
        src="Q"+str(i-1) if i>1 else ("bounded" if v=="A" else "IN")
        b.hold("M"+str(i),src,"read")
        b.hold("Q"+str(i),"M"+str(i),phase if i>=3 else "copy")
        if v=="B" and i>=3:
            b.rc("Q"+str(i)+"reserve","C10","Q"+str(i)+" memory to GND",8)
    # Four equal impedances into a unity follower implement an arithmetic mean.
    for n in "1234":
        b.rc("mix"+n,"R100","TAP"+n+" to mean")
    b.amp("meanOut","mean")
    b.amp("SUM","LEVEL")


def stair(b,v):
    two_phase(b,"RESET")
    b.invert("negSpan",[("SPAN","R100")])
    if v=="B":
        b.invert("negAdd",[("ADD","R100")])
    for n in "123":
        b.mux("INC"+n,"step"+n,"interval")
    b.amp("delta","interval")
    terms=[("CV","R100"),("delta","R100")]
    if v=="B":
        terms.append(("DEPTH","R100"))
    # Half-scale internal candidate. Restore after summation. Limit ADD contract to ±2 V.
    b.invert("negHalf",terms,"R51")
    b.invert("next",[("negHalf","R51")])
    b.hold("trial","next","read","HOME",trial=True)
    hit=bounds(b,"trial",v=="A")
    b.hold("CV","bounded","copy","HOME")
    b.timer("EDGE",b.both(hit,"copy"),"R100","C10")
    b.timer("LAP",b.both("copy","step3"),"R100","C10")
    # Hold reset beyond Q3's own propagation delay.
    b.timer("roll","Q3","R10","C1")
    reset=b.either("STOP","roll")
    b.job("count","Clock notcopy, inhibit GND, reset "+reset+
          ". Q0/Q1/Q2 = step1/2/3. Q3 pin 7 triggers roll. Q4…9 and carry open","time")
    b.edge("time","path","step1…3","5 V one-hot")


def lands(b,v):
    b.run()
    b.invert("reverseX",[("SCAN","R100")])
    # Reduce SHIFT by five with an unloaded 40k:10k chain.
    for j in range(5):
        b.rc("shift"+str(j),"R10",("SHIFT" if j==0 else "S"+str(j))+" to "+
             ("GND" if j==4 else "S"+str(j+1)))
    b.amp("offset","S4")
    b.invert("X",[("reverseX","R100"),("negOffset","R100")])
    b.invert("negOffset",[("offset","R100")])
    for i in range(5):
        b.rc("ladder"+str(i),"R51",("GND" if i==0 else "L"+str(i))+" to "+
             ("+REF" if i==4 else "L"+str(i+1)))
    b.rc("hystGuard","R1","HYST to Hdrive",6)
    mismatch=[]
    down=[]
    for n in "1234":
        t="T"+n
        b.amp("threshold"+n,"L"+n)
        # Switch the feedback term. Identical denominator on the two comparator inputs.
        b.mux("Hdrive",t,"feedback"+n)
        b.mux("GND",b.neg(t),"feedback"+n)
        for side,src,h in [("plus","X","feedback"+n),("minus","threshold"+n,"GND")]:
            for j,(k,val) in enumerate([(src,"R51"),("+REF","R51"),(h,"R1M")]):
                b.rc(side+n+str(j),val,k+" to "+side+n,12)
        b.comparator(t,"plus"+n,"minus"+n)
        if v=="B":
            t=b.reg("sample"+n,t,"CLOCK")
        q=b.reg("Q"+n,t,"take")
        fall=b.both(q,b.neg(t))
        down.append(fall)
        mismatch.append(b.either(fall,b.both(b.neg(q),t)))
    def any_high(items):
        x=items[0]
        for y in items[1:]:
            x=b.either(x,y)
        return x
    dirty=any_high(mismatch)
    b.timer("wait",dirty)
    b.gate("notwait","notwait","busy")
    b.gate("busy","busy","take")
    # Qualify a real change just before the common capture.
    b.reg("changed",dirty,"take")
    b.delay("take","late")
    b.timer("STEP",b.both("late","changed"),"R100","C10")
    blank=b.both("late","take")
    enable=b.both(blank,"RUN")
    if v=="A":
        # On a cancelled excursion retain the previous address direction.
        keep=b.both("falling",b.neg(dirty))
        b.reg("falling",b.either(any_high(down),keep),"take")
        mirror=b.both("falling","FALL")
    for n in "12345":
        b.rc("branch"+n,"R1","BAND"+n+" to feed"+n,6)
    for k in range(5):
        condition="notQ1" if k==0 else ("Q4" if k==4 else b.both("Q"+str(k),"notQ"+str(k+1)))
        if v=="A" and k!=2:
            b.mux("feed"+str(5-k),b.both(b.both(condition,enable),mirror),"selected bus")
            condition=b.both(condition,b.neg(mirror))
        b.mux("feed"+str(k+1),b.both(enable,condition),"selected bus")
    b.rc("selectLimit","R1","selected bus to CV memory",6)
    b.rc("coast","C10","CV memory to GND",6)
    b.mux("GND","STOP","selected bus")
    b.amp("CV","CV memory")
    b.edge("path","time","T1…4 thermometer","5 V")
    b.edge("time","path","feedback complements, band enables","5 V")
