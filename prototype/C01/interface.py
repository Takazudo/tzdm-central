"""Physical controls and crossings. Both panel alternatives use the same assignments."""
from prototype.shared.contract import ROLES

# Open sense first, grounded second. Keep print limits separate from the action.
LEGENDS = {
    "TIE": ["HIT", "TIE"],
    "ONCE": ["LOOP", "ONCE"],
    "REHOME": ["STAY", "HOME"],
    "FALL": ["NORM", "MIRROR"]
}
SWITCH = {
    "TIE": ["Strike next entry", "Suppress next entry"],
    "ONCE": ["Loop", "Stop after fourth dwell"],
    "REHOME": ["Stay at limit", "Reload HOME at limit"],
    "FALL": ["Normal lookup", "Reverse descending lookup"]
}

PORTS = {
    "CLK":"Start one timed advance", "RESET":"Clear sequence and inhibit clocks while high",
    "START":"Arm first step for next clock", "ENTER":"Pulse on a new dwell",
    "WRAP":"Pulse on loop return", "DONE":"Pulse when last dwell expires in one-shot mode",
    "TRIGA":"Request next A voltage", "TRIGB":"Request next B voltage",
    "HIT":"One pulse per winning window", "WHO":"High while A owns shared output",
    "LOST":"Pulse for a discarded lock request", "CVA":"Hold last accepted A sample",
    "CVB":"Hold last accepted B sample", "IN":"Source for the first memory",
    "CLEAR":"Discharge both banks, even during freeze", "FREEZE":"Preserve Q3 and Q4 while high",
    "THAW":"Pulse on first resumed transfer", "SUM":"Mean after tap weights and master level",
    "EDGE":"Pulse on reaching or crossing a bound", "LAP":"Pulse when interval three commits",
    "ADD":"External signed increment before depth", "SCAN":"Voltage compared to four thresholds",
    "STEP":"Pulse on a new occupied band", "TOP":"High in highest occupied band",
    "CLOCK":"Sample all four band decisions together",
}
CV = ["Selected live level","Winner through shared slew","Weighted mean","Committed accumulator","Addressed plateau"]
FUNCTION = {
    "LV":("Raise the live voltage for position ","0…5 V"),
    "LEN":("Set clocks on entry to position ","1…8 clocks over eight sectors"),
    "A":("Set phrase A position ","0…5 V"),"B":("Set phrase B position ","0…5 V"),
    "TAP":("Weight the copy at Q","0…1"),"BAND":("Set plateau ","0…5 V"),
    "GLIDE":("Lengthen the shared rise and fall","Approx. 10…61 ms for 5 V"),
    "LOCK":("Extend exclusive control after a win","0…500 ms"),
    "LEVEL":("Scale the four-way mean","0…1"),"RETURN":("Feed Q4 back to the write summer","0…0.51"),
    "HOME":("Set reset level","0…5 V"),"SPAN":("Set both ends of the interval pots","0…5 V"),
    "INC":("Adjust signed increment ","−SPAN…+SPAN"),"DEPTH":("Multiply ADD","−1…+1"),
    "HYST":("Widen downward threshold separation","0…255 mV"),
    "SHIFT":("Move scan voltage before comparison","−1…+1 V")
}


def surface(b, s, v, ids):
    gate_in, knob, analog_in, logic_out, analog_out, toggles = [],[],[],[],[],[]
    for c in ids:
        prefix, key = c[0], c[1:]
        base = key.rstrip("12345")
        block="hands"
        states=[]
        lamp=None
        priority="live"
        normal="As set, clockwise increases magnitude or signed value"
        load="High impedance wiper follower"
        if prefix=="i":
            priority="patch"
            fn=PORTS[key]
            normal="0 V"
            if key in ("SCAN","IN","ADD"):
                recipe="input"
                span="−2…+2 V" if key=="ADD" else "0…5 V"
                analog_in.append(key)
                load="1 MΩ nominal"
            else:
                recipe="gate"
                span="0…5 V nominal, low ≤0.8 V, high ≥2.2 V"
                gate_in.append(key)
                load="100 kΩ shunt plus 100 kΩ series to hysteretic receiver"
        elif prefix=="o":
            priority="patch"
            block="send"
            recipe="cv"
            load="≥100 kΩ, 0…10 nF"
            fn=CV[s-1] if key=="CV" else ("Buffered memory "+key[-1] if base=="Q" else PORTS[key])
            if key.startswith("CV") or base=="Q" or key=="SUM":
                span="0…5 V nominal"
                normal="Hold or track as selected, reset to zero" if s!=4 else "HOME on reset"
                if s==5: normal="Track selected fader, BAND1 before first capture"
                analog_out.append(key)
            else:
                span="0/3.2 V nominal" if s<=2 else "0/5 V nominal"
                normal="Low unless asserted"
                logic_out.append(key)
        elif prefix=="t":
            priority="setup"
            states=LEGENDS[base]
            fn=SWITCH[base][1]+(" from step "+key[-1] if base=="TIE" else "")
            span="Two maintained throws, first at open sense, second grounded"
            normal="Mechanical position"
            load="10 kΩ pull-up"
            toggles.append(key)
            recipe="toggle"
            if s>2:
                recipe=None
                b.front(c,"C908280","2 sense, 1 ground, 3 open")
                b.rc(key+"pull","R10","5V to "+key+" contact",block="hands")
                b.rc(key+"bounce","R100",key+" contact to "+key+" filter",block="hands")
                b.rc(key+"debounce","C100",key+" filter to ground",block="hands")
                b.gate(key+"Filter",key+"Filter",key)
                if key=="REHOME": b.neg(key)
        else:
            fn,span=FUNCTION[base]
            fn+=key[len(base):]
            recipe={"s":"slider","k":"knob","b":"signed"}[prefix]
            if key in ("HYST","SPAN","LEVEL","LOCK"): priority="secondary"
            if prefix=="s":
                normal="As set, upward increases"
                lamp="Integral red LED follows wiper voltage, dark near zero. L unused"
                if s!=3 and s!=4:
                    load="Wiper to meter amplifier, driven E feeds selector"
                if s==3:
                    recipe=None
                    b.front(c,"C17590043","1 GND, 3 Q"+key[-1]+", 2 wiper, B anode E cathode L open. Reverse track ends for inverted mounting")
                    b.rc(key+"lamp","R2",key+" E to ground",block="hands")
                    b.part(key+"rev","hands","C2500","discrete","Lamp reverse return",key+" 1 E, 3 B, 2 open")
                    b.amp(key+" B",key+" wiper",key+" E","hands")
                if s in (3,4): b.amp(key,key+" wiper",block="hands")
            if key in ("LEVEL","RETURN") or (s==4 and prefix=="b"):
                recipe=None
                low,high={"LEVEL":("GND","meanOut"),"RETURN":("GND","Q4"),
                          "DEPTH":("negAdd","ADD")}.get(key,("negSpan","SPAN"))
                b.front(c,"C5440403" if prefix=="b" else "C5830005","1 "+low+", 2 wiper, 3 "+high)
                if s in (3,4): b.amp(key,key+" wiper",block="hands")
            if key=="GLIDE":
                recipe=None
                b.front(c,"C5830005","1 ground, 2 tied to 3 to GLIDE bias feed, clockwise adds resistance")
                load="20 kΩ minimum to OTA bias"
            knob.append(key)
        if recipe: b.call(recipe,block,c,control=c)
        b.controls.append(dict(id=c,label=key,role=ROLES[prefix],role_alias=None,reason=None,
            function=fn.strip(),priority=priority,range=span,normal=normal,load=load,states=states,
            lamp=lamp,centre_zero=prefix=="b",block=block,instance="allocated by expansion"))

    b.cross("rack","hands","supply",["VCC","VEE","GND","5V","CREF"]+
            (["+REF"] if s==4 else [])+(["3V2"] if s<=2 and toggles else []))
    if s==5: b.cross("hands","path","reference",["+REF"])
    if s<=2 and toggles: b.edge("time","rack","3V2","local distribution")
    b.edge("hands","send","VCC, VEE, GND","supply")
    b.cross("hands","time","gate 5 V",gate_in)
    b.cross("hands","time","switch",toggles if s<=2 else [k+"Filter" for k in toggles])
    b.cross("hands","time","buffered dial",[k for k in knob if k.startswith("LEN") or k=="LOCK"])
    b.cross("hands","path","control or CV",[k for k in knob+analog_in if not k.startswith("LEN") and k!="LOCK"])
    b.cross("path","send","analog CV",analog_out)
    b.cross("time","send","logic",logic_out)
    if s==3:
        b.cross("path","hands","pot drive",["meanOut"])
        b.edge("send","hands","Q1…4 pre-driver branches","tap drive")
    if s==4:
        b.cross("path","hands","pot drive",["negSpan"]+(["negAdd"] if v=="B" else []))


def finish(b,ids):
    def item(key,category,title,quantity,controls=()):
        if quantity:
            b.plan["extras"].append(dict(id=key,category=category,description=title,qty=quantity,controls=list(controls)))
    for key,letters,title in [("knobs","kb","Jtung LS10125ZW D shaft knobs, verify insert and pointer"),
            ("black","i","Black jack nuts"),("red","o","Red jack nuts"),("rings","io","Silver 6 × 9 × 0.5 mm washers"),
            ("switchNut","t","Toggle nut sets"),("switchRing","t","Toggle washers"),
            ("switchPost","t","1.4 mm toggle spacers")]:
        controls=[c for c in ids if c[0] in letters]
        item(key,"finish",title,len(controls),controls)
    item("panel","mechanical","Grounded 3U panel, selected alternative only",1)
    item("posts","mechanical","12 mm M3 loose stack posts",4)
    item("bolts","mechanical","M3 stack fasteners",8)
    item("rackScrews","mechanical","Rack fasteners, two diagonal",2)
    item("ribbon","lead","Keyed rack power ribbon",1)
    if any(c["recipe"]=="processor" for c in b.plan["calls"]):
        item("debug","lead","Removable target-compatible SWD lead",1)
