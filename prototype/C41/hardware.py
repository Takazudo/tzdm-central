"""Meter each active and parked converter leg. Reuse C28 electrical building blocks."""
from collections import Counter
from math import log
from prototype.C28.hardware import Frame, FS, pwm, API
from .front import surface, audio_input, CV_OUT, event_input


def conversion(b):
    audio = [c[1:]+"bus" for c in b.ident["controls"] if c[0]=="i" and audio_input(b.idx,c[1:])]
    returns = [c[1:] for c in b.ident["controls"] if c[0]=="o" and c[1:] not in CV_OUT]
    assert 1 <= len(audio) <= 2 and 1 <= len(returns) <= 3
    adc = audio + [None]*(2-len(audio))
    dac = returns[:2] + [None]*(2-len(returns))
    b.audio, b.returns = audio, returns[:2]
    b.auxiliary = returns[2:]
    for name in b.auxiliary:
        # The stereo slave has no third DAC. A separate, AC-coupled monitor.
        b.edge("clock","path","GP12 "+name,"375 kHz PWM")
        b.resistor("monitorIdle",100,"GP12","GND",4)
        feed="GP12"
        for j in range(3):
            feed=b.lowpass("monitor"+str(j),feed,4,"C1")
        b.raw("monitorLink","C13585",feed+" to auxiliaryAC",6)
        b.invert(name,[("auxiliaryAC","R10")],"R22")
        b.number("Monitor duty swing","3 / (2.2 × 3.208)",3/(2.2*3.208),"fraction",
                 "Subtract from .5 to compensate inversion. Verify independent timing and ripple.")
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
             "ADC + DAC + two DMA windows, Excludes analog phase.")
    b.number("DAC nominal","2 × 2.2 × 15/22",3,"V peak",
             "Negative signed code for positive output. Use 15/22 of FS per normalized unit, before cable.")



def scan(b):
    names, signed_nets = [], set()
    for c in b.controls:
        p, n = c["id"][0], c["id"][1:]
        if p == "o" and n in CV_OUT:
            pwm(b,n,10,True)
        if p in "ksb" or p=="i" and not audio_input(b.idx,n) and not event_input(b.idx,n):
            names.append(n+"bus" if p=="i" else n)
            if p=="b" or c["range"].startswith("±"):
                signed_nets.add(names[-1])
    b.scan = names
    assert len(names) <= 8
    for pin,n in enumerate(names,40):
        k = "GP"+str(pin)
        signed = n in signed_nets
        b.resistor(k+"feed",20 if signed else 10,n,k)
        if signed:
            b.resistor(k+"bias",20,"+REF",k)
            b.resistor(k+"guard",100,"+REF",k,6)
            b.number(n+" guarded zero","6 / 4.2",6/4.2,"V",
                     k+" nominal unloaded (Vin + 6)/4.2. Fit both ±5 V endpoints and verify zero independently.")
        b.resistor(k+"load",10,k,"GND")
        b.rc(k+"reservoir","C10",k+" to GND",6)
        b.part(k+"limit","path","C47546","discrete","ADC clamp","1 GND 2 3V2 3 "+k)
    b.number("External ADC reserve",f"8 − {len(names)}",8-len(names),"pins",
             "GPIO40 onward in order "+", ".join(names)+". Signed CV biased by +REF. Others halved.")
    b.number("Direct settle","5.05 kΩ × 10.5 nF × ln(8192)",5.05*10.5*log(8192),"µs",
             "12-bit half-code RC estimate, ignore input leakage and ADC kick. Continuous dedicated pools.")
    b.number("Digital inputs","Event and switch count",len(b.bits),"pins",
             ", ".join(f"GP{pin} {net}" for net,pin in b.bits.items()) or "No contacts"+" after GP0…5 codec.")


def budget(b,pop):
    q = Counter()
    for line in pop["lines"]:
        q[line["mpn"]] += line["qty"]
    parts = {"OPA4197IPWR":6,"OPA4191IPWR":1,"LM393BIPWR":1,"TMUX6112PWR":.1,
             "SSI2164S-TU":8,"AD633ARZ":6}
    idle = sum(q[m]*v for m,v in parts.items())
    ref = 1.3+.63+.063*q["PTV09A-4025F-B104"]
    ref += 1.3*q["PTV09A-4225F-B103"] + .4
    switch = (38*5.30+58*4.75)/(.8*11.3)
    plus, minus = idle+ref+2.31+1.2+switch+7, idle+8+1.3*q["PTV09A-4225F-B103"]
    b.number("Reference load","1.30 + .63 + .40 bias + .063 per pot + 1.3 per signed",ref,"mA","Including threshold and divider allowance.")
    b.number("Converted input","(38 × 5.30 + 58 × 4.75)/(.8 × 11.3)",switch,"mA","Both converters at estimated ceilings.")
    b.number("Positive rail",f"{idle:g} + {ref:g} + 2.31 + 1.2 + {switch:.4f} + 7",plus,"mA",
             "Unloaded dual packages, REF load, lamp, reference IQ, converters and dynamic allowance.")
    b.number("Negative rail",f"{idle:g} + 8 + signed load",minus,"mA","Dual devices plus drive and negative bias.")
    b.number("Hot margin","0.80 × 120 − larger rail",96-max(plus,minus),"mA",
             "50 °C allocation. Reject over budget or hot foldback. Excludes faults and startup.")



def assemble(identity, spec):
    b = Frame(identity)
    surface(b, spec)
    conversion(b)
    scan(b)
    b.pack()
    for part in b.plan["local"]:
        selection = part["selection"]
        if selection["mpn"] == "PCM3060PWR":
            selection["gaps"].append(dict(field="current supplier evidence",
                consequence="DigiKey refresh returned HTTP 403. Earlier mapping is historical only.",
                resolve="Recheck exact model and packing against "+selection["order_code"]+" before relying on it"))
    return b
