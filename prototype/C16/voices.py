"""Strike timing, mode equations, control paths and independent feature changes."""
from math import pi, exp, log


def mode(b, start, drive, tune, loss, r):
    """Two signed integrators. Charge X from the strike, sense Y in quadrature."""
    b.fast.update(("X","Y","minusY"))
    b.invert("minusY",[("Y","R51")],"R51")
    for name,src in (("X","minusY"),("Y","X")):
        b.cell(name+"rotate",src,tune,name+"sum",r)
        b.cell(name+"loss",name,loss,name+"sum","R100")
        b.amp(name,"GND",name+"sum")
        b.part(name+"cap","path","laneStore","passive","Mode integrator",name+" to "+name+"sum",
               limits={"V":50},stress=12)
        b.rc(name+"leak","R1M",name+" to "+name+"sum",12)
        b.rc(name+"brake","R15",name+" to "+name+"brakeTap",12)
        b.mux(name+"brakeTap",start,name+"sum")
    b.rc("impulse","R20",drive+" to Xsum",12)
    b.filter("body","Y","R100","C100",True)


def strike(b,name,request,clear="RUN",r="R100",c="C10"):
    b.job("time",name+" on "+request+" rising at B, A low, /CLR "+clear+", complement not"+name,"time")
    b.rc(name+"R",r,name+" RXCX to 5V",block="time")
    b.rc(name+"C",c,name+" CX to RXCX",block="time")
    b.inv[name],b.inv["not"+name]="not"+name,name
    return name


def heel(b):
    # Capture the release request on its edge. A contact change is never a clock.
    b.timer("heel","GATE","R100","C100")
    # Register the dual-output timer before asking for its physical /Q.
    releaseReady=b.both("RUN",b.neg("heel"))
    strike(b,"reply","request",releaseReady,"R22","C100")
    b.reg("armed","5V","GATE",b.both("RUN",b.neg("reply")))
    b.reg("enabled","LIFTOn","GATE")
    event="TOE" if b.v=="A" else b.neg("GATE")
    b.reg("request",b.both("armed","enabled"),event,releaseReady)
    # Re-arm the request FF on the next strike. One reply per GATE.
    b.reg("secondary","5V","reply",releaseReady)
    b.reg("stopped","5V","full",releaseReady)
    b.ramp("age",b.either("STOP","heel"),["R1M","R1M"],"+REF","full","C1u")
    b.store("stored","age","reply","precision")
    # Summing amplifier: 0.47 − 0.047(BASE + excursion).
    b.gate_signal("excursion","SPAN","secondary")
    b.invert("tune",[("-REF","R100"),("-REF","R100"),("BASE","R100"),("excursion","R100")],"R4")
    b.div("fallCV","FALL","R100","R20")
    if b.v=="B":
        b.gate_signal("brake","DAMP","secondary")
        b.div("dampCV","brake","R100","R4")
        b.diff("damping","fallCV","dampCV")
    b.timer("down",b.neg("heel"))
    b.timer("upRaw",b.neg("reply"))
    inhibit=b.gate("upRaw","secondary")
    b.gate(inhibit,inhibit,"UP")
    # Block spurious falling edges until a qualified pulse has finished.
    first=b.both("down",b.neg("secondary"))
    second="UP"
    b.gate_signal("main","THUMP",first)
    b.gate_signal("accent","ACC",first)
    b.gate_signal("soft","THUMP",second)
    b.invert("force",[("main","R51"),("soft","R100"),("accent","R100")],"R51")
    mode(b,b.either("STOP",b.either("heel","reply")),"force","tune","damping" if b.v=="B" else "fallCV","R10")
    b.noise()
    b.filter("tickNoise","white","R10","C10",True)
    b.diff("clickCV","+REF","CLICK","R100","R51")
    b.cell("edge","tickNoise","clickCV","edgedsum")
    b.tia("edged")
    b.gate_signal("knock","edged",first)
    b.gate_signal("tap","edged",second)
    b.invert("DRUM",[("body","R20"),("knock","R51"),("tap","R100")],"R51")
    t=.5 if b.v=="Core" else .8 if b.v=="A" else .35
    age=min(5,.00225+5*(t-.007))
    b.number("Stored age",f"min(5,.00225 + 5 × ({t} − .007))",age,"V","Nominal 5 µA and 1 µF at the sample edge. Allow 1.54 ms acquisition")
    b.number("Reply frequency",f"159.155 × 10^(−(.47 − .047 × (2.5 + .982 × {age}))/ .66)",
             1/(2*pi*.001)*10**(-(.47-.047*(2.5+.982*age))/.66),"Hz","BASE halfway, SPAN full, 350 Ω on resistance estimate")
    d=5/6-(.982*5*4.7/104.7 if b.v=="B" else 0)
    b.number("Decay time",f"100 / (1 + 10 × 10^(−{d:.5f}/.66))",100/(1+10*10**(-d/.66)),"ms",
             ("FALL and DAMP full during the reply." if "sDAMP" in b.ids else "FALL full.")+
             " 1 MΩ leakage parallel to variable conductance")
    b.number("Age reset residue","2.25 + (5000 − 2.25) exp(−7/.45)",2.25+(5000-2.25)*exp(-7/.45),"mV",
             "Three separate 1 kΩ + 350 Ω dump paths. Includes the 5 µA bias during reset")
    b.number("Worst previous-note contribution","5250 exp(−6/((1.001+.5) × 1.1/3))",
             5250*exp(-6/((1.001+.5)*1.1/3)),"mV","Conditional bounds of 6 ms minimum, 1.1 µF maximum, 500 Ω per switch. Verify over temperature")
    b.number("Discharge branch peak","5.25/.999",5.25/.999,"mA","Zero switch resistance bound per branch. Local capacitor impulse, separate from continuous rack estimate")


def wire(b):
    b.timer("kick","HIT","R22","C100")
    b.timer("push",b.neg("kick"),"R100","C10")
    b.div("energy","ACC","R100","R100","+REF")
    b.gate_signal("force","energy","push")
    b.store("pitchKick","+REF","kick","precision","R100")
    b.gate_signal("bend","pitchKick","BENDOn")
    b.invert("pitch",[("-REF","R51"),("TUNE","R100"),("bend","R100")],"R4")
    b.div("decay","RING","R100","R20")
    mode(b,b.either("STOP","kick"),"force","pitch","decay","R4")
    b.gain("SHELL","body")
    # Precision positive half wave, standby feedback keeps the amplifier out of saturation.
    src="SKIN" if b.v=="A" else "SHELL"
    b.fast.add("rectifier")
    b.amp("rectifier",src,"sense")
    b.part("steer","path","C2500","discrete","Standby and pass diodes","1 sense, 3 rectifier output, 2 crest")
    b.rc("senseR","R22","crest to sense",12)
    b.rc("rectifierC","C22p","rectifier to sense",12)
    b.rc("loadR","R22","crest to GND",12)
    b.div("wireFloor","WIRE","R100","R100")
    b.div("wireTrip","wireFloor","R51","R1M","+REF")
    # Buffer the signed standby lobe, translate both comparator pins and feed back only after isolation.
    b.amp("detected","crest")
    for node,src in (("wirePlus","detected"),("wireMinus","wireTrip")):
        b.rc(node+"Signal","R100",src+" to "+node,20)
        for j in (1,2):
            b.rc(node+"Bias"+str(j),"R51","+REF to "+node,6)
    b.comparator("above","wirePlus","wireMinus")
    b.rc("hystA","R1M","above to wireFeedback",6)
    b.rc("hystB","R1M","wireFeedback to wirePlus",6)
    b.timer("burst","above","R100","C10")
    b.noise()
    b.filter("bright","white","R10","C10",True)
    b.filter("dark","bright","R51","C1")
    terms=[]
    for name,release,level in [("wire","R51","wireSound")]+([("rasp","R1M","slowWire")] if b.v=="B" else []):
        b.store(name+"env","SNAP","burst","precision",release)
        b.diff(name+"VC","+REF",name+"env","R100","R51")
        b.cell(name+"noise","HIGH",name+"VC",level+"sum")
        b.tia(level)
        terms.append((level if name=="wire" else "RASP","R51" if name=="wire" else "R100"))
    b.invert("SNARE",terms,"R51")
    b.number("Settled frequency","338.63 × 10^(−(.46078 − .1175)/.66)",
             1/(2*pi*.00047)*10**(-(5*4.7/51-.1175)/.66),"Hz","Half TUNE after bend dies")
    gain=200/51
    trip=1505/1051
    rise=trip+.05*(trip+5*gain)/(1+gain)
    excursion="−5 V on SHELL, half amplitude in standby, collector low."
    decay="SHELL starts at 2 V with RING full."
    if "iSKIN" in b.ids:
        excursion+=" With SKIN patched, the −3 V input limit leaves more margin."
        decay+=" For a patched SKIN test, supply the same decay externally."
    b.number("Comparator low excursion","(−2.5 + 5 × 200/51)/(1 + 200/51 + .05)",(-2.5+5*gain)/(1+gain+.05),"V",
             excursion)
    b.number("Crest rising threshold","T + .05 × (T + 5 × 200/51)/(1 + 200/51)",rise,"V",
             "T = 1505/1051 V at half WIRE. Collector low, feedback isolated from shell")
    b.number("Crest falling threshold","rising − 5 × .05",rise-.25,"V","Ideal 5 V high, zero low")
    b.number("Tail window",f"τ ln(2/{rise:.5f})",100/(1+10*10**(-(5/6)/.66))*log(2/rise),"ms",
             decay)
    b.number("Wire time constant",("1000" if b.v=="B" else "51")+" kΩ × 100 nF",100 if b.v=="B" else 5.1,"ms",
             "Slow branch when fitted. Gain falls exponentially in control volts, not linearly in elapsed time")


def grains(b):
    # Every analog channel reserves a pair of clamps and a charge bucket of its own.
    for i,n in enumerate(["LOAD","EMPTY","GRAIN","TONE","WIDTH","SHAKE"]+(["SIZE"] if b.v=="B" else [])):
        pin="GP"+str(40+i)
        b.rc(n+"series","R10",n+" buffer to "+pin,12,"time")
        b.rc(n+"foot","R10",pin+" to GND",4,"time")
        b.rc(n+"adc","C10",pin+" to GND",4,"time")
        b.part(n+"clip","time","C47546","discrete","ADC steering","1 GND, 3 "+pin+", 2 3V2")
    b.rc("levelIn","R10","HIT collector to GP4",6,"time")
    b.rc("levelLoad","R20","GP4 to GND",4,"time")
    b.part("logicClip","time","C47546","discrete","Gate steering","1 GND, 3 GP4, 2 3V2")
    for n in ("GP8","GP9"):
        b.rc(n+"idle","R10",n+" to GND for reset",4)
    b.filter("poleA","GP8","R10","C1")
    b.filter("poleB","poleA","R10","C1")
    b.filter("band","poleB","R100","C10",True)
    b.gain("RAIN","band","R20","R10")
    b.gain("TICK","GP9","R10","R20")
    b.number("ADC settling","6.91 × 5 kΩ × 10 nF",345.5,"µs","Track step to 0.1%, ideal bucket. Leave 1 ms before accepting a new setting")
    b.number("SHAKE conversion","4 V × 0.5 × 4096 / 3.2",2560,"codes","12 nominal bits. One input code represents 1.5625 mV")
    b.number("Carrier rejection","20 log10(1 + (2π × 375000 × 10 µs)²)",20*log(1+(2*pi*3.75)**2,10),"dB",
             "Two independent 10 kΩ × 1 nF poles. Check AM sidebands and aliases")
    factor=.85 if b.v=="A" else .8
    b.number("Third collision energy",f"{factor}²",factor**2,"relative",
             "EMPTY halfway, first energy unity."+(" CUP enabled." if "tCUP" in b.ids else ""))
    b.number("Busy frame","96 MHz / 31.25 kHz − 8 × 240 − 640",512,"cycles",
             "Reserve 240 cycles per active slot and 640 for I/O and clipping. Deadline must survive all simultaneous events")
    b.number("Click duration","(8 + 48 × "+("0.75" if b.v=="B" else "0.25")+") / 31250",
             (44 if b.v=="B" else 20)/31250*1000,"ms",
             ("GRAIN at one quarter with SIZE at +2.5 V." if "iSIZE" in b.ids else "GRAIN at one quarter.")+
             " No change in timer intervals")


def twin(b,n,r,src):
    # Two equal series arms each side. The driven return on the body adjusts its effective shunt.
    b.fast.update([n+"Y",n+"K"])
    for i,(x,y) in enumerate(((src,n+"A"),(n+"A",n+"sense"))):
        b.rc(n+"R"+str(i),r,x+" to "+y,12)
        b.rc(n+"Ca"+str(i),"C10",n+"A to "+n+"K",12)
        b.rc(n+"C"+str(i),"C10",(src if i==0 else n+"Bnode")+" to "+(n+"Bnode" if i==0 else n+"sense"),12)
    b.rc(n+"shunt",r,n+"Bnode to "+n+"K",12)
    b.rc(n+"vary",r,n+"Bnode to "+("TUNE" if n=="body" else n+"K"),12)
    if n=="body":
        b.amp("bodyB","bodyBnode")
    b.amp(n+"Y",n+"sense")
    # Feedback k = 100/104.7 - (10/51)g. Use a buffered base and a current subtractor.
    b.div(n+"base",n+"Y","R4","R100")
    b.cell(n+"trim",n+"Y","life",n+"neg")
    # Cell outputs require zero volts. Return to a transimpedance stage and sum with the base.
    b.rc(n+"gfb","R10",n+"adjust to "+n+"neg",12)
    b.rc(n+"gcomp","C22p",n+"adjust to "+n+"neg",12)
    b.amp(n+"adjust","GND",n+"neg")
    b.invert(n+"reverse",[(n+"base","R51"),(n+"adjust","R51")],"R51")
    b.invert(n+"K",[(n+"reverse","R51")],"R51")
    b.diff(n+"band",src,n+"Y","R10","R51")


def rim(b):
    b.timer("first","HIT","R100","C1")
    b.timer("blank","HIT","R100","C10")
    b.timer("second",b.both("pending","due"),"R100","C1")
    b.reg("pending","5V",b.neg("blank"),b.both("RUN",b.neg("second")))
    b.diff("distance","+REF","PLACE")
    b.div("gapMix","distance","R100","R100","GAP")
    b.div("limit","gapMix","R10","R1M","+REF")
    b.ramp("position",b.either("STOP",b.either("blank",b.neg("pending"))),["R1M"],"limit","due")
    if b.v=="A":
        b.reg("flip","SWAPOn","HIT")
        # Delay the first pulse through a Schmitt RC until the selector settles.
        b.delay("first","settled","R10","C1")
        early=b.either(b.both("settled","notflip"),b.both("second","flip"))
        late=b.either(b.both("second","notflip"),b.both("settled","flip"))
    else:
        early,late="first","second"
    b.div("velocity","VEL","R100","R100","+REF")
    b.gate_signal("edgeImpulse","velocity",early)
    b.gate_signal("bodyImpulse","velocity",late)
    b.div("life","TAIL","R100","R20")
    twin(b,"edge","R20","edgeImpulse")
    twin(b,"body","R100","bodyImpulse")
    # A short high pass supplies the delayed wood transient without reusing the leading voice.
    b.filter("woodClick","bodyImpulse","R10","C10",True)
    b.diff("lessWood","+REF","WOOD")
    b.invert("woodVC",[("PLACE","R100"),("lessWood","R100")],"R20")
    b.invert("attenWood",[("woodVC","R51")],"R51")
    b.diff("depth","+REF","PLACE","R100","R20")
    b.cell("woodGain","woodClick","attenWood","bodyMixsum","R100")
    b.cell("lowGain","bodyband","depth","bodyMixsum","R20")
    b.tia("bodyMix")
    body="bodyMix"
    if b.v=="B":
        b.delay("plugSense","plugged","R100","C100")
        strike(b,"window","second",b.both("RUN","plugged"),"R100","C100")
        # Only the external audio traverses this smoothed gain window. Select the internal decay directly at rest.
        b.filter("windowShape",b.neg("window"),"R10","C100")
        b.div("insertVC","windowShape","R100","R100")
        b.cell("external","RETURN","insertVC","externalInvsum")
        b.tia("externalInv")
        b.invert("externalAudio",[("externalInv","R51")],"R51")
        body=b.swap("insert","bodyMix","externalAudio","plugged")
        b.number("Empty RETURN sense","5 × 2/2.2",5*2/2.2,"V","TN closed to the 1 MΩ tip load. With a plug the sense rises to +REF independently of audio")
        b.number("Detection threshold","5 × 100/104.7",5*100/104.7,"V","Allow 100 ms for insertion and contact settling before HIT")
        b.number("Internal return gain","1000/(1000 + 1.5 + .35)",1000/1001.85,"ratio","Held through the complete decay. At 7 ms the 8.99 ms envelope still has 46% left")
        b.number("External attenuation after close","−2.5 × (1 − exp(−1))/.033",-2.5*(1-exp(-1))/.033,"dB","One millisecond after window ends, ideal 5 V control with 1 ms filter")
    if b.v=="A":
        b.swap("LATE",body,"edgeband","flip")
    else:
        b.amp("LATE",body)
    b.invert("PAIR",[("edgeband","R51"),(body,"R51")],"R37")
    place,gap=(4.9,0) if b.v=="Core" else (4,1) if b.v=="A" else (5,0)
    limit=((5-place+gap)/2*100+5)/101
    b.number("Inter-strike interval",f".7 + 10 × {limit:.5f}",.7+10*limit,"ms",
             f"PLACE {place} V and GAP {gap} V. 10 µA into 100 nF after blanking. Allow reset residue and switch delay")
    b.number("Edge mode","1/(2π × 20 kΩ × 10 nF)",1/(2*pi*.0002),"Hz","Matched twin tee. Corresponding high body setting is 159 Hz")
    b.number("Most regenerative return","100/104.7 − (10/51) × 10^(−5/6/.66)",100/104.7-10/51*10**(-5/6/.66),
             "ratio","TAIL high. Require measured loop stability with both cable loads and all TUNE settings")
    b.number("Delayed weight","10^(−0.2 × (5 − PLACE)/.66)",10**(-.2*(5-place)/.66),"relative",
             "Internal low voice before 51/20 gain."+
             (" A plug in RETURN bypasses this weight." if "iRETURN" in b.ids else ""))


def clap(b):
    valid=b.both("RUN",b.neg("CUT"))
    strike(b,"start","HIT",valid,"R22","C100")
    # Falling reset opens the clock and triggers ONE. Hold the decade counter reset while idle.
    b.reg("active","5V",b.delay("start","permit"),valid)
    reset=b.either("start",b.neg("active"))
    go=b.both("active",b.neg("start"))
    b.job("count","CD4017B. 14 clock cross, 13 Q4 inhibit, 15 "+reset+
          ". 3 Q0 open, 2 Q1, 4 Q2, 7 Q3, 10 Q4. Other outputs isolated","time")
    strike(b,"recycle","cross",go,"R22","C100")
    dump=b.either(reset,b.either("recycle","Q4"))
    b.div("lower","+REF","R100","R22")
    b.div("spacing","GAP","R100","R100","lower")
    boost="+REF"
    if b.v=="A":
        b.invert("negative",[("+REF","R51"),("FLAM","R51")],"R51")
        b.invert("boost",[("negative","R51")],"R51")
        boost="boost"
    b.rc("clockFixed","R1M","+REF to clock capacitor",6)
    b.rc("clockScale","R1M",boost+" to clock capacitor",12)
    b.part("clockC","path","laneStore","passive","Spacing capacitor","clock capacitor to GND",limits={"V":50},stress=12)
    b.rc("clockReset","R15","clock brake to GND",6)
    b.mux("clock capacitor",dump,"clock brake")
    b.comparator("cross","clock capacitor","spacing")
    b.noise()
    b.filter("room","white","R51","C1")
    b.filter("paper","AIR","R22","C10",True)
    for i,n in enumerate(("ONE","TWO","THREE","FOUR")):
        event=go if i==0 else "Q"+str(i)
        pulse=strike(b,"tap"+str(i+1),event,go if i else valid,"R22","C100")
        b.store(n+"peak",n,pulse,"precision","R100",reset)
        b.diff(n+"VC","+REF",n+"peak","R100","R51")
        b.cell(n+"tap","paper",n+"VC",("even" if i%2 else "odd")+"sum")
    for side in ("odd","even"):
        b.tia(side,"R37")
    # Tail starts on the fourth clock. Only CUT, reset or the next HIT interrupts it.
    strike(b,"roomOpen","Q4",go,"R22","C100")
    b.store("airEnv","+REF","roomOpen","precision",reset=reset)
    b.diff("roomVC","+REF","airEnv","R100","R51")
    b.diff("timeVC","+REF","TAIL","R100","R20")
    b.cell("follow","airEnv","timeVC","backsum")
    b.tia("back","R37")
    b.invert("returnAir",[("back","R51")],"R51")
    b.rc("leakAir","R1M","airEnv node to returnAir",6)
    b.cell("cloud","room","roomVC","tailsum")
    b.tia("tail","R20")
    b.invert("BURST",[("odd","R51"),("even","R51")],"R37")
    if b.v=="B":
        b.div("crossVC","PAN","R100","R51")
        for n,direct,other in (("L","odd","even"),("R","even","odd")):
            b.cell(n+"spill",other,"crossVC",n+"sum")
            for src in (direct,"tail"):
                b.rc(n+src,"R51",src+" to "+n+"sum",12)
            b.tia(n,"R37")
    else:
        b.invert("CLAP",[(x,"R51") for x in ("odd","even","tail")],"R37")
    asym=7.5 if b.v=="A" else 5
    target=(2.5+5*22/122)/2
    b.number("Tap spacing",f"1.54 − 50 ln(1 − {target:.4f}/{asym})",1.54-50*log(1-target/asym),"ms",
             ("Mid GAP with FLAM at 5 V." if "iFLAM" in b.ids else "Mid GAP with both timing feeds at 5 V.")+
             " The first interval omits the 1.54 ms recycle time.")
    b.number("Muted tap gain","−2.55/.033",-2.55/.033,"dB","Ideal gain at zero sampled peak. Verify switching feedthrough separately")
    b.number("Room decay constant","100/(1 − 37.4/51)",100/(1-37.4/51),"ms","Maximum TAIL, before exponential VC conversion")
    b.number("Tap residual","10^(−.51 × 5 × (1 − exp(−10/10))/.66)",
             10**(-.51*5*(1-exp(-1))/.66),"ratio","10 ms after a full sample ends, other contours excluded")
    if b.v=="B":
        b.number("Opposite side","−5 × 51/151/.033",-5*51/151/.033,"dB","Full PAN, single tap, tail excluded")


ENGINES={76:heel,77:wire,78:grains,79:rim,80:clap}
