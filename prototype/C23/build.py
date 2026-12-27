"""C23 design obligations. Use the accepted pilot helpers and the v1 recipe API."""
import sys
from pathlib import Path
from runpy import run_path
import json

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from proposals import study, report, summary

# Restrict the pilot's sibling imports to its own module directory.
sys.path.insert(0, str(HERE.parent / "C22"))
pilot = run_path(str(HERE.parent / "C22/build.py"))
sys.path.pop(0)
storage = run_path(str(HERE.parent / "C01/parts.py"))["lane_store"]
api = pilot["api"]
R1, R10, R20, R51, R100, R1M = "C106235 C98220 C105575 C861458 C14675 C105578".split()
NF, TEN, UF, BULK = "C163508 C85973 C15849 C13585".split()
AMP, SW, NAND = "C2057327", "mux", "nand"


def sar():
    item = dict(manufacturer="Texas Instruments", mpn="ADS8689IPWR", suffix="ADS8689IPWR",
                supplier="DigiKey", order_code="296-48486-2-ND", package="TSSOP-16 (PW)",
                value_spec="16-bit 100 kSPS single-ended SAR", rating="AVDD 4.75–5.25 V, DVDD 1.65 V to AVDD, internal 4.096 V",
                tolerance="INL ±1.2 LSB max under specified conditions", assembly="unresolved",
                rationale="Protected bipolar input, internal reference and SPI with conversion status",
                gaps=[dict(field="assembly", consequence="No standard process confirmed",
                           resolve="Check JLCPCB exact suffix then Global Sourcing then consignment"),
                      dict(field="application", consequence="Loss of reference can invalidate data despite input protection",
                           resolve="Verify sequencing, biased capacitance, reference faults, settling and calibration")])
    def claim(keys):
        return " · ".join(k+"="+item[k] for k in keys.split())
    return item, [
        dict(id="sar-ti", authority="manufacturer", url="https://www.ti.com/lit/ds/symlink/ads8689.pdf",
             revision="SBAS633E, August 2022", locator="Table 5-1, §§6.1–6.8, 7.3.2–3, 7.4–5, 8.3–4, PW addendum",
             conditions=claim("manufacturer mpn package suffix value_spec tolerance rating")+" · nominal 5 V analog and 3.3 V digital with internal reference for performance table",
             date="2026-12-27", verdict="NEEDS BENCH"),
        dict(id="sar-order", authority="supplier",
             url="https://www.digikey.de/en/products/detail/texas-instruments/ADS8689IPWR/6600062",
             revision="Product page 2026-12-27", locator="Manufacturer product number, tape and reel, supplier device package",
             conditions=claim("manufacturer mpn package supplier order_code")+" · identity only",
             date="2026-12-27", verdict="CONFIRMED - distributor identity only")]


class Memory(pilot["Build"]):
    def __init__(self, expected):
        self.expected = expected
        self.key = expected["key"]
        self.num = int(self.key[1:4])
        self.a, self.b = self.key.endswith("-A"), self.key.endswith("-B")
        self.cpu = self.num in (111, 112, 114)
        self.n = 5 if self.num in (112, 114) else 4
        self.lanes = range(1, self.n+1)
        self.plan = dict(version=1, calls=[], local=[], extras=[])
        self.jobs, self.blocks, self.edges, self.signals, self.controls = {}, [], [], [], {}
        self.details = study(self.num, self.key.split("-")[1])

    def local(self, uid, block, code, kind, role, terminals, **extra):
        if code not in ("sar", "hold"):
            return super().local(uid, block, code, kind, role, terminals, **extra)
        selection, sources = sar() if code == "sar" else storage()
        self.plan["local"].append(dict(id=uid, reason=role, test=self.details["experiment"]["procedure"],
            need=dict(id=uid, block=block, kind=kind, role=role, terminals=terminals),
            selection=selection, sources=sources, **extra))

    def follower(self, source, dest):
        self.job("route", AMP, dest+" unity, minus at output, plus "+source)

    def twice(self, uid, source):
        self.rc(uid+"Back", "route", R51, "gain feedback", uid+" to "+uid+" minus")
        self.rc(uid+"Foot", "route", R51, "gain return", uid+" minus to ground")
        self.job("route", AMP, uid+" gain two, plus "+source+", minus local feedback divider")

    def digital_line(self, label, dst="route"):
        self.path("time", dst, label, "3V2 output, cold low")
        self.rc(label+"Idle", dst, R100, "reset low", label+" to ground", 3.4)

    def toggle(self, label, action, up, down):
        cid = "t"+label
        self.control(cid, "hand", action, "maintained ON–ON", down+" suggested, retain lever",
                     "10 kΩ at 3V2, up grounds sense", [up, down])
        self.call("toggle", "hand", cid, control=cid)
        self.path("hand", "time", label, "active low, 1 kΩ to GPIO")

    def processor(self):
        self.call("processor", "time", "brain")
        if self.num == 112:
            self.call("reference", "route", "precision")  # ROWREF only
        self.path("time", "sense", "3V2", "GPIO clamps and converter supply")
        self.path("sense", "hand", "3V2", "control supply")
        self.path("sense", "route", "3V2", "converter supply")
        for i in self.lanes:
            self.digital_line("L"+str(i), "hand")
        self.adc()
        self.dac()

    def adc(self):
        # The protected input rating is independent of the converter reference.
        self.path("sense","route","5V","ADC analog supply")
        self.rc("AcqLimit","route","C4049550","input isolation","PICK to AIN_P",24)
        self.rc("AcqTank","route",NF,"input filter","AIN_P to AIN_GND",12)
        self.rc("avBleed","route",R10,"unpowered AVDD return","5V to ground")
        for pin, supply in (("AVDD","5V"),("DVDD","3V2"),("REFCAP","REFCAP"),("REFIO","REFIO")):
            ends = supply+" to "+dict(AVDD="AGND",DVDD="DGND").get(pin,"REFGND")
            if pin != "REFIO":
                self.rc(pin,"route",UF,"SAR high frequency bypass",ends)
            for i in range(1 if pin=="REFIO" else 2):
                self.rc(pin+"Bulk"+str(i),"route",BULK,"SAR reservoir",ends)
        self.local("sar16","route","sar","ic","capture PICK on CNV rise",
                   "1 DGND, 2 AVDD 5V, 3 AGND, 4 REFIO, 5 REFGND, 6 REFCAP, 7 AIN_P, "
                   "8 AIN_GND, 9 SAR_RUN active low reset, 10 SDI ground, 11 CNV, 12 SCK, "
                   "13 BIT, 14 open, 15 RVS, 16 DVDD 3V2, all grounds common",
                   rails={"AVDD":"AVDD","DVDD":"DVDD"}, programming=None,
                   allocation=dict(instance="sar16",capacity=1,used=[dict(slot="7/8",function="PICK via AcqLimit")],
                                   unused=[],bypass=["AVDD","DVDD"]))
        for name in ("CNV","SCK"):
            self.digital_line(name)
        self.path("time","route","SAR_RUN","3V2, low resets ADC")
        self.rc("sarReset","route",R10,"power-on reset","SAR_RUN to ground",3.4)
        self.path("route","time","RVS","3V2 conversion status")
        self.rc("rvsBias","time",R100,"idle status","RVS to ground",3.4)
        self.path("route","time","BIT","3V2 SAR result, MSB first")
        self.rc("bitBias","time",R100,"idle data","BIT to ground",3.4)
        self.path("route","time","AVCheck","half AVDD monitor")
        self.rc("avTop","route",R51,"AVDD sense","5V to AVCheck")
        self.rc("avFoot","route",R51,"AVDD sense","AVCheck to ground")
        self.rc("avC","time",NF,"monitor reservoir","AVCheck to ground",3.4)
        self.local("avClamp","time","C47546","discrete","GPIO clamp","1 ground, 2 3V2, 3 AVCheck")

    def dac(self):
        pair = {111:["NOW","LAST"],112:["COPY"],114:["LOOP","OLD"]}[self.num]
        self.ic("pair","route","dac","1/5 3V2, 3/4/7 ground, 6 SCL, 8 SDA, 10 VREFIO, 2 DA, 9 DB",
                {"3V2":3.4},["2","9"],pair,"zero shadow, output isolated")
        self.rc("DACbulk","route",UF,"DAC local supply","1 to ground",3.4)
        self.rc("DACfilter","route",UF,"internal reference","10 to ground",2.6)
        for net in ("SDA","SCL"):
            self.path("time","route",net,"open drain I²C at 3V2")
            self.rc(net+"Pull","route","C4049550","bus pull-up",net+" to 3V2",3.4)
        self.path("route","time","SDA","ACK and readback")
        self.digital_line("ALLOW")
        for j, name in enumerate(pair):
            pin = "D"+"AB"[j]
            self.path("route","time",pin+"Check","0–2.5 V monitor")
            self.rc(pin+"Tap","route",R1,"monitor isolation",pin+" to "+pin+"Check",3.4)
            self.rc(pin+"CheckC","time",NF,"monitor charge",pin+"Check to ground",3.4)
            self.twice("X"+name,pin)
            self.job("route", SW, "X"+name+" / ALLOW / "+name)
            self.rc(name+"Mute","route",R1M,"mute return",name+" to ground")
            self.output(name,self.details["voices"][j],"zero when inhibited","0–5 V",True)

    def p111(self):
        self.path("sense","hand","IN1–4","independent buffered DC")
        self.path("hand","route","GAIN1–4 and L1–4","attenuated inputs and one-hot selection")
        for i in self.lanes:
            k=str(i)
            self.sense("IN"+k,"Source for slot "+k,span="0–5 V")
            self.slider(i,"GAIN","Scale IN"+k+" before sampling","1 ground, 3 IN"+k+" buffer","up 0–1")
            self.job("route",SW,"GAIN"+k+" wiper / L"+k+" / BUS")
            if self.a:
                self.toggle("KEEP"+k,"Protect future recall on slot "+k,"KEEP","REC")
        self.rc("busIdle","route",R1M,"break bias","BUS to ground")
        self.follower("BUS","PICK")
        if self.b:
            for name in ("NOW","LAST"):
                self.follower(name,"copy"+name)
            for j, ends in enumerate(("copyNOW to plus","plus to ground","copyLAST to minus","DIFF to minus")):
                self.rc("delta"+str(j),"route",R51,"difference ratio",ends,10)
            self.job("route",AMP,"DIFF, plus half copyNOW, minus copyLAST and feedback junction")
            self.output("DIFF","NOW minus LAST before jack limits","zero at inhibit","−5 to +5 V",True)

    def p112(self):
        self.sense("PEN","Candidate ink on every armed visit",span="0–5 V")
        if self.a:
            self.sense("WIPE","Latch one pending fader restore on rise",gate=True)
        self.path("route","hand","ROWREF","buffered 5 V for five tracks")
        self.follower("+REF","ROWREF")
        self.path("hand","route","V1–5, L1–5","wipers and live one-hot")
        for i in self.lanes:
            k=str(i)
            self.slider(i,"V","Live value and initial mark "+k,"1 ground, 3 ROWREF","up 0–5 V")
            self.toggle("INK"+k,"Record PEN on visit "+k,"INK","HOLD")
            self.digital_line("R"+k)
            self.job("route",SW,"V"+k+" / L"+k+" / LIVE")
            self.job("route",SW,"V"+k+" / R"+k+" / INITBUS")
        self.digital_line("PENEN")
        self.job("route",SW,"buffered PEN / PENEN / INITBUS")
        self.rc("initIdle","route",R1M,"open input bias","INITBUS to ground")
        self.rc("liveIdle","route",R1M,"live bias","LIVE to ground")
        self.follower("INITBUS","PICK")
        self.output("LIVE","Follow selected track between visits","zero during prime","0–5 V",True)
        if self.b:
            self.digital_line("WROTE","out")
            self.output("WROTE","1 ms pulse after committed PEN write including equal code","low","0 or 3.2 V")

    def p114(self):
        self.sense("IN","New component of the overdub",span="0–5 V")
        self.sense("HOLD","High blocks replacement in every slot",gate=True)
        self.follower("IN buffer","PICK")
        if self.a:
            self.sense("UNDO","Latch a boundary restore request on rise",gate=True)
        if self.b:
            self.toggle("ODD","Permit only odd laps when raised","ODD","ALL")
        for i in self.lanes:
            k=str(i)
            self.slider(i,"DUB","Fraction admitted at visit "+k,"1 ground, 3 limited TOP"+k,"up 0–100%")
            self.rc("top"+k,"hand",R1,"ADC headroom","3V2 to TOP"+k,3.4)
            self.rc("iso"+k,"hand",R1,"ADC isolation","DUB"+k+" wiper to WEIGHT"+k,3.4)
            self.rc("acq"+k,"time",TEN,"ADC reservoir","WEIGHT"+k+" to ground",3.4)
            self.path("hand","time","WEIGHT"+k,"0–3.15 V travel")


    def logic(self, dest, a, b=None, block="route"):
        self.job(block,NAND,f"{a} / {b or a} / {dest}")

    def both(self, dest, a, b, block="route"):
        self.logic("/"+dest,a,b,block)
        self.logic(dest,"/"+dest,block=block)

    def counter(self):
        def gate(dest, a, b=None):
            self.logic(dest,a,b,"time")
        self.ic("wheel","time","count","16 +5 V, 8/13 ground, 14 TICK, 15 RESET, 12 open",
                {"5V":5.25},"3 2 4 7 10 1 5 6 9 11".split(),
                ["lane 4","lane 1","lane 2","lane 3","wrap"])
        for tag, source, r, c in [("READY","5V",R100,UF),("DELAY","CLK",R10,NF),("WRAP","Q4",R10,NF)]:
            self.rc(tag+"R","time",r,"timing feed",source+" to "+tag)
            self.rc(tag+"C","time",c,"timing reservoir",tag+" to ground")
        self.local("restart","time","diode","discrete","restart","anode READY, cathode 5V")
        gate("/RST","RST")
        gate("INIT","READY","/RST")
        gate("RUN","INIT")
        gate("/WRAP","WRAP")
        gate("RESET","RUN","/WRAP")
        gate("/DELAY","DELAY")
        gate("/CLK","CLK")
        gate("NOTLOW","/CLK","/DELAY")
        gate("LOW","NOTLOW")
        gate("/SET","LOW","RUN")
        gate("ARM","/SET","/ARM")
        gate("/ARM","RUN","ARM")
        gate("RAW","/DELAY")
        self.both("TICK","RAW","ARM","time")
        # Latch the first accepted rise. Q0 before the first step is only a parked address.
        gate("/HIT","TICK","RUN")
        gate("SEEN","/HIT","/SEEN")
        gate("/SEEN","RUN","SEEN")
        self.path("time","route","INIT","reset discharge")
        self.path("time","route","SEEN","first visit latch")
        for i in self.lanes:
            k=str(i)
            q="Q"+str(i%4)
            self.rc("lateR"+k,"time",R10,"break delay",q+" to late"+k)
            self.rc("lateC"+k,"time",NF,"break delay","late"+k+" to ground")
            self.both("L"+k,q,"late"+k,"time")
            self.path("time","hand","L"+k,"5 V delayed make")
        self.path("hand","route","L1–4","stage select")
        self.logic("RUNF","INIT")
        self.both("ACTIVE","RUNF","SEEN")
        # Assert blank before the counter moves. Release after wrap and analog discharge.
        self.path("sense","route","CLK","raw conditioned rise")
        self.ic("blank","route","C133954","16 5V, 8 ground, Q/A/B/clear/CX/RXCX, pin 4 QUIET (/Q), 12 open",
                {"5V":5.25},["13/1/2/3/14/15","5/9/10/11/6/7"],
                ["BLANK / ground / CLK / RUNF / blank timing pair"],
                "A B clear ground, outputs and timing pins open")
        self.rc("blankR","route",R100,"inhibit width","5V to pin 15")
        self.rc("blankC","route",TEN,"inhibit width","pin 14 to pin 15")
        self.both("BEAT","ACTIVE","QUIET")

    def cells(self, prefix, read, track):
        self.sense("IN","Common buffered charge source",span="0–5 V")
        for i in self.lanes:
            k=str(i)
            cap="C"+k
            tap=prefix+k
            self.both("G"+k,"L"+k,track)
            self.rc("limit"+k,"route","C4049550","charge current","IN buffer to feed"+k,12)
            self.job("route",SW,"feed"+k+" / G"+k+" / "+cap)
            self.rc("store"+k,"route","hold","independent memory",cap+" to ground",12)
            self.follower(cap,tap)
            self.rc("reset"+k,"route",R10,"discharge","dump"+k+" to ground",12)
            self.job("route",SW,cap+" / DUMP / dump"+k)
            self.rc("select"+k,"route",R1,"selector collision limit",tap+" to pick"+k,6)
            self.job("route",SW,"pick"+k+" / L"+k+" / "+read)
            self.output(tap,("Continuously leaking value " if self.num==113 else "Track then retain ")+k,
                        "reset discharges to zero","0–5 V",True)
        self.rc("quiet","route",R1M,"break bias",read+" to ground",12)
        self.output(read,"Follow selected tap through the whole beat","reset selects discharged tap 4","0–5 V",True)

    def local_gate(self, label):
        # These level detectors feed the front logic directly, unlike the clock.
        edge = self.edges[-1]
        assert edge["signal"] == label
        self.signals.remove(edge)
        edge.update(destination="route", input="route "+label)

    def p113(self):
        self.sense("LOAD","High admits IN for the active stage, including a stopped clock",gate=True)
        self.local_gate("LOAD")
        if self.a:
            self.sense("DRY","High drains all cells and vetoes LOAD",gate=True)
            self.local_gate("DRY")
            self.logic("/DRY","DRY")
            self.logic("DUMP","RUNF","/DRY")
            self.both("WET","LOAD","/DRY")
        else:
            self.logic("DUMP","RUNF")
        self.both("TRACK","BEAT","WET" if self.a else "LOAD")
        self.cells("CELL","READ","TRACK")
        self.path("route","hand","CELL1–4","buffered taps")
        self.path("hand","route","LOSS1–4","local bleed targets")
        for i in self.lanes:
            k=str(i)
            self.slider(i,"LOSS","Increase the loss rate of CELL"+k,"1 CELL"+k+" buffer, 3 ground",
                        "up from residual leak to nominal 100 ms time constant")
            self.follower("LOSS"+k+" wiper","bleed"+k)
            self.rc("leak"+k,"route",R1M,"continuous return","C"+k+" to bleed"+k,12)
            if self.b:
                self.rc("mean"+k,"route",R51,"equal vote","CELL"+k+" buffer to MEAN",12)
        if self.b:
            self.output("MEAN","Average all four buffered memories continuously","zero after reset","0–5 V",True)

    def ramp(self, name, enable, threshold):
        # Complementary latch outputs. A crossing can set DONE once per enable.
        self.logic("reset"+name,enable)
        self.rc(name+"R","route",R1M,"ramp feed","5V to ramp"+name)
        self.rc(name+"C","route","hold","timing capacitor","ramp"+name+" to ground")
        self.job("route",SW,"ramp"+name+" / reset"+name+" / foot"+name)
        self.rc(name+"Foot","route","z","dump current","foot"+name+" to ground")
        self.rc(name+"Pull","route","C99782","threshold pull","5V to crossed"+name)
        self.logic("/set"+name,enable,"crossed"+name)
        self.logic("done"+name,"/set"+name,"/done"+name)
        self.logic("/done"+name,enable,"done"+name)
        return "crossed"+name+" / "+threshold+" / ramp"+name

    def p115(self):
        self.logic("DUMP","RUNF")
        # Track ends follow the ramp rail. Buffers keep the four tracks off the ladder.
        for j in range(6):
            self.rc("end"+str(j),"route",R10,"travel ladder",
                    ("ground" if j==0 else "T"+str(j))+" to "+("5V" if j==5 else "T"+str(j+1)))
        self.follower("T1","LOWEND")
        self.follower("T5","HIGHEND")
        self.path("route","hand","LOWEND and HIGHEND","buffered aperture rails")
        self.path("hand","route","OPEN1–4","threshold wipers")
        for i in self.lanes:
            k=str(i)
            self.slider(i,"OPEN","Lengthen tracking for H"+k,"1 LOWEND, 3 HIGHEND","up ≈18–179 ms")
            self.job("route",SW,"OPEN"+k+" / L"+k+" / LENGTH")
        self.rc("lengthIdle","route",R1M,"break default","LENGTH to ground")
        jobs=[]
        if self.a:
            self.local("kLAG","hand","C5830005","front","continuous",
                       "1 LOWEND, 3 HIGHEND, 2 common onset threshold",control="kLAG")
            self.control("kLAG","hand","Postpone every opening","CW ≈18–179 ms",
                         "physical setting, no click","100 kΩ linear")
            self.path("hand","route","LAG","onset threshold")
            jobs.append(self.ramp("Lag","BEAT","LAG wiper"))
            self.both("GO","BEAT","doneLag")
        opening="GO" if self.a else "BEAT"
        jobs.append(self.ramp("Open",opening,"LENGTH"))
        self.ic("compare","route","C2869777","8 VCC, 4 ground, collector/minus/plus",
                {"VCC":12},["1/2/3","7/6/5"],jobs,"plus ground, minus LOWEND, collector open")
        self.both("TRACK",opening,"/doneOpen")
        self.cells("H","SCAN","TRACK")
        self.both("SHUT","RAW_CLOSE","ACTIVE")
        self.ic("close","route","C133954","16 5V, 8 ground, Q/A/B/clear/CX/RXCX, 4/12 open",
                {"5V":5.25},["13/1/2/3/14/15","5/9/10/11/6/7"],
                ["RAW_CLOSE / TRACK falling / 5V / RUNF / close timing pair"],
                "A B clear grounded, timing and outputs open")
        self.rc("closeR","route","C163425","closure pulse","5V to pin 15")
        self.rc("closeC","route",TEN,"closure pulse","pin 14 to 15")
        self.output("SHUT","One positive pulse on tracking fall","low","0 or 5 V")
        if self.b:
            self.output("AIR","Gate follows TRACK including early cut","low","0 or 5 V")

    def finish(self):
        self.common()
        for cid in ("iRST","iHOLD","iDRY","iLOAD"):
            if cid in self.controls:
                self.controls[cid]["range"]="0–5 V, level"
        for cid in ("iWIPE","iUNDO"):
            if cid in self.controls:
                self.controls[cid]["range"]="0–5 V, rising edge"
        if not self.cpu:
            next(b for b in self.blocks if b["id"]=="time")["topology"]="Decoded wheel, reset priority and qualified address"
        else:
            next(b for b in self.blocks if b["id"]=="time")["topology"]="Timestamped scheduler with shadow registers"
        if self.num==111:
            self.edges[:] = [e for e in self.edges if e["signal"]!=self.details["inputs"]]
        next(b for b in self.blocks if b["id"]=="route")["domain"]="mixed"
        for (block, code), jobs in self.jobs.items():
            for j in range(0,len(jobs),4):
                self.ic(block+code+str(1+j//4),block,code,pilot["HEAD"][code],
                        {"5V":5.25} if code==NAND else pilot["DUAL"],pilot["PINS"][code],
                        jobs[j:j+4],pilot["PARK"][code])
        for j in range(0,len(self.signals),2):
            group=self.signals[j:j+2]
            signals=[e["signal"] for e in group]
            if "GND" not in signals:
                self.path("rack","sense","GND","return")
                group.append(self.edges[-1])
                signals.append("GND")
            uid="link"+str(1+j//2)
            for edge in group:
                edge["link"]=uid
            self.call("stack","rack",uid,other="sense",signals=signals)
        for edge in self.edges:
            if edge["link"] is None and edge["signal"]=="SDA":
                edge["link"]=next(e["link"] for e in self.signals if e["signal"]=="SDA")
        self.hardware()
        out=api["expand"](self.plan,{b["id"]:b["board"] for b in self.blocks},self.key+".csv")
        for b in self.blocks:
            b["instances"]=[n["id"] for n in out["population"]["needs"] if n["block"]==b["id"]]
        for k,c in self.controls.items():
            c["instance"]=out["front"][k]
        row=dict(scope="proposal",version=1,key=self.key,family=self.expected["family"],hold=True,
                 tests="NOT RUN",delta=self.expected["delta"],analysis=self.key+".md",
                 controls=list(self.controls.values()),supplemental=[],
                 diagram=dict(blocks=self.blocks,edges=self.edges,drawing=self.key+".md"),
                 population=out["population"],sources=out["sources"],
                 patch=self.details["patch"],experiment=self.details["experiment"])
        md=report(row,self)
        check_circuit(row,self.expected)
        api["reconcile"](row,self.plan)
        return row,md+"\n"+api["table"](row)

    def hardware(self):
        def extra(uid,category,description,qty,controls=None):
            if qty:
                self.plan["extras"].append(dict(id=uid,category=category,description=description,
                                                qty=qty,controls=controls or []))
        for prefix, item in [("i","Black jack nut and silver washer"),("o","Red jack nut and silver washer"),
                             ("t","Lever nut, washer and 1.4 mm spacer"),("k","Jtung LS10125ZW D knob")]:
            ids=[k for k in self.controls if k.startswith(prefix)]
            extra(prefix+"Finish","finish",item,len(ids),ids)
        for uid,name,qty in [("panel","Grounded 3U aluminium panel, 1.5 mm",1),("stud","12 mm insulated post",4),
                             ("screw","Stack screw",8),("fix","Rack screw and washer",2)]:
            extra(uid,"mechanical",name,qty)
        extra("busLead","lead","Keyed 10-contact ribbon",1)
        if self.cpu:
            extra("service","lead","Removable SWD lead",1)


def files():
    rows, plans = {}, {}
    for key,expected in catalog()[1].items():
        if expected["circuit_group"]=="C23":
            b=Memory(expected)
            row,md=b.finish()
            rows[key],plans[key]=row,b.plan
            yield row["analysis"],md
            yield row["population"]["csv"],api["expanded_csv"](row)
    assert len(rows)==15
    yield "interfaces.csv",pilot["interfaces"](rows)
    yield "README.md",summary(list(rows.values()))
    for name,data in [("records",list(rows.values())),("recipes",plans)]:
        yield name+".json",json.dumps(data,ensure_ascii=False,indent=2)+"\n"


if __name__=="__main__":
    for name,text in files():
        target=HERE/name
        if "--check" in sys.argv:
            if target.read_bytes()!=text.encode():
                raise ValueError("Drift in "+name)
        else:
            target.write_text(text,encoding="utf-8")
