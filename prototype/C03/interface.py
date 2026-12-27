"""Stable panel sources. Captions run from open sense to grounded sense."""
from prototype.shared.contract import ROLES

SWITCHES = {
    "COAST": (["TRACK","HOLD"],"Follow the drummer or isolate the loop capacitor"),
    "DOUBLE": (["ONE","TWO"],"Feed back LOCAL or HALF for two local cycles"),
    "REST": (["GATE","END"],"Open the copied gate or mark only its natural end")
}
INPUTS = {
    "MOVE":"Apply signed displacement through DEPTH",
    "RESET":"Inhibit events and reinitialise while high",
    "SYNC":"Replace the internal boundary with incoming rises",
    "REF":"Supply rising phase references",
    "STRIKE":"Start four new delays on a rise",
    "KILL":"Clear pending events and pulses while high",
    "MIRROR":"High at the stroke reads the four distances from the top",
    "GATE":"Time the high interval and start a copy on each rise",
    "CLK":"Advance all phases on a rise",
    "SHIFT":"Queue one extra advance of 5 and 7 on a rise",
}
DIALS = {
    "LATE": ("Move the second attack later", "0…1 cycle fraction before limiting"),
    "EVEN": ("Set even-cycle delay with reversed modulation", "0…1 before limiting"),
    "DEPTH": ("Scale MOVE at the centre click, null at zero", "−1…0…+1"),
    "INERT": ("Slow correction by adding resistance", "0…10 kΩ nominal"),
    "TOL": ("Permit more time between phase edges", "0…9.53 ms nominal"),
    "RANGE": ("Lengthen the full sweep", "9.1…100 ms nominal"),
    "SCALE": ("Scale the duration selected at the attack", "0.5…1.5×"),
    "FIRST": ("Set substitute width before first release", "0…200 ms before scaling"),
    "CEIL": ("Cap measured duration", "8.98…200 ms"),
    "THRESH": ("Raise the hard accent trip", "0…5 V"),
    "LOW": ("Raise the soft accent lower trip", "0…5 V")
}
ANALOG = {
    "RAMP": ("Follow the rising beat phase","0…5 V","Held at full after a missed clock, zero in reset"),
    "ERROR": ("Read tuning correction relative to the live RATE setting","−5…+5 V","Approaches zero in reset"),
    "VALUE": ("Follow the selected voice knob until another wins","0…5 V","Zero before first event and in KILL"),
    "LEN": ("Read completed width at 25 mV/ms","0…5 V","Hold last capture, zero before one exists"),
    "CHANGE": ("Subtract the preceding width from the latest","−5…+5 V","First subtracts zero, zero in reset"),
    "ACC": ("Follow the mean of enabled weights with inactive terms zero","0…5 V","Keep flags until next beat, all off on reset")
}
VOICES = ["ONE","TWO","THREE","FOUR"]
OUTPUTS = dict(DOWN="Mark the start",UP="Trigger the displaced voice",PAIR="Combine both attacks",
               LOCAL="Play the local square wave",HALF="Play every second local cycle",
               LOCK="Indicate three consecutive good comparisons",END="Mark the last of four crossings",
               COPY="Play the borrowed time",CUT="Indicate premature interruption",HIT="Strike above THRESH",
               SOFT="Strike inside the LOW to THRESH window",BASE="Mark every accepted clock")
OUTPUTS.update({k:"Trigger after DLY"+str(i) for i,k in enumerate(VOICES,1)})


def dial(s,v,k):
    if k == "RATE":
        if s==11 and v=="B":
            return "Set the internal clock only, disconnected by SYNC","≈0.51…5.56 Hz free"
        return (("Increase ramp slope","≈0.51…5.61 Hz free") if s==11 else
                ("Set reset tuning and ERROR origin","0…5 V, central acquisition zone only"))
    if k.startswith("DLY"):
        return "Delay "+VOICES[int(k[-1])-1]+(" or advance in mirror" if v=="B" else ""), "0.98…99.02% of sweep"
    if k.startswith("CV"):
        return "Choose VALUE for "+VOICES[int(k[-1])-1],"0…5 V"
    if k.startswith("DIV"):
        return "Add weight on multiples of "+k[-1], "0…1.25 V contribution"
    return DIALS[k]


def surface(b, s, v, ids):
    ctrl, edge, pulse, cv = [],[],[],[]
    for c in ids:
        p,k = c[0],c[1:]
        block = "send" if p=="o" else "hands"
        lamp, states = None, []
        priority = "patch" if p in "io" else "live"
        if p == "i":
            fn, normal = INPUTS[k], "0 V"
            if k == "MOVE":
                span, load = "−2…+2 V","1 MΩ"
                b.call("input",block,c,control=c)
                b.invert("negMove",[("MOVE","R100")])
                b.cross("hands","path","buffered external voltage",["MOVE"])
                b.cross("path","hands","inverting track drive",["negMove"])
            else:
                span, load = "0…5 V, low ≤0.8 and high ≥2.2 V","100 kΩ shunt plus 100 kΩ series"
                edge.append(k)
                args = {}
                if k=="SYNC":
                    normal = "tick via normalLimit"
                    args.update(normal=normal, reason="Free cycle until a cable replaces the boundary")
                b.call("gate",block,c,control=c,**args)
        elif p=="o":
            load = "≥100 kΩ, 0…10 nF"
            if k in ANALOG:
                fn, span, normal = ANALOG[k]
                if k=="RAMP" and v!="B":
                    normal = "Free-running until RESET holds zero"
                cv.append(k)
                b.call("cv",block,c,control=c)
            else:
                normal = "Low when inactive"
                span = "0/3.2 V before output resistor" if s==15 else "0/5 V before output resistor"
                fn = OUTPUTS[k]
                if k=="COPY" and v=="A":
                    fn += " or emit its end pulse"
                pulse.append(k)
                b.call("audio",block,c,control=c)
        elif p=="t":
            states,fn = SWITCHES[k]
            span,normal,load = "Maintained two-way","Physical setting","10 kΩ pull-up"
            priority = "setup" if k=="DOUBLE" else "live"
            b.front(c,"C908280","2 sense, 1 ground, 3 open")
            b.rc(k+"pull","R10","5V to "+k+" contact",block="hands")
            b.rc(k+"bounce","R100",k+" contact to "+k+"RC",block="hands")
            b.rc(k+"debounce","C100",k+"RC to GND",block="hands")
            b.gate(k+"RC",k+"RC",k)
            b.cross("hands","time","filtered switch sense",[k+"RC"])
        else:
            fn, span = dial(s,v,k)
            load, normal = "High impedance follower","As set, clockwise increases"
            if k in ("RATE","FIRST","TOL","RANGE","LOW") or k.startswith("CV"):
                priority = "secondary"
            if p=="k":
                b.call("knob",block,c,control=c)
            elif p=="b":
                b.front(c,"C5440403","1 negMove, 2 wiper, 3 MOVE")
                b.amp(k,"DEPTH wiper",block="hands")
            else:
                normal = "As set, upward increases"
                lamp = "Red tracks wiper level, dark near zero. L open"
                if k == "INERT":
                    b.front(c,"C17590043","1 pcFeed, 2 tied to 3 INERT return, B track lamp, E cathode, L open")
                    b.rc("trackingLED","R4","tracking buffer to INERT B",block="hands")
                    b.amp("tracking buffer","COAST contact",block="hands")
                    b.part("lampRev","hands","C2500","discrete","Reverse path","1 ground at E, 3 B, 2 open")
                    lamp = "Red in TRACK, dark in HOLD, L open"
                    load = "Loop current through 4.7 kΩ minimum plus switch"
                else:
                    drive = "basis" if k=="SCALE" else None
                    if drive:
                        b.front(c,"C17590043","1 ground, 3 "+drive+", 2 wiper, B anode, E cathode, L open")
                        b.rc(k+"lamp","R2",k+" E to ground",block="hands")
                        b.part(k+"reverse","hands","C2500","discrete","Reverse path",k+" 1 E, 3 B, 2 open")
                        b.amp(k+" B",k+" wiper",k+" E","hands")
                        lamp += ". Full brightness follows "+drive
                    else:
                        b.call("slider",block,c,control=c)
                    b.amp(k,k+" wiper",block="hands")
            if k!="INERT":
                ctrl.append(k)
        b.controls.append(dict(id=c,label=k,role=ROLES[p],role_alias=None,reason=None,function=fn,
                               priority=priority,range=span,normal=normal,load=load,states=states,
                               lamp=lamp,centre_zero=p=="b",block=block,instance=c))
    b.cross("rack","hands","supply",["GND","VCC","VEE","5V","CREF","+REF"])
    b.edge("hands","send","VCC, VEE, GND","supply")
    b.cross("hands","time","5 V receiver",edge)
    b.cross("hands","path","buffered settings",ctrl)
    b.cross("time","send","3.2 V logic" if s==15 else "5 V logic",pulse)
    b.cross("path","send","analog voltage",cv)
