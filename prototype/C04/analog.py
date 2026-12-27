"""Explicit timing, charge and steering obligations for the two analog instruments."""
def mirror(b,name):
    # A six-lead matched discrete pair, one package with both devices assigned.
    pins=f"1 and 4 +REF, 2/5/6 {name}base, 3 feeds {name} Iabc"
    fields=dict(manufacturer="Nexperia",mpn="BCM857BS,115",suffix=",115",package="SOT363-3 (SC-88, TSSOP6)",
        value_spec="Matched PNP pair",tolerance="2 mV ΔVBE at −2 mA and −5 V only",
        rating="−45 V VCEO, −100 mA per transistor",supplier="JLCPCB",order_code="C105887",
        assembly="unresolved",rationale="Provide a floating bias current to the timing OTA",
        gaps=[dict(field="low-current matching",consequence="The 2 mA match limit cannot bound timeout error at 4.4 µA",
                   resolve="Characterize the mirror at 4.4 µA across temperature and unequal collector voltages"),
              dict(field="assembly",consequence="Pair cannot be released",resolve="Verify standard JLCPCB process first, then Global Sourcing or consignment")])
    identity=" · ".join(k+"="+fields[k] for k in "manufacturer mpn package suffix value_spec tolerance rating".split())
    sources=[dict(id="pnp-ordering",authority="manufacturer",url="https://www.nexperia.com/chemical-content/BCM857BS.html",
        revision="Live ordering table read 2026-12-27",date="2026-12-27",locator="BCM857BS,115 row, 12NC 934058729115",
        conditions=identity+" · 934058729115 maps the ,115 suffix to SOT363-3 (SC-88). Electrical limits from companion data sheet",
        verdict="PASS - primary-source confirmed"),
        dict(id="pnp",authority="manufacturer",url="https://assets.nexperia.com/documents/data-sheet/BCM857BS.pdf",
        revision="12 August 2026",date="2026-12-27",locator="Tables 1–3, quick reference, pinning and package",
        conditions=identity+" · E/B/C 1/2/6 and 4/5/3. TSSOP6 is SOT363-3. Match at −2 mA, −5 V, 25 °C only. Suffix from 12NC table",
        verdict="PASS - primary-source confirmed"),
        dict(id="order-pnp",authority="supplier",url="https://jlcpcb.com/partdetail/C105887",
        revision="Owner capture 2026-12-23",date="2026-12-23",locator="rec-bcm857bs-115, src-bcm857bs-115-jlcpcb, model and brand",
        conditions=" · ".join(k+"="+fields[k] for k in "manufacturer mpn package supplier order_code".split())+" · Supplier TSSOP-6 corresponds to Nexperia table 3 TSSOP6",
        verdict="CONFIRMED - distributor identity only")]
    key=name+"pair"
    b.plan["local"].append(dict(id=key,need=dict(id=key,block="path",role=name+" mirror",terminals=pins,kind="discrete"),
        reason="Drive the ramp independently of the second collector load",test="Measure bias against temperature, compliance and rail variation",
        selection=fields,sources=sources))
    b.rc(name+"baseR","R1M",name+"base to GND")


def clean(b,signal):
    # Force two physical Schmitt sections. The helper caches inverse identities.
    low=b.gate(signal,signal)
    return b.gate(low,low,signal+"Clean")


def edge(b,signal,name,block="GND",slow=False):
    # Hold B low through /CLR release, acknowledge only after the Q edge.
    ack=b.delay(name,name+"ack")
    clear=b.both("RUN",b.neg(b.either(block,ack))) if block!="GND" else b.both("RUN",b.neg(ack))
    trigger=b.reg(name+"Req","5V",signal,clear)
    return b.timer(name,trigger,"R100","C100" if slow else "C10")


def store(b,name,count,reset):
    for i in range(count):
        k=name+"C"+str(i)
        b.part(k,"path","laneStore","passive",name+" feedback store",name+" to "+name+"Sum",
               limits={"V":50},stress=8)
    b.amp(name,"GND",name+"Sum")
    b.rc(name+"dis","R1",name+" to "+name+"reset",8)
    b.mux(name+"reset",reset,name+"Sum")


def steer(b,name,enable,dest):
    b.mux(name+"Current",enable,dest)
    b.mux(name+"Current",b.neg(enable),"GND")


def blend(b,out,*nodes):
    for i,n in enumerate(nodes):
        b.rc(out+str(i),"R100",n+" to "+out+"Node",8)
    return b.amp(out,out+"Node")


def inhibit(b,reset=None):
    b.rc("por","R100","5V to POR",block="time")
    b.rc("porC","C1u","POR to GND",block="time")
    b.gate("POR",b.neg(reset) if reset else "5V","STOP")
    b.gate("STOP","STOP","RUN")
    b.inv.update(STOP="RUN",RUN="STOP")


def beats(b,v):
    # The input acts immediately. The switch refreshes the delay on every high,
    # including a second reset while the release node is still charging.
    b.rc("resetLimit","R1","GND to resetSink")
    b.mux("resetSink","RESET","release")
    b.rc("releaseR","R1M","+REF to release")
    b.rc("releaseC","C10","release to GND")
    b.rc("midTop","R100","+REF to mid")
    b.rc("midFoot","R100","mid to GND")
    b.comparator("ready","release","mid")
    b.gate(b.neg("RESET"),"ready","resetHold")
    inhibit(b,"resetHold")
    b.edge("time","path","RESET","5 V discharge command")
    b.edge("path","time","ready","5 V release comparator")
    b.inv["FIRE"]="notFIRE"  # complementary timer output
    blank=b.either("STOP","FIRE")
    blend(b,"tripDrive","LINE","+REF")
    b.comparator("above","LEVEL","tripDrive")
    edge(b,clean(b,"above"),"FIRE",slow=True)
    zero="GND"
    if v=="A":
        b.rc("near0","R1M","+REF to guard")
        b.rc("baseline","R10","guard to ground")
        b.comparator("positive","LEVEL","guard")
        zero=b.both(b.both("DRAIN","packetB"),b.neg("positive"))
    store(b,"LEVEL",1,b.either(blank,zero) if v=="A" else blank)
    b.rc("decay","R1M","LEAK to LEVELSum",6)
    for lane in "AB":
        pkt=edge(b,clean(b,lane),"packet"+lane,blank)
        enable=b.both(pkt,b.neg(blank))
        if v=="A":enable=b.both(enable,b.neg(zero))
        b.rc(lane+"bias0","R10","GND to "+lane+"biasMid",5)
        b.rc(lane+"bias1","R20",lane+"biasMid to "+lane+" Iabc",9)
        b.rc(lane+"atten","R100","AMT"+lane+" to "+lane+"drive")
        if lane=="B" and v=="A":
            # Route before the 1 kΩ terminations. Ron is part of the attenuator.
            b.mux("Bdrive","DRAIN","Bplus")
            b.mux("Bdrive",b.neg("DRAIN"),"Bminus")
        else:
            b.rc(lane+"bridge","R1",lane+"drive to "+lane+"minus")
        for side in ("plus","minus"):
            b.rc(lane+side,"R1",lane+side+" to GND",1)
        b.job("ota",lane+" Iabc, diode and buffers open, "+lane+"plus and "+lane+"minus to "+lane+"Current")
        steer(b,lane,enable,"LEVELSum")
    if v=="B":
        blend(b,"threshold","WARN","WARN","tripDrive","GND")
        b.comparator("warning","LEVEL","threshold")
        edge(b,clean(b,"warning"),"NEAR",blank)
    b.edge("path","time","above"+(", positive" if v=="A" else ", warning" if v=="B" else ""),"5 V comparator")
    b.edge("time","path","charge, dump, reset"+(", DRAIN and complement" if v=="A" else ""),"5 V enables")


def ramp(b,name,stop,reset,threshold):
    mirror(b,name)
    b.rc(name+"drive","R20","+REF to "+name+"minus")
    b.rc(name+"div","R1",name+"minus to GND",1)
    b.rc(name+"balance","R1",name+"plus to GND",1)
    b.job("ota",name+" Iabc from mirror, diode and buffers open, "+name+"plus and "+name+"minus to "+name+"Current")
    store(b,name,5 if name=="silence" else 4,reset)
    steer(b,name,b.neg(reset if stop=="GND" else b.either(stop,reset)),name+"Sum")
    b.comparator(name+"Trip",name,threshold)
    return clean(b,name+"Trip")


def shape(b,name,event):
    # Fixed discharge pulse starts a separate constant-RC width discriminator.
    b.timer(name+"start",event)
    b.rc(name+"rise","R1M","+REF to "+name+"RC")
    b.rc(name+"hold","C10",name+"RC to ground")
    b.rc(name+"guard","R1",name+"RC to "+name+"low",6)
    b.mux(name+"low",name+"start","GND")
    b.comparator(name+"wide","duration",name+"RC")
    # One arming edge per cue. The first falling window ends the cue for good.
    window=b.either(name+"start",name+"wide")
    latched=b.reg(name+"active","5V",b.delay(name+"start",name+"arm"),b.both(window,"RUN"))
    b.gate(name+"wide",latched,"no"+name)
    b.gate("no"+name,"no"+name,name)


def punctuation(b,v):
    inhibit(b)
    hit=edge(b,clean(b,"TRIG"),"hit",slow=True)
    armed=b.reg("armed","5V",hit)
    erase=b.either(b.neg(armed),hit)
    # Sample pre-hit state before clearing QUIET.
    back=b.reg("answer","QUIET",hit)
    clear=b.both("RUN",b.neg(b.delay(hit,"lateHit")))
    blend(b,"half","+REF","GND")
    blend(b,"duration","half","WIDTH")
    b.amp("floorRef","CREF")
    blend(b,"waitLevel","WAIT","DEPTH","floorRef")
    b.inv["QUIET"]="notQUIET"  # register complement
    crossed=ramp(b,"silence","QUIET",erase,"waitLevel")
    b.reg("QUIET",armed,crossed,clear)
    shape(b,"GAP","QUIET")
    shape(b,"BACK",b.both(back,b.delay(hit,"readAnswer")))
    if v=="A":
        b.invert("reverseRate",[("RATE","R100")])
        blend(b,"cycle","+REF","+REF","reverseRate","GND","GND")
        b.inv["FILLstart"]="notFILLstart"
        b.inv["reload"]="notreload"
        clearCycle=b.either(b.neg("QUIET"),"FILLstart")
        # Hold the return through a separate longer reset interval.
        clearCycle=b.either(clearCycle,"reload")
        again=ramp(b,"osc","GND",clearCycle,"cycle")
        b.timer("reload",again,"R100","C100")
        shape(b,"FILL",b.both(again,"QUIET"))
    if v=="B":
        blend(b,"extraTime","LONG","floorRef","GND")
        b.inv["stopped"]="notstopped"  # use the D register complement
        crossed=ramp(b,"extra","stopped",b.neg("QUIET"),"extraTime")
        b.reg("stopped","5V",crossed,"QUIET")
        shape(b,"STOPCUE","stopped")
    b.edge("time","path","ramp reset, steering and pulse starts","5 V logic")
    b.edge("path","time","silenceTrip, width windows"+{"Core":"","A":", oscTrip","B":", extraTrip"}[v],"5 V comparator")
