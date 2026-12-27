"""Signal obligations for the gesture instruments. All levels referenced to rack return."""
from pathlib import Path
import json
from prototype.C01.parts import Build


class Gesture(Build):
    def run(self, reset=None):
        self.rc("por","R100","5V to POR",block="time")
        self.rc("porC","C1u","POR to ground",block="time")
        self.gate("POR",self.neg(reset) if reset else "5V","STOP")
        self.gate("STOP","STOP","RUN")
        self.inv.update(STOP="RUN",RUN="STOP")

    def invsum(self, name, *signals):
        return self.invert(name, [(s, "R100") for s in signals])

    def pair(self, name, a, b):
        self.rc(name+"a", "R100", a+" to "+name+" tap", 12)
        self.rc(name+"b", "R100", b+" to "+name+" tap", 12)
        return self.amp(name, name+" tap")

    def half(self, name, *signals, isolate=True):
        """Precision positive part of the negative sum. Isolate the diode node."""
        for j, source in enumerate(signals):
            self.rc(name+"feed"+str(j), "R100", source+" to "+name+" virtual earth", 12)
        self.rc(name+"fb", "R100", name+" rectified bus to virtual earth", 12)
        self.rc(name+"comp", "C22p", name+" drive to virtual earth", 12)
        self.part(name+"D", "path", "C2500", "discrete", "Forward and standby paths",
                  name+" 1 virtual earth, 3 drive, 2 rectified bus")
        self.amp(name+" drive", "GND", name+" virtual earth")
        if not isolate:
            return name+" rectified bus"
        return self.amp(name, name+" rectified bus")

    def magnitude_negative(self, name, src):
        pos = self.half(name+"Neg", src)
        return self.invsum(name, src, pos, pos)

    def store(self, name, src, sample, clear):
        self.rc(name+"R", "R15", src+" to "+name+" source", 12)
        self.mux(name+" source", sample, name+" memory")
        self.rc(name+"zero", "R15", "GND to "+name+" clear", 12)
        self.mux(name+" clear", clear, name+" memory")
        self.cap(name)
        self.amp(name, name+" memory")

    def cap(self, name):
        self.part(name+"C","path","laneStore","passive","Low-loss storage",
                  name+" memory to GND",limits={"V":50},stress=12)

    def matched_arm(self, name, terminals, *, peak=False):
        mpn="RT0603BRD0710KL"
        fields=dict(manufacturer="YAGEO",mpn=mpn,suffix=mpn,package="0603",value_spec="10 kΩ",
                    tolerance="±0.1%",rating="100 mW at 70 °C, 75 V maximum",assembly="unresolved",
                    supplier="JLCPCB",order_code="C95204",rationale="Limit peak comparison error" if peak else "Bound lead threshold imbalance",
                    gaps=[dict(field="assembly",consequence="Process not confirmed",
                               resolve="Confirm C95204 for JLCPCB assembly, then Global Sourcing or consignment")])
        root=Path(__file__).resolve().parents[2]
        owner=root/".claude/skills/component-yageo-rt-precision-resistors/sources.json"
        refs=[]
        for source in json.loads(owner.read_text())["sources"]:
            if source["record_id"]!="rec-rt0603brd0710kl":
                continue
            primary=source["authority_class"]=="MANUFACTURER_PRIMARY"
            assert source["availability"]=="AVAILABLE"
            keys="manufacturer mpn package "+("suffix value_spec tolerance rating" if primary else "supplier order_code")
            refs.append(dict(id=source["source_id"],authority="manufacturer" if primary else "supplier",
                url=source["authoritative_url"],revision=source["revision"],locator=source["locator"],
                date=source["retrieval_date"],conditions=" · ".join(k+"="+fields[k] for k in keys.split()),
                verdict="PASS - primary-source confirmed" if primary else "CONFIRMED - distributor identity only"))
        self.plan["local"].append(dict(id=name,reason="Keep both peak thresholds above equality" if peak else "Keep lead hysteresis larger than divider imbalance",
            test="Check equal-voltage crossing from both directions over common-mode range",
            need=dict(id=name,block="path",role="Peak comparison arm" if peak else "Lead comparison arm",kind="passive",terminals=terminals),
            selection=fields,sources=refs,limits=dict(ohm=10000,pct=.1,V=75,W=.1),stress=12))

    def mult(self, x, y):
        mpn = "AD633ARZ-R7"
        fields = dict(manufacturer="Analog Devices", mpn=mpn, suffix=mpn, package="SOIC_N-8 R-8",
                      value_spec="XY/10 V + Z", tolerance="±2% full-scale total error at ±15 V, 25 °C",
                      rating="±8…18 V operating", assembly="unresolved", supplier="LCSC", order_code="C77810",
                      rationale="Four-quadrant DC transfer with a distinct summing input",
                      gaps=[dict(field="assembly", consequence="No process acceptance",
                                 resolve="Check exact reel at JLCPCB then Global Sourcing and consignment"),
                            dict(field="derated error", consequence="Residual at null can open MASK",
                                 resolve="Measure feedthrough and offsets at ±11.3 V including both polarities")])
        def source(key, authority, url, rev, loc, names, status):
            return dict(id=key, authority=authority, url=url, revision=rev, locator=loc, date="2026-12-27",
                        conditions=" · ".join(n+"="+fields[n] for n in names.split()), verdict=status)
        refs = [source("product-spec","manufacturer","https://www.analog.com/media/en/technical-documentation/data-sheets/ad633.pdf",
                       "Rev K","pp 3, 5 Table 5, ordering guide",
                       "manufacturer mpn package suffix value_spec rating tolerance","PASS - primary-source confirmed"),
                source("product-order","supplier","https://www.lcsc.com/product-detail/C77810.html",
                       "Listing reviewed 2026-12-27","Part number, package, manufacturer",
                       "manufacturer mpn package supplier order_code","CONFIRMED - distributor identity only")]
        pins = "7 X1 "+x+", 8 X2 GND, 1 Y1 "+y+", 2 Y2 GND, 3 VEE, 4 Z GND, 5 W raw, 6 VCC"
        rails = {r:self.rc("product"+r,"C100","Product "+r+" to GND",12) for r in ("VCC","VEE")}
        self.plan["local"].append(dict(id="product",reason="Preserve the signs of both operands",
            test="Sweep both zeros independently and test four quadrants",
            need=dict(id="product",block="path",role="DC multiplier",kind="ic",terminals=pins),
            selection=fields,sources=refs,rails=rails,programming=None,
            allocation=dict(instance="product",capacity=1,used=[dict(slot="XY",function=pins)],
                            unused=[],bypass=list(rails.values()))))


def velocity(b, v):
    b.rc("diffC","C1u","PLAY to AC",6)
    b.rc("diffR","R10","AC to derivative virtual ground",6)
    b.rc("diffF","R100","slope to feedback midpoint",12)
    b.rc("diffF2","R100","feedback midpoint to derivative virtual ground",12)
    b.rc("diffPole","C100","slope to derivative virtual ground",12)
    b.amp("slope","GND","derivative virtual ground")
    b.invert("speed",[("SENSE","R51"),("BIAS","R1M")],"R51")
    b.invsum("reverse","speed")
    b.rc("guardFeed","R1M","+REF to guard")
    b.rc("guardReturn","R100","guard to GND")
    b.amp("floor","guard")
    b.invsum("sink","DECAY","-REF")  # 5 - DECAY
    b.invsum("tail","sink")
    for name, src in [("UP","reverse"),("DOWN","speed")]:
        b.half(name+"Fast",src,"floor")
        b.rc(name+"attack","R15",name+"Fast to charge feed",12)
        b.part(name+"Pair","path","C2500","discrete","Peak isolation",
               name+" 1 charge feed, 3 memory, 2 open")
        b.rc(name+"release","R100",name+" memory to tail",17)
        b.rc(name+"C","C1u",name+" memory to GND",12)
        b.amp(name+"Held",name+" memory")
        b.invsum(name+"Back",name+"Held")
        b.half(name,name+"Back")
    b.amp("POS","PLAY")
    if v=="Core":
        return
    # Measure hand motion before attenuating the accent path. The precision
    # bus sees only the two 100k summing arms (same load as the P063 cells).
    rise=b.half("rise","slope",isolate=False)
    b.invsum("minusMotion","slope",rise,rise)
    b.invsum("motion","minusMotion")
    b.rc("senseR","R10","motion to active+",12)
    b.rc("sensePad","R10","active+ to GND",6)
    b.rc("senseH","R1M","active collector to active+",6)
    b.rc("tripTop","R10","floor to trip")
    b.rc("tripFoot","R10","trip to GND")
    b.comparator("active","active+","trip")
    b.edge("path","time","active","collector 0/5 V")
    if v=="A":
        b.run("CLEAR")
        b.timer("copy",b.neg("active"),"R37","C100")
        b.timer("erase","notcopy","R37","C100")
        erase=b.either("STOP","erase")
        # A passive catch would spend much of the slow stroke in diode drop.
        # Use the second comparator to stop tracking just before equality.
        for node,source in (("higherPlus","motion"),("higherMinus","peak")):
            b.matched_arm(node+"in",source+" to "+node,peak=True)
            b.matched_arm(node+"pad",node+" to GND",peak=True)
        b.rc("higherH","R1M","higher collector to higherPlus",6)
        b.rc("higherBalance","R1M","higherPlus to GND",6)
        for j in (1,2):
            b.rc("higherRef"+str(j),"R1M","+REF to higherMinus",6)
        b.comparator("higher","higherPlus","higherMinus")
        b.edge("path","time","higher","peak comparison 0/5 V")
        tracking=b.both(b.both("active","higher"),b.both(b.neg(erase),"notcopy"))
        b.rc("topR","R15","motion to protected feed",12)
        b.mux("protected feed",tracking,"peak memory")
        b.cap("peak")
        b.amp("peak","peak memory")
        b.rc("eraseLimit","R15","GND to erase source",12)
        b.mux("erase source",erase,"peak memory")
        b.store("LAST","peak",b.both("copy","RUN"),"STOP")
        b.edge("time","path","track while active AND higher outside copy and erase, copy AND RUN, erase OR STOP, STOP","SPST logic")
    else:
        b.run()
        b.rc("restR","R1M","+REF to rest")
        b.rc("restC","C1u","rest to GND")
        b.rc("restDischarge","R15","rest to discharge source",6)
        inhibit=b.either("active","STOP")
        b.mux("discharge source",inhibit,"GND")
        b.amp("ramp","rest")
        b.rc("dw1","R10","DWELL to level")
        b.rc("dw2","R20","level to +REF")
        b.rc("dw3","R20","level to GND")
        b.rc("restSense","R10","ramp to still+")
        b.rc("restH","R1M","elapsed to still+")
        b.comparator("elapsed","still+","level")
        b.edge("path","time","elapsed","collector 0/5 V")
        b.edge("time","path","reset ramp, qualified STILL","logic 0/5 V")
        b.amp("STILL",b.both("elapsed",b.neg(inhibit)))


def spread(b, v):
    right="RIGHT"
    if v=="B":
        b.invsum("opposite","RCV")
        b.invsum("negRight","RIGHT","AMT")
        right=b.invsum("adjusted","negRight")
    b.pair("middle","LEFT",right)
    b.invsum("transpose","middle","SHIFT")
    b.invsum("MID","transpose")
    b.invsum("negRightSignal",right)
    b.invsum("difference","LEFT","negRightSignal")
    b.magnitude_negative("negGap","difference")
    b.invsum("absolute","negGap")
    # Symmetric comparator pads translate both terminals toward +5 V.
    for node,src,h in [("leader",right,"LEAD"),("other","LEFT","halfRail")]:
        for j,(level,r) in enumerate([(src,"R10"),("+REF","R10"),(h,"R1M")]):
            if r=="R10":
                b.matched_arm(node+str(j),level+" to "+node)
            else:
                b.rc(node+str(j),r,level+" to "+node,12)
    b.pair("halfRail","+REF","GND")
    b.comparator("LEAD","leader","other")


def sweep(b, v):
    b.invsum("backwards","TRAVEL")
    b.invsum("negativePosition","SCAN","DEPTH")
    b.invert("negativeWidth",[("OVER","R100"),("baseWidth","R51")],"R51")
    b.rc("floorTop","R100","+REF to width tap")
    b.rc("floorFoot","R22","width tap to ground")
    b.amp("baseWidth","width tap")
    b.invert("knee",[("-REF","R51"),("SOFT","R100")],"R51")
    for j,(a,z) in enumerate([("GND","third"),("third","twoThirds"),("twoThirds","+REF")]):
        b.rc("ladder"+str(j),"R51",a+" to "+z)
    b.amp("one","third")
    b.amp("two","twoThirds")
    for letter,centre in zip("ABCD",["GND","one","two","+REF"]):
        x=b.invsum(letter+"Pos","negativePosition",centre)
        neg=b.half(letter+"Neg",x,isolate=False)
        raw=b.half(letter+"Raw",x,neg,neg,"negativeWidth",isolate=False)
        b.rc(letter+"Soft","R10",raw+" to "+letter+" rounded")
        b.part(letter+"Limit","path","C2500","discrete","Soft ceiling",
               letter+" 1 rounded, 3 knee, 2 open")
        b.amp(letter+"Zone",letter+" rounded")
    if v=="A":
        b.invsum("negWrap","AZone","DZone")
        b.invsum("wrapped","negWrap")


def interaction(b, v):
    for n,bias in (("X","XA"),("Y","YB")):
        b.invert(n+"minus",[(n,"R51"),(bias,"R100")],"R51")
        b.invsum(n+"drive",n+"minus")
    b.mult("Xdrive","operand" if v=="A" else "Ydrive")
    b.amp("dry","raw")
    b.rc("softSource","R10","dry to curved",8)
    b.part("curveD","path","C2500","discrete","Bipolar rounding",
           "1 and 2 GND, 3 curved")
    b.amp("soft","curved")
    b.magnitude_negative("maskNeg","AMOUNT")
    b.invsum("MASK","maskNeg")
    if v=="B":
        b.invsum("negativeMix","AMOUNT","BASE")
        b.invsum("PROD","negativeMix")
    else:
        b.amp("PROD","AMOUNT")


def mirror(b, v):

    for j,(src,dst) in enumerate(zip(["AXIS","d1","d2","axisTap","d4"],["d1","d2","axisTap","d4","GND"])):
        b.rc("range"+str(j),"R100",src+" to "+dst)
    b.amp("manual","axisTap")
    b.rc("fineTop","R100","FINE to fine tap")
    b.rc("fineFoot","R1","fine tap to GND")
    b.amp("fineTrim","fine tap")
    terms=[("manual","R100"),("fineTrim","R100")]
    if v=="A":
        b.run()
        b.timer("window","SET","R100","C100")
        b.store("capture","NOTE",b.both("window","RUN"),"STOP")
        b.edge("time","path","window AND RUN, STOP","sample and zero, 0/5 V")
        terms.append(("capture","R100"))
    b.invert("negativePivot",terms)
    b.invsum("negativeUp","NOTE","ROOT")
    b.invsum("UP","negativeUp")
    b.invsum("negativeRoot","ROOT")
    b.invsum("reflected","negativePivot","negativePivot","NOTE","negativeRoot")
    if v=="B":
        b.invsum("parallel","negativePivot","negativePivot","negativeUp")


ENGINES={61:velocity,62:spread,63:sweep,64:interaction,65:mirror}
