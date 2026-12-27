"""Proposed physical obligations. No pin routing or firmware."""
from prototype.C01.parts import Build, API
from prototype.C01.interface import finish
from prototype.shared.contract import ROLES


class Circuit(Build):
    def __init__(self, study, version):
        super().__init__()
        self.study = study
        self.v = version
        self.cpu = study in (117, 119)

    def long(self, q, trigger):
        self.job("time", f"{q} on {trigger} rising at B, A grounded, /CLR RUN, complement not{q}", "time")
        self.rc(q+"r1", "R100", q+" RXCX to "+q+" midpoint", block="time")
        if q == "snapPulse":
            self.rc(q+"r2", "R100", q+" midpoint to tap2", block="time")
            self.rc(q+"r3", "R100", "tap2 to tap3", block="time")
            self.rc(q+"r4", "R100", "tap3 to 5V", block="time")
        else:
            self.rc(q+"r2", "R100", q+" midpoint to 5V", block="time")
        self.rc(q+"cap", "C10", q+" CX to RXCX", block="time")
        self.inv[q], self.inv["not"+q] = "not"+q, q
        return q

    def conditioned(self, signal):
        # Preserve rising polarity and put only one Schmitt input on the collector.
        inverse = self.gate(signal, "5V", signal+"Inv")
        return self.gate(inverse, "5V", signal+"Edge")

    def qualify(self, q, clk, data="5V", long=False, clr="RUN", end=None):
        # B stays low on release of /CLR, even when the external gate is high.
        ack = self.delay(end or q, q+"Ack")
        request = self.reg(q+"Req", data, clk, self.both(clr, self.neg(ack)))
        return self.long(q, request) if long else self.timer(q, request)

    def address(self, n):
        self.rc("powerR", "R100", "5V to readiness", block="time")
        self.rc("powerC", "C1u", "readiness to GND", block="time")
        self.gate(self.neg("readiness"), self.neg("readiness"), "ready")
        self.gate("ready", self.neg("RST"), "STOP")
        self.gate("STOP", "STOP", "RUN")
        self.inv.update(STOP="RUN", RUN="STOP")
        clean = self.gate(self.neg("CLK"), self.neg("CLK"), "clean")
        self.qualify("guard", clean)
        self.reg("active", "5V", "notguard")
        # First edge sees active=0, then the counter steps for each later visit.
        self.reg("step", "active", "guard", self.both("RUN", self.neg("guardAck")))
        self.timer("roll", "Q"+str(n), "R10", "C1")
        reset = self.either("roll", "STOP")
        self.job("count", f"14 step, 13 GND, 15 {reset}. Q0…9 pins 3/2/4/7/10/1/5/6/9/11. "
                 f"Q0…Q{n-1} address in order, Q{n} wraps. Remaining Q and carry 12 open", "time")
        # Delay decode until the ripple reset is complete, before sampling any bus.
        self.delay("guardAck", "settled", "R37", "C1")
        self.reg("visible", "5V", "settled", self.both("RUN", self.neg("guardReq")))
        return [self.both("visible", "Q"+str(i)) for i in range(n)]

    def ceramic(self, name, node):
        self.part(name, "path", "laneStore", "passive", "Low absorption timing store",
                  node+" to ground", limits={"V":50}, stress=8)

    def toggle(self, key):
        self.front("t"+key, "C908280", "2 contact, 1 GND, 3 isolated. Raised closes 2–1 subject to sample check")
        self.rc(key+"Pull", "R10", "5V to "+key+" contact", block="hands")
        self.rc(key+"Filter", "R100", key+" contact to "+key+" filtered", block="hands")
        self.rc(key+"Debounce", "C100", key+" filtered to GND", block="hands")
        self.job("nand", key+" = NAND("+key+" filtered, same)", "hands")

    def decay(self):
        sel = self.address(6)
        self.qualify("write", "notguard", long=True)
        self.timer("HIT", "write", "R100", "C10")
        if self.v == "B":
            self.hold("peakStore", "PEAK", "guard")
        else:
            self.amp("peakStore", "+REF")
        for j, choice in enumerate(sel):
            i, prev = str(j+1), str((j-1)%6+1)
            self.hold("ENV"+i, "peakStore", self.both(choice, "write"), lane=True)
            self.rc("bleed"+i, "R1M", "ENV"+i+" memory to DEC"+i+" return")
            self.rc("mean"+i, "R100", "ENV"+i+" to mean")
            if self.v == "A":
                self.reg("cut"+i, "CUT"+i, "guard")
                kill = self.both(self.both(choice, "write"), "cut"+i)
                self.rc("sink"+prev, "R1", "dump"+prev+" to GND")
                self.mux("dump"+prev, kill, "ENV"+prev+" memory")
        self.amp("MIX", "mean")
        self.edge("time", "path", "STOP, guard, six qualified writes"+(", six predecessor dumps" if self.v=="A" else ""), "5 V logic")
        self.edge("send", "hands", "ENV1…6 before cable drivers", "buffered track excitation")

    def bow(self):
        sel = self.address(4)
        for i, choice in enumerate(sel, 1):
            for prefix, bus in (("V","target"), ("GL","speed")):
                name = prefix+str(i)
                self.rc(name+"Isolate", "R1", name+" to "+name+" protected")
                self.mux(name+" protected", choice, bus)
        self.rc("targetMemory", "C10", "target to ground during address break")
        self.rc("targetReset", "R1", "target drain to GND")
        self.mux("target drain", "STOP", "target")
        self.rc("speedIdle", "R1M", "speed to GND")
        self.amp("RAW", "target")
        self.amp("rate", "speed")
        self.rc("cmdIn", "R100", "rate to command virtual earth")
        self.rc("cmdFb", "R100", "command to command tap", 9)
        self.rc("cmdPlus", "R51", "command tap to command virtual earth", 9)
        self.rc("cmdComp", "C22p", "command to command virtual earth", 9)
        self.amp("command", "GND", "command virtual earth")
        self.rc("bias", "R37", "command to bias feed", 12)
        self.mux("bias feed", "operate", "Iabc")
        self.amp("steer", "RAW", "MOVE")
        self.rc("scale", "R100", "steer to OTA+", 12)
        self.rc("ground", "R1", "OTA+ to GND", 1)
        self.rc("balance", "R1", "OTA− to GND", 1)
        self.job("ota", "Iabc via gated bias feed, diode open, OTA+ and OTA− sense, current to MOVE. Buffers open")
        self.rc("zero", "R2", "MOVE to ramp", 7)
        for i in range(2):
            self.ceramic("ramp"+str(i), "ramp")
        self.rc("drain", "R1", "clear to GND")
        self.mux("clear", "STOP", "ramp")
        self.amp("BOW", "ramp")
        if self.v == "A":
            self.qualify("snapPulse", self.conditioned("SNAP"), "5V", long=True)
            self.rc("snapR", "R1", "RAW to fast")
            self.mux("fast", self.both("visible", "snapPulse"), "ramp")
        allow = self.both("visible", "notsnapPulse") if self.v=="A" else "visible"
        self.gate(self.neg(allow), self.neg(allow), "operate")
        self.rc("floor", "R1M", "+REF to band")
        self.rc("floorLow", "R10", "band to GND")
        if self.v=="B":
            self.rc("widen", "R100", "BAND to band")
        self.amp("radius", "band")
        for name, a, other in (("above","BOW","RAW"), ("below","RAW","BOW")):
            for k, src in enumerate((a,"radius",other,"GND")):
                self.rc(name+str(k), "R51", src+" to "+name+("Plus" if k<2 else "Minus"))
            self.comparator(name, name+"Plus", name+"Minus")
        self.delay("notguard", "late", "R10", "C1")
        enable = self.both("active", self.both("late", "notguard"))
        self.reg("arrived", "5V", self.both(enable, self.both("above","below")),
                 self.both("RUN", "notguard"))
        # Truncate a late pulse so the next equal neighbour can sound.
        near_run = self.both("RUN", "notguard")
        self.job("time", "NEAR on arrived rise at B, A grounded, /CLR "+near_run+", inverse isolated","time")
        self.rc("nearR","R100","NEAR RXCX to 5V",block="time")
        self.rc("nearC","C10","NEAR CX to RXCX",block="time")
        self.edge("path","time","above, below","open collectors pulled to 5 V")
        self.edge("time","path","STOP, operate, four paired selects"+(", fast transfer" if self.v=="A" else ""), "5 V logic")

    def heel(self):
        sel = self.address(4)
        for i, choice in enumerate(sel, 1):
            for prefix, bus in (("V","press"), ("REL","answer")):
                name = prefix+str(i)
                self.rc(name+"Isolate", "R1", name+" to protected "+name)
                self.mux("protected "+name, choice, bus)
        for bus in ("press","answer"):
            self.rc(bus+"Idle", "R1M", bus+" to ground")
            self.amp(bus+"Buf", bus)
        self.qualify("pick", "notguard", long=True)
        self.hold("A", "pressBuf", "pick", lane=True)
        self.qualify("DOWN", "notpick")
        self.reg("armed", "5V", "clean", self.both("RUN", self.neg("fallAck")))
        accept = "armed"
        if self.v=="A":
            muted = [self.both(x,"MUTE"+str(i)) for i,x in enumerate(sel,1)]
            anymute = self.either(self.either(*muted[:2]), self.either(*muted[2:]))
            accept = self.both(accept, self.neg(anymute))
        self.qualify("fall", self.neg("clean"), accept, long=True)
        phase, src = "fall", "answerBuf"
        if self.v=="B":
            self.defer()
            phase, src = "copy", "queued"
        self.hold("B", src, phase, lane=True)
        self.qualify("UP", "not"+phase)
        self.edge("time","path","STOP, pick, fall"+(", L/R write selects, bank and copy" if self.v=="B" else ""), "5 V track controls")
        self.edge("time","path","four paired selects", "one hot after address guard")

    def defer(self):
        # Grounded plug is data. A negative switched sentinel identifies an empty jack.
        self.rc("sentinel", "R10", "−REF to DEFER normal", 10, "hands")
        for k, src in enumerate(["DEFER", "+REF"]):
            self.rc("translate"+str(k), "R51", src+" to shifted", 12)
        self.rc("thresholdHi", "R10", "+REF to middle")
        self.rc("thresholdLo", "R10", "middle to GND")
        self.rc("tripA", "R10", "middle to offset")
        self.rc("tripB", "R10", "offset to GND")
        self.comparator("present", "shifted", "offset")
        self.rc("logicUpper", "R10", "+REF to trip")
        self.rc("logicLower", "R20", "trip to GND")
        self.rc("hysteresis", "R1M", "deferHigh to shifted")
        self.comparator("deferHigh", "shifted", "trip")
        self.edge("path", "time", "present, deferHigh", "5 V comparator flags")
        # Ping-pong stores keep the old completed word readable while acquiring its replacement.
        self.delay("notfall", "committed")
        self.reg("latest", "notlatest", "committed")
        for bank, chosen, read in (("L","latest","notbank"), ("R","notlatest","bank")):
            self.hold(bank, "answerBuf", self.both("fall", chosen), lane=True)
            self.rc(bank+"Read", "R1", bank+" to protected "+bank)
            self.mux("protected "+bank, read, "answerBus")
        self.rc("idleBus","R1M","answerBus to GND")
        self.amp("queued","answerBus")
        present = self.conditioned("present")
        pulse = self.conditioned("deferHigh")
        self.reg("patched", present, "fall")
        self.reg("direct", "notpatched", "committed", self.both("RUN", self.neg("copyAck")))
        self.reg("pending", "patched", "committed", self.both(self.both("RUN",present), self.neg("consumed")))
        self.reg("take", "pending", pulse, self.both("RUN", self.neg("copyAck")))
        spent = self.delay("take","spent")
        self.gate(self.gate("take",self.neg(spent)), "5V", "consumed")
        request = self.either("direct","take")
        self.reg("bank", "latest", self.delay(request, "bankClock"))
        self.long("copy", self.delay("bankClock","readReady"))
        self.delay("copy", "copyAck")

    def digital(self, ids):
        self.call("processor", "time", "cpu")
        for control in ids:
            letter, key = control[0], control[1:]
            if letter == "i":
                self.rc(key+"Top","R10",key+" collector to logic input",block="time")
                self.rc(key+"Bottom","R20",key+" logic input to GND",block="time")
                self.part(key+"Clamp","time","C47546","discrete","Logic guard",
                          "1 GND 2 3V2 3 "+key+" logic input")
            elif letter in "sk":
                self.rc(key+"Top","R10",key+" buffer to sample")
                self.rc(key+"Bottom","R10",key+" sample to GND")
                self.rc(key+"Bucket","C10",key+" sample to GND")
                self.part(key+"Clamp","path","C47546","discrete","ADC guard",
                          "1 GND 2 3V2 3 "+key+" sample")
            elif letter=="o" and key!="ACC":
                self.rc(key+"Quiet","R10",key+" GPIO to GND",block="time")
        self.edge("time","path","3V2, GND","local supply")
        self.edge("path","time","five samples"+(" and LEAN" if "kLEAN" in ids else ""),"0…2.5 V ADC")
        if self.study == 117:
            self.edge("time","path","SCLK, SYNC, SDIN","3V2 SPI")
            self.dac()

    def dac(self):
        self.rc("supply","C100","DAC VDD to AGND",3.4)
        self.rc("bulk","C1u","DAC VDD to AGND",3.4)
        self.rc("internal","C1u","VREFIO to AGND",2.6)
        for pin in ["SYNC","SDIN","SCLK"]:
            self.rc(pin+"Idle","R10",pin+" to "+("3V2" if pin=="SYNC" else "GND"),3.4)
        self.rc("gainHi","R51","ACC to gain tap")
        self.rc("gainLo","R51","gain tap to GND")
        self.amp("ACC", "DAC A", "gain tap")
        mpn = "DAC80502DRXT"
        choice = dict(manufacturer="Texas Instruments", mpn=mpn, suffix=mpn, package="WSON-10 (DRX)",
            value_spec="Dual 16-bit voltage DAC", rating="2.7…5.5 V", tolerance="Conversion limits by parameter",
            supplier="LCSC", order_code="C2861168", assembly="unresolved",
            rationale="SPI accent lead with internal reference. Check JLCPCB, then Global Sourcing or consignment",
            gaps=[dict(field="assembly", consequence="No WSON process acceptance",
                       resolve="Verify exact DRXT and exposed pad process with assembler")])
        def fields(keys):
            return " · ".join(k+"="+choice[k] for k in keys.split())
        sources = [
            dict(id="dac-spec", authority="manufacturer", date="2026-12-27",
                 url="https://www.ti.com/lit/ds/symlink/dac80502.pdf", revision="SBAS793A",
                 locator="§6 p3, §7.3 p4 and package option table DAC80502DRXT",
                 conditions=fields("manufacturer mpn package suffix value_spec tolerance rating")+" · supply and identity only",
                 verdict="PASS - primary-source confirmed"),
            dict(id="dac-order", authority="supplier", date="2026-12-27",
                 url="https://www.lcsc.com/product-detail/C2861168.html", revision="Listing read 2026-12-27",
                 locator="Product name and WSON package attributes",
                 conditions=fields("manufacturer mpn package supplier order_code"),
                 verdict="CONFIRMED - distributor identity only")]
        self.plan["local"].append(dict(id="dac",reason="Change ACC before striking HIT",
            test="Confirm A after gain two within 12 mV before limiter, ACC tip within 100 mV at HIT into 100 kΩ and 1 nF, B disabled",
            need=dict(id="dac",block="path",kind="ic",role="Accent level",
                      terminals="1 3V2, 2 A, 3 RSTSEL low, 4 AGND, 5 SPI2C low, 6 SCLK, 7 SYNC, 8 SDIN, 9 B open, 10 VREFIO"),
            selection=choice,sources=sources,programming=None,rails={"VDD":"supply"},
            allocation=dict(instance="dac",capacity=2,used=[dict(slot="2",function="A drives gain two")],
                            unused=[dict(slot="9",function="B powered down, output isolated")],bypass=["supply"])))


SWITCH = {"CUT":("CUT","RING","dump the preceding voice at entry","leave its tail alone"),
          "ON":("ON","OFF","play the latched count","skip this group while consuming its beat"),
          "FLIP":("RISE","FALL","increase accent through the group","decrease accent through the group"),
          "BACK":("END","START","end at predicted boundary","start on CLK"),
          "MUTE":("MUTE","PLAY","keep B and omit UP","sample REL and send UP")}
KNOBS = {"DEC":("Stretch the live tail","0.10…1.1 s nominal time constant"),
         "REP":("Choose group size","1…5 in five marked sectors"),
         "GL":("Slow the glide into destination","0…5 V command"),
         "V":("Set the destination voltage","0…5 V"),
         "REL":("Tune the release while holding","0…5 V"),
         "WIDTH":("Set the open fraction","0…100% of predicted beat"),
         "BAND":("Widen the arrival test","45…496 mV radius"),
         "LEAN":("Move inner hits from early through even to late","0…5 V, centre mark, continuous")}
PORT = {"RST":"Cancel activity and return to first entry", "ENV":"Independent decaying level",
        "MIX":"Average the six live stores", "PEAK":"Capture the next peak at entry",
        "ACC":"Latched accent for each strike", "END":"Mark final strike only", "RAW":"Selected target without glide",
        "BOW":"Moving voltage", "NEAR":"First entry into the arrival band this visit",
        "SNAP":"Force arrival on a rising edge", "TEXT":"Route rising strikes through their matching fall",
        "GATE":"Show the predicted open interval", "PASS":"Complete accepted strike", "GAP":"Complete rejected strike",
        "SWAP":"Invert new routing while high", "A":"Store press pitch", "B":"Store delivered answer pitch",
        "DOWN":"Mark updated A", "UP":"Mark updated B", "DEFER":"Clock out the newest completed release"}
CLOCK = {116:"Restart the next voice",117:"Start the next group and discard its predecessor",
         118:"Select the next target and speed",119:"Predict and open the next window",
         120:"Rise selects press, fall samples its answer"}
CV = {"ENV","MIX","ACC","RAW","BOW","A","B"}


def panel(b, ids):
    s = b.study
    gate, pots, modes, analog, level, pulses = [], [], [], [], [], []
    for c in ids:
        prefix, name = c[0], c[1:]
        base = name.rstrip("123456")
        stage = name[len(base):]
        block = "hands"
        lamp, states, params = None, [], {}
        priority = "patch"
        if prefix in "io":
            action = (CLOCK[s] if name=="CLK" else ("Dry arrival" if s==116 else "Each strike")
                      if name=="HIT" else PORT[base])
            if prefix=="o":
                block = "send"
                dc = base in CV
                recipe = "cv" if dc and name!="ACC" else "audio"
                (level if dc else pulses).append(name)
                span = ("0…5 V nominal" if name!="ACC" else "0…4.5 V") if dc else ("0/3.2 V" if b.cpu else "0/5 V")
                normal = {"A":"Hold until downstroke","B":"Hold until delivered release","RAW":"Track selected V",
                          "BOW":"Chase RAW","ACC":"Hold last accent, zero on mute or reset",
                          "MIX":"Follow tails","ENV":"Decay toward ground"}.get(base,"Low between events")
                load = "≥100 kΩ, ≤1 nF" if recipe=="audio" else "≥100 kΩ, ≤10 nF"
            else:
                recipe, span, load, normal = "gate","0…5 V, low ≤0.8, high ≥2.2 V","100 kΩ shunt plus 100 kΩ sense","0 V"
                if name in ("PEAK","DEFER"):
                    recipe, load = "input","1 MΩ"
                    if name=="PEAK":
                        span, normal = "0…5 V CV","+REF via 10 kΩ"
                        b.rc("peakNormal","R10","+REF to PEAK normal",12,"hands")
                    else:
                        normal = "−REF via 10 kΩ"
                    params = dict(normal=normal,reason="Full peak without patch" if name=="PEAK" else "Identify inserted low independently of pulse")
                    analog.append(name)
                else:
                    gate.append(name)
        elif prefix=="t":
            up, down, on, off = SWITCH[base]
            action = f"Up {on}. Down {off}"
            states, priority = [up,down], "live"
            normal, span, load = "Maintained position", "Up grounded, down open", "10 kΩ pull-up"
            recipe = "toggle" if b.cpu else None
            if not b.cpu:
                b.toggle(name)
            modes.append(name)
        else:
            action, span = KNOBS[base]
            priority = "live" if prefix=="s" or base in ("REL","GL") else "secondary"
            normal = "As set, up increases" if prefix=="s" else "As set, clockwise increases, no detent"
            load = "10 kΩ track" if prefix=="s" else "100 kΩ track"
            recipe = "slider" if prefix=="s" else "knob"
            if prefix=="s":
                lamp = "Red meter follows setting, dark at foot"
                b.amp(name+" buffer",name+" wiper",block="hands")
            if base=="DEC":
                recipe = None
                lamp = "Red meter follows scaled tail, dark at minimum even during a hit"
                b.front(c,"C17590043","1 ground, 3 fed by ENV"+stage+" via 1 kΩ, 2 wiper, B anode E cathode L free")
                b.rc(name+"Top","R1","ENV"+stage+" to "+name+" top",block="hands")
                b.rc(name+"Led","R2",name+" E to GND",block="hands")
                b.part(name+"Reverse","hands","C2500","discrete","Lamp protection","1 "+name+" E, 3 "+name+" B, 2 open")
                b.amp(name+" B",name+" wiper",name+" E","hands")
            pots.append(name)
        if recipe:
            b.call(recipe,block,c,control=c,**params)
        if stage:
            action += " · stage "+stage
        label = "W"+stage if base=="WIDTH" else name
        b.controls.append(dict(id=c,label=label,reason="Leave the stage number visible beside the cable row" if label!=name else None,
            role=ROLES[prefix],role_alias=None,range=span,priority=priority,states=states,function=action,normal=normal,
            load=load,lamp=lamp,centre_zero=False,block=block,instance="allocated at expansion"))
    b.cross("rack","hands","protected supply",["VCC","VEE","GND","5V","CREF"])
    b.edge("hands","send","VCC, VEE, GND","supply")
    if modes and b.cpu:
        b.cross("time","hands","logic supply",["3V2"])
    b.cross("hands","time","collector at 5 V",gate)
    b.cross("hands","time","contact sense" if b.cpu else "Schmitt 5 V",modes)
    b.cross("hands","path","buffered control",pots+analog)
    if s==118 or (s==116 and b.v!="B") or (s==120 and b.v=="B"):
        b.cross("hands","path","precision reference",["+REF"])
    b.cross("path","send","analog level",level)
    b.cross("time","send","gate or pulse",pulses)
    finish(b,ids)


def build(identity, timing, topology):
    key, v = identity["key"].split("-")
    s = int(key[1:])
    b = Circuit(s,v)
    b.block("rack","engine","power","Protect rack and set threshold","Filter both rails, derive +5 V and CREF",
            "Keyed input, Schottkys, PTCs, reservoirs, linear supply and divider")
    b.block("hands","front","mixed","Read "+", ".join(c[1:] for c in identity["controls"] if not c.startswith("o")),
            "Isolate the tracks and condition incoming edges","Switched normals, reference, meter feedback and receivers")
    b.block("time","engine","mixed","Qualify events and prioritize reset",timing,
            "Controller, buck, LDO, crystal, ADC and SWD" if b.cpu else "Decoded counter, D registers, one-shots and Schmitt gates")
    b.block("path","engine","analog",{116:"Restart and average six tails",117:"Read counts and set accent before HIT",
            118:"Follow selected destination and detect arrival",119:"Acquire calibrated opening fractions",
            120:"Store press and release independently"}[s],topology[0],topology[1])
    b.block("send","front","analog","Drive "+", ".join(c[1:] for c in identity["controls"] if c.startswith("o")),
            "Isolate cables and feed back slow levels","Separate OPA4197 sections, series limits, remote sense for CV")
    for op in ("power","logic","threshold","reference"):
        b.call(op,"hands" if op=="reference" else "rack",op)
    b.edge("rack","time","VCC, 5V, GND","power")
    b.edge("rack","path","VCC, VEE, 5V, GND","power")
    panel(b, identity["controls"])
    if b.cpu:
        b.digital(identity["controls"])
    else:
        {116:b.decay,118:b.bow,120:b.heel}[s]()
    b.pack()
    out = API["expand"](b.plan,{x["id"]:x["board"] for x in b.blocks},identity["key"]+".csv")
    for block in b.blocks:
        block["instances"] = [x["id"] for x in out["population"]["needs"] if x["block"]==block["id"]]
    for control in b.controls:
        control["instance"] = out["front"][control["id"]]
    return b,out
