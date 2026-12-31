"""R lane front end. Reuse C28 power, converters and channel allocation."""
from math import log
from prototype.C19.parts import API
from prototype.C28.hardware import Frame, budget
from prototype.C28.front import event
from prototype.shared.contract import ROLES
from prototype.C01.interface import finish

FS = 46875
GATES = set("HIT TRIG KILL WASH STOP GRAB MUTE PUFF STEP VENT TAP GATE SEAL PLUCK PEDAL STRUM CLK STRK HOME LOCK PALM PULSE FLIP RST SKIP CLEAN HOLD DROP CATCH RUB BRAKE SHAKE RESET CLAMP FREE LATCH CLEAR".split())
PITCH = {"VOCT", "PITCH", "NOTE"}
CONTACTS = dict(END=["OPEN","CLOSED"], PULL=["PUSH","PULL"], LIFT=["DOWN","UP"],
                DIR=["FWD","REV"], SIGN=["DIFF","SUM"], FOLD=["PASS","FOLD"])


def parameters(ids, spec):
    extra = dict(x.split("=",1) for x in spec.split("|"))
    params = {}
    for c in ids:
        p,n = c[0],c[1:]
        if p=="o":
            action = extra.get(c, {"OUT":"Main body mix","L":"Left pickup","R":"Right pickup"}.get(n))
            span = "0…3.2 V nominal, 2 ms high" if n=="LAP" else "AC ±3 V peak"
        elif p=="i":
            if n in GATES:
                action = extra.get(c,"Excite the body on a rising edge")
                span = "0…5 V, ≥3 V high, ≤0.5 V low"
            elif n=="IN":
                action,span = "Inject external audio before resonance","AC ±3 V peak"
            elif n in PITCH:
                action,span = "Transpose root before tuning compensation","±1 V, 1 V/oct"
            else:
                action,span = extra[c], "0…5 V" if n=="FORCE" else "±5 V"
        elif p=="t":
            action,span = extra[c]," → ".join(CONTACTS[n])
        else:
            action = extra.get(c)
            if action is None:
                if n in ("BASE","NOTE","ROOT","TUNE"):
                    action = "Tune unloaded fundamental 110…550 Hz"
                elif n in ("TIME","LOSS","RING","TAIL","DEC","LIFE","DAMP","LEAK","WALL","DRAG"):
                    action = "Shorten amplitude T60 from 3 to 0.1 s" if n in ("LOSS","DAMP","LEAK","WALL","DRAG") else "Lengthen amplitude T60 from 0.1 to 3 s"
                else:
                    raise KeyError(c)
            span = "0…5 V track, "+action
        assert action
        params[n] = (action,span)
    return params


def surface(b, spec):
    ids = b.ident["controls"]
    ins, outs, bits = [], [], []
    PARAM = parameters(ids, spec)
    if any(c[0]=="i" and c[1:] in GATES for c in ids):
        b.resistor("trHi", 20, "+REF", "TRIP", 6, "hands")
        b.resistor("trLo", 10, "TRIP", "GND", 6, "hands")
        b.rc("trC", "C100", "TRIP to GND", 6, "hands")
    for c in ids:
        p, n = c[0], c[1:]
        action, span = PARAM[n]
        block = "hands"
        lamp = None
        normal, load = "Clockwise increases", "100 kΩ buffered, no click"
        priority = "patch" if p in "io" else "live"
        if p == "i":
            normal = "0 V"
            load = "1 MΩ, 4.7 kΩ series"
            if n in GATES:
                event(b,c,n)
                span += ", ≥1 ms"
                load = "100 kΩ to ground plus 100 kΩ sense"
                bits.append(n+"Q")
                if b.idx==173 and n=="HIT" and b.v!="A":
                    b.resistor("peakArm",4,n,"PEAKsense",12,"hands")
                    b.part("peakLimit","hands","C155248","discrete","Peak guard","1 VEE 2 VCC 3 PEAKsense")
                    b.amp("PEAKbuf","PEAKsense",block="hands")
                    ins.append("PEAKbuf")
            else:
                b.part("tip"+n,"hands","C56407603","front","input",
                       f"T {n}, S ground, TN {normal}",control=c,normal=normal)
                b.rc(n+"load","R1M",n+" to GND",12,"hands")
                b.rc(n+"arm","R4",n+" to "+n+"sense",12,"hands")
                b.part(n+"protect","hands","C155248","discrete","Input guard",
                       "1 VEE 2 VCC 3 "+n+"sense")
                b.amp(n+"buf",n+"sense",block="hands")
                ins.append(n+"buf")
        elif p == "o":
            block = "send"
            normal = "Zero idle, TN isolated"
            load = "1.5 kΩ series to ≥100 kΩ, ≤1 nF"
            b.front(c,"C56407603",n+" tip, S ground, TN open",block)
            b.amp(n+"drive",n,block=block)
            b.rc(n+"out","R15",n+"drive to "+n+" tip",24,block)
            outs.append(n)
        elif p == "t":
            b.call("toggle","hands","sw"+n,control=c)
            normal, load = CONTACTS[n][0]+" startup patch", "10 kΩ pull-up, active low"
            bits.append(n)
        else:
            if p == "s":
                b.front(c,"C17590043",f"1 ground 3 +REF 2 {n} wiper B anode E cathode L open at 0°")
                b.amp("lampB",n+" wiper","lampE","hands")
                b.rc("lampI","R2","lampE to GND",6,"hands")
                b.part("lampReturn","hands","C2500","discrete","LED reverse bypass","1 lampE 3 lampB 2 open")
                normal, load = "Up increases", "10 kΩ buffered"
                lamp = "Red follows travel, B+ E− L free"
            else:
                b.front(c,"C5830005",f"1 ground 2 {n} wiper 3 +REF")
            b.amp(n,n+" wiper",block="hands")
            ins.append(n)
        b.controls.append(dict(id=c,label=n,role=ROLES[p],role_alias=None,reason=None,
            function=action,priority=priority,range=span,normal=normal,load=load,
            states=CONTACTS[n] if p=="t" else [],lamp=lamp,centre_zero=False,block=block,instance="unallocated"))
    b.scans = [n for n in ins if n!="INbuf"]
    b.outputs = outs
    b.cross("hands","path","buffered analog",ins)
    b.cross("hands","clock","3V2 contact or event",bits)
    b.cross("path","send","audio or envelope",outs)
    b.bits = {n:6+i for i,n in enumerate(bits)}
    finish(b,ids)
    b.plan["extras"].extend([
        dict(id="case",category="mechanical",description="External powered 3U enclosure with free bus position",qty=1,controls=[]),
        dict(id="leads",category="lead",description="Removable mono patch leads, fully patched",qty=len(outs)+sum(c.startswith("i") for c in ids),controls=[]),
        dict(id="substrates",category="mechanical",description="Front and engine substrates, fit on hold",qty=2,controls=[])])


def conversion(b):
    adc = ["INbuf" if "iIN" in b.ident["controls"] else None, None]
    dac = (b.outputs + [None])[:2]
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


def scan(b):
    names = b.scans
    b.scan = names
    assert len(names) <= 8
    for pin,n in enumerate(names,40):
        k = "GP"+str(pin)
        signed = n.endswith("buf") and n not in ("FORCEbuf","PEAKbuf")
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
    if b.bits:
        b.number("Digital inputs","Event and switch count",len(b.bits),"pins",
                 ", ".join(f"GP{pin} {net}" for net,pin in b.bits.items())+" after GP0…5 codec.")
    else:
        b.number("Logic reserve","6 through 39",34,"pins","Inputs disabled except GP0…5 and analog bank.")


def assemble(identity, spec, modes):
    b = Frame(identity)
    surface(b,spec)
    conversion(b)
    if "LAP" in b.outputs:
        b.edge("clock","path","GP12 lap","3V2 pulse")
        b.resistor("lapIdle",100,"GP12","GND",4)
        b.lowpass("LAP","GP12",4,"C1")
    assert b.outputs[2:] in ([],["LAP"])
    scan(b)
    b.pack()
    for part in b.plan["local"]:
        selection = part["selection"]
        if selection["mpn"]=="PCM3060PWR":
            selection["gaps"].append(dict(field="current supplier evidence",
                consequence="DigiKey refresh returned HTTP 403. Earlier mapping is historical only.",
                resolve="Recheck exact model and packing against "+selection["order_code"]+" before relying on it"))
    b.number("Nominal radius","10^(−3/46875)",10**(-3/FS),"ratio","T60 = 1 s. Keep unrounded coefficients.")
    b.number("Per-frame ceiling",f"720 + {modes} × 140",720+140*modes,"cycles",
             "Design allocation including both pickups and coincident events. Reject above 1920.")
    b.number("State reserve",f"2 × {modes} × 4096 × 4 + 32768",32768*modes+32768,"bytes",
             "Two float32 histories per mode plus shared work space. See engineering limits.")
    return b
