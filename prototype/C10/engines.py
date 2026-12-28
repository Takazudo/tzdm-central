"""Continuous-time signal paths and their physical obligations."""


def noise(p):
    p.single("windSource","noise","1 5V, 8 GND, 2/4/5/6 grounded, 3 WHITE, 7 PINK open",
             "Factory program, internal clock, white stream")
    p.part("noiseSeat","socket","socket","Replaceable noise source","Contacts 1…8 to same numbered leads",
           installed="windSource")
    p.rc("dc","100n","WHITE to centred noise")
    p.rc("bias","1M","centred noise to ground")
    p.lp("noiseAC","centred noise","22k","1n")


def blend(p,name,a,b,ra="100k",rb="100k"):
    p.rc(name+"a",ra,a+" to "+name+" junction")
    p.rc(name+"b",rb,b+" to "+name+" junction")
    return p.amp(name,name+" junction")


def mode(p,id,r,ec,loss,drives,*,bore=False,extra=False,brake=False):
    # x' = -w v, v' = w (x - d v + drives). Leaks are additional.
    x,v,h,d=[id+tail for tail in ("X","V","H","D")]
    p.cell(d,v,loss,fb="20k")
    p.inv(h,(x,"51k"),(d,"51k"),*drives,fb="51k")
    for name,src in [(v,h),(x,v)]:
        p.cell(name,src,ec,r,integrate=True,bore=bore)
        if extra:
            p.rc(name+"second",r,src+" to "+name+" Iin, second equal current")
        if brake:
            p.rc(name+"brake","22k",name+" to "+name+" brake leg")
            p.switch(name+" brake leg","BRAKE",name+" virtual earth")


def tune(p,name="pitch",detune="TUNE",spread=False):
    args=[("-REF","51k+10k" if spread else "51k+20k+10k"),("FREQ","100k")]
    if detune:
        args.append((detune,"1M"))
    if spread:
        args.append(("SPREAD","100k+100k"))
    return p.inv(name,*args,fb="10k")


def zone(p,tag,src):
    # Threshold window. Two switches in parallel on the middle path.
    p.cmp(tag+"Low","lowMark",src)
    p.cmp(tag+"High",src,"highMark")
    for side in ("Low","High"):
        p.switch(tag+"Source",tag+side,tag+"Middle")
    if tag=="mallet":
        p.switch(tag+"Source",tag+"High",tag+"Bright")
    for end in (("Middle","Bright") if tag=="mallet" else ("Middle",)):
        p.rc(tag+end+"off","1M",tag+end+" to GND when window opens")


def bar(p,v):
    p.home="excite"
    if v!="A":
        p.call("pulse","excite","strikePulse")
    p.inv("hit",("strikePulse Q","100k"),("EXC","100k"),fb="10k")
    p.tap("lowMark","+REF","20k","10k")
    p.tap("highMark","+REF","10k","20k")
    blend(p,"strikePoint","POS","P-CV","20k","100k")
    p.amp("malletSource","hit")
    zone(p,"mallet","strikePoint")
    p.inv("edge",("-REF","51k"),("HARD","51k"),fb="10k")
    p.inv("topDrive",("hit","100k"),("malletBright","51k"),fb="20k")
    p.home="body"
    p.cell("upperHit","topDrive","edge")
    p.home="excite"
    if v=="A":
        # Clear release with B still high triggers a 221. Hold clear through overlap.
        p.rc("senseR","2k2","STRIKE to sensed",5.3)
        p.rc("senseC","1n","sensed to GND",5.3)
        p.rc("guardR","2k2","LOCK to guard",5.3)
        p.rc("guardC","1n","guard to GND",5.3)
        p.ic("interlock","lock","14 5V, 7 GND. A/B/Y in each slot",
             [dict(slot="1/2/3",function="quiet = NAND(sensed,sensed)"),
              dict(slot="4/5/6",function="LOCK = NAND(quiet,keep)"),
              dict(slot="9/10/8",function="keep = NAND(LOCK,DAMP)"),
              dict(slot="12/13/11",function="rearm = NAND(guard,guard)")],[],["5V"])
        p.ic("damper","C133954",
             "16 5V, 8 GND, 1 low, 2 DAMP, 3 rearm, 13 BRAKE, 4 open. 14 CX and 15 RXCX. 9 low, 10 STRIKE, 11 high, 5 strikePulse Q, 6 CX, 7 RXCX, 12 open",
             [dict(slot="13/1/2/3/14/15",function="DAMP rising only when armed. STRIKE holds clear low through DAMP overlap"),
              dict(slot="5/9/10/11/6/7",function="Non-retriggerable strikePulse Q")],[],["5V"])
        p.rc("strikeR","37k4","5V to damper 7")
        p.rc("strikeC","10n","damper 6 to 7")
        p.rc("brakeR","37k4","5V to damper 15")
        p.rc("brakeC","1u","damper 14 to 15")
    p.home="body"
    tune(p)
    tune(p,"upperPitch",spread=True)
    p.tap("decay","RING","20k","10k")
    for mid,r,src,ec in [("lo","100k","hit","pitch"),("mid","51k","malletMiddle","pitch"),
                         ("hi","22k","upperHit","upperPitch")]:
        mode(p,mid,r,ec,"decay",[(src,"100k")],brake=v=="A")
    mid="midX"
    tops=[("hiX","51k")]
    if v=="B":
        p.amp("listenSource","midX")
        zone(p,"listen","PICK")
        mid="listenMiddle"
        # The upper pickup has its own path, independent of the mid mode.
        p.switch("hiX","listenHigh","nearEnd")
        p.rc("nearBias","1M","nearEnd to ground")
        tops.append(("nearEnd","51k"))
    p.inv("TOP",*tops,fb="100k")
    p.inv("BODY",("loX","22k"),(mid,"22k"),("TOP","51k"),fb="100k")


def line(p,v):
    p.home="excite"
    noise(p)
    p.ic("pluckPulse","C133954",
         "16 5V, 8 GND, 1 low, 2 PLUCK, 3 high, 13 pluckPulse Q, 4 open, 14 CX, 15 RXCX",
         [dict(slot="13/1/2/3/14/15",function="PLUCK rising to pluckPulse Q")],
         [dict(slot="5/9/10/11/6/7",function="9/10/11 low, 5/12 and 6/7 isolated")],["5V"])
    p.rc("pluckTiming","37k4","5V to pluckPulse 15",5.25)
    p.rc("pluckCap","10n","pluckPulse 14 to 15",5.25)
    p.rc("charge","1k","pluckPulse Q to burst diode",5.3)
    p.part("burstDiode","C2500","discrete","Peak detector","1 charge, 3 envelope, 2 open")
    p.rc("memory","100n","envelope to ground")
    p.rc("release","100k","envelope to ground")
    p.inv("width",("-REF","100k"),("BURST","100k+20k"),fb="51k")
    p.cmp("on","envelope","width")
    p.inv("pluck",("noiseAC","100k"),("EXC","100k"),fb="10k")
    p.switch("pluck","on","burst")
    p.rc("quiet","1M","burst to ground")
    p.inv("pickGain",("-REF","51k"),("PICK","51k"),fb="20k")
    p.home="body"
    p.cell("picked","burst","pickGain")
    for leg,r,src in [("floor","10k","+REF"),("zero","20k","GND"),("throw","20k","LENGTH"),("cv","100k","L-CV")]:
        p.rc("sweep"+leg,r,src+" to clock demand")
    p.rc("slew","100n","clock demand to ground")
    p.amp("timeCV","clock demand")
    p.single("timer","osc","1 GND, 2 and 6 ramp, 3 CLK, 4 and 8 5V, 5 timeCV, 7 discharge",
             "Voltage-controlled RC astable")
    p.rc("ra","4k7","5V to discharge",5.3)
    p.rc("rb","4k7","discharge to ramp",5.3)
    p.rc("ct","1n","ramp to ground")
    p.single("clock","driver","1 5V, 3 ground, 7 CLK, 5 and 6 open, 2 CP1, 4 CP2, 8 VGG",
             "Divide external clock and form two phases, verify dead time")
    p.single("delay","bbd","1 GND, 2 CP1, 3 biased audio, 4 VGG, 5 5V, 6 CP2, 7 OUT1, 8 OUT2",
             "Transfer alternating charge packets through 1024 stages")
    p.rc("biasUp","51k","5V to biased audio")
    p.rc("biasDown","51k","biased audio to ground")
    p.rc("blockIn","1u","filteredSend to biased audio")
    for i in ("1","2"):
        p.rc("load"+i,"100k","OUT"+i+" to GND")
        p.rc("mix"+i,"10k","OUT"+i+" to read node")
    p.rc("reject","10n","read node to GND")
    p.rc("blockOut","1u","read node to return AC")
    p.rc("baseline","100k","return AC to GND")
    p.lp("return","return AC","51k","1n")
    p.inv("RAW",("return","10k"))
    p.lp("dark","return","100k","10n")
    p.inv("treble",("-REF","51k"),("BRIGHT","51k"),fb="10k")
    p.cell("brightTap","return","treble")
    p.inv("darkNeg",("dark","51k"),fb="51k")
    p.inv("colour",("darkNeg","51k"),("brightTap","51k"),fb="20k")
    p.tap("lossEC","LOSS","20k","10k")
    p.cell("feedback","colour","lossEC")
    send="feedback"
    if v=="A":
        p.inv("reverse",("feedback","51k"),fb="51k")
        p.cmp("straight","CREF","INVERT")
        p.switch("feedback","straight","normalLeg")
        p.switch("reverse","INVERT","flipLeg")
        p.inv("phaseMix",("normalLeg","51k"),("flipLeg","51k"),fb="51k")
        send=p.inv("select",("phaseMix","51k"),fb="51k")
    if v=="B":
        p.amp("touchLogic","TOUCH")
        p.tap("touchEC","touchLogic","10k","10k")
        p.cell("touched","feedback","touchEC")
        send=p.inv("restore",("touched","51k"),fb="51k")
    p.inv("send",("picked","20k"),(send,"20k"),fb="10k")
    p.lp("aa1","send","51k","1n")
    p.lp("filteredSend","aa1","51k","1n")
    p.inv("STRING",("colour","10k"))


def bridge(p,v):
    p.home="excite"
    p.call("pulse","excite","hitPulse")
    p.inv("attackA",("hitPulse Q","100k"),("A-IN","100k"),fb="10k")
    p.inv("attackB",("B-IN","100k"),fb="10k")
    p.home="body"
    tune(p,"pitchA",None)
    tune(p,"pitchB","DETUNE")
    blend(p,"link","BRIDGE","LINK","20k","100k")
    p.tap("contact","+REF","100k","1k")
    p.cmp("linked","link","contact")
    p.inv("minusB",("bridgeBX","51k"),fb="51k")
    p.inv("BA",("bridgeAX","51k"),("minusB","51k"),fb="51k")
    p.inv("AB",("BA","51k"),fb="51k")
    if v=="A":
        p.inv("opposite",("WEIGHT","51k"),fb="51k")
    if v=="B":
        p.cmp("down","CREF","LIFT")
    for side in "AB":
        w=[] if v!="A" else [(("WEIGHT" if side=="A" else "opposite"),"100k+100k+100k+100k+100k")]
        p.inv("stiff"+side,("-REF","51k+20k"),("link","100k"),*w,fb="20k")
        p.switch("BA" if side=="A" else "AB","linked","join"+side)
        src="join"+side
        if v=="B":
            p.switch(src,"down","link"+side)
            src="link"+side
        p.cell("force"+side,src,"stiff"+side,fb="10k")
        p.tap("tail"+side,"TAIL"+side,"20k","10k")
        mode(p,"bridge"+side,"51k","pitch"+side,"tail"+side,
             [("attack"+side,"100k"),("force"+side,"51k")])
        p.inv(side,("bridge"+side+"X","20k"))
    p.inv("MIX",("A","100k"),("B","100k"),fb="51k")


def bow(p,v):
    p.home="excite"
    blend(p,"speed","SPEED","S-CV","20k","100k")
    blend(p,"pressure","PRESS","P-CV","20k","100k")
    p.inv("negative",("speed","100k"),fb="20k")
    src="negative"
    if v=="A":
        p.inv("positive",("negative","51k"),fb="51k")
        p.cmp("forward","CREF","REV")
        p.switch("positive","REV","back")
        p.switch("negative","forward","forth")
        inputs=[("back","51k"),("forth","51k")]
    else:
        inputs=[(src,"51k")]
    if v=="B":
        noise(p)
        p.inv("roughEC",("-REF","51k"),("ROSIN","51k"),fb="20k")
        p.cell("rough","noiseAC","roughEC")
        inputs.append(("rough","1M"))
    p.inv("relative",("bowV","51k"),*inputs,fb="51k",precision=True)
    p.inv("SLIP",("relative","20k"))
    p.rc("base","4k7","relative to base1")
    p.rc("divide","1k","base1 to GND",1)
    p.rc("match","1k","base2 to ground",1)
    p.rc("tail","22k","common emitters to VEE",14)
    for i in ("1","2"):
        p.rc("collector"+i,"10k","VCC to C"+i)
        p.amp("buffer"+i,"C"+i)
    p.part("pair","pair","discrete","Matched current steering",
           "1/4 common emitters, 2 base1, 5 base2, 6 C1, 3 C2")
    blend(p,"half","buffer2","GND")
    p.rc("diff","100k","buffer1 to difference minus")
    p.rc("diffFB","100k","grip to difference minus")
    p.amp("grip","half","difference minus",True)
    p.rc("clip","10k","relative to sliding node")
    p.part("friction","C2500","discrete","Limit sliding subtraction","1 and 2 ground, 3 sliding node")
    p.amp("sliding","sliding node")
    p.inv("shape",("grip","100k"),fb="10k")
    p.inv("force",("shape","51k"),("sliding","100k"),fb="51k")
    p.inv("ec",("-REF","51k"),("pressure","51k"),fb="20k")
    p.home="body"
    p.cell("pull","force","ec")
    p.inv("traction",("pull","51k"),fb="51k")
    p.home="body"
    tune(p)
    p.inv("loss",("-REF","51k"),("LOSS","51k"),fb="20k")
    mode(p,"bow","51k","pitch","loss",[("traction","51k"),("EXC","1M")])
    p.inv("BODY",("bowX","20k"))


def pipe(p,v):
    p.home="excite"
    noise(p)
    blend(p,"air","AIR","BREATH")
    blend(p,"vent","VENT","V-CV")
    p.inv("airEC",("-REF","51k"),("air","51k"),fb="20k")
    p.inv("hissEC",("-REF","51k"),("HISS","51k"),fb="10k")
    p.lp("breathy","noiseAC","100k","10n")
    p.cell("hiss","noiseAC","hissEC")
    p.inv("jet",("breathy","100k"),("hiss","100k"),fb="22k")
    p.cell("wind","jet","airEC")
    p.tap("minimum","+REF","100k","1k")
    p.cmp("breathing","air","minimum")
    p.switch("wind","breathing","openAir")
    src="openAir"
    if v=="B":
        p.cmp("unblocked","CREF","TONGUE")
        p.switch(src,"unblocked","gated")
        src="gated"
    p.inv("WIND",(src,"20k"))
    p.rc("hyst","1M","high to register sense")
    p.rc("sense","100k","air to register sense")
    blend(p,"set","vent","+REF","51k","100k")
    p.tap("breakpoint","set","10k","20k")
    p.cmp("high","register sense","breakpoint")
    p.cmp("low","CREF","high")
    p.home="body"
    p.amp("highDrive","high")
    p.amp("lowDrive","low")
    tune(p)
    for tag,enable,opposite in [("base","low","high"),("over","high","low")]:
        p.switch("WIND",enable,tag+"Jet")
        p.inv(tag+"Tail",("-REF","51k"),(opposite+"Drive","51k"),fb="10k")
        mode(p,tag,"100k","pitch",tag+"Tail",[(tag+"Jet","1M")],
             extra=tag=="over",bore=v=="A" and tag=="over")
    p.inv("PIPE",("baseX","20k"),("overX","20k"))


ENGINES={46:bar,47:line,48:bridge,49:bow,50:pipe}
