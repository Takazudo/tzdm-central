"""Continuous-time models. Named drives and comparators appear in the package audit."""


def ellipse(b, v):
    b.run("SYNC")
    b.bias("speedBias","RATE","SPEED")
    for axis,other in (("u","v"),("v","u")):
        b.store(axis,2,"lo" if axis=="u" else "GND")
        inverted=b.inv1("neg"+axis,axis)
        for i in range(4):
            b.rc(axis+"grow"+str(i),"R1M",inverted+" to "+axis+" gain"+str(i),12)
            inverted=axis+" gain"+str(i)
        b.mux(inverted,"RUN",axis+" VG")
        b.div(axis+"sixth",axis,"R100","R20")
        b.knee(axis+"limit",axis+"sixth",axis+" VG")
        # Regeneration and loss are radial corrections and must not change sign.
        normal,reverse=(other,"neg"+other) if axis=="u" else ("neg"+other,other)
        drive=b.swap(axis+"rot",normal,reverse,"REV") if v=="A" else normal
        b.ota(axis,drive,"speedBias",axis)
        b.rc(axis+"softR","R100",axis+" to "+axis+" soft",12)
        b.knee(axis+"bend",axis+" soft","GND","R100")
        b.amp(axis+"soft",axis+" soft")
        b.blend(axis+"tone",axis,axis+"soft","ROUND")
    b.product("shear","utone","LEAN","vtone")
    b.product("X","utone","WIDTH")
    b.product("Y","shear","HEIGHT")
    if v=="B":
        b.rc("diagX","R100","X to diagonal node",6)
        b.rc("diagY","R100","Y to diagonal node",6)
        b.amp("DIAG","diagonal node")


def spring(b, v):
    b.run()
    b.bias("springBias","RATE")
    moving=b.both("RUN",b.neg("BRAKE")) if v=="A" else "RUN"
    b.timer("strike", b.clean_edge("hitEdge","TRIG"))
    b.inv1("kickMinus","KICK")
    b.product("pushTerm","PUSH","FORCE")
    b.product("linearLoss","VEL","DAMP")
    b.rc("speedBack","R100","fast node to ground",10)
    b.knee("dragThreshold","VEL","fast node")
    b.amp("fastOnly","fast node")
    b.product("fastLoss","fastOnly","DRAG")
    b.inv1("opposing","pushTerm")
    b.add("accelIn","POS","opposing",("VEL","R1M"),"linearLoss","fastLoss")
    b.inv1("negV","VEL")
    b.store("POS",2)
    b.store("VEL",2,clear=b.either("STOP","BRAKE") if v=="A" else "STOP")
    if v=="B":
        b.div("pedestal","hi","R1M","R100")
        b.div("travel","WALL","R20","R100")
        b.add("boundary","pedestal","travel")
        b.compare("collision","POS","boundary")
        b.compare("inbound","VEL","GND",approach=True)
        b.timer("HIT",b.both("collision","inbound"),"R100","C100")
        moving=b.both(moving,b.neg("HIT"))
        b.hold("incoming","VEL",moving,lane=True)
        b.feed("reflect","incoming","VEL","HIT","R4")
        b.feed("replace","VEL","VEL","HIT","R4")
    b.ota("position","negV","springBias","POS",moving)
    b.ota("velocity","accelIn","springBias","VEL",moving)
    b.feed("kick","kickMinus","VEL",b.both(moving,"strike"),"R2")
    for state in ("POS","VEL"):
        b.div(state+"limitTap",state,"R100","R10")
        b.knee(state+"clip",state+"limitTap",state+" VG","R20")


def endpoints(b):
    b.div("bottom","hi","R100","R3")
    b.div("top","hi","R2","R100")


def direction(b, node, seed_down):
    high=b.compare(node+"High",node,"top")
    low=b.compare(node+"Low","bottom",node)
    b.latch(node+"Down",b.either(b.both(high,"RUN"),b.both("STOP",seed_down)),
            b.either(b.both(low,"RUN"),b.both("STOP",b.neg(seed_down))))
    return high,low


def relay(b, v):
    b.run("RESET")
    endpoints(b)
    lead="LEAD" if v=="A" else "GND"
    live=b.both("PLAY","RUN")
    # Reserve both monostable complements before they feed the owner latch.
    b.inv.update(fromA="notfromA",notfromA="fromA",fromB="notfromB",notfromB="fromB")
    b.latch("ownsB",b.either("fromA",b.both("STOP",lead)),
            b.either("fromB",b.both("STOP",b.neg(lead))))
    b.div("width","OVER","R100","R100")
    # An elapsed comparator may still be high after backing down to zero.
    allow=b.compare("overOpen","OVER","bottom")
    for tag in "AB":
        a=tag=="A"
        node="raw"+tag
        owner="notownsB" if a else "ownsB"
        b.store(node,4,"GND" if a else "lo")
        high,low=direction(b,node,"GND" if a else "5V")
        # Parked threshold is already asserted on resumption. Only a renewed
        # low-to-high edge of the comparator may emit a pulse.
        clock=b.clean_edge(tag+"arrival",high if a else low)
        accepted=b.reg("arrived"+tag,b.both(owner,live),clock,
                       b.both("RUN",b.neg(low if a else high)))
        b.timer("from"+tag,accepted,"R100","C100")
        b.rc(tag+"elapsedR","R100","from"+tag+" to elapsed"+tag,6)
        b.rc(tag+"elapsedC","C100","elapsed"+tag+" to ground",6)
        b.amp(tag+"time","elapsed"+tag)
        b.compare(tag+"extra","width",tag+"time")
        extra=b.both(allow,b.both("from"+tag,tag+"extra"))
        drive=b.both(live,b.either(owner,extra))
        b.swap(tag+"drive","lo","hi",node+"Down")
        b.bias(tag+"biasV","RATE"+tag)
        b.ota(tag,tag+"drive",tag+"biasV",node,drive)
        b.filter(tag+"slow",node,"R100","C100")
        if not a and v=="B":
            b.blend("preB",node,"Bslow","ROUND")
            b.invert("mirrorB",[("preB","R100"),("lo","R100")])
            b.swap("B","preB","mirrorB","OPPOSE")
        else:
            b.blend(tag,node,tag+"slow","ROUND")
    b.gate("notfromA","notfromB","PASS")


def vibrato(b, v):
    b.run()
    endpoints(b)
    active=b.both("RUN","GATE")
    if v=="A":
        # Mode never clocks a note. Leaving OFF immediately cancels eligibility.
        enabled=b.both("RUN","OFF")
        armed=b.reg("played","OFF",b.clean_edge("noteEdge","GATE"),clear=enabled)
        release=b.both(b.both(armed,b.neg("GATE")),enabled)
        # Capture expiry independently of the analog store it discharges.
        expired=b.reg("expired","5V",b.clean_edge("tailEnd","fadeFull"),clear=release)
        tail=b.both(release,b.neg(expired))
        active=b.either(b.both(active,b.neg("OFF")),tail)
        b.div("tailLength","TAIL","R20","R100")
        b.add("tailDrive","lo","tailLength")
        b.ramp("fade",tail,"tailDrive","top",n=4)
    b.div("delayDial","WAIT","R100","R100")
    b.add("startLevel","delayDial",("TIME","R1M"))
    waiting=b.ramp("waitLevel",active,"lo","startLevel")
    start=b.both(active,waiting)
    for control,node in ([("RATE","rateProgress"),("SPAN","RAMP")] if v=="B" else [("OPEN","RAMP")]):
        b.div(control+"portion",control,"R20","R100")
        b.add(control+"drive","lo",control+"portion")
        b.ramp(node,start,control+"drive","top",n=2)
    progression="rateProgress" if v=="B" else "RAMP"
    b.inv1("minusWeight",progression)
    b.product("rateNow","SLOW",progression,"FAST",x2="FAST",y2="minusWeight")
    b.bias("oscBias","rateNow")
    b.store("wave",1)
    direction(b,"wave","GND")
    b.swap("directionV","lo","hi","waveDown")
    b.add("asym","directionV",("SKEW","R1M"))
    b.ota("osc","asym","oscBias","wave")
    b.div("centre","hi","R100","R100")
    b.invert("centred",[("wave","R100"),("centreNeg","R100")])
    b.inv1("centreNeg","centre")
    b.product("depthV","RAMP","DEPTH")
    terms=[("lo","R100"),("depthV","R51")]
    b.part("veeClamp","rack","C47460","discrete","Protect VCA on loss of VEE",
           "SS14 anode VEE, cathode ground")
    if v=="A":
        terms.append((b.inv1("fadeMinus","fade"),"R51"))
    b.invert("atten",terms,"R20")
    b.cell("gainCell","centred","atten","mod VG","R100")
    b.rc("modGain","R10","mod to mod VG",12)
    b.rc("modComp","C1","mod to mod VG",12)
    b.amp("mod","GND","mod VG")
    b.swap("VIB","GND","mod",active)


def contour(b, v):
    b.run("HOME")
    endpoints(b)
    b.div("hand","DRIVE","R100","R100")
    b.div("jack","MOVE","R100","R100")
    b.add("demand","hand","jack")
    b.add("band","bottom",("BRAKE","R1M"))
    b.inv1("negative","demand")
    pos=b.compare("positive","demand","band")
    neg=b.compare("negativeGo","negative","band")
    b.store("POS",2)
    b.compare("speedOpen","SPEED","bottom")
    if v=="B":
        high,low=direction(b,"POS","GND")
        up=b.either(b.both("TURN","notPOSDown"),b.both(b.neg("TURN"),pos))
        down=b.either(b.both("TURN","POSDown"),b.both(b.neg("TURN"),neg))
        b.swap("magnitude","demand","negative",neg)
        b.inv1("opposite","magnitude")
        b.swap("reflected","magnitude","opposite","POSDown")
        drive=b.swap("signed","demand","reflected","TURN")
    else:
        high=b.compare("endHi","POS","top")
        low=b.compare("endLo","bottom","POS")
        up,down,drive=pos,neg,"demand"
    b.gate(b.neg(high),b.neg(low),"END")
    inward=b.either(b.both(up,b.neg(high)),b.both(down,b.neg(low)))
    moving=b.both(b.both(inward,b.either(pos,neg)),b.both("RUN","speedOpen"))
    b.product("slope","SPEED","GND",y2=drive)
    b.feed("advance","slope","POS",moving,"R1M")
    b.div("centre","hi","R100","R100")
    # Keep midpoint hysteresis far below the endpoint window for retracing.
    b.rc("midSense","R1","POS to midSense",1)
    b.rc("midHys","R1M","right to midSense",6)
    b.comparator("right","midSense","centre")
    b.invert("remaining",[("POS","R100"),("lo","R100")])
    b.swap("tent","POS","remaining","right")
    knee="KNEE"
    if v=="A":
        b.latch("returning",b.both(neg,"RUN"),b.either(pos,"STOP"))
        knee=b.swap("whichKnee","KNEE","BACK","returning")
    # Triangle interpolation gives exactly the chosen mid and end values.
    b.gain("tent4","tent")
    b.add("rightSpan","POS",b.inv1("negativeTent","tent"))
    b.product("shoulder","tent4",knee)
    b.product("endPart","rightSpan","PEAK")
    b.invert("sum",[("shoulder","R100"),("endPart","R100")])
    b.gain("SHAPE",b.inv1("positiveSum","sum"))
