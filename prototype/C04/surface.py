"""Panel semantics and board crossings. The two arrangements share one manifest."""
from prototype.shared.contract import ROLES
from prototype.C01.interface import finish

SWITCH = {
    "FEED": ("NEW", "ADD", "Restart on HIT or top up the pending accent without moving its deadline"),
    "SPLIT": ("ALL", "ALT", "All echoes on TICK or send even echoes only to ALT"),
    "OLDEST": ("ROT", "AGE", "Rotate through free drums or take the longest idle"),
    "STEAL": ("OUT", "CUT", "Spill when full or choke and reclaim the first started busy drum"),
    "DRAIN": ("ADD", "SUB", "B charges or subtracts down to the zero clamp"),
    "FREEZE": ("REC", "HOLD", "Swap lists at BAR or repeat the playing list and discard new hits"),
    "FWD": ("REV", "FWD", "Reflect the capture times or preserve their order"),
}
PORTS = dict(HIT="Launch the bounce", STOP="Cancel echoes and erase accent", BOOST="Increase the fraction restored by a feed hit",
    TICK="Selected rebounds", ACC="Sampled accent at each rebound", LAST="Final rebound on either route", ALT="Even rebounds when split",
    TRIG="Request a drum", RESET="Clear deadlines, pulses and pointer", SPILL="Unserved strike", CHOKE="Mute cue before reassignment",
    A="Deliver one A packet", B="Deliver one B packet", LEVEL="Buffered capacitor voltage", FIRE="Mark crossing and blank both lanes",
    NEAR="Announce entry into the warning band", EDIT="Modulate the silence threshold via DEPTH",
    GAP="First silence crossing", QUIET="Hold throughout a detected rest", BACK="First returning attack",
    FILL="Repeated cues during quiet", BAR="Close capture and restart playback", IN="Record one attack", CLEAR="Erase lists and flags, finish committed minimum highs",
    REPLY="Play retained attacks", FIRST="Mark first audible attack", FULL="Overflow on hit 65, minimum 1 ms high even across BAR",
    SYNC="Playback restart including empty frames", STRCH="Scale reply length at the boundary")
FIELDS = dict(GAP=("Set first interval","40…500 ms"),RATIO=("Multiply each gap","0.25…0.90"),
    LOSS=("Remove a fraction on transfer","0…100%"),FLOOR=("Shortest allowed interval","10…100 ms"),
    REST=("Recovery for drum ","20…2000 ms"), WIDTH=("Pulse length","1…10 ms"),
    AMT=("Weight lane ","0…≈1.71 V per hit"),LEAK=("Drain stored charge","off…100 ms nominal time constant"),
    LINE=("Fire threshold","2.5…5 V"),WARN=("Warning fraction","25…75% of LINE"),
    WAIT=("Silence threshold at zero edit","≈70…260 ms"), DEPTH=("Scale and invert EDIT","−1…0…+1"),
    RATE=("Increase fill tempo","≈5…10 Hz"),LONG=("Add a further timeout","≈51…202 ms"),
    TRIM=("Keep start of reply","0…100%"),SIZE=("Set time multiplier before STRCH","0.5…1.5×"))
CV = {"BOOST":"0…5 V", "STRCH":"0…5 V", "EDIT":"−1…+1 V"}


def special(b, name, low, high):
    # The wiper follower is independent of the integral lamp servo.
    b.front("s"+name,"C17590043",f"lower {low}, upper {high}, 2 wiper, B anode, E cathode, L open")
    b.rc(name+"lamp","R2",name+" E to ground",6,"hands")
    b.part(name+"rev","hands","C2500","discrete","Reverse protection",name+" 1 E, 3 B, 2 open")
    b.amp(name+" B",name+" wiper",name+" E","hands")


def panel(b,s,v,ids):
    cpu=s in (16,17,20)
    gates,knobs,modes,outs,levels=[],[],[],[],[]
    for c in ids:
        k,n=c[0],c[1:]
        block="hands"
        priority="live"
        normal="As set, clockwise increases"
        load="Buffered wiper"
        lamp=None
        states=[]
        if k=="i":
            normal="0 V"
            priority="patch"
            fn=PORTS[n]
            if s==18 and n=="RESET": fn="Abort on 0.5 ms or longer, inhibit through release delay"
            if s==19: fn={"TRIG":"Restart silence timing and acknowledge QUIET","EDIT":PORTS[n]}[n]
            if n in CV:
                recipe="input"
                load="1 MΩ"
                span=CV[n]
                if n!="EDIT": knobs.append(n)
            else:
                recipe="gate"
                load="100 kΩ shunt plus 100 kΩ receiver leg"
                span="0…5 V, ≤0.8 low, ≥2.2 high"
                gates.append(n)
        elif k=="o":
            recipe="cv" if n in ("ACC","LEVEL") else "audio"
            block="send"
            priority="patch"
            fn=("Strike drum "+n[-1]) if n.startswith("V") else PORTS[n]
            if n=="STOP": fn="Single extra silence cue"
            if n=="LAST" and v!="B":fn="Final rebound"
            if n=="CHOKE":priority="secondary"
            load="≥100 kΩ with ≤10 nF"
            if recipe=="cv":
                levels.append(n)
                span="0…5 V nominal"
                normal="Zero on clear, then analog state"
            else:
                outs.append(n)
                span="0/3.2 V source" if cpu else "0/5 V source"
                normal="Low until asserted"
        elif k=="t":
            a,z,fn=SWITCH[n]
            states=[a,z]
            span="Open sense / grounded"
            normal="Maintained position"
            priority="secondary" if n=="FREEZE" else "setup"
            load="10 kΩ pull-up"
            modes.append(n)
            recipe="toggle"
            if not cpu:
                recipe=None
                b.front(c,"C908280","2 contact, 1 ground, 3 isolated")
                b.rc("biasMode","R10","5V to contact",block="hands")
                b.rc("filterMode","R100","contact to DRAINraw",block="hands")
                b.rc("timeMode","C100","DRAINraw to ground",block="hands")
                b.gate("DRAINraw","DRAINraw","DRAIN")
                modes[-1]="DRAINraw"
        else:
            base="REST" if n.startswith("REST") else "AMT" if n.startswith("AMT") else n
            fn,span=FIELDS[base]
            fn+=n[len(base):]
            if n=="WIDTH" and s==19: span="≈3.1…14.1 ms"
            if n in ("LONG","WIDTH","WARN","SIZE"):priority="secondary"
            recipe={"s":"slider","k":"knob","b":"signed"}[k]
            if k=="s":
                normal="As set, upward increases"
                lamp="Integral red follows wiper, L open"
                if n in ("LOSS","LEAK","WARN"):
                    recipe=None
                    rail={"LOSS":"ACC","LEAK":"LEVEL","WARN":"tripDrive"}[n]
                    special(b,n,rail if n=="LOSS" else "GND","GND" if n=="LOSS" else rail)
                    lamp={"LOSS":"Red shows retained accent, dims upward","LEAK":"Red shows drainage demand","WARN":"Red shows warning contribution"}[n]
                b.amp(n,n+" wiper",block="hands")
            if k=="b":
                recipe=None
                b.amp("inverseEdit","GND","editNull","hands")
                for name,source in (("feed","EDIT"),("return","inverseEdit")):
                    b.rc("edit"+name,"R51",source+" to editNull",6,"hands")
                b.rc("editHF","C22p","inverseEdit to editNull",6,"hands")
                b.front(c,"C5440403","1 inverseEdit, 2 wiper, 3 EDIT")
                b.amp(n,n+" wiper",block="hands")
                normal="Centre detent nominal zero"
            knobs.append(n)
        if recipe: b.call(recipe,block,c,control=c)
        b.controls.append(dict(id=c,label=n,role=ROLES[k],role_alias=None,reason=None,function=fn,
            priority=priority,range=span,normal=normal,load=load,states=states,lamp=lamp,centre_zero=k=="b",
            block=block,instance="pending"))
    b.cross("rack","hands","supply",["VCC","VEE","GND","5V","CREF","+REF"]+
            (["3V2"] if cpu and modes else []))
    if cpu and modes:b.edge("time","rack","3V2","switch supply")
    b.edge("hands","send","VCC, VEE, GND","supply")
    b.cross("hands","time","5 V edge",gates)
    b.cross("hands","time","mode contact",modes)
    b.cross("hands","path","buffered control",knobs)
    b.cross("path","send","DC",levels)
    b.cross("time","send","logic",outs)
    if levels:b.edge("send","hands",levels[0]+" before tip stage","track drive")
    if s==18 and v=="B": b.cross("path","hands","warning scale",["tripDrive"])
    finish(b,ids)
    return gates,knobs,modes,outs
