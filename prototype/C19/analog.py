"""Return matrix and spring transducers. All references are logical functions."""


def cv(b,name,inputs):
    # Buffer the passive average so the exponential control ports do not set its ratio.
    for i,(src,r) in enumerate(inputs):
        b.resistor(name+str(i),r,src,name+"tap")
    b.rc(name+"smooth","C100",name+"tap to GND",12)
    return b.amp(name,name+"tap")


def delay(b,lane,n):
    t="TIME"+str(n)+"tap"
    b.chip(lane+"line","delay",f"1 VA, 2 local bias, 3 AGND and 4 DGND to common return, 5 monitor open, 6 via floor to {t}, "
           "7/8 current filters, 9/10 and 12/11 integrators, 16/15 and 13/14 input/output filters",
           [("1",lane+" delay and reconstruction")],["VA"])
    def rc(tag,val,ends):
        b.rc(lane+tag,val,lane+" "+ends,6)
    rc("floor","R10","6 to "+t)
    for pin in ("7","8"):
        rc("cc"+pin,"C100",pin+" to GND")
    for a,d in [(9,10),(11,12)]:
        rc("int"+str(a),"C100",f"{a} to {d}")
    for i in range(3):
        b.raw(lane+"bias"+str(i),"C45783",lane+" pin 2 to GND",5)
    for i in range(5):
        b.raw(lane+"bulk"+str(i),"C45783",lane+" VA to GND",6)
    b.raw(lane+"couple","C13585",lane+" limited to AC",6)
    for key,src,dst in [("in","AC","pre"),("inFB","15","pre"),("out","12","post"),("outFB","14","post")]:
        rc(key+"r","R10",src+" to "+key+"mid")
        rc(key+"s","R4",key+"mid to "+dst)
    for key,src,pin,out in [("pre","pre","16","15"),("post","post","13","14")]:
        rc(key+"sense","R10",src+" to "+pin)
        for i in range(5):
            rc(key+"c"+str(i),"C1",src+" to ground")
        for tag,ends in [("pole",src+" to ground"),("fb",pin+" to "+out)]:
            b.part(lane+key+tag,"path","shunt","passive","PT filter",lane+" "+ends,limits={"V":50},stress=6)
    rc("isolate","R4","14 to out")
    rc("rf","C10","out to ground")
    b.raw(lane+"dc","C13585",lane+" out to "+lane+"ACout",6)
    b.resistor(lane+"load",100,lane+"ACout","GND")
    b.amp(lane+"tap",lane+"ACout")
    b.invert(lane,[(lane+"tap","R10")],"R51")


def echo(b):
    play=b.both("RUN",b.neg("KILL"))
    inject=b.both(play,b.neg("PAUSE")) if b.v=="A" else play
    b.mux("IN",inject,"fresh")
    b.resistor("freshIdle",100,"fresh","GND")
    b.diff("loss","+REF","RETURN")
    b.scale("cvHalf","XCV",51,51,ref="+REF")
    cv(b,"steer",[("PASS",10),("cvHalf",100)])
    b.diff("inverse","+REF","steer")
    for name,v in [("stay","steer"),("cross","inverse")]:
        cv(b,name,[(v,20),("loss",10),("GND",10)])
    crossB="Btap"
    if b.v=="B":
        b.invert("anti",[("Btap","R51")],"R51")
        # Subtract twice B when selected, avoiding simultaneous low-Z contact paths.
        b.mux("anti","FLIP","sign")
        b.resistor("signIdle",100,"sign","GND")
        b.invert("signSum",[("Btap","R51"),("sign","R51"),("sign","R51")],"R51")
        crossB=b.invert("signed",[("signSum","R51")],"R51")
    for lane,n,opposite in [("A",1,crossB),("B",2,"Atap")]:
        b.cell(lane+"same",lane+"tap","stay",lane+"returnsum")
        b.cell(lane+"swap",opposite,"cross",lane+"returnsum")
        b.transimpedance(lane+"return",20)
        b.mux(lane+"return",play,lane+"feed")
        b.resistor(lane+"idle",100,lane+"feed","GND")
        b.invert(lane+"excite",[("fresh","R100"),(lane+"feed","R10")],"R10")
        b.resistor(lane+"stop",4,lane+"excite",lane+"limited")
        b.diode(lane+"bound","GND",lane+"limited","GND")
        delay(b,lane,n)
    b.invert("BRIGHT",[("A","R100"),("B","R100")],"R51")
    b.lowpass("DARK","BRIGHT",10,"C10")
    b.number("First repeat","3 × 10/100 × 14.7/19.4 × 10^(−0.5/20) × 5.1",3*.1*14.7/19.4*10**(-.5/20)*5.1,"V peak",
             "Either direct port before cable, no feedback, nominal 4 MHz midband, excludes coupling losses.")
    b.number("Loop ceiling","20/51 × 10^(2.5/20) × 1.1 × 1.05 × 1.03",20/51*10**(.125)*1.1*1.05*1.03,
             "per pass","Conditional measured row sum ≤1.10 including control error, filters ≤1.05 relative, 3% resistor allowance. Verify all frequencies.")
    b.number("Time floor","10 × .99",9.9,"kΩ","Above 6.6 kΩ at 5 MHz. Verify cold startup and wiper failure.")
    if b.v=="A":
        b.number("PAUSE threshold","5/3 × 1.1",5/3*1.1,"V","Rising, neglect collector saturation. Matrix stays enabled.")
    if b.v=="B":
        b.number("ALT return","1 − 2/(1 + 200 × (2/51000 + 1/100000))",1-2/(1+200*(2/51000+1/100000)),"ratio",
                 "Illustrative 200 Ω switch driving both arms and 100 kΩ bleed, verify actual polarity and gain.")


def spring(b):
    b.chip("receiver","pickup","8 VCC 4 VEE, OUT/−/+",
           [("1/2/3","P1 from protected coil, negative input P1fb"),("7/6/5","RECOVER from P1AC, negative input P2fb")],
           ["VCC","VEE"],"hands")
    for j,dst in [(1,"P1"),(2,"RECOVER")]:
        k=f"P{j}fb"
        b.rc(k+"r","R10",k+" to ground",12,"hands")
        b.rc(k+"f","R100",dst+" to "+k,12,"hands")
        b.rc(k+"c","C22p",dst+" to "+k,12,"hands")
    b.rc("removeDC","C100","P1 to P1AC",12,"hands")
    b.rc("secondBias","R100","P1AC to ground",12,"hands")
    b.job("time","SLICE on B FIRE rise, A GND, clear RUN, complement open","time")
    b.rc("width","R10","OPEN to SLICE RXCX",6,"time")
    b.rc("window","C1u","SLICE CX to RXCX",6,"time")
    b.edge("path","time","OPEN","timing resistance")
    b.mux("HPF","SLICE","hitWindow")
    b.resistor("silence",100,"hitWindow","GND")
    strike="hitWindow"
    if b.v=="A":
        b.timer("TICK","KICK","R10","C100")
        b.rc("kickAC","C100","TICK to kickNode",6)
        b.rc("kickDecay","R10","kickNode to ground",6)
        b.amp("thump","kickNode")
        strike=b.invert("stroke",[("hitWindow","R20"),("thump","R37")],"R10")
    for control in ("HIT","WASH","BRAKE"):
        b.diff(control+"loss","+REF",control)
        cv(b,control+"gain",[(control+"loss",10),("GND",10)])
    b.cell("strikeCell",strike,"HITgain","DRIVEsum")
    b.transimpedance("DRIVE")
    b.chip("driver","drive","1,4,5 VEE. 7 VCC. 3 DRIVE, 2 local feedback from 6, 6 to ballast. 8 flag open",
           [("6/2/3","Drive six parallel ballast branches")],["VEE1","VEE4","VEE5","VCC"],"send")
    b.cell("washCell","RECOVER","WASHgain","washsum")
    b.transimpedance("wash")
    b.cell("brakeCell","wash","BRAKEgain","WETsum")
    b.transimpedance("WET")
    b.mux("IN","THRU","dry")
    b.resistor("dryIdle",100,"dry","GND")
    b.invert("MIX",[("dry","R20"),("WET","R20")],"R10")
    if b.v=="B":
        b.amp("ROOM","RECOVER")
    b.number("Window endpoints",".7 × (10 + 100) × 1",77,"ms max nominal","7 ms at minimum. Effective C, track and timer coefficient need testing.")
    b.number("Driver current","3000 / hypot(250 + .8, 10)",3000/((250.8)**2+100)**.5,"mA peak",
             "3 V at unity HIT, 1 kHz inductive approximation. Current flatness deteriorates with frequency.")
    b.number("Pickup","0.020 × (1 + 100/10)²",2.42,"V peak","Both gains full. Check ±30 mV before overload.")
    b.number("Return attenuation","2.5/.033",2.5/.033,"dB","BRAKE down at nominal control slope. WASH remains independent.")
    if b.v=="A":
        b.number("Simultaneous maximum","3/2 + 5.25 × 10/37.4",1.5+5.25*10/37.4,"V peak",
                 "Full-scale slice and high rail edge. TICK length 0.7 ms into 1 ms AC return.")
    if b.v=="B":
        b.number("ROOM","2.42 × 100/101.5",2.42*100/101.5,"V peak","20 mV pickup, BRAKE down, loaded at 100 kΩ.")
