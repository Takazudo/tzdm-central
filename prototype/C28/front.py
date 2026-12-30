"""Electrical contracts in register order. Independent builds use only their own delta."""
from prototype.shared.contract import ROLES
from prototype.C01.interface import finish

CONTACTS = {"KEY": ["KICK", "EXT"], "EXT": ["SC", "CV"],
            "ORDER": ["D>R", "R>D"], "REV": ["FWD", "REV"]}
EVENT = {"CH", "OH", "CHOKE", "CLK", "TRIG"}
PARAM = {
    "CH": ("Start short articulation and retire open", "0…5 V"),
    "OH": ("Start long articulation", "0…5 V"),
    "CHOKE": ("Kill and inhibit while high", "0…5 V"),
    "TRIG": ("Restart the ride", "0…5 V"),
    "CLK": ("One rising edge per quarter", "0…5 V, 80…200 BPM"),
    "ACC": ("Latch strike strength", "0…5 V to 0.6…1 gain"),
    "METAL": ("Transpose all six phases", "−7…+7 st"),
    "METALCV": ("Add common pitch", "±5 V to ±5 st"),
    "SPREAD": ("Separate the six log frequencies", "0.7…1.3 × log spacing"),
    "CUT": ("Raise shared high-pass corner", "3…9 kHz"),
    "CHD": ("Lengthen closed decay", "15…90 ms τ"),
    "OHD": ("Lengthen open decay", "80…500 ms τ"),
    "SOFT": ("Slow the choke ramp", "1…20 ms"),
    "RAW": ("Continuous unfiltered six-way sum", "±3 V peak"),
    "RATE": ("Increase read increment", "0.5…1.5×"),
    "RATECV": ("Add rate before bounding", "±5 V to ±0.25×"),
    "START": ("Skip the leading edge of either window", "0…20 ms at 1×"),
    "TONE": ("Open the reconstruction low-pass", "3…15 kHz"),
    "END": ("Extend the selected window", "25…100% of source span"),
    "BELL": ("Fade from bell to bow", "0…1 bow"),
    "DEC": ("Lengthen whole ride decay", "0.12…1.2 s τ"),
    "DAMP": ("Accelerate high-band loss", "1…6× decay rate"),
    "REV": ("Latch read direction on strike", "forward or reverse"),
    "TAIL": ("Isolate shaped ride after attack", "±3 V peak"),
    "OUT": ("Main mono audio", "±3 V nominal peak"),
    "ENV": ("Positive amplitude command", "0…5 V"),
    "KICK": ("Excite wet branch and supply dry and local key", "±3 V peak"),
    "SC": ("External audio detector only", "±3 V peak"),
    "CV": ("Direct reduction command, independent of REL", "0…5 V"),
    "KEY": ("Choose internal kick or EXT selection", "one key"),
    "EXT": ("Choose external audio or positive control", "ignored with KICK"),
    "ORDER": ("Set first and second effect", "delay first or room first"),
    "DIV": ("Step through three zones", "1/16, 1/8, 3/16"),
    "FB": ("Raise local delay feedback", "0…0.80"),
    "ROOM": ("Increase low-band RT60 target", "0.25…2.5 s"),
    "LOW": ("Open return low-pass", "80…450 Hz"),
    "DUCK": ("Increase wet attenuation per full key", "0…24 dB loss"),
    "REL": ("Extend audio follower recovery", "40…300 ms τ"),
    "MIX": ("Linear dry to ducked wet", "0…1 wet"),
    "COMP": ("Lower master threshold", "4.5…0.5 V peak, 2:1"),
    "DRIVE": ("Increase interstage curvature", "1…4×"),
    "WET": ("Post-duck return before MIX", "±3 V peak"),
    "TEXT": ("Texture for wet excitation only", "±3 V peak"),
    "SEND": ("Raise texture level", "0…1 contribution"),
    "RELCV": ("Offset audio recovery", "±5 V to ±130 ms"),
    "RET": ("Replace the shaped field before duck", "±3 V peak"),
    "TRIM": ("Attenuate insert or normal, unity clockwise", "0…1"),
}


def event(b, c, n):
    b.part("tip"+n, "hands", "C56407603", "front", "input",
           "S and TN ground, T "+n, control=c, normal="0 V")
    for tag, value, a, z in [("bias",100,n,"GND"), ("sense",100,n,n+"plus"),
                             ("hyst","1M",n+"Q",n+"plus"), ("up",10,"3V2",n+"Q")]:
        b.resistor(n+tag, value, a, z, 12, "hands")
    b.part(n+"limit", "hands", "C47546", "discrete", "Limit event excursion",
           "1 ground 2 VCC 3 "+n+"plus")
    b.job("cmp", n+"Q open collector from + "+n+"plus and − TRIP", "hands")


def surface(b):
    ids = b.ident["controls"]
    ins, outs, bits = [], [], []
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
            if n in EVENT:
                event(b,c,n)
                span += ", ≥1 ms"
                load = "100 kΩ to ground plus 100 kΩ sense"
                bits.append(n+"Q")
            else:
                if n == "RET":
                    normal = "SEND before output limit"
                b.part("tip"+n,"hands","C56407603","front","input",
                       f"T {n}, S ground, TN {normal}",control=c,normal=normal)
                b.rc(n+"load","R1M",n+" to GND",12,"hands")
                b.rc(n+"arm","R4",n+" to "+n+"sense",12,"hands")
                b.part(n+"protect","hands","C155248","discrete","Input guard",
                       "1 VEE 2 VCC 3 "+n+"sense")
                b.amp(n+"buf",n+"sense",block="hands")
                if n != "RET":
                    ins.append(n)
        elif p == "o":
            block = "send"
            normal = "Zero idle, TN isolated"
            if n == "RAW":
                normal = "Free after start, TN isolated"
            if n == "SEND":
                action, span = "Filtered field before insert and duck", "±3 V peak"
                b.edge("send","hands","SEND before output limit","RET normal")
            if n == "ENV" and b.idx == 140:
                action = "Selected key before depth"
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
                high = "RETbuf" if n == "TRIM" else "+REF"
                b.front(c,"C5830005",f"1 ground 2 {n} wiper 3 {high}")
                if n == "TRIM":
                    load = "100 kΩ on RET buffer, no click"
            b.amp(n,n+" wiper",block="hands")
            ins.append(n)
        b.controls.append(dict(id=c,label=n,role=ROLES[p],role_alias=None,reason=None,
            function=action,priority=priority,range=span,normal=normal,load=load,
            states=CONTACTS.get(n,[]),lamp=lamp,centre_zero=False,block=block,instance="unallocated"))
    b.cross("hands","path","buffered analog",ins)
    b.cross("hands","clock","3V2 contact or event",bits)
    b.cross("path","send","audio or envelope",outs)
    b.bits = {n:6+i for i,n in enumerate(bits)}
    finish(b,ids)
    b.plan["extras"].extend([
        dict(id="case",category="mechanical",description="External powered 3U enclosure with free bus position",qty=1,controls=[]),
        dict(id="leads",category="lead",description="Removable mono patch leads, fully patched",qty=len(outs)+sum(c.startswith("i") for c in ids),controls=[]),
        dict(id="substrates",category="mechanical",description="Front and engine substrates, fit on hold",qty=2,controls=[])])
