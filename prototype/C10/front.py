"""Panel contracts, power and named crossings."""
from prototype.shared.contract import ROLES

FUNCTIONS={
    "STRIKE":"Fire a short mallet pulse", "HIT":"Pulse body A only",
    "P-CV":"Shift the strike point", "BODY":"Read the weighted body",
    "TOP":"Hear the upper mode separately", "POS":"Cross the middle-mode node",
    "HARD":"Open the high-mode excitation", "RING":"Reduce dissipation in all modes",
    "SPREAD":"Raise the uppermost ratio", "FREQ":"Raise the common frequency",
    "TUNE":"Trim all modes above or below centre", "DAMP":"Pulse the brake until timeout or next strike",
    "LENGTH":"Lengthen the clock period and lower the return pitch",
    "LOSS":"Increase loss", "BRIGHT":"Admit more wideband return",
    "BURST":"Prolong excitation after the leading edge", "PLUCK":"Start a noise window",
    "L-CV":"Add or subtract electrical length", "STRING":"Hear the coloured return before LOSS",
    "RAW":"Monitor the reconstructed delay tap before colour", "INVERT":"Choose return polarity",
    "TOUCH":"Attenuate the return while held", "DETUNE":"Trim only body B",
    "WEIGHT":"Shift bridge response toward A and reduce B reciprocally",
    "BRIDGE":"Exchange displacement through a spring term", "TAILA":"Lengthen A",
    "TAILB":"Lengthen B", "A-IN":"Add a continuous force to A", "B-IN":"Add a continuous force to B",
    "LINK":"Increase coupling electrically", "A":"Isolate body A", "B":"Isolate body B",
    "MIX":"Hear the signed sum of both displacements", "LIFT":"Disconnect both transfer directions",
    "PRESS":"Increase the strength of friction", "SPEED":"Raise bow velocity magnitude",
    "S-CV":"Offset speed before direction", "SLIP":"Monitor inverted bow minus body velocity",
    "REV":"Reverse the direction of motion", "ROSIN":"Add filtered grain to relative velocity",
    "AIR":"Raise drive and cross the register break", "HISS":"Blend in bright turbulence",
    "VENT":"Raise both transition thresholds", "BREATH":"Apply external wind pressure",
    "V-CV":"Raise vent setting electrically", "PIPE":"Combine lower and upper resonances",
    "WIND":"Hear the gated jet independently", "BORE":"Choose the upper partial",
    "TONGUE":"Interrupt excitation without discharging the pipe"
}
STATES={"REV":["FWD","REV"],"BORE":["2","3"],"INVERT":["POS","NEG"]}
GATES={"PLUCK","HIT","STRIKE","DAMP","TOUCH","LIFT","TONGUE"}
TO_EXC={46:"STRIKE POS P-CV EXC HARD DAMP",47:"PLUCK EXC BURST PICK",
        48:"HIT A-IN B-IN",49:"PRESS SPEED P-CV S-CV REV ROSIN",
        50:"AIR VENT HISS BREATH V-CV TONGUE"}


# The shared logic recipe screens a fixed 2 V drop. The delay line draws
# more. Keep the dependent threshold, gate and pulse obligations explicit
# for this family only, using the same parts and terminal assignments.
LINE_MA={"Core":20.76,"A":22.39,"B":21.89}


def line_supply(p,v):
    i=LINE_MA[v]
    p.rc("logicFilter","100",f"VCC to regulator input at {i} mA, {i*i*.101:.4f} mW at 101 Ω",
         round(i*.101,6))
    rails={"input":p.rc("regInput","1u","filtered VCC to ground"),
           "output":p.rc("regOutput","10u","5V to ground",5.25)}
    p.part("lineReg","C87360","ic","logic","8 filtered VCC, 1 +5 V, 2/3/6/7 ground, 4/5 open",
           allocation=dict(instance="lineReg",capacity=1,used=[dict(slot="1",function="Supply local 5V")],
                           unused=[],bypass=list(rails.values())),rails=rails,programming=None)
    p.rc("crefTop","20k","5V to CREF",5.25)
    p.rc("crefFoot","10k","CREF to ground",5.25)
    p.rc("crefCap","100n","CREF to ground",5.25)


def line_gate(p,c,label):
    p.part(c+"Panel","C56407603","front","input","S ground, T signal, TN 0 V",control=c,normal="0 V")
    p.rc(c+"Load","100k1",label+" tip to ground")
    p.rc(c+"Limit","100k1",label+" tip to "+label+" plus")
    p.part(c+"Clamp","C47546","discrete","gate clamp","1 ground, 2 VCC, 3 "+label+" plus")
    p.rc(c+"Hyst","1M",label+" collector to "+label+" plus")
    p.cmp(label,label+" plus","CREF")


def front(p,n,v,ids):
    p.block("rack","engine","power","Protect the rack and derive references",
            "±12 V in, assume ±11.3 V after protection. Keep 5V logic apart from ±REF.",
            "Keyed header, diode and resettable fuse per rail, local reservoirs, reference inverter and regulator")
    p.block("hands","front","mixed","Read gestures and external sources",
            "Empty inputs return to zero. Up and clockwise increase. Preserve bipolar centre marks.",
            "Protected tip followers or gate comparators. Light each slider from its wiper and buffer E separately.")
    p.block("send","front","analog","Isolate the listening taps",
            "Local unity feedback before 1.5 kΩ. Patch each output independently.",
            "One driver per tip with grounded sleeve and free TN")
    gates=any(c[1:] in GATES for c in ids)
    logic=n!=49 or v!="Core"
    threshold=gates or n==50 or (n==49 and v=="A")
    for r,use in [("power",True),("reference",True),("logic",logic),("threshold",threshold)]:
        if use and not (n==47 and r in ("logic","threshold")):
            p.call(r,"rack",r)
    p.home="rack"
    if n==47:
        line_supply(p,v)
    p.part("negCatch","C47460","discrete","Negative rail rise clamp",
           "VEE anode to ground cathode. Additional catch during asymmetric start")
    p.cross("rack","hands","power",["VCC","VEE","GND","+REF"]+
            (["-REF"] if n!=47 else [])+(["5V"] if gates or v=="A" and n in (49,50) else [])+
            (["CREF"] if gates else []))
    p.edge("hands","send","VCC VEE GND","power")
    for block in ("excite","body"):
        p.edge("rack",block,"VCC VEE GND ±REF"+(" 5V" if logic else "")+(" CREF" if threshold else ""),"power")
    paths={}
    p.home="hands"
    for c in ids:
        prefix,label=c[0],c[1:]
        dest="excite" if label in TO_EXC[n].split() else "body"
        home="hands"
        role=ROLES[prefix]
        func=FUNCTIONS.get(label)
        if label=="EXC":
            func={46:"Add excitation continuously before position weighting",
                  47:"Mix external excitation inside the pluck window",
                  49:"Apply an independent force to the body"}[n]
        if label=="PICK":
            func="Select pickup weights after the modes" if n==46 else "Set burst gain independently of delay"
        if n==49:
            func={"P-CV":"Add pressure before friction control","BODY":"Monitor body displacement"}.get(label,func)
        priority="patch" if prefix in "io" else "secondary" if prefix in "bt" else "live"
        if c=="kFREQ":
            priority="setup"
        lamp=None
        states=[]
        recipe={"s":"slider","k":"knob","b":"signed","o":"audio","i":"input","t":None}[prefix]
        normal="As set, clockwise increases"
        span="0…5 V continuous"
        load="100 kΩ across +REF and ground, buffered"
        domain="buffered DC"
        if prefix=="i":
            normal="0 V"
            span="±5 V" if label in ("P-CV","L-CV","S-CV","EXC","A-IN","B-IN") else "0…5 V"
            if c=="iP-CV":
                span="0…5 V"
            load="1 MΩ, 4.7 kΩ series"
            if label in ("EXC","A-IN","B-IN"):
                domain="audio"
            if label in GATES:
                recipe="gate"
                span="0…5 V, ≥1 ms high and low"
                load="100 kΩ shunt, 100 kΩ series with 1 MΩ feedback"
                domain="5 V logic"
        if prefix=="o":
            home="send"
            normal="Open load"
            span="Audio, aim within ±5 V, clip on excess"
            load="1.5 kΩ source to ≥100 kΩ, ≤1 nF"
            domain="audio"
        if prefix=="s":
            normal="As set, upward increases"
            load="10 kΩ track, E follower isolates lamp sense"
            lamp="Red follows local travel, dark at bottom, independent of jack modulation"
            p.amp(label,label+" lamp cathode E")
        if prefix=="b":
            normal="Centre tick targets 0 V, verify offset"
            span="−5…+5 V with centre detent"
            load="10 kΩ across ±REF, buffered"
        if prefix=="t":
            states=STATES[label]
            span="0 / 4.55 V nominal"
            normal="Maintained, open transition tends low"
            load="10 kΩ pull-down after 1 kΩ series"
            domain="switch level"
            p.part("lever"+label,"C908280","front",role,
                   "2 common, 1 ground "+states[0]+", 3 5V "+states[1],control=c)
            p.rc(label+"limit","1k",label+" common to "+label,5.3)
            p.rc(label+"off","10k",label+" to ground")
            p.rc(label+"filter","100n",label+" to ground")
        if n==47 and recipe=="gate":
            line_gate(p,c,label)
        elif recipe:
            p.call(recipe,home,c,control=c)
        path=(dest,"send",domain) if prefix=="o" else ("hands",dest,domain)
        paths.setdefault(path,[]).append(label)
        p.controls.append(dict(id=c,label=label,role=role,role_alias=None,reason=None,
            function=func,priority=priority,range=span,normal=normal,load=load,states=states,
            lamp=lamp,centre_zero=prefix=="b",block=home,instance="pending"))
    for path,labels in paths.items():
        p.cross(*path,labels)
    for k,letters,title in [("knobs","kb","Jtung LS10125ZW, verify D insert and index"),
        ("black","i","Black jack nut"),("red","o","Red jack nut"),("rings","io","Silver 6 × 9 × 0.5 mm washer"),
        ("leverNut","t","Switch nut"),("leverWasher","t","Switch washer"),("leverGap","t","Switch spacer 1.4 mm")]:
        keys=[c for c in ids if c[0] in letters]
        if keys:
            p.plan["extras"].append(dict(id=k,category="finish",description=title,qty=len(keys),controls=keys))
    for k,title,num in [("panel","Grounded 3U aluminium front",1),("post","M3 loose 12 mm stack post",4),
                        ("bolt","M3 stack screw",8),("rackBolt","Diagonal rack screw",2),("lead","Keyed power ribbon",1)]:
        p.plan["extras"].append(dict(id=k,category="lead" if k=="lead" else "mechanical",description=title,qty=num,controls=[]))
