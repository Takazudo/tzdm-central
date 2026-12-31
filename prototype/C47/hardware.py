"""Counted input, conversion and output assignments using C28 power and bias."""
from prototype.C28.hardware import Frame, FS, budget as audio_budget, API
from .front import surface


def conversion(b, spec):
    adc = [n+"buf" for n in spec.audio_in if "i"+n in b.ident["controls"]]
    dac = [n for n in spec.audio_out if "o"+n in b.ident["controls"]]
    assert len(adc) <= 2 and len(dac) <= 2
    adc += [None]*(2-len(adc))
    dac += [None]*(2-len(dac))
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
    b.number("Converter traversal","1000 × (ADC + DAC + 32)/46875",
             1000*((17.4 if any(adc) else 0)+(20 if any(dac) else 0)+32)/FS,"ms",
             "Active AC legs only, plus two scheduling windows. Add analysis, event and DC settling times.")


class ControlFrame(Frame):
    """The GP40 scan bank needs only digital power. No ADC/DAC codec rail."""

    def converter(self):
        pass

    def edge(self, src, dst, signal, kind, *args, **kwargs):
        if "I²S" in kind:
            signal,kind = ("3V2", "power") if src=="clock" else ("GP40 upward", "0…2.5 V DC")
        return super().edge(src,dst,signal,kind,*args,**kwargs)


def budget(b,pop):
    if not isinstance(b,ControlFrame):
        return audio_budget(b,pop)
    from collections import Counter
    q=Counter()
    for line in pop["lines"]:
        q[line["mpn"]]+=line["qty"]
    idle=q["OPA4191IPWR"]+q["LM393BIPWR"]+6*q["OPA4197IPWR"]
    ref=1.93+.063*q["PTV09A-4025F-B104"]
    switch=58*4.75/(.8*11.3)
    plus,minus=idle+ref+2.31+1.2+switch+7,idle+8
    b.number("Reference load","1.93 + .063 per knob",ref,"mA","Includes threshold and divider allowance.")
    b.number("Converted input","58 × 4.75 / (.8 × 11.3)",switch,"mA","Single digital feed.")
    b.number("Positive rail",f"{idle} + {ref:g} + 2.31 + 1.2 + {switch:.4f} + 7",plus,"mA",
             "Dual packages, REF load, lamp, reference IQ, converter and dynamic allowance.")
    b.number("Negative rail",f"{idle} + 8",minus,"mA","Dual packages plus sinking and bias.")
    b.number("Hot margin","0.80 × 120 − larger rail",96-max(plus,minus),"mA",
             "50 °C allocation. Excludes faults and startup.")


def assemble(identity, spec):
    b = Frame(identity) if spec.audio_in or spec.audio_out else ControlFrame(identity)
    surface(b, spec)
    if spec.audio_in or spec.audio_out:
        conversion(b, spec)
    scan = []
    for c in b.controls:
        p, n = c["id"][0], c["id"][1:]
        if p in "ks" or p == "i" and n not in spec.audio_in + spec.events:
            scan.append(n + ("buf" if p == "i" else ""))
        if p == "o" and n not in spec.audio_out:
            pin = "GP"+str(16 + len([m for m in b.math if m["subject"].startswith("DC send")]))
            gate = n in spec.gates
            b.edge("clock","path",pin+" "+n,"3V2 GPIO" if gate else "3V2 PWM")
            b.resistor(n+"boot",100,pin,"GND",4)
            src = pin
            if not gate:
                for j in range(2):
                    src = b.lowpass(n+"pole"+str(j),src,4,"C10")
            b.resistor(n+"lo",20,n+"neg","GND")
            b.resistor(n+"hi",10,n,n+"tap")
            b.resistor(n+"trim",10,n+"tap",n+"neg")
            b.amp(n,src,n+"neg")
            b.number("DC send "+n,"3.208 × (1 + (10 + 10)/20)",6.416,"V",
                     pin+" full-scale before cable. "+("Logic high." if gate else "Scale duty for 0…5 V at calibrated load."))
    assert len(scan)<=8 and len(b.bits)<=10
    for pin,n in enumerate(scan,40):
        k="GP"+str(pin)
        b.resistor(k+"feed",10,n,k)
        b.resistor(k+"load",10,k,"GND")
        b.rc(k+"reservoir","C10",k+" to GND",6)
        b.part(k+"limit","path","C47546","discrete","ADC clamp","1 GND 2 3V2 3 "+k)
    b.number("Direct scan","20 × "+str(len(scan)),20*len(scan),"µs",
             "GP40 upward, discard and retain at fixed address for each of "+", ".join(scan))
    if b.bits:
        b.number("Logic inputs","One GPIO per collector or switch",len(b.bits),"pins",
                 ", ".join(f"GP{p} {n}" for n,p in b.bits.items()))
    b.pack()
    for part in b.plan["local"]:
        if part["selection"]["mpn"]=="PCM3060PWR":
            part["selection"]["gaps"].append(dict(field="current supplier evidence",
                consequence="DigiKey returned HTTP 403 in C28. Reel identity is historical.",
                resolve="Check 296-38201-2-ND packing and suffix before reliance."))
    return b
