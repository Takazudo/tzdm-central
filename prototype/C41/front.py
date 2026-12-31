"""Effect front obligations using C28 normal, protection and loading conventions."""
from prototype.shared.contract import ROLES
from prototype.C01.interface import finish
from prototype.C28.front import event

EVENT = set("CLK GRAB RESET CUT INV THROW GATE ARM RST SYNC HOME HOLD TRIG PUNCH BRAKE STEP TAKE SWAP".split())
AUDIO = {"IN", "RET", "AUX", "SC", "SIDE"}
CV_OUT = set("LAP MASK END CUE WRAP TURN ENV RAIL OPEN DIP QUIET PHASE FIRE STILL GATE".split())


def event_input(idx, name):
    return name in EVENT or name == "KEY" and idx == 204


def audio_input(idx, name):
    return name in AUDIO or name=="KEY" and idx in (217,221)


def parameters(spec):
    values = dict(IN="Live programme", OUT="Insert after MIX", L="Left after MIX",
                  R="Right after MIX", MIX="Fade dry to wet;0…1 wet")
    values.update(item.split("=", 1) for item in spec.split("|"))
    return values


def surface(b, spec):
    values = parameters(spec)
    ids = b.ident["controls"]
    ins, outs, bits = [], [], []
    if any(event_input(b.idx, x[1:]) for x in ids if x.startswith("i")):
        b.resistor("trHi", 20, "+REF", "TRIP", 6, "hands")
        b.resistor("trLo", 10, "TRIP", "GND", 6, "hands")
        b.rc("trC", "C100", "TRIP to GND", 6, "hands")
    for c in ids:
        p, n = c[0], c[1:]
        action, _, span = values[n].partition(";")
        span = span or ("0…5 V" if event_input(b.idx, n) and p=="i" else "±3 V peak")
        states = span.split("/") if p=="t" else []
        block = "hands"
        lamp = None
        normal, load = "Clockwise increases", "100 kΩ buffered, no click"
        priority = "patch" if p in "io" else "live"
        if p == "i":
            normal = "0 V"
            load = "1 MΩ, 4.7 kΩ series"
            if event_input(b.idx, n):
                event(b,c,n)
                span += ", ≥1 ms"
                load = "100 kΩ to ground plus 100 kΩ sense"
                bits.append(n+"Q")
            else:
                b.part("tip"+n,"hands","C56407603","front","input",
                       f"T {n}, S ground, TN {normal}",control=c,normal=normal)
                b.rc(n+"load","R1M",n+" to GND",12,"hands")
                b.rc(n+"arm","R4",n+" to "+n+"sense",12,"hands")
                b.part(n+"protect","hands","C155248","discrete","Input guard",
                       "1 VEE 2 VCC 3 "+n+"sense")
                b.amp(n+"bus",n+"sense",block="hands")
                ins.append(n+"bus")
        elif p == "o":
            block = "send"
            normal = "Zero idle, TN isolated"
            load = "1.5 kΩ series to ≥100 kΩ, ≤1 nF"
            if n in {"RAIL","OPEN","PHASE"}:
                normal = "5 V idle after startup, zero during reset or fault, TN isolated"
            b.front(c,"C56407603",n+" tip, S ground, TN open",block)
            b.amp(n+"drive",n,block=block)
            b.rc(n+"out","R15",n+"drive to "+n+" tip",24,block)
            outs.append(n)
        elif p == "t":
            b.call("toggle","hands","sw"+n,control=c)
            normal, load = states[0]+" at POS.1", "10 kΩ pull-up, active low"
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
                if p == "b":
                    b.front(c,"C5440403",f"1 -REF 2 {n} wiper 3 +REF")
                    normal,load = "Centre click at zero", "10 kΩ buffered between ±REF"
                else:
                    b.front(c,"C5830005",f"1 ground 2 {n} wiper 3 +REF")
            b.amp(n,n+" wiper",block="hands")
            ins.append(n)
        b.controls.append(dict(id=c,label=n,role=ROLES[p],role_alias=None,reason=None,
            function=action,priority=priority,range=span,normal=normal,load=load,
            states=states,lamp=lamp,centre_zero=p=="b",block=block,instance="unallocated"))
    b.cross("hands","path","buffered analog",ins)
    b.cross("hands","clock","3V2 contact or event",bits)
    b.cross("path","send","audio or recovered CV",outs)
    b.bits = {n:6+i for i,n in enumerate(bits)}
    finish(b,ids)
    b.plan["extras"].extend([
        dict(id="case",category="mechanical",description="External powered 3U enclosure with free bus position",qty=1,controls=[]),
        dict(id="leads",category="lead",description="Removable mono patch leads, fully patched",qty=len(outs)+sum(c.startswith("i") for c in ids),controls=[]),
        dict(id="substrates",category="mechanical",description="Front and engine substrates, fit on hold",qty=2,controls=[])])
