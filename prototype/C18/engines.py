"""One functional circuit per gesture. All signal names refer to pre-limit nodes."""
from math import pi, log, exp


def ghost(b):
    a,follow = b.v=="A", b.v=="B"
    b.cross("hands","path","audio and buffered control",["IN","KEY","level","FLOOR","ROOF","SOFT"]+(["FOLLOW"] if follow else []))
    b.cross("path","hands","rectified",["magnitude"])
    b.cross("path","send","audio",["PASS"])
    b.cross("time","send","gate",["MASK"])
    b.edge("path","time","ABOVE BELOW VALID","5 V collector")
    b.edge("time","path","MASK","gate")
    b.absolute("magnitude","KEY")
    b.low("HOLD","magnitude","level",10,"C1u")
    b.comparison_supply()
    x = "level"
    if follow:
        b.scale("shift","FOLLOW",100,20)
        x = b.diff("shifted","level","shift")
        b.number("Parallel motion","3 × 20 / 120",.5,"V","3 V FOLLOW. Example [0.8,2.2] becomes [1.3,2.7], no endpoint clamp")
    b.compare("ABOVE",x,"FLOOR")
    b.compare("BELOW","ROOF",x)
    b.diff("gap","ROOF","FLOOR")
    b.scale("minimum","+REF",100,2)
    # Halve the signed gap to keep the common mode positive at reverse extremes.
    b.scale("halfGap","gap",51,51)
    b.compare("VALID","halfGap","minimum")
    inside = b.both("ABOVE","BELOW")
    b.gate(b.neg(inside),"5V","INSIDE")
    chosen = "INSIDE"
    if a:
        b.gate("INSIDE","5V","OUTSIDE")
        b.cross("time","hands","mode alternatives",["INSIDE","OUTSIDE"])
        b.cross("hands","time","buffered choice",["choice"])
        chosen = "choice"
        b.number("Outside high","4.5 × 1000 / 1001.5",4.5*1000/1001.5,"V","Conservative 4.5 V drive, no valid state during bounce")
    b.gate(b.gate(chosen,b.both("VALID","RUN")),"5V","MASK")
    # Recreate a precision five volt command. The HC output is not the reference.
    b.resistor("admit",4,"+REF","passFeed")
    b.mux("passFeed","MASK","target")
    b.resistor("mute",4,"GND","muteFeed")
    b.mux("muteFeed",b.neg("MASK"),"target")
    b.edge("time","path","notMASK","gate")
    b.amp("targetDrive","target")
    for n,r in [("quick",1),("rounded",22)]:
        b.resistor(n+"r",r,"targetDrive",n+"cap",6,"hands")
        b.rc(n+"c","C1u",n+"cap to GND",6,"hands")
        b.amp(n,n+"cap",block="hands")
    b.cross("path","hands","gain target",["targetDrive"])
    b.diff("close","+REF","SOFT")
    b.scale("atten","close",51,51)
    b.line("PASS","atten")
    b.number("Admitted plateau","2 V × 10^(−0/20) × 100/101.5",2*100/101.5,"V peak","Inside 0.8…2.2 V at 1.5 V detector, complement rejects this point" if a else "Settled detector 1.5 V between 0.8 and 2.2 V, FOLLOW absent")
    b.number("Closed attenuation","5 / (2 × 0.033)",5/.066,"dB nominal","Settled zero command, ignore feedthrough. About 0.49 mV for 3 V in")
    b.number("Width guard","2 × (5 × 2.2/102.2 + 0.01175)",2*(11/102.2+.01175),"V","Nominal reopen. Close near 0.192 V before the ordering can reverse")


def share(b):
    b.cross("hands","path","buffered audio or contour",["IN","SENSE","immediate","average","BIAS"])
    b.cross("path","hands","absolute audio and split",["rect","extracted","remainder"])
    b.absolute("rect","SENSE")
    b.low("FAST","rect","immediate",1,"C10")
    b.low("SLOW","rect","average",20,"C100")
    d = b.diff("attack","immediate","average")
    if b.v=="A":
        b.negative("release","attack")
        b.cross("path","hands","difference polarity",["attack","release"])
        b.cross("hands","path","selected sign",["difference"])
        d="difference"
        b.number("Release detail","2 × (exp(−1/7) − exp(−1/0.51))",2*(exp(-1/7)-exp(-1/.51)),"V","1 ms after dropping a 2 V plateau with REL selected, before contact loss")
    b.scale("offset","BIAS",100,10)
    b.negative("minusBias","offset")
    b.diff("biased",d,"minusBias")
    b.maximum("edge","biased","GND")
    # Terminate the reference output independently of the servo's ability to follow.
    # Positive cell input makes the TIA return negative, opposing edgeDrive.
    b.cell("reference","+REF","vc","refNull")
    b.amp("refSense","GND","refNull")
    b.resistor("refFeedback",10,"refSense","refNull")
    for n in "123":
        b.rc("refPole"+n,"C22p","refSense to refNull",12)
    b.resistor("refReturn",10,"refSense","servoNull")
    b.resistor("edgeDrive",10,"edge","servoNull",6)
    b.resistor("dead","1M","-REF","servoNull")
    b.amp("drive","GND","servoNull")
    b.rc("servoC","C1","drive to servoNull",12)
    b.resistor("bleed","1M","drive","servoNull")
    # First half returns surplus to the op amp, second half drives both VC pins.
    b.diode("steer","servoNull","drive","push")
    b.resistor("feed",4,"push","vc")
    b.line("extracted","vc")
    b.diff("remainder","IN","extracted")
    b.amp("TIP","EDGE",block="hands")
    b.amp("REST","BODY",block="hands")
    for n in ("EDGE","BODY"):
        b.resistor(n+"average",51,n,"mix",7,"hands")
    b.resistor("twice",51,"SUM","sumHalf",7,"hands")
    b.resistor("half",51,"sumHalf","GND",7,"hands")
    b.amp("SUM","mix","sumHalf","hands")
    if b.v=="B":
        b.comparison_supply()
        b.cross("hands","path","threshold",["THR"])
        b.resistor("thresholdTop",51,"THR","threshold")
        b.resistor("thresholdBottom",10,"GND","threshold")
        b.resistor("thresholdFloor", "1M","+REF","threshold")
        b.amp("trip","threshold")
        b.compare("HIT","edge","trip")
        b.cross("path","send","5 V gate",["HIT"])
        b.number("HIT midpoint","(2.5/51+5/1000)/(1/51+1/10+1/1000)",(2.5/51+.005)/(1/51+.1+.001),"V","Before ±11.75 mV hysteresis, independent of EDGE")
    b.number("Reference termination","−5 × 10/51", -50/51,"V","Independent 10 kΩ transimpedance at nominal unity. The 66 pF feedback pole has τ = 0.66 µs")
    b.number("Peak select","10 × (5/51 + 5/1000 − 0.60/1000)",10*(5/51+.005-.0006),"V",
             "Nominal unity onset at +0.60 V drive, 0.60 V model. A 2 V step reaches 1.452 V in 1 ms")
    b.number("Overload return","1.45226 × 100 − 5000/51 − 5 − 0.6",145.226-5000/51-5-.6,"µA",
             "At −0.6 V drive the first diode returns surplus from servoNull into drive, away from refNull")
    b.number("Half split","(0.54/10 − 5/1000 + 0.975/1000) × 51/5",(.049+.000975)*51/5,"ratio",
             "Approximate settled drive 0.975 V including the bleed. 2 V in gives 1.019 V TIP and 0.981 V REST")
    b.number("Cable phase error","100 × x / √(1+x²), x = 2π × 5 kHz × (1.5 kΩ ∥ 100 kΩ) × 1 nF",
             100*(x:=2*pi*5000*1500e-9/1.015)/(1+x*x)**.5,"%","Residual with DC correction only. Divide each measured complex spectrum by its own H(f)")
    b.number("Reconstruction","3 × (1 − 100/101.5)",3*(1-100/101.5),"V peak","DC example only. Internal sum is IN. See the frequency-dependent test below")
    b.number("Timing separation","20 × .99 × .09 − (1.001+120) × .0105",20*.99*.09-121.001*.0105,"ms","Assume 90 nF effective or more, ±20% pot and 5% FAST cap. Recheck bias")


def tide(b):
    if b.v=="B":
        b.high("LOWCUT","KEY","filtered","C100")
        b.number("Bass rejection","50 / sqrt(50²+338.63²)",50/(50**2+338.63**2)**.5,"ratio","50 Hz sine with LOWCUT fully up. Audio bypasses this filter")
    src = "filtered" if b.v=="B" else "KEY"
    b.cross("hands","path","audio and reference",["IN",src,"THRESH","SQUASH"])
    b.cross("path","hands","excess and compressed signal",["excess","reduced"])
    b.absolute("peak",src)
    b.diff("over","peak","THRESH")
    b.maximum("excess","over","GND")
    b.decay("FAST","excess",1,10,1)
    b.decay("SLOW","excess",51,100,3,b.v=="A")
    if b.v=="B":
        b.maximum("rawWinner","FAST","MEMORY","hands")
        # Bound the common feed, leaving the stores free to follow a filtered step.
        b.resistor("capUpper",51,"+REF","capJoin",6,"hands")
        b.resistor("capSeries",20,"capJoin","capTap",6,"hands")
        b.resistor("capFoot",100,"capTap","GND",6,"hands")
        b.amp("ceiling","capTap",block="hands")
        b.minimum_front("winner","rawWinner","ceiling")
        b.number("Reduction ceiling","5 × 100/(51+20+100)",500/171,"V",
                 "SQUASH full. FAST can reach 3.078 V on the −2 to +2 V ramp. Limit before both LOSS and gain")
        b.number("Upper reference corner","5.01 × 100.1/(50.949+19.8+100.1)",5.01*100.1/170.849,"V",
                 "Assume +REF ≤5.01 V. Allow 50 mV total downstream error including overshoot. Reject any excursion above 3 V")
        b.number("Maximum nominal reduction","500/171 × 22/122 / 0.033",500/171*22/122/.033,"dB",
                 "0.527 V nominal cell command. A peak above the ceiling may extend the plateau without increasing its depth")
    else:
        b.maximum("winner","FAST","MEMORY","hands")
    b.scale("command","SQUASH",100,22)
    b.line("reduced","command")
    b.amp("LOSS","SQUASH",block="hands")
    b.resistor("makeF",51,"OUT","makehalf",7,"hands")
    b.resistor("makeG",51,"makehalf","GND",7,"hands")
    b.amp("OUT","MAKE","makehalf","hands")
    if b.v=="A":
        b.number("Clear residual","3 exp(−30/(1.3 × 3.6))",3*exp(-30/(1.3*3.6)),"V","30 ms high, ≤300 Ω switch, 3.6 µF. FAST remains live")
    for n,r,charge,cap in [("FAST",60,1,1),("SLOW",150,51,3)]:
        up=cap*r*charge/(r+charge)
        end=2*r/(r+charge)*(1-exp(-10/up))
        memory=exp(-10/up-40/(cap*r))
        b.number(n+" single","2R/(R+Rc) × (1−exp(−10/τup))",end,"V","2 V excess for 10 ms, both time knobs midway. τup = "+str(round(up,3))+" ms")
        b.number(n+" burst","single × (1−q^12)/(1−q)",end*(1-memory**12)/(1-memory),"V","12 hits with 40 ms gaps. q = exp(−10/τup−40/τdown), τdown = "+str(r*cap)+" ms")
    b.number("Tail separation","0.68057 exp(−250/450) − 0.12516 exp(−250/450)",(.68057-.12516)*exp(-250/450),"V","MEMORY and SQUASH full. FAST falls to 30.5 mV so SLOW wins both at 250 ms")
    b.number("Gain loss","2 × 22 / 122 / 0.033",44/122/.033,"dB nominal","2 V LOSS, unity MAKE. 2 V audio becomes 0.56 V before cable")


def balance(b):
    a,hold = b.v=="A", b.v=="B"
    b.comparison_supply()
    b.high("SPLIT","IN","treble","C10")
    b.cross("hands","path","audio and weighted control",["IN","treble","SENSE","SMOOTH","TILT"])
    b.diff("bass","IN","treble")
    bands=[("HIGH","treble"),("LOW","bass")]
    if a:
        b.high("CENTRE","IN","midHP","C10")
        b.rc("midPassR","R4","midHP to bandRC",6,"hands")
        b.rc("midPassC","C10","bandRC to GND",6,"hands")
        b.amp("middle","bandRC",block="hands")
        b.cross("hands","path","middle audio",["middle"])
        bands.append(("MID","middle"))
        b.number("Mid peak","sqrt(3386 × 152)",(3386*152)**.5,"Hz","CENTRE at bottom. Upper pole fixed, bandwidth narrows as lower pole rises")
    b.scale("third","+REF",20,10)
    b.scale("twoThird","+REF",10,20)
    b.compare("SHORT","third","SMOOTH")
    b.compare("MED","twoThird","SMOOTH")
    if hold:
        b.cross("hands","time","5 V level",["LATCH"])
        b.gate("LATCH","RUN","TRACK")
        b.edge("time","path","TRACK","switch enable")
        b.number("Hold drift","1 nA × 0.5 s / 95 nF",.5/95*1000,"mV","1 nA aggregate leakage assumption, both switches off for half a second")
    for n,x in bands:
        rect=b.absolute(n+"abs",x)
        b.resistor(n+"base","1M",rect,n+"store",6)
        for mode,r in [("MED",100),("SHORT",10)]:
            b.resistor(n+mode,r,rect,n+mode+"arm",6)
            b.mux(n+mode+"arm",mode,n+"store")
        b.rc(n+"C","C100",n+"store to GND",6)
        if hold:
            b.amp(n+"live",n+"store")
            b.resistor(n+"sample",1,n+"live",n+"sampleIn",6)
            b.mux(n+"sampleIn","TRACK",n+"hold")
            b.part(n+"holdC","path","laneStore","passive","Simultaneous level sample",n+"hold to ground",limits={"V":50},stress=6)
        b.amp(n,n+("hold" if hold else "store"))
    b.cross("path","send","level",[n for n,x in bands])
    b.negative("negativeLow","LOW")
    b.cross("path","hands","signed comparison endpoints",["HIGH","negativeLow"])
    b.maximum("louder","HIGH","LOW")
    b.diff("unsense","+REF","SENSE")
    b.resistor("sensitivity",100,"unsense","veto")
    b.resistor("silence",22,"GND","veto")
    b.resistor("floor","1M","+REF","veto")
    b.amp("minimum","veto")
    b.compare("AUDIBLE","louder","minimum")
    b.compare("BRIGHT","TILT","GND")
    b.edge("path","time","BRIGHT AUDIBLE","5 V collectors")
    b.gate(b.gate(b.both("BRIGHT","AUDIBLE"),"RUN"),"5V","WIN")
    b.cross("time","send","gate",["WIN"])
    b.number("Crossover","1 / (2π × 54700 × 10 nF)",1/(2*pi*54700e-8),"Hz","Mid travel, low = input − high. At equality each mean is 0.450 V per peak volt")
    b.number("Rising bias","2 × 4.7/1000 × 2.5",.0235,"V","At electrical centre HIGH must beat LOW by about 23.5 mV. Mechanical click may differ")
    b.number("Veto minimum","5 / (1+1000/22+1000/100)",5/(1+1000/22+10),"V","Max sensitivity. Held pair also feeds both comparators")


def cycle(b):
    b.high("LOWCUT","IN","ac","C100")
    b.comparison_supply()
    b.cross("hands","path","filtered audio and thresholds",["ac","FLOOR","HYST","BLANK"]+(["LOCK"] if b.v=="A" else []))
    b.absolute("rect","ac")
    b.resistor("activity",100,"rect","mean")
    b.rc("activityC","C100","mean to GND",6)
    b.amp("level","mean")
    b.resistor("levelTop",100,"FLOOR","floorTap")
    b.resistor("levelFoot",22,"GND","floorTap")
    b.resistor("levelBias","1M","+REF","floorTap")
    b.amp("floor","floorTap")
    b.compare("LOUD","level","floor")
    b.compare("CROSS","ac","GND",False)
    b.resistor("regen",100,"HYST","CROSSP")
    b.resistor("balance",100,"GND","CROSSM")
    b.resistor("feedbackFloor","1M","raw","CROSSP")
    b.resistor("feedbackMid","1M","half","CROSSM")
    b.amp("raw","CROSS")
    b.diff("feedback","raw","half")
    b.cross("path","hands","bipolar feedback",["feedback"])
    b.edge("path","time","LOUD CROSS BUSY","5 V collectors")
    b.edge("time","path","DUMP","5 V timing")
    b.gate(b.gate("RUN","LOUD"),"5V","ACTIVE")
    b.gate(b.neg("CROSS"),"5V","positive")
    event="positive"
    if b.v=="B":
        b.gate("positive","5V","negative")
        b.cross("time","hands","selectable edge",["positive","negative"])
        b.cross("hands","time","selected phase",["direction"])
        event=b.gate(b.neg("direction"),"5V","selected")
        b.number("Phase displacement","0.5 / 200",2.5,"ms","200 Hz symmetric input, equal excursions and steady direction")
    # Sample first. A delayed copy can only strobe the saved class while the raw event persists.
    valid=b.reg("seen","ACTIVE",event)
    busy=b.reg("occupied","BUSY",event)
    wait=b.delay(event,"strobe")
    strobe=b.both(b.both(event,wait),valid)
    b.timer("CLEAN",b.both(strobe,b.neg(busy)))
    b.timer("EXTRA",b.both(strobe,busy),"R10","C10")
    b.cross("time","send","5 V pulses and gate",["CLEAN","EXTRA","ACTIVE"])
    b.gate("notCLEAN","RUN","DUMP")
    b.resistor("charge","1M","+REF","ramp",6)
    b.rc("timebase","C10","ramp to GND",6)
    b.resistor("discharge",1,"GND","dumpSource",6)
    b.mux("dumpSource","DUMP","ramp")
    b.amp("rampV","ramp")
    for name,src,r in [("hand","BLANK",51),("base","+REF",100),("foot","GND",51)]:
        b.resistor(name+"Blank",r,src,"reference",7)
    lock=b.v=="A"
    if lock:
        b.resistor("bend",100,"LOCK","reference",8)
    b.amp("period","reference")
    b.compare("BUSY","period","rampV")
    for pos in (0,5):
        cv=(pos/51+.05+((-.02 if pos==0 else .02) if lock else 0))/(2/51+.01+(.01 if lock else 0))
        b.number("Blank "+str(pos)+" V","0.7 × 37.4 × .01 − 10 ln(1 − Vtrip/5)",.2618-10*log(1-cv/5),"ms",
                 f"Vtrip {cv:.3f} V"+(", including aligned ±2 V LOCK" if lock else "")+". Ignore decision delay and small hysteresis")
    b.number("Initial charge floor","5 × 1.3/1001.3",6500/1001.3,"mV","Ramp continues to receive up to 5 µA during dump. Add the transient residue below")
    b.number("Discharge residue","5e6 exp(−200/13.65)",5e6*exp(-200/13.65),"µV","At least 200 µs CLEAN, 1.30 kΩ and 10.5 nF")
    b.number("Trigger example","0.7 × 10 kΩ × 10 nF",70,"µs","EXTRA width. A 500 µs second arrival during a 5 ms blank leaves the ramp running")
