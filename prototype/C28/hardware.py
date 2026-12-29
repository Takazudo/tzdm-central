"""Extend C19's actual supply, channel and identity allocators. No sample I/O."""
from collections import Counter
from math import log
from prototype.C19.parts import Instrument, API
from .front import surface

FS = 46875
BANK = ("DIV", "FB", "ROOM", "LOW")


class Frame(Instrument):
    def call(self, recipe, block, key, **params):
        # Avoid two mostly parked high-current quads. Build a local reference explicitly.
        if recipe != "reference":
            return super().call(recipe, block, key, **params)
        self.chip("standard","C194571","2 VCC 4 GND 5 NR 6 +REF 1/3/7/8 open",
                  [("1","Five volt reference")],["VCC"],"rack")
        self.raw("refBulk","C13585","VCC to GND at standard",12,"rack")
        self.rc("refFilter","C1u","NR to GND",6,"rack")
        self.raw("refESR","C137771","+REF to isolated reservoir",.2,"rack")
        self.raw("refStore","C13585","isolated reservoir to GND",6,"rack")
        self.resistor("refArm",51,"+REF","zero",6,"rack")
        self.resistor("refFeed",51,"-REF","zero",6,"rack")
        self.rc("refPole","C22p","-REF to zero",6,"rack")
        self.amp("-REF","GND","zero","rack")
        self.low_current("rack")


def conversion(b):
    """A physical pair, including the quiet legs. Only Grid B admits a second audio source."""
    adc = ["KICK" if b.idx >= 139 else None, "TEXT" if b.idx == 139 and b.v == "B" else None]
    dac = ["FIELD" if b.idx == 140 else "OUT",
           {136:"RAW",138:"TAIL",139:"WET"}.get(b.idx) if b.v == "A" else None]
    entries = [(pin, label or parked) for pin,label,parked in zip(
        ("25","26","20","18"),adc+dac,["AC ground"]*2+["Zero word, open"]*2)]
    b.chip("pair","codec",
        "1 FMT, 2 DEMP, 27 IFMD ground. 28 MODE through 220k to 3V2. "
        "3 DOUT to GP3, 12 DIN from GP4. 6+9 MCLK GP0, 5+10 BCLK GP1, 4+11 LRCK GP2. "
        "15 RESET GP5. 7 3V2 24 VA 21 VCOM only. 8,16,22,23 GND. 13,14,17,19 open.",
        entries,["VA","3V2"])
    a = b.plan["local"][-1]["allocation"]
    b.plan["local"][-1]["reason"] = "Recover the stereo bus with only the allocated legs active"
    for job, label in list(zip(a["used"],adc+dac)):
        if not label:
            a["unused"].append(job)
            a["used"].remove(job)
    for net in ("3V2","VA","VCOM"):
        b.raw(net+"local","C13585",net+" to GND at pair",6)
    b.rc("biasRF","C100","VCOM to GND",6)
    for j,(src,dst,r) in enumerate([("3V2","m1",100),("m1","m2",100),("m2","MODE",20),("RESET","GND",10)]):
        b.resistor("strap"+str(j),r,src,dst,4)
    for pin,n in zip(("VINL","VINR"),adc):
        if not n:
            b.raw(pin+"idle","C13585",pin+" to GND",6)
            continue
        b.resistor(n+"pad",20,n,pin+"tap")
        b.resistor(n+"leg",10,pin+"tap","GND")
        b.rc(n+"RF","C1",pin+"tap to GND",12)
        b.raw(n+"link","C13585",pin+"tap to "+pin,12)
        b.part(n+"catch","path","C47546","discrete","Converter steering","1 GND 2 VA 3 "+pin)
    for pin,n in zip(("VOUTL+","VOUTR+"),dac):
        if n:
            b.raw(n+"link","C13585",pin+" to "+n+"ac",6)
            b.invert(n,[(n+"ac","R10")],"R22")
            for j in range(3):
                b.rc(n+"RF"+str(j),"C22p",n+" across feedback",12)
    b.number("Converter traversal","1000 × (17.4 + 20 + 32)/46875",69400/FS,"ms",
             "ADC + DAC + two DMA windows, omit ADC for voices and add event arbitration. Excludes analog phase.")
    b.number("DAC nominal","2 × 2.2 × 15/22",3,"V peak",
             "Negative signed code for positive output. Use 15/22 of FS per normalized unit, before cable.")


def pwm(b, name, pin, gain=False):
    source = "GP"+str(pin)
    b.edge("clock","path",source+" "+name,"3V2 PWM")
    b.resistor(name+"boot",10 if name=="LOSS" else 100,source,"3V2" if name=="LOSS" else "GND",4)
    mid = b.lowpass(name+"a",source,4,"C100")
    second = name+"b" if gain else name
    b.lowpass(second,mid,4,"C100")
    if gain:
        b.resistor(name+"lo",20,name+"neg","GND")
        b.resistor(name+"hi",10,name,name+"tap")
        b.resistor(name+"trim",15,name+"tap",name+"neg")
        b.amp(name,second,name+"neg")


def scan(b):
    if b.idx < 139:
        names = [c[1:] for c in b.ident["controls"] if c[0] in "ks" or c in ("iACC","iMETALCV","iRATECV")]
    else:
        names = ["BANK","AUDIOKEY","CV","DUCK","REL"]
        if b.idx == 139:
            names += ["MIX","COMP"] + {"A":["DRIVE"],"B":["SEND"],"Core":[]}[b.v]
        elif b.v == "A":
            names.append("RELCV")
        for pin,n in enumerate(BANK,20):
            b.mux(n,"GP"+str(pin),"BANK")
            b.resistor(n+"off",100,"GP"+str(pin),"GND",4)
        b.edge("clock","path","GP20…23 DIV FB ROOM LOW","one-hot select")
    b.scan = names
    assert len(names) <= 8
    for pin,n in enumerate(names,40):
        k = "GP"+str(pin)
        signed = n in ("RELCV","RATECV","METALCV")
        b.resistor(k+"feed",20 if signed else 10,n,k)
        if signed:
            b.resistor(k+"bias",20,"+REF",k)
            b.resistor(k+"guard",100,"+REF",k,6)
            b.number(n+" guarded zero","6 / 4.2",6/4.2,"V",
                     k+" nominal unloaded (Vin + 6)/4.2. Fit both ±5 V endpoints and verify zero independently.")
        b.resistor(k+"load",10,k,"GND")
        b.rc(k+"reservoir","C1" if n=="BANK" else "C10",k+" to GND",6)
        b.part(k+"limit","path","C47546","discrete","ADC clamp","1 GND 2 3V2 3 "+k)
    b.number("External ADC reserve",f"8 − {len(names)}",8-len(names),"pins",
             "GPIO40 onward in order "+", ".join(names)+". Signed CV biased by +REF. Others halved.")
    b.number("Direct settle","5.05 kΩ × 10.5 nF × ln(8192)",5.05*10.5*log(8192),"µs",
             "12-bit half-code RC estimate, ignore input leakage and ADC kick. Continuous dedicated pools.")
    if b.idx >= 139:
        b.number("Switched settle","5.3 kΩ × 1.1 nF × ln(8192)",5.3*1.1*log(8192),"µs",
                 "Allow 500 Ω switch and 50 pF additional. Wait 80 µs then discard one conversion.")
    b.number("Digital inputs","Event and switch count",len(b.bits),"pins",
             ", ".join(f"GP{pin} {net}" for net,pin in b.bits.items())+" after GP0…5 codec.")


def detector(b, prefix, src, attack, release, cap):
    """Precision half-wave, negative absolute and negative peak memory with positive output."""
    p = prefix
    b.resistor(p+"input",51,src,p+"null")
    b.resistor(p+"back",51,p+"half",p+"null")
    b.amp(p+"raw","GND",p+"null")
    b.diode(p+"pair",p+"null",p+"raw",p+"half")
    b.invert(p+"abs",[(src,"R51"),(p+"half","R51"),(p+"half","R51")],"R51")
    b.amp(p+"sink",p+"abs",p+"rect")
    b.diode(p+"peak",p+"rect",p+"sink","open")
    b.resistor(p+"atk",attack,p+"rect",p+"extra" if p=="MASTER" else p+"mem",6)
    if p == "MASTER":
        b.resistor("atkAdd",2,"MASTERmem","MASTERextra",6)
    for j in range(release):
        b.resistor(p+"rel"+str(j),100,p+"mem" if not j else p+str(j),
                   "GND" if j==release-1 else p+str(j+1),6)
    b.rc(p+"store",cap,p+"mem to GND",6)
    b.amp(p+"hold",p+"mem")
    b.invert(p,[(p+"hold","R51")],"R51")


def key_path(b):
    for n,pin in [("KICK",14),("SC",15)]:
        b.mux(n,"GP"+str(pin),"PICK")
        b.resistor(n+"off",100,"GP"+str(pin),"GND",4)
    b.resistor("pickIdle",100,"PICK","GND")
    b.amp("keyIn","PICK")
    b.rc("keyHP","C100","keyIn to HP",12)
    b.resistor("keyR",20,"HP","GND")
    b.amp("keyHPF","HP")
    detector(b,"AUDIOKEY","keyHPF",1,3,"C1u")
    b.resistor("rateArm",37,"AUDIOKEYmem","discharge",6)
    b.mux("discharge","GP16","GND")
    b.resistor("relOff",100,"GP16","GND",4)
    b.resistor("purge",1,"AUDIOKEYmem","dump",6)
    b.mux("dump","GP17","GND")
    b.resistor("dumpOff",100,"GP17","GND",4)
    b.edge("clock","path","GP14 KICK GP15 SC GP16 REL GP17 clear","exclusive gates and PWM")
    b.number("Tail rejection pole","1/(2π × 20k × 100n)",79.57747,"Hz",
             "AC key only. At 40 Hz magnitude ≈0.449. Require release and ripple tests with long tails.")
    b.number("Fast release duty","37.75 × (1/40 − 1/300)",37.75*(1/40-1/300),"fraction",
             "1 µF, 350 Ω assumed switch, parallel conductance, 0 duty for 300 ms.")
    if b.idx == 140:
        hybrid(b)


def hybrid(b):
    b.special["product"] = []
    b.part("reverse","rack","C47460","discrete","Protect VCA on missing rail","Anode VEE cathode ground")
    pwm(b,"LOSS",12)
    if b.v == "A":
        pwm(b,"ENV",10,True)
    wet = "FIELD"
    if b.v == "B":
        b.amp("SEND","FIELD")
        for side,ref in [("Hi","+REF"),("Lo","-REF")]:
            b.scale("guard"+side,ref,20,37)
        b.resistor("hot",4,"TRIM","protected")
        b.part("hotPair","path","C47546","discrete","Limit insert","1 guardLo 2 guardHi 3 protected")
        wet = b.amp("returnBuf","protected")
    b.cell("duck",wet,"LOSS","wetNegsum")
    b.transimpedance("wetNeg")
    b.invert("wetPos",[("wetNeg","R51")],"R51")
    b.diff("delta","wetPos","KICK")
    b.scale("dryHalf","KICK",51,51)
    b.product("halfSum","delta","MIX","dryHalf")
    b.resistor("sumHi",51,"SUM","sumTap")
    b.resistor("sumLo",51,"sumTap","GND")
    b.amp("SUM","halfSum","sumTap")
    # Ratio target from the control cell's closed-loop gain and a 1:2 voltage divider.
    detector(b,"MASTER","SUM",10,1,"C1u")
    b.resistor("bleed","1M","MASTERmem","GND",6)
    b.diff("firm","+REF","COMP")
    for j,net in enumerate(["firm"]*8+["+REF","GND"]):
        b.resistor("thresh"+str(j),100,net,"thresholdTap")
    b.amp("threshold","thresholdTap")
    b.cell("servo","MASTER","LOG","errorsum")
    b.transimpedance("error")
    b.resistor("target",51,"threshold","balance")
    b.resistor("meas",51,"error","balance")
    b.amp("search","GND","balance")
    b.rc("smooth","C10","search to balance",12)
    b.diode("servoClamp","balance","search","LOG")
    b.resistor("logTop",51,"LOG","halfLog")
    b.resistor("logLow",51,"halfLog","GND")
    b.amp("masterCV","halfLog")
    b.cell("master","SUM","masterCV","compNegsum")
    b.transimpedance("compNeg")
    b.invert("OUT",[("compNeg","R51")],"R51")
    b.number("Gain pin at full depth","24 × 0.033",.792,"V",
             "Positive VC reduces SSI2164 gain. GP12 duty .792/3.208 nominal. Calibrate zero and slope.")
    b.number("Master charge","(12.2 || 100 || 1000) × 1 µF",1/(1/12.2+1/100+1/1000),"ms",
             "Time to 63% of loaded asymptote. 90.91 ms release. Calibrate storage and threshold.")


def budget(b,pop):
    q = Counter()
    for line in pop["lines"]:
        q[line["mpn"]] += line["qty"]
    parts = {"OPA4197IPWR":6,"OPA4191IPWR":1,"LM393BIPWR":1,"TMUX6112PWR":.1,
             "SSI2164S-TU":8,"AD633ARZ":6}
    idle = sum(q[m]*v for m,v in parts.items())
    ref = 1.3+.63+.063*q["PTV09A-4025F-B104"]
    switch = (38*5.30+58*4.75)/(.8*11.3)
    plus, minus = idle+ref+2.31+1.2+switch+7, idle+8
    b.number("Reference load","1.30 + .63 + .063 per knob",ref,"mA","Including threshold and divider allowance.")
    b.number("Converted input","(38 × 5.30 + 58 × 4.75)/(.8 × 11.3)",switch,"mA","Both converters at estimated ceilings.")
    b.number("Positive rail",f"{idle:g} + {ref:g} + 2.31 + 1.2 + {switch:.4f} + 7",plus,"mA",
             "Unloaded dual packages, REF load, lamp, reference IQ, converters and dynamic allowance.")
    b.number("Negative rail",f"{idle:g} + 8",minus,"mA","Dual devices plus drive and negative bias.")
    b.number("Hot margin","0.80 × 120 − larger rail",96-max(plus,minus),"mA",
             "50 °C allocation. Reject over budget or hot foldback. Excludes faults and startup.")


def assemble(identity):
    b = Frame(identity)
    surface(b)
    conversion(b)
    if b.idx >= 139:
        key_path(b)
    if b.idx == 137 and b.v == "A":
        pwm(b,"ENV",10,True)
    scan(b)
    b.pack()
    for part in b.plan["local"]:
        selection = part["selection"]
        if selection["mpn"] in ("PCM3060PWR","AD633ARZ"):
            selection["gaps"].append(dict(field="current supplier evidence",
                consequence="DigiKey refresh returned HTTP 403. Earlier mapping is historical only.",
                resolve="Recheck exact model and packing against "+selection["order_code"]+" before relying on it"))
    return b
