"""Electrical contracts in register order. Independent builds use only their own delta."""
from prototype.shared.contract import ROLES
from prototype.C01.interface import finish

def event(b, c, n):
    b.part("tip"+n, "hands", "C56407603", "front", "input",
           "S and TN ground, T "+n, control=c, normal="0 V")
    for tag, value, a, z in [("bias",100,n,"GND"), ("sense",100,n,n+"plus"),
                             ("hyst","1M",n+"Q",n+"plus"), ("up",10,"3V2",n+"Q")]:
        b.resistor(n+tag, value, a, z, 12, "hands")
    b.part(n+"limit", "hands", "C47546", "discrete", "Limit event excursion",
           "1 ground 2 VCC 3 "+n+"plus")
    b.job("cmp", n+"Q open collector from + "+n+"plus and − TRIP", "hands")


def surface(b, spec):
    ids = b.ident["controls"]
    ins, outs, bits = [], [], []
    if spec.events:
        b.resistor("trHi", 20, "+REF", "TRIP", 6, "hands")
        b.resistor("trLo", 10, "TRIP", "GND", 6, "hands")
        b.rc("trC", "C100", "TRIP to GND", 6, "hands")
    for c in ids:
        p, n = c[0], c[1:]
        action, span = spec.roles[c]
        throws = span.split("/") if p == "t" else []
        block = "hands"
        lamp = None
        normal, load = "Clockwise increases", "100 kΩ buffered, no click"
        priority = "patch" if p in "io" else "live"
        if p == "i":
            normal = "0 V"
            load = "1 MΩ, 4.7 kΩ series"
            if n in spec.events:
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
                b.amp(n+"buf",n+"sense",block="hands")
                ins.append(n+"buf")
        elif p == "o":
            block = "send"
            normal = "TN open, " + spec.idle[b.v]
            load = "1.5 kΩ series to ≥100 kΩ, ≤1 nF"
            b.front(c,"C56407603",n+" tip, S ground, TN open",block)
            b.amp(n+"drive",n,block=block)
            b.rc(n+"out","R15",n+"drive to "+n+" tip",24,block)
            outs.append(n)
        elif p == "t":
            b.call("toggle","hands","sw"+n,control=c)
            normal, load = throws[0]+" startup patch", "10 kΩ pull-up, active low"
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
            states=throws,lamp=lamp,centre_zero=False,block=block,instance="unallocated"))
    b.cross("hands","path","buffered analog",ins)
    b.cross("hands","clock","3V2 contact or event",bits)
    b.cross("path","send","conditioned output",outs)
    b.bits = {n:6+i for i,n in enumerate(bits)}
    finish(b,ids)
    b.plan["extras"].extend([
        dict(id="case",category="mechanical",description="External powered 3U enclosure with free bus position",qty=1,controls=[]),
        dict(id="leads",category="lead",description="Removable mono patch leads, fully patched",qty=len(outs)+sum(c.startswith("i") for c in ids),controls=[]),
        dict(id="substrates",category="mechanical",description="Front and engine substrates, fit on hold",qty=2,controls=[])])
