"""Each function emits obligations from a particular signal path, before any grouping."""
from math import atan, degrees, pi, log10


def splice(b):
    b.block("time","engine","logic","Capture before clearing","READ then ZERO. Qualify the next arrival after clear.",
            "Schmitt power reset, non-retriggerable monostables and validity register")
    b.edge("rack","time","5V GND","supply")
    b.edge("path","time","RISE INSIDE WIDE FRESH","5 V collector")
    b.edge("time","path","READ ZERO VALID notVALID STOP SAMPLE WINDOW EDGE","5 V switches")
    b.run()
    source = "TRIG" if b.v=="A" else "A"
    # Common positive offset keeps the comparator inputs away from ground.
    for name, sig in [("detect",source),("zero","shifted")]:
        b.resistor(name+"src",10,sig,name)
        b.resistor(name+"bias",10,"+REF",name)
    b.scale("shifted","SHIFT",100,2)
    b.resistor("schmitt","1M","RISE","detect")
    b.comparator("RISE","detect","zero")
    fresh = b.both("RISE",b.neg(b.delay("RISE","late")))
    b.timer("READ",b.both(fresh,"notZERO"),"R37","C1")
    b.timer("ZERO","notREAD","R10","C10")
    # Elapsed time has its own ceiling. Neither command nor the held period can mask it.
    b.scale("deadline","+REF",10,37)
    b.comparator("FRESH","deadline","halfRamp")
    b.reg("LOST","5V",b.neg("FRESH"),b.both("RUN","notZERO"))
    permit = b.both("RUN","notLOST")
    b.reg("ARMED","5V","READ",permit)
    b.reg("VALID","ARMED","READ",permit)
    b.gate(b.gate("READ","notLOST"),"5V","SAMPLE")
    b.resistor("rampFeed","1M","-REF","rampNull")
    b.rc("rampC","C10","rampNull to ramp",12)
    b.amp("ramp","GND","rampNull")
    b.resistor("rampLimit",15,"ramp","dump",12)
    b.mux("dump",b.either("ZERO","STOP"),"rampNull")
    b.resistor("readLimit",15,"ramp","sample",12)
    b.mux("sample","SAMPLE","memory")
    b.rc("periodC","C1","memory to GND",12)
    b.resistor("emptyLimit",15,"GND","clearIn",12)
    b.mux("clearIn","STOP","memory")
    b.amp("period","memory")
    b.invert("negW",[("WIDTH","R51"),("W-CV","R51")],"R51")
    # Equal divider on ramp cancels the 10 V product scale.
    b.product("threshold","GND","period",xn="negW")
    b.scale("halfRamp","ramp",51,51)
    for src in ("halfRamp","threshold"):
        b.resistor(src+"Rs",51,src,src+"lift")
        b.resistor(src+"Rb",51,"+REF",src+"lift")
    b.comparator("INSIDE","thresholdlift","halfRamplift")
    b.gate(b.neg("READ"),b.neg("READ"),"EDGE")
    b.scale("wCheck","negW",100,22,ref="+REF")
    b.scale("wZero","+REF",22,100)
    b.comparator("WIDE","wZero","wCheck")
    b.gate(b.neg(b.both(b.both("VALID","WIDE"),b.either("ZERO","INSIDE"))),"5V","WINDOW")
    b.diff("speed","+REF","SOFT")
    b.resistor("speedMix",1,"speed","softBias",6)
    b.resistor("speedFloor",22,"+REF","softBias")
    b.amp("rate","softBias")
    b.product("slew","WINDOW","rate",xn="wet")
    b.resistor("rounding",2,"slew","smooth",7)
    b.rc("smoothC","C10","smooth to negativeWet",12)
    # Integrate the speed-weighted error at a virtual ground.
    b.amp("negativeWet","GND","smooth")
    b.invert("wet",[("negativeWet","R51")],"R51")
    b.diff("dry","+REF","wet")
    b.linear("keep","A","dry","negJoinsum")
    b.linear("add","LEVEL","wet","negJoinsum")
    b.transimpedance("negJoin")
    b.invert("edited",[("negJoin","R51")],"R51")
    # Hard return keeps multiplier offset and the long SOFT tail out of the idle output.
    for source,enable in [("edited","VALID"),("A","notVALID")]:
        b.resistor(source+"isolate",15,source,source+"safe",12)
        b.mux(source+"safe",enable,"selected")
    b.resistor("joinPark","1M","selected","GND")
    b.amp("JOIN","selected")
    if b.v=="B":
        b.invert("removed",[("JOIN","R51")],"R51")
        b.invert("negativeSwap",[(x,"R51") for x in ("A","LEVEL","removed")],"R51")
        b.invert("SWAP",[("negativeSwap","R51")],"R51")
    if b.v=="A":
        b.number("Timing override","200 Hz A / 100 Hz TRIG",2,"A cycles per arrival","Both inputs running, TN open")
    elif b.v=="B":
        b.number("Recovered source","1 + 2 − (0.75 × 1 + 0.25 × 2)",1.75,"V","Quarter wet instantaneous mix, A = 1 V and scaled B = 2 V")
    b.number("Independent expiry","2 × 5 × 37.4 / 47.4",10*37.4/47.4,"V ramp",
             "FRESH falls at half-ramp = deadline. Even full WIDTH + 5 V cannot veto this event")
    b.number("Latest nominal bypass","0.096 + 2 × 5 × 37.4 / 47.4 / 0.5",.096+20*37.4/47.4,"ms",
             "Zero reset pedestal, from last READ. Test 19 ms limit including logic and switch delays")
    b.number("Arrival period","5 V × 10 ms / (1 MΩ × 10 nF)",5,"V","Ideal full cycle before timing overhead")
    b.number("Quarter insert","0.25 × (10 − 0.096) + 0.070",2.546,"ms","After settling, nominal READ 26 µs and ZERO 70 µs")
    b.number("Double pitch","0.25 × (5 − 0.096) + 0.070",1.296,"ms","One earlier cycle after each pitch step")
    b.number("Sample acquisition","6.91 × 1.85 kΩ × 1.05 nF",13.424,"µs","0.1% settling, assumed 350 Ω switch, below nominal READ")
    b.number("Slow seam","10 × 2.2 kΩ × 10 nF / (5/23)",1012,"µs","Nominal 1/e error time, ignores product offset")


def pair(b):
    # Quadrature oscillator. The first derivative of cosine is negative sine.
    b.invert("negTune",[("RATE","R20"),("RANGE","R10"),("DEPTH","R20")],"R10")
    b.diff("tune","-REF","negTune")
    for name, other, sign in [("cos","sin","−"),("sin","cos","+")]:
        b.resistor(name+"bias",37,"tune",name+"Iabc",18)
        b.resistor(name+"scale",100,other+"state",name+"small")
        b.resistor(name+"foot",1,name+"small","GND",3)
        b.resistor(name+"balance",1,name+"zero","GND",3)
        b.job("ota",name+"Iabc, diode and buffers open. "+sign+" input "+name+
              "small, opposite input "+name+"zero, current into "+name+"cap")
        b.part(name+"store","path","laneStore","passive","Quadrature memory",name+"cap to ground",
               limits={"V":50},stress=12)
        b.amp(name+"state",name+"cap")
        b.resistor(name+"regen","1M",name,name+"cap")
        b.diode(name+"limit","GND",name+"cap","GND")
        b.resistor(name+"gain",4,name,name+"fb")
        b.resistor(name+"base",1,name+"fb","GND",5)
        b.amp(name,name+"state",name+"fb")
        if b.v=="A":
            b.resistor(name+"tn",15,name,"internal "+("cosine" if name=="cos" else "sine"),12)
    src = "IN"
    if b.v=="B":
        b.invert("negativeSend",[("IN","R10"),("LOOP","R51")],"R10")
        src = b.invert("sendIn",[("negativeSend","R51")],"R51")
    for branch, stages in [("S",[(100,10),(51,1)]), ("C",[(22,10),(4,1)])]:
        prev = src
        for n,(r,c) in enumerate(stages,1):
            key = branch+str(n)
            b.resistor(key+"low",r,prev,key+"cap")
            b.rc(key+"delay","C"+str(c),key+"cap to ground",12)
            b.resistor(key+"feed",51,prev,key+"fb")
            b.resistor(key+"back",51,key,key+"fb")
            prev = b.amp(key,key+"cap",key+"fb")
    b.product("real","C2","I" if b.v=="A" else "cos")
    b.product("imag","S2","Q" if b.v=="A" else "sin")
    b.diff("UP","real","imag")
    b.invert("negDown",[("real","R51"),("imag","R51")],"R51")
    b.invert("DOWN",[("negDown","R51")],"R51")
    angle = sum(sign*2*degrees(atan(2*pi*1000*rc*1e-6)) for sign,rc in zip((1,-1,1,-1),(1000,220,51,4.7)))
    if b.v=="A":
        b.number("Reversed external Q","1000 − 100",900,"Hz at UP","Q polarity reversal interchanges product signs")
    b.number("Quadrature separation","Σ ±2 atan(2π f RC)",angle,"degrees","1 kHz, two all-pass sections per branch")
    b.number("Carrier setpoint","2π × 100 × 100 nF × 101 / 19.2",330.522,"µA","Small-signal gm/Iabc = 19.2 per volt at room temperature")
    b.number("Upper partial","1000 + 100",1100,"Hz","Matched 3 V peak carriers, correct handedness")
    b.number("Lower partial","1000 − 100",900,"Hz","DOWN, same test")
    b.number("Single shifted peak","3 × 3 / 10",.9,"V","Ideal cancellation, open loop")
    if b.v=="B":
        b.number("Next partial","0.9 × 10/51 × 0.3",.05294,"V","Full LOOP, ideal 3 V carrier")


def ladder(b):
    b.diff("fall","+REF","SWEEP")
    b.invert("inverseCV",[("F-CV","R100")],"R20")
    # Keep the common drive above zero for the specified positive external range using a floor.
    b.invert("negControl",[("fall","R100"),("inverseCV","R100"),("+REF","R1M")],"R10")
    b.invert("control",[("negControl","R51")],"R51")
    b.scale("spacing","SPREAD",20,10)
    for j in range(3):
        terms = [("control","R10")]+[("spacing","R100")]*j
        b.invert("negativeBand"+str(j),terms,"R10")
        b.invert("vc"+str(j),[("negativeBand"+str(j),"R51")],"R51")
    prev="IN"
    for n in range(1,7):
        if n==4 and b.v=="B":
            prev="SPLIT"
        k="section"+str(n)
        b.cell(k,prev,"vc"+str((n-1)//2),k+"null",k+"lp")
        b.rc(k+"integrate","C1",k+"lp to "+k+"null",12)
        b.amp(k+"lp","GND",k+"null")
        b.resistor(k+"in",51,prev,k+"feedback")
        for j in range(2):
            b.resistor(k+"weight"+str(j),51,k+"lp",k+"feedback")
        b.resistor(k+"gain",51,k,k+"feedback")
        prev=b.amp(k,"GND",k+"feedback")
        if n==3 and b.v=="B":
            b.resistor("splitTN",15,k,"buffered stage 3",12)
        if n%2==0:
            out="branch"+str(n)
            if b.v=="A" and n!=4:
                b.invert(k+"neg",[(k,"R51")],"R51")
                b.resistor(k+"isolate",1,k,k+"safe",8)
                b.mux(k+"safe",b.neg("FLIP"),out+"select")
                b.mux(k+"neg","FLIP",out+"select")
                b.resistor(k+"pull","1M",out+"select","GND")
                b.amp(out,out+"select")
            else:
                b.amp(out,k)
    if b.v=="A":
        b.block("time","engine","logic","Derive straight selection","FLIP high disables the direct paths","Tied Schmitt NAND")
        b.edge("rack","time","5V GND","supply")
        b.edge("path","time","FLIP","5 V")
        b.edge("time","path","notFLIP","5 V")
    b.invert("wetSum",[("TAP"+str(n),"R100") for n in (2,4,6)],"R22")
    b.invert("WET",[("wetSum","R51")],"R51")
    b.invert("MIX",[("wetSum","R22"),("negDry","R100")],"R22")
    b.invert("negDry",[("DRY","R51")],"R51")
    if b.v=="A":
        b.number("Reversed TAP2 at notch","0.22 × (3 + 3)",1.32,"V peak","Equal DRY and reversed TAP2, other taps closed")
    if b.v=="B":
        b.number("Fourth tap phase","−2 atan(1)",-90,"degrees","SPLIT supplies a single stage at its own corner, independent of IN")
    b.number("Open pole","1/(2π × 51 kΩ × 1 nF)",3120.685,"Hz","Cell gain unity")
    b.number("Equal-corner notch","3120.685 × 10^(−0.3/0.66)",3120.685*10**(-.3/.66),"Hz","Half sweep, no CV, spread zero. Inverted TAP2 changes cancellation to addition")
    b.number("TAP4 return","3 × 22/100",.66,"V peak","One fully open tap, before cable")
    b.number("Aligned limit","4 × 3 × 22/100",2.64,"V peak","Coherent worst case without transient peaking")


def imprint(b):
    b.block("time","engine","logic","Decode band direction and sampling",
            "Choose a single adjacent destination. Unfilled outer band stays closed.",
            "Schmitt NAND decoder and hold release")
    b.edge("rack","time","5V GND","supply")
    b.edge("path","time","UPPER LOWER rising1…4"+(" HOLD" if b.v=="B" else " FLIP" if b.v=="A" else ""),"5 V logic")
    b.edge("time","path","RUN STOP allow1…4 DIRECT"+(" TRACK" if b.v=="B" else " notFLIP" if b.v=="A" else ""),"switch commands")
    # Comparator relaxation oscillator and two independent PWM thresholds.
    for k,s in enumerate(["+REF","GND","CLOCK"]):
        b.resistor("oscH"+str(k),100,s,"hyst")
    b.resistor("oscR",51,"CLOCK","saw")
    b.rc("oscC","C1","saw to GND")
    b.comparator("CLOCK","hyst","saw")
    for control in ("ATTACK","DECAY"):
        b.resistor(control+"offset",100,"+REF",control+"set")
        b.resistor(control+"zero",100,"GND",control+"set")
        b.resistor(control+"manual",100,control,control+"set")
        b.comparator(control+"fast","saw",control+"set")
    b.scale("shifted","SHIFT",51,51,ref="+REF")
    for name, hi, lo in [("upper",20,37),("lower",37,20)]:
        b.scale(name,"+REF",hi,lo)
    b.resistor("hiSense",10,"shifted","hiPlus")
    b.resistor("loSense",10,"lower","loPlus")
    b.resistor("hiHyst","1M","UPPER","hiPlus")
    b.resistor("loHyst","1M","LOWER","loPlus")
    b.comparator("UPPER","hiPlus","upper")
    b.comparator("LOWER","loPlus","shifted")
    moving = b.either("UPPER","LOWER")
    b.gate(moving,moving,"DIRECT")
    b.run()
    if b.v=="B":
        b.gate("RUN",b.neg("HOLD"),"blank")
        b.gate("blank","blank","TRACK")
    names = ["BASS","LOWMID","HIMID","AIR"]
    for n, label in enumerate(names,1):
        t=str(n)
        for source in ("VOICE","CARR"):
            k=source+t
            # A buffered output for each band. Isolate the middle high-pass and low-pass poles.
            if n>1:
                b.rc(k+"highC","C10",source+" to "+k+"high",12)
                b.resistor(k+"highR",[0,0,100,22,4][n],k+"high","GND")
            if n<4:
                feed = source if n==1 else b.amp(k+"isolated",k+"high")
                b.resistor(k+"lowR",[0,100,22,4][n],feed,k+"low")
                b.rc(k+"lowC","C10",k+"low to GND",12)
            b.amp(k,k+("low" if n<4 else "high"))
        # Precision positive peak with an active standby path.
        k="peak"+t
        b.amp(k+"drive","VOICE"+t,k+"minus")
        b.diode(k+"steer",k+"minus",k+"drive",k)
        b.resistor(k+"fb",22,k,k+"minus")
        b.rc(k+"comp","C22p",k+"drive to "+k+"minus",12)
        b.resistor(k+"bleed","1M",k,"GND")
        node="env"+t
        # Compare the driven band to a buffered live store, never the standby diode node.
        live = b.amp(("live" if b.v=="B" else "contour")+t,node)
        for side,source in [("voice","VOICE"+t),("follow",live)]:
            sense=side+"Sense"+t
            b.mux(source,"RUN",sense+"in")
            b.resistor(sense+"feed",100,sense+"in",sense,24)
            b.resistor(sense+"high",51,"VCC",sense)
            b.resistor(sense+"low",51,sense,"GND")
        # Lower the + input slightly. Zero and negative voice must leave the attack open.
        last="voiceSense"+t
        for j,dest in enumerate(["deadA"+t,"deadB"+t,"GND"]):
            b.resistor("guard"+t+str(j),"1M",last,dest)
            last=dest
        b.comparator("rising"+t,"voiceSense"+t,"followSense"+t)
        b.gate(b.gate("RUN","rising"+t),"5V","allow"+t)
        b.mux(k,"allow"+t,"charge"+t)
        b.resistor("discharge"+t,15,"GND","reset"+t,12)
        b.mux("reset"+t,"STOP",node)
        for control, fast, slow, src in [("ATTACK",2,100,"charge"+t),("DECAY",20,"1M","GND")]:
            key=control+t
            b.resistor(key+"slow",slow,src,node)
            b.resistor(key+"fast",fast,src,key+"port",8)
            b.mux(key+"port",control+"fast",node)
        b.rc(node+"store","C1u",node+" to GND",8)
        if b.v=="B":
            b.resistor("holdR"+t,1,"live"+t,"sample"+t,8)
            b.mux("sample"+t,"TRACK","held"+t)
            b.part("memory"+t,"path","laneStore","passive","Frozen envelope","held"+t+" to GND",
                   limits={"V":50},stress=8)
            b.resistor("startup"+t,1,"GND","zero"+t,8)
            b.mux("zero"+t,"STOP","held"+t)
            b.amp("contour"+t,"held"+t)
        if b.v=="A":
            b.resistor("safe"+t,1,label,label+"safe",8)
            b.mux(label+"safe",b.neg("FLIP"),"route"+t)
            b.mux(names[-n]+"safe","FLIP","route"+t)
            b.resistor("routePark"+t,"1M","route"+t,"GND")
        if b.v!="A":
            b.resistor("safe"+t,1,label,label+"safe",8)
        for direction, index in [("LOWER",n+1),("DIRECT",n),("UPPER",n-1)]:
            src = ("route"+str(index) if b.v=="A" else names[index-1]+"safe") if 1<=index<=4 else "GND"
            b.mux(src,direction,"select"+t)
        b.resistor("mute"+t,"1M","select"+t,"GND")
        b.linear("band"+t,"CARR"+t,"select"+t,"negativeOutsum")
    b.transimpedance("negativeOut",20)
    b.invert("OUT",[("negativeOut","R51")],"R51")
    b.invert("negativeEnv",[(name,"R100") for name in names],"R22")
    b.invert("ENV",[("negativeEnv","R51")],"R51")
    if b.v=="A":
        b.number("Reversed bass","5 − 1",4,"carrier band","Direct SHIFT, FLIP held and lowest envelope alone")
    b.number("Negative half-cycle","(11.3/51 − 3/100)/(2/51 + 1/100 + 1/3000)",
             (11.3/51-.03)/(2/51+.01+1/3000),"V at +","Each band at −3 V, nominal resistors, ideal enabled switch")
    b.number("Zero-store turn-on","(11.3/51)/(2/51 + 1/100) × 100/3000",
             (11.3/51)/(2/51+.01)/30,"V voice","Deliberate input threshold above silence. Weak attacks can be missed")
    b.number("Startup discharge","6.91 × 1.865 kΩ × 1.1 µF",6.91*1.865*1.1,"ms",
             "0.1% at 350 Ω assumed switch resistance, qualify STOP width separately")
    b.number("Isolated band corners","1/(2π × 100 kΩ × 10 nF)",159.155,"Hz","Other isolated poles 723 and 3386 Hz, buffered middle poles")
    b.number("Fast charge","(350 Ω + 2.55 kΩ ∥ 100 kΩ) × 1 µF",2.8366,"ms","350 Ω assumed switch, continuously enabled, ignore concurrent bleed")
    b.number("Low band injection","3 × (3/5) × 20/51",.70588,"V peak","3 V held peak and 3 V corresponding carrier before overlap or loading")
    if b.v=="B":
        b.number("Hold droop","1.18 nA × 1 s / 95 nF",12.421,"mV","Conditional room leakage only, exclude board contamination")


def slope(b):
    b.block("time","engine","logic","Resolve rising polarity and mode",
            "Use the positive current setting for rising errors", "Schmitt NAND complements and analog selection strobes")
    b.edge("rack","time","5V GND","supply")
    b.edge("path","time","POS"+(" LOCK HOT COLD" if b.v=="A" else ""),"collector logic")
    b.edge("time","path","notPOS"+(" upSelect downSelect pass" if b.v=="A" else ""),"5 V switches")
    b.diff("EDGES","GAIN","ROUND")
    b.scale("positive","EDGES",100,22,ref="+REF")
    b.scale("mid","+REF",22,100)
    b.comparator("POS","positive","mid")
    b.neg("POS")
    for name, cv in [("UP","U-CV"),("DOWN","D-CV")]:
        b.invert(name+"neg",[(name,"R10"),(cv,"R51")],"R10")
        b.diff(name+"bias","-REF",name+"neg")
    if b.v=="A":
        b.gate(b.neg("POS"),b.neg("LOCK"),"upSelect")
        b.gate("upSelect","upSelect","downSelect")
    b.resistor("upIso",1,"UPbias","upSafe",7)
    b.resistor("downIso",1,"DOWNbias","downSafe",7)
    b.mux("upSafe","upSelect" if b.v=="A" else "POS","bias")
    b.mux("downSafe","downSelect" if b.v=="A" else "notPOS","bias")
    b.resistor("park","1M","bias","-REF")
    b.resistor("set",51,"bias","Iabc",16)
    b.amp("steer","GAIN","MOVE")
    b.resistor("atten",100,"steer","plus")
    b.resistor("foot",1,"plus","GND",1)
    b.resistor("balance",1,"minus","GND",1)
    b.job("ota","Iabc, diode and buffers open, plus and minus sense, current to MOVE")
    b.resistor("zeroR",2,"MOVE","state",5)
    b.part("tank","path","laneStore","passive","Slew storage","state to GND",
           limits={"V":50},stress=12)
    b.amp("ROUND","state")
    if b.v=="A":
        # Translate a symmetric window onto the positive comparator supply.
        b.scale("release","DOWNneg",100,2)
        b.diff("upper","mid","release")
        b.diff("lower","upper","mid")
        b.diff("lowLimit","mid","lower")
        b.comparator("HOT","positive","upper")
        b.comparator("COLD","lowLimit","positive")
        b.gate("LOCK",b.neg(b.either("HOT","COLD")),"pass")
        b.mux("EDGES","pass","residual")
        b.resistor("quiet",100,"residual","GND")
        b.amp("raspFeed","residual")
    else:
        b.amp("raspFeed","EDGES")
    if b.v=="B":
        b.resistor("signRaise",10,"VCC","signRef")
        b.resistor("signPull",15,"+REF","signRef",6)
        b.scale("signSense","steer",100,22,ref="+REF")
        b.comparator("SIGN","signSense","signRef")
    b.invert("negMix",[("ROUND","R100"),("RASP","R100")],"R51")
    b.invert("MIX",[("negMix","R51")],"R51")
    if b.v=="A":
        b.number("Release window","5 × 2.2/102.2 × 122/22",.597,"V","Absolute error at maximum DOWN, zero D-CV")
    b.number("Iabc maximum panel","(−5 + 5 + 10) / 52 kΩ",192.308,"µA","Assume Iabc input at −10 V, ignore switch drop")
    b.number("Positive ceiling","192.308 µA × tanh(110/52) / 100 nF",1.868,"V/ms","11.1 V steer, 26 mV thermal voltage")
    b.number("Tracking tail","I × 2.2 kΩ",.411,"V","MOVE reaches target before the storage capacitor")
    b.number("Five volt step","5 / 1.868",2.677,"ms","Linear extrapolation before exponential tail")
    if b.v=="B":
        b.number("SIGN trip","5 + (11.3 − 5) × 1.5/11.5 × 122/22",9.557,"V steer","Threshold before current calibration")
