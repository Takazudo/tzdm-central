"""Physical obligations tied to the five signal paths. No physical design."""
from functools import partial


def contact(b, v):
    front = partial(b.rc, block="hands")
    b.local_input("PIEZO")
    for i in range(5):
        front("leak"+str(i),"R1M",f"bias {i} to {i+1}, 0 is PIEZO and 5 is ground",10)
    front("strike","R51","PIEZO to protected pickup",55)
    b.part("guard","hands","C155248","discrete","Strike clamp","Series pair from VEE through protected pickup to VCC")
    b.job("fet","raw follows protected pickup, local unity feedback","hands")
    front("padHi","R100","raw to padded",10)
    front("padLo","R10","padded to ground",2)
    b.switch("PAD","raw","padded","selected")
    b.amp("selectedBuffer","selected",block="hands")
    b.audio_slider("GAIN","selectedBuffer")
    front("gainFB","R100","drive to gain return",12)
    front("gainFoot","R10","gain return to ground",6)
    b.job("fet","drive from + GAIN and − gain return","hands")
    front("splitFloor","R10","drive to split feed",12)
    b.variable("SPLIT","split feed","bass tap",False)
    front("splitPole","C10","bass tap to ground",12)
    b.amp("bass","bass tap",block="hands")
    for k,src,dst in (("plus","drive","positive"),("foot","positive","ground"),
                      ("minus","bass","negative"),("feedback","treble","negative")):
        front("diff"+k,"R51",src+" to "+dst,12)
    b.amp("treble","positive","negative","hands")
    b.audio_slider("KNOCK","treble")
    b.audio_slider("SCRAPE","bass")
    b.edge("hands","send","KNOCK → HIT, SCRAPE → RUB"+(", raw → BODY" if v=="A" else ""),"audio")
    b.rear("hands","path","pre-fader high band and threshold",["treble","GUARD"])
    b.half("cut","treble")
    b.invert("strikeLevel",[("cut","R10")],"R10")
    # 1/2 pedestal on both comparator inputs keeps the detector within common mode.
    b.rc("tripFloor","R100","+REF to trip tap",6)
    b.rc("tripKnob","R10","GUARD to trip tap",6)
    b.amp("threshold","trip tap")
    for arm,src in (("sense","strikeLevel"),("limit","threshold")):
        b.rc(arm+"signal","R10",src+" to "+arm,10)
        b.rc(arm+"offset","R10","+REF to "+arm,6)
    b.rc("backlash","R1M","edge to sense",8)
    b.comparator("edge","sense","limit")
    b.edge("path","time","edge","5 V collector")
    b.run()
    b.timer("event","edge","R100","C100")
    if v=="B":
        b.rear("hands","time","gate",["MUTE"])
        b.reg("admit","5V","event",b.both("RUN",b.neg("MUTE")))
        out=b.both("admit","event")
    else:
        out="event"
    b.rear("time","send","5 V pulse to GATE",[out])


def pedal(b,v):
    front=partial(b.rc,block="hands")
    b.audio_slider("SEND","IN")
    front("pedalTop","R100","SEND to attenuated",10)
    front("pedalFoot","R10","attenuated to ground",2)
    b.amp("feed","attenuated",block="hands")
    if v=="A":
        b.switch("TAIL","GND","+REF","tail request")
        b.rear("hands","time","contact",["tail request"])
        b.gate("tail request","tail request","play")
        b.gate("play","play","tail")
        b.inv["tail"]="play"
        b.edge("time","path","play, tail","5 V switch commands")
        b.rear("time","hands","send enable",["play"])
        front("muteR","R15","feed to mute feed",3)
        b.job("mux","mute feed through switch high on play to pedal tap","hands")
        front("muteBleed","R1M","pedal tap to ground",3)
        b.amp("muted","pedal tap",block="hands")
    b.edge("hands","send","muted" if v=="A" else "feed","pedal level")
    b.front("oPED","C56407603","T PED, TN isolated, S signal ground","send")
    b.rc("pedCap","C1u","pedal level buffer to AC feed",12,"send")
    b.rc("pedBleed","R1M","AC feed to ground",12,"send")
    b.rc("pedProtect","R15","AC feed to PED",24,"send")
    front("returnCap","C100","RET follower to HP tap",12)
    b.variable("HPF","HP tap","HP foot",False)
    front("returnFoot","R10","HP foot to ground",12)
    b.amp("wetAC","HP tap",block="hands")
    b.audio_slider("BACK","wetAC")
    front("wetFB","R100","wet to wet return",12)
    front("wetFoot","R10","wet return to ground",4)
    b.amp("wet","BACK","wet return","hands")
    front("polIn","R51","wet to polarity node",12)
    front("polFb","R51","reverse to polarity node",12)
    b.amp("reverse","GND","polarity node","hands")
    b.switch("PHASE","wet","reverse","wet selected")
    b.amp("W","wet selected",block="hands")
    front("moveNormal","R1","THROW to MOVE normal",6)
    if v=="B":
        front("cleanNormal","R15","IN to CLEAN normal",24)
    b.rear("hands","path","rack audio",["IN","W"]+(["CLEAN"] if v=="B" else []))
    b.rear("hands","path","control",["THROW","MOVE"])
    b.div("position","THROW","R51","R51","MOVE")
    if v=="A":
        b.swap("u","position","+REF","tail")
    else:
        b.amp("u","position")
    b.invert("backward",[("u","R51"),("-REF","R51")],"R51")
    b.div("bias","-REF","R10","R10")
    for tag,axis in (("dry","u"),("wet","backward")):
        b.half(tag+"bend",axis,bias="bias")
        b.invert(tag+"negative",[(axis,"R51")],"R51")
        b.invert(tag+"CV",[(tag+"negative","R100"),(tag+"bend","R10")],"R8")
    for name,src,cv,out in (("direct","IN","dryCV","main"),("return","W","wetCV","main"),
                            ("cueDry","CLEAN" if v=="B" else "IN","wetCV","cue"),("cueWet","W","dryCV","cue")):
        b.cell(name,src,cv,out+" summing node")
    for bus in ("main","cue"):
        b.tia(bus)
        b.invert(bus.upper(),[(bus,"R51")],"R51")
    b.rear("path","send","exchange buses",["MAIN","CUE"])


def leak(b,v):
    f=partial(b.rc,block="hands")
    if v=="A":
        b.variable("PHASE","B","lag")
        f("lagCap","C22p","lag to ground",10)
        f("lagInput","R51","B to phase feedback",10)
        f("lagFB","R51","corrected to phase feedback",10)
        b.amp("corrected","lag","phase feedback","hands")
    else:
        b.amp("corrected","B",block="hands")
    b.front("kLEVEL","C5830005","1 ground, 2 coarse, 3 corrected")
    b.amp("coarseBuffer","coarse",block="hands")
    f("mirrorIn","R10","corrected to mirror node",10)
    f("mirrorFB","R10","mirror to mirror node",10)
    b.amp("mirror","GND","mirror node","hands")
    b.front("bFINE","C5440403","1 mirror, 2 fine, 3 corrected")
    b.amp("trim","fine",block="hands")
    f("setLevel","R10","coarseBuffer to scale node",10)
    f("setFine","R1M","trim to scale node",10)
    f("scaleFB","R20","inverted to scale node",12)
    b.amp("inverted","GND","scale node","hands")
    f("signIn","R10","inverted to sign return",12)
    f("signFB","R10","positive to sign return",12)
    b.amp("positive","GND","sign return","hands")
    b.switch("FLIP","positive","inverted","signed tap")
    b.amp("matchedB","signed tap",block="hands")
    b.rear("hands","path","comparison pair",["A","matchedB"])
    b.part("bridge","path","ratio","passive","Unity difference bridge",
           "R1 1 matchedB to 8 minus, R2 2 error to 7 minus, R3 3 ground to 6 plus, R4 4 A to 5 plus, 9 quiet ground",
           limits=dict(ohm=10000,pct=7.5,W=.8,V=80),stress=12)
    b.job("dual","error from bridge plus and minus")
    b.job("dual","reference follows A for the monitor")
    b.rear("path","hands","isolated monitor feeds",["error","reference"])
    b.audio_slider("REF","reference")
    b.audio_slider("RESID","error")
    f("residFB","R100","residue to gain node",12)
    f("residFoot","R10","gain node to ground",10)
    b.part("limit","hands","C2500","discrete","Antiparallel feedback limiter","1 and 2 residue, 3 gain node")
    b.amp("residue","RESID","gain node","hands")
    b.edge("hands","send","residue → NULL, REF → MATCH","audio")
    if v=="B":
        b.half("negative","error")
        b.invert("absolute",[("error","R10"),("negative","R10"),("negative","R10")],"R10")
        # absolute is positive for either sign. A precision peak capture, followed by slow decay.
        # Finite error gain. The isolated held voltage drives the lower feedback leg.
        b.rc("peakReturn","R15","PEAK follower to peak feedback",24)
        b.rc("peakGain","R100","peakDrive to gain junction",12)
        b.rc("peakSeries","R51","gain junction to peak feedback",12)
        b.part("standby","path","C2500","discrete","Standby loop","1 peak feedback, 3 peakDrive, 2 isolated")
        b.amp("peakDrive","absolute","peak feedback")
        b.part("catch","path","C155248","discrete","Low leakage peak diode","1 peakDrive, 3 charging, 2 isolated")
        b.rc("attack","R15","charging to held",24)
        b.rc("release","R1M","held to ground",12)
        b.timing_cap("memory","path","held to ground",12)
        b.amp("PEAK","held")
        b.rear("path","send","pre-limit peak CV",["PEAK"])


def beacon(b,v):
    f=partial(b.rc,block="hands")
    f("midHi","R10","+REF to centre",5)
    f("midLo","R10","centre to ground",5)
    b.amp("mid","centre",block="hands")
    # Triangle reversal uses a buffered open collector. Thresholds come from its own high and low.
    for tag,r in (("tone","R15"),("clock","R10")):
        b.job("cmp",tag+" OC from + "+tag+" trip and − mid","hands")
        f(tag+"pull","R10","5V to "+tag+" OC",5.3)
        b.amp(tag+" logic",tag+" OC",block="hands")
        f(tag+"feedback","R20",tag+" logic to "+tag+" trip",5.3)
        f(tag+"sense","R10",tag+" triangle to "+tag+" trip",5.3)
        f(tag+"floor",r,tag+" logic to "+tag+" series",5.3)
        if tag=="tone":
            b.variable("FREQ","tone series","tone virtual mid",False)
        else:
            b.front("sSPACE","C17590043","1 clock series, 2+3 clock virtual mid, B anode, E cathode, L free")
            f("spaceLamp","R2","SPACE E to ground",5.3)
            b.amp("SPACE B","clock logic","SPACE E","hands")
            b.part("spaceDiode","hands","C2500","discrete","Lamp feedback","1 SPACE E, 3 SPACE B, 2 isolated")
        if tag=="tone":
            b.timing_cap("toneint","hands","tone triangle to tone virtual mid",6)
        else:
            f("clockint","Cbulk","clock triangle to clock virtual mid",6)
        b.amp(tag+" triangle","mid",tag+" virtual mid","hands")
    for tag,src,dst in (("signal","tone triangle","tone plus"),("ground","tone plus","ground"),
                        ("bias","mid","tone minus"),("return","voice","tone minus")):
        f("toneDiff"+tag,"R51",src+" to "+dst,6)
    b.amp("voice","tone plus","tone minus","hands")
    if v=="A":
        f("normal","R15","voice to EXT normal",24)
    b.audio_slider("LEVEL","EXT" if v=="A" else "voice")
    b.audio_slider("LISTEN","PROBE")
    f("length","R10","GATE to duty tap",5.3)
    f("bias","R4","mid to duty tap",5.3)
    b.job("cmp","window OC from + duty tap and − clock triangle","hands")
    f("winPull","R10","5V to window OC",5.3)
    b.switch("BURST","5V","window OC","enable")
    b.rear("hands","path","audio",["LEVEL","LISTEN","THRU","PROBE"])
    b.rear("hands","time","active window",["enable"])
    if v=="B":
        b.switch("SILENT","GND","5V","gap mode")
        b.rear("hands","time","monitor command",["gap mode"])
        b.gate("gap mode","enable","hear")
        b.neg("hear")
    b.neg("enable")
    b.edge("time","path","notenable"+(", nothear" if v=="B" else ""),"active-high attenuation")
    for tag,src,gate in (("insert","LEVEL","notenable"),("listen","LISTEN","nothear" if v=="B" else "GND")):
        if gate!="GND":
            b.div(tag+"CV",gate,"R10","R10")
        b.cell(tag,src,tag+"CV" if gate!="GND" else "GND",tag+" summing node")
        if tag=="insert":
            b.rc("through","R51","THRU to insert summing node",12)
        b.tia(tag)
        b.invert("SEND" if tag=="insert" else "MON",[(tag,"R51")],"R51")
    b.rear("path","send","audio",["SEND","MON"])
    # Narrow fixed witness, independent of monitor level and the burst clock.
    b.div("probeSmall","PROBE","R51","R10")
    b.rc("dampHigh","R8","band to damping",10)
    b.rc("dampLow","R1","damping to ground",3)
    for tag,src in (("feed","probeSmall"),("low","low"),("fb","high")):
        b.rc("sv"+tag,"R51",src+" to high return",12)
    b.amp("high","damping","high return")
    for out,src in (("band","high"),("low","band")):
        b.rc(out+"feed","R20",src+" to "+out+" virtual ground",12)
        b.rc(out+"int","C10",out+" to "+out+" virtual ground",12)
        b.amp(out,"GND",out+" virtual ground")
    b.half("detect","band")
    b.invert("positive",[("detect","R10")],"R37")
    b.rc("catch","R15","positive to rectifier",12)
    b.part("charge","path","C2500","discrete","Envelope charging","1 rectifier, 3 activity, 2 isolated")
    b.rc("decay","R100","activity to ground",12)
    b.rc("hold","C100","activity to ground",12)
    b.rc("levelTop","R100","+REF to detect level",6)
    b.rc("levelBottom","R4","detect level to ground",6)
    b.amp("envelope","activity")
    b.rc("sense","R10","envelope to detect plus",12)
    b.rc("hyst","R1M","SEEN to detect plus",6)
    b.comparator("SEEN","detect plus","detect level")
    b.rear("path","send","activity gate",["SEEN"])


def latency(b,v):
    # Offset threshold T=(10+floor+THR)/4. Positive input = (tip+5+0.1*OC)/2.1.
    f=partial(b.rc,block="hands")
    f("floorTop","R100","+REF to floor tap",6)
    f("floorFoot","R37","floor tap to ground",3)
    b.amp("floor","floor tap",block="hands")
    for k,src in enumerate(["+REF","THR","+REF","floor"]):
        f("thr"+str(k),"R51",src+" to quarter sum",6)
    b.amp("T","quarter sum",block="hands")
    names=["START","BACK"]+(["CLEAR"] if v=="B" else [])
    for i,name in enumerate(names):
        b.local_input(name)
        f(name+"load","R100",name+" to ground",12)
        f(name+"input","R100",name+" to "+name+" sense",12)
        f(name+"offset","R100","+REF to "+name+" sense",12)
        f(name+"up","R10","3V2 to "+name+" collector",3.4)
        f(name+"hyst","R1M",name+" collector to "+name+" sense",12)
        b.part(name+"clamp","hands","C47546","discrete","Input protection","1 GND, 2 VCC, 3 "+name+" sense")
        b.job("cmp",name+" collector from + "+name+" sense and − T","hands")
        b.job("low","both inputs "+name+" collector, output active low to GP"+str(4+i),"hands")
    b.rear("hands","path","active low digital",names)
    b.call("processor","path","cpu")
    if v=="A":
        b.call("toggle","hands","tHOLD",control="tHOLD")
        b.rear("hands","path","active low GP7",["HOLD"])
    for i,name in enumerate(("OPEN","CLOSE","WAIT")):
        b.rc(name+"feed","R10",name+" to GP"+str(40+i),6)
        b.rc(name+"foot","R10","GP"+str(40+i)+" to ground",3)
        b.rc(name+"settle","C100","GP"+str(40+i)+" to ground",3)
        b.part(name+"diode","path","C47546","discrete","ADC clamp","1 GND, 2 3V2, 3 GP"+str(40+i))
    b.rear("hands","path","wiper buffers",["OPEN","CLOSE","WAIT"])
    for i,name in enumerate(("EARLY","GOOD","LATE","MISS")):
        b.rc(name+"idle","R10","GP"+str(8+i)+" to ground",3.4)
        b.gain(name,"GP"+str(8+i),"R10","R20")
    b.rear("path","send","logic raised to 4.8 V",["EARLY","GOOD","LATE","MISS"])
    if v=="A":
        b.rc("quiet","R10","GP12 to ground",3.4)
        b.filter("smooth","GP12","R10","C100")
        b.filter("steady","smooth","R10","C100")
        b.gain("CV","steady","R10","R20")
        b.rear("path","send","delay CV",["CV"])


ENGINES={96:contact,97:pedal,98:leak,99:beacon,100:latency}
