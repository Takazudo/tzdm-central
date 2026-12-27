"""Independent continuous-time and event paths. Values in parts.py are SI."""
def organ(b,v):
    b.job("reg","Local negative supply for AS3340AD only")
    b.rc("negout","C1u","NEG5 to GND")
    b.job("as","1 RZ, 2 RT, 4 pulse, 5 width, 6/9 sync open, 7 tracking, 8/10 unused outputs, 11 timing, 13 LIN, 14 scale, 15 SUM")
    for key,value,ends,volts in [
        ("rz","R24","pin 1 to RZ adjust",12),("rztrim","T10","RZ adjust to NEG5, strap wiper low",5),
        ("rt","R576","pin 2 to NEG5",10),("scale","R1500","pin 14 to scale adjust",6),
        ("scaletrim","T500","scale adjust to ground, strap wiper low",2),
        ("track","T20","pin 7 to ground, wiper HF",11),("hf","R1M","HF to SUM",12),
        ("ct","C1","pin 11 to GND",12),("lin","R1M","VCC to LIN",12),
        ("base","T10","+REF to GND, wiper ROOT",5.1),("bias","R499k","ROOT to SUM",6),
        ("fixed","R499k","+REF to SUM",6),("pitch","R100","PITCH to SUM",6),
        ("coarse","R100","FREQ to SUM",6),("fine","R1M","TUNE to SUM",6),
        ("pwtop","R100","VCC to pin 5",12),
        ("pwfoot","R20","pin 5 to ground",4),("pwfilter","C100","pin 5 to ground",4)]:
        b.rc(key,value,ends,volts)
    for name in ("SUM","LIN"):
        b.rc(name+"snub","R470",name+" to snubber "+name,2)
        b.rc(name+"cap","C10","snubber "+name+" to ground")
    b.div("internal","pin 4","R24","R24")
    b.rc("normalLimit","R1","internal to EXT normal via INT",6)
    b.run("START" if v=="A" else None)
    # Releasing clear on falling edges gives a half-cycle to settle before count.
    # A single Schmitt input sees the open collector. Isolate the dry switch.
    b.gate("EXT","5V","fall")
    b.gate("fall","5V","countClock")
    b.gate("fall","5V","dryClock")
    b.reg("sync1","5V","fall")
    b.reg("enable","sync1","fall")
    for n,terminal,tap in [(2,"QA","QA"),(3,"QB","QA"),(5,"QC","QB"),(7,"QB AND QC","QC")]:
        key="DIV"+str(n)
        load=b.gate("D7B","D7C") if n==7 else b.neg("D"+str(n)+terminal[-1])
        b.job("binary",f"D{n} CLK=countClock /CLR=enable /LOAD={load} (low at {terminal}), {tap} to {key} gate, unused outputs isolated","time")
    for key,gate in [("DRY","dryClock"),("DIV2","D2A"),("DIV3","D3A"),("DIV5","D5B"),("DIV7","D7C")]:
        b.mux(key,gate,key+" switched")
        b.rc(key+"pull","R51",key+" switched to GND")
        b.rc(key+"dc","C1u",key+" switched to "+key+" AC",10)
        b.rc(key+"load","R100",key+" AC to "+("lowSum" if key in ("DIV5","DIV7") else "mixSum"),10)
    b.amp("deep","GND","lowSum")
    b.rc("deepfb","R51","deep to lowSum",10)
    b.rc("deepcomp","C22p","deep to lowSum",10)
    lower=b.invert("lower",[("deep","R100")])
    if v=="B":
        b.div("depth","CHOP","R100","R100","CV")
        b.gain("span","depth")
        b.mux("span",b.neg("D2A"),"cut")
        b.rc("cutpull","R100","cut to GND",11)
        lower=b.product("chopped","GND","cut","lower","lower")
    b.rc("mixlow","R51",lower+" to mixSum",10)
    b.rc("mixfb","R20","mixSum to MIX",10)
    b.rc("mixcomp","C22p","mixSum to MIX",10)
    b.amp("MIX","GND","mixSum")
    b.amp("LOW",lower)


def sustain(b,name,neg,slow=False):
    # Positive small-signal conductance, symmetric nonlinear loss.
    if slow:
        for n in range(3):
            tap=name+" sustain "+str(n)
            b.rc(name+"pump"+str(n),"R1M",neg+" to "+tap,10)
            neg=tap
    b.rc(name+"start","R1M",neg+" to "+name+" summing node",10)
    b.div(name+"sixth",name,"R100","R20")
    b.part(name+"lim","path","C2500","discrete","Bipolar amplitude sense",
           "1 and 2 "+name+" sixth tap buffer, 3 "+name+" loss")
    b.rc(name+"loss","R51" if slow else "R10",name+" loss to "+name+" summing node",5)


def rotate(b,v):
    b.invert("speed",[("FREQ","R100"),("TUNE","R1M"),("PITCH","R100"),("-REF","R100")],"R20")
    # Integrators give dX/dt = +gY/RC, dY/dt = -gX/RC.
    x,y=("X","Y") if v=="A" else ("SIN","COS")
    for axis,src in [(x,"neg"+y),(y,x)]:
        b.cell(axis,src,"speed",axis+" summing node")
        b.rc(axis+"int","C1",axis+" to "+axis+" summing node, select matched pair",10)
        b.amp(axis,"GND",axis+" summing node")
        sustain(b,axis,b.invert("neg"+axis,[(axis,"R100")]),slow=True)
    if v=="A":
        b.swap("SIN","X","negX","HALF")
        b.swap("COS","Y","negY","HALF")
    b.product("position","DEPTH","MOVE","ANGLE")
    # Limit to the quadrant using comparator-selected endpoints.
    for name,src in (("offset","GND"),("sense","position")):
        b.rc(name+"top","R100","+REF to "+name)
        b.rc(name+"foot","R100",src+" to "+name,10)
    b.comparator("under","offset","sense")
    b.comparator("over","sense","+REF")
    b.swap("floor","position","GND","under")
    b.swap("t","floor","+REF","over")
    b.div("halfSin","SIN","R100","R100")
    b.product("line","COS","t","halfSin","SIN")
    b.product("bow","t","+REF",y2="t")
    b.gain("curve","bow","R51","R10")
    b.product("bulged","line","curve","line")
    b.gain("TURN","bulged")
    if v=="B":
        b.product("PROD","TURN","FOLLOW")


def timed(b,name,trigger,control,r,c):
    # Threshold between 0.71 and 4.29 V. Discharge before reuse.
    for i,src in enumerate(("+REF","GND",control)):
        b.rc(name+"set"+str(i),"R20" if i==2 else "R100",src+" to "+name+" stop level",block="time")
    b.rc(name+"charge",r,name+" Q to "+name+" ramp",block="time")
    b.rc(name+"ramp",c,name+" ramp to GND",block="time")
    b.job("mux",name+" ramp to discharge when not"+name+" high","time")
    b.rc(name+"sink","R15",name+" discharge to GND",block="time")
    b.job("cmp",name+"OK high for + stop level above − ramp","time")
    b.rc(name+"pull","R10","5V to "+name+"OK",block="time")
    # Stretch the terminal clear with a 221. No new window on release.
    b.timer(name+"end",b.neg(name+"OK"),"R10","C1")
    b.reg(name,"5V",trigger,b.both("RUN","not"+name+"end"))
    return name


def field(b,v):
    b.job("noise","Internal digital white stream to anti-alias RC")
    b.part("carrier","path","socket","socket","Socket for installed noise source",
           "Pins 1…8 straight through, verify notch and contacts",installed="pathnoise1")
    b.filter("band","white pin 3","R4","C1")
    b.filter("whiteAC","band","R1M","C100",True)
    b.filter("dark","whiteAC","R10","C10")
    b.gain("colourCV","COLOR","R10","R10")
    b.product("grainFeed","whiteAC","colourCV","dark","dark")
    # Average only the detector stimulus. Keep the audio colour branch bright.
    b.filter("density","whiteAC","R20","C10")
    if v=="A":
        b.rc("whiteFeed","R1","density to WHITE normal",5)
    b.div("peaks","SOURCE" if v=="A" else "density","R100","R100","+REF")
    b.div("amount","SPARKS","R100","R100","S-CV")
    b.div("offset","+REF","R10","R10")
    b.rc("offsetHalf","R1M","+REF to halfBias",6)
    b.invert("negThresh",[("offset","R100"),("+REF","R1M"),("halfBias","R1M")])
    b.rc("amountSeries","R1M","amount to densityScale",6)
    b.invert("threshold",[("negThresh","R100"),("densityScale","R499k")])
    b.rc("peakIn","R10","peaks to event comparator +")
    b.rc("peakHys","R1M","event to event comparator +")
    b.comparator("event","event comparator +","threshold")
    b.div("restLevel","REST","R100","R100","R-CV")
    b.run()
    # D captures eligibility only on actual positive threshold edges.
    b.gate("event","5V","notEvent")
    b.gate("notEvent","5V","fresh")
    b.reg("busy","5V","fresh",b.both("RUN","notrelease"))
    timed(b,"first","busy","WIDTH","R51","C100")
    last="first"
    if v=="B":
        timed(b,"gap","notfirst","PAIR","R100","C100")
        timed(b,"second","notgap","WIDTH","R51","C100")
        last="second"
    timed(b,"quiet","not"+last,"restLevel","R1M","C100")
    b.timer("release","notquiet","R10","C10")
    hit=b.either("first","second") if v=="B" else "first"
    b.gate(hit,hit,"mute")
    b.gate("mute","mute","TICKS")
    gate_vca(b,"grainFeed","mute","GRAIN","R1","C10")


def gate_vca(b,src,mute,out,r,c):
    # Use an analog reference for mute, ground via the lower arm for pass.
    b.mux("+REF",mute,"muteReference")
    b.div("muteV","muteReference","R10","R20")
    b.filter("envelope","muteV",r,c)
    b.cell("gate",src,"envelope","audioSum")
    b.rc("gatefb","R51",out+" to audioSum",12)
    b.rc("gatecomp","C22p",out+" to audioSum",12)
    b.amp(out,"GND","audioSum")


def carrier(b,tag,drive):
    # A transimpedance integrator reverses current polarity.
    for axis,source,invert in [("I","Q",True),("Q","I",False)]:
        name=tag+axis
        b.rc(name+"att","R499k",tag+source+" to "+name+" differential tap",10)
        b.rc(name+"foot","R1",name+" differential tap to GND",.1)
        b.rc(name+"match","R1",name+" reference to GND",.1)
        b.rc(name+"null","T20","−REF to +REF, wiper "+name+" trim",10.1)
        b.rc(name+"inject","R499k",name+" trim to "+name+" reference",6)
        b.rc(name+"bias","R20",drive+" to "+name+" Iabc",20)
        b.rc(name+"range","R100",drive+" to "+name+" Iabc, parallel bias correction",20)
        polarity="+ reference, − tap" if invert else "+ tap, − reference"
        b.job("ota",name+" Iabc, "+polarity+", diodes open, buffer input grounded and output open. Iout to "+name+" summing node")
        b.rc(name+"int","C1",name+" to "+name+" summing node, select four matched",10)
        b.amp(name,"GND",name+" summing node")
        sustain(b,name,b.invert("neg"+name,[(name,"R100")]))


def difference(b,v):
    # The buffered average directly supplies left Iabc. Matched admittances
    # implement the same right sum with one noninverting amplifier.
    b.div("driveLeft","BASE","R100","R100","B-CV")
    for tag,src,r in (("base","driveLeft","R100"),("gap","GAP","R499k"),
                      ("cv","G-CV","R499k"),("trim","TRIM","R1M")):
        b.rc(tag+"weight",r,src+" to right plus",12)
        source="driveRight" if tag=="base" else "GND"
        b.rc(tag+"ratio",r,source+" to right minus",12)
    b.rc("baseLead","C22p","driveLeft to right plus",12)
    b.rc("baseComp","C22p","driveRight to right minus",12)
    b.amp("driveRight","right plus","right minus")
    carrier(b,"left","driveLeft")
    carrier(b,"right","driveRight")
    second="rightI"
    if v=="A":
        b.amp("rightNormal","rightI")
        b.rc("normalLimit","R1","rightNormal to RIGHT normal",6)
        second="ALT"

    # Keep each multiplier bias current and both spill arms off the RC node.
    def isolate(name,source):
        tap=name+"AC"
        b.rc(name+"block","C100",source+" to "+tap,12)
        b.rc(name+"return","R51",tap+" to GND",12)
        return b.amp(name+"Feed",tap)

    left=isolate("left","leftI")
    right=isolate("right",second)
    scaled=b.product("scaled",right,"DRIVE")
    b.product("RAW",left,isolate("scaled",scaled))
    b.filter("pole1","RAW","R20","C10")
    b.filter("pole2","pole1","R20","C10")
    b.filter("pole3","pole2","R20","C10")
    b.div("spill",left,"R100","R100",right)
    b.product("leak","spill","LEAK")
    b.invert("DIFF",[("pole3","R20"),("leak","R100")],"R51")
    if v=="B":
        b.filter("upper","RAW","R4","C10",True)
        b.filter("SUM","upper","R4","C10",True)


def reverse(b,v):
    b.run()
    b.div("mid","+REF","R100","R100")
    b.job("tz","1 triangle, 2/3 bias, 4/5/15/16/20/31 GND, 6/19/24/28/29/30 open, "
          "9…13 zero mix current open, 7 EXPO, 14 TCAP, 17 STOP, 18 forward, 21 LIN, "
          "22 scale, 23 mid, 26 BW, 32 mid. EP electrically isolated, 25 shunted")
    b.rc("mixpark","R10","pin 25 to GND",10)
    for rail in ("VEE","5V"):
        b.rc(rail+"reservoir","Cbulk",rail+" SSI2130 local reservoir to GND",12)
    for name in ("a","b","c","d"):
        b.rc("timing"+name,"C1","TCAP to ground, parallel matched")
    for pin in ("2","3"):
        b.rc("bias"+pin,"R4","pin "+pin+" to GND")
    b.rc("bw","R270","pin 26 to BW tap",2)
    b.rc("bwC","C10","BW tap to ground")
    b.rc("trim","T10","scale adjust to pin 22, wiper strapped to pin 22",2.6)
    b.rc("scalefeed","R51","mid to scale adjust")
    for src,r in (("PITCH","R100"),("TUNE","R1M"),("FREQ","R100")):
        b.rc("expo"+src,r,src+" to EXPO")
    b.rc("lin","R499k","magnitude to LIN",10)
    b.filter("coupled","MOD","R100","C1u",True)
    b.swap("feed","MOD","coupled","AC")
    if v=="A":
        b.product("mod","REV","BAL","feed")
    elif v=="B":
        b.hold("mod","feed",b.both("RUN",b.neg("FREEZE")),lane=True)
    b.div("index","INDEX","R100","R100","I-CV")
    b.product("depth","feed" if v=="Core" else "mod","index")
    b.invert("negative",[("mid","R100"),("BIAS","R499k"),("depth","R51")])
    b.invert("positive",[("negative","R100")])
    b.div("level","positive","R100","R100","+REF")
    b.rc("signSeries","R1","level to sign sense",6)
    b.rc("signHyst","R1M","forward to sign sense")
    b.comparator("directionOC","sign sense","mid")
    b.gate("directionOC","5V","SIGN")
    b.gate("SIGN","5V","forward")
    for polarity in ("positive","negative"):
        b.amp(polarity+"Drive",polarity,"magnitude")
    b.part("steer","path","C2500","discrete","Precision maximum positive leg",
           "1 positiveDrive, 3 magnitude, 2 isolated")
    b.part("steerN","path","C2500","discrete","Precision maximum negative leg",
           "1 negativeDrive, 3 magnitude, 2 isolated")
    b.rc("absLoad","R10","magnitude to GND",10)
    b.div("quarter","mid","R100","R100")
    b.rc("zeroTop","R20","quarter to FULL plus")
    b.rc("zeroFoot","R51","FULL plus to GND")
    b.rc("triRead","R20","triangle to FULL minus")
    b.rc("triFb","R51","FULL to FULL minus",10)
    b.amp("FULL","FULL plus","FULL minus")
    gate_vca(b,"FULL","forward","selected","R1","C100")
    b.product("reverse","selected","BACK")
    b.invert("REV",[("reverse","R10")],"R20")


ENGINES={31:organ,32:rotate,33:field,34:difference,35:reverse}
