"""Analog functions and asynchronous control logic. No physical placement."""
from .parts import Local


class Mixer(Local):
    def comparator(self,key,plus,minus):
        # Local tail and speed decisions only. The external gate receivers keep 4.7 kΩ.
        self.job("cmp",key+" open collector, + "+plus+" and − "+minus)
        self.rc(key+"pull","R51","5V to "+key)
        return key

    def sumneg(self,n,*signals,gain="R51"):
        return self.invert(n,[(s,"R51") for s in signals],gain)

    def level(self,control,source=None):
        return self.invert(control+"VC",[(source or control,"R100"),("-REF","R100")],"R51")

    def tia(self,n,feedback="R51",comp="C22p"):
        self.rc(n+"comp",comp,n+" to "+n+" node",12)
        if feedback:self.rc(n+"fb",feedback,n+" to "+n+" node",12)
        return self.amp(n,"GND",n+" node")

    def atten(self,n,src,vc):
        self.cell(n,src,vc,n+" node")
        return self.tia(n)

    def mean(self,n,*signals):
        for i,src in enumerate(signals):
            self.rc(n+"arm"+str(i),"R51",src+" to "+n+" star",22)
        return self.amp(n,n+" star")

    def diff(self,n,a,z):
        for suffix,src,end in [("P",a,"+"),("foot","GND","+"),("M",z,"−"),("FB",n,"−")]:
            self.rc(n+suffix,"R51",src+" to "+n+end,22)
        for suffix in ("foot","FB"):
            self.rc(n+suffix+"Cap","C22p","across "+n+suffix,12)
        return self.amp(n,n+"+",n+"−")

    def select(self,n,a,z,enable):
        # Assert each branch only when immediate and delayed requests agree.
        delayed=self.delay(enable,n+"Stable","R10","C10")
        low=self.both(self.neg(enable),self.neg(delayed))
        high=self.both(enable,delayed)
        for tag,src,en in [("Lo",a,low),("Hi",z,high)]:
            self.rc(n+tag,"R15",src+" to protected "+n+tag,22)
            self.mux("protected "+n+tag,en,n+" tap")
        self.rc(n+"park","R1M",n+" tap to ground",12)
        return self.amp(n,n+" tap")

    def half(self,n,*sources):
        """Negative half-wave of a sum, standby diode limits recovery excursion."""
        for i,s in enumerate(sources):
            self.rc(n+"arm"+str(i),"R51",s+" to "+n+" sense",12)
        self.rc(n+"feed","R51",n+" rectified to "+n+" sense",12)
        self.rc(n+"comp","C22p",n+" driver to "+n+" sense",12)
        self.part(n+"pair","path","C2500","discrete","negative precision rectifier",
                  "1 "+n+" rectified, 3 "+n+" driver, 2 "+n+" sense")
        self.amp(n+" driver","GND",n+" sense")
        return self.amp(n,n+" rectified")


def common(b,v):
    for i,c in enumerate("ABC",1):
        b.atten("minus"+c,"IN"+str(i),b.level(c))
    third="minusC"
    if v=="B":
        b.mux(third,b.neg("OMIT"),"third")
        third="third"
    b.sumneg("AVG",b.mean("negativeMean","minusA","minusB",third))
    # TRIM is fed by local AVG or the switched REF follower.
    b.sumneg("shared",b.atten("negativeBus","TRIM",b.level("REJECT")))
    for i,c in enumerate("ABC",1):
        b.sumneg("DIF"+str(i),"minus"+c,"shared")


def hinge(b,v):
    b.mean("mid","L","R")
    b.sumneg("negMid","mid")
    b.mean("rawSide","L",b.sumneg("negR","R"))
    b.diff("error","low","rawSide")
    b.sumneg("high","error")
    b.invert("cut",[("-REF","R100"),("SPLIT","R100")],"R20")
    b.cell("pole","error","cut","low node")
    b.tia("low",None,"C1")
    if v=="B":
        high=b.select("upper","high","error","CROSS")
    else:
        high="SIDEIN" if v=="A" else "high"
    b.cell("bottom","low",b.level("BASS"),"bands node")
    b.cell("top",high,b.level("AIR"),"bands node")
    b.sumneg("sideMix",b.tia("bands"))
    b.div("widthCV","WIDTH","R100","R10")
    b.sumneg("SIDE",b.atten("minusSide","TRIM","widthCV"))
    b.sumneg("negativeSpread","SIDE","LEAN")
    b.select("spread","negativeSpread","GND","MONO")
    b.sumneg("LEFT","negMid","spread")
    b.sumneg("RIGHT","negMid",b.sumneg("reverse","spread"))


def returns(b,v):
    send=b.level("SEND")
    b.sumneg("drive",b.atten("negDrive","IN",send))
    if v=="A":
        b.sumneg("chain",b.atten("negChain","RETA",send))
        b.select("driveB","drive","chain","ORDER")
    if v=="B":
        b.sumneg("magnitude",b.half("positive","DUCK"),b.half("negative",b.sumneg("back","DUCK")))
        b.rc("peakR","R4","magnitude to detector anode",12)
        b.part("peakD","path","C2500","discrete","peak charge","1 detector anode, 3 envelope, 2 open")
        b.rc("attack","C1u","envelope to GND",12)
        b.rc("release","R100","envelope to GND",12)
        b.amp("duck","envelope")
    b.cell("direct","IN",b.level("DRY"),"dryBus node" if v=="B" else "mix node")
    if v=="B":b.tia("dryBus","R20")
    for n in "AB":
        raw="INV"+n
        flip=b.delay(raw,n+"flip","R100","C100")
        end=b.delay(flip,n+"end","R100","C100")
        ready=b.either(b.both(raw,end),b.both(b.neg(raw),b.neg(end)))
        source=b.select(n+"selected","RET"+n,b.sumneg(n+"negative","RET"+n),flip)
        b.mux("FX"+n,ready,n+"wet")
        b.rc(n+"fadeR","R10",n+"wet to "+n+"rise")
        b.rc(n+"fadeC","C100",n+"rise to ground")
        # During mute isolate the wiper and discharge the rise node explicitly.
        b.rc(n+"down","R10",n+"rise to "+n+"fall")
        b.mux("GND",b.neg(ready),n+"fall")
        b.amp(n+"gain",n+"rise")
        b.cell(n+"return",source,b.level("FX"+n,n+"gain"),"mix node")
    mix=b.tia("mix","R20")
    if v=="B":
        b.div("keyVC","duck","R100","R20")
        # Keep dry outside the detector by splitting the two virtual grounds.
        b.atten("SUMwet",mix,"keyVC")
        b.diff("SUM","SUMwet","dryBus")
    else:b.sumneg("SUM",mix)


def field(b,v):
    # Two negative half-ramps form a hard-limited unipolar position.
    b.sumneg("position",b.half("start","ANGLE","DEPTH"),
          b.sumneg("end",b.half("over","ANGLE","DEPTH","-REF")))
    b.mean("halfRef","-REF","GND")
    b.mean("quarterRef","halfRef","GND")
    b.mean("rearRef","halfRef","-REF")
    for n,ref in enumerate(("quarterRef","halfRef","rearRef"),1):
        b.half("r"+str(n),"CURVE",ref)
    b.sumneg("minusY","CURVE","r2","r2")
    b.sumneg("minusX","CURVE","r1","r1",b.sumneg("p3","r3"),"p3")
    b.sumneg("X","minusX")
    b.sumneg("Y","minusY")
    for n,terms in dict(NW=["minusY"],NE=["quarterRef","X"],SE=["halfRef","Y"],SW=["quarterRef","minusX"]).items():
        b.invert(n+"vc",[(x,"R100") for x in terms],"R20")
    rear="REAR" if v=="A" else "IN"
    b.sumneg("spillSource",b.atten("opposite",rear,b.level("SPILL")))
    for n,opp in zip(("NW","NE","SE","SW"),("SE","SW","NW","NE")):
        b.cell(n+"main","IN",n+"vc",n+" node")
        b.cell(n+"copy","spillSource",opp+"vc",n+" node","R100")
        b.tia(n)
    if v=="B":
        for side,a,z in [("L","NW","SW"),("R","NE","SE")]:
            b.mux(b.mean(side+"mean",a,z),"FOLD",side+" tap")
            b.rc(side+"bias","R1M",side+" tap to ground",12)
            b.amp(side,side+" tap")


def queue(b,v):
    # Delay release before priority. Every stored request is eligible on re-evaluation.
    b.sumneg("holdComplement","-REF","HOLD")
    b.div("holdFloor","+REF","R100","R20")
    b.mean("threshold","holdComplement","holdFloor")
    request={}
    for n in "ABC":
        b.rc(n+"charge","R4","+REF to "+n+" charge")
        b.mux(n+" charge","KEY"+n,n+" hold")
        b.rc(n+"bleed","R1M",n+" hold to GND")
        b.rc(n+"tail","C100",n+" hold to GND")
        b.amp(n+"held",n+" hold")
        b.rc(n+"level","R10",n+"held to "+n+" sense")
        b.rc(n+"regen","R1M",n+"valid to "+n+" sense")
        b.comparator(n+"valid",n+" sense","threshold")
        raw=b.neg(n+"valid")
        request[n]=b.gate(raw,raw,n+"request")
    order="ORDER"
    if v=="A":
        b.rc("por","R100","5V to POR",block="time")
        b.rc("porC","C1u","POR to ground",block="time")
        b.gate("POR","POR","STOP")
        b.gate("STOP","STOP","RUN")
        b.rc("period","R51","tick to clockRC",block="time")
        b.rc("periodC","C10","clockRC to ground",block="time")
        b.gate("clockRC","clockRC","tick")
        b.reg("freeze","LOCK","tick")
        b.reg("locked","freeze","tick")
        b.reg("primed","5V","tick")
        b.reg("armed","primed","tick")
        load=b.both("armed","notlocked")
        def latch(n,src):
            q="stored"+n
            b.reg(n+"first",src,"tick")
            b.reg(n+"sync",n+"first","tick")
            return b.reg(q,b.either(b.both(q,b.neg(load)),b.both(n+"sync",load)),"tick")
        order=latch("direction",order)
        request={n:latch(n,r) for n,r in request.items()}
    a,m,c=request.values()
    anykey=b.either(a,b.either(m,c))
    b.gate(b.neg(anykey),b.neg(anykey),"BUSY")
    first=b.neg(order)
    winners=dict(A=b.both(a,b.either(first,b.neg(b.either(m,c)))),
                 B=b.both(m,b.neg(b.either(b.both(a,first),b.both(c,order)))),
                 C=b.both(c,b.either(order,b.neg(b.either(a,m)))))
    b.level("BED")
    b.mean("midPoint","+REF","GND")
    b.rc("rateSense","R10","FADE to speed sense")
    b.rc("rateHyst","R1M","slow to speed sense")
    b.comparator("slow","speed sense","midPoint")
    fast=b.neg("slow")
    for n in "ABC":
        audible=b.either(winners[n],b.neg("BUSY"))
        src=b.atten(n+"trim","IN"+n,b.level(n))
        # Limit overlap current and never leave a floating target in a steady state.
        for side,sig,enable in [("On","GND",audible),("Bed","BEDVC",b.neg(audible))]:
            b.rc(n+side+"R","R15",sig+" to "+n+side)
            b.mux(n+side,enable,n+" target")
        b.rc(n+"slow","R100",n+" target to "+n+" slew")
        b.rc(n+"fast","R10",n+" target to "+n+" fast pole")
        b.mux(n+" fast pole",fast,n+" slew")
        b.rc(n+"fade","C1u",n+" slew to ground")
        b.cell(n+"final",src,b.amp(n+"cut",n+" slew"),"SUM node")
    b.tia("SUM","R20")
    if v=="B":
        b.invert("allTracks",[(n+"trim","R51") for n in "ABC"],"R20")
        b.diff("REST","allTracks","SUM")


ENGINES={81:common,82:hinge,83:returns,84:field,85:queue}
