"""Editable faceplate dictionary. Electrical identity is always the full source key."""
from collections import defaultdict
from prototype.shared.contract import ROLES
from prototype.C01.interface import finish

LABELS = {}
SWITCH = dict(LIFT=["OFF","ON"], BEND=["FLAT","DROP"], CUP=["DRY","CUP"], SWAP=["RIM","DEEP"])
POTS = {
    "SPAN": ("GND","stored"), "HIGH": ("dark","bright"), "RASP": ("GND","slowWire"),
    "TUNE79": ("bodyB","bodyK"), "AIR": ("room","white"),
}
FUNCTION = {
    76: dict(THUMP="Raise the initial energy in the low mode", CLICK="Open the short noise attack",
        FALL="Slow the decay of both strikes", BASE="Raise the starting note", SPAN="Raise the pitch interval per second of hold",
        LIFT="OFF suppresses secondary strikes. ON accepts one after arming", GATE="Rise strikes and restarts elapsed time",
        ACC="Add a positive attack offset to THUMP", DRUM="Sum the struck mode and noise", UP="Mark a qualified second hit",
        TOE="Request one second hit since the last rise, even after release", DAMP="Increase damping live only after lift"),
    77: dict(WIRE="Raise the positive crest needed to shake the wires", RING="Let shell oscillations persist",
        SNAP="Increase the level sampled by each wire opening", TUNE="Raise the settled shell pitch",
        HIGH="Move from softened to bright high-passed wire noise", BEND="FLAT holds tuning. DROP adds a short downward sweep",
        HIT="Kick the shell once", ACC="Increase the force of the kick", SHELL="Isolated ringing mode",
        SNARE="Listen to the wire contribution alone", SKIN="Replace the shell detector feed with an external sound",
        RASP="Return a longer independent rattle in parallel"),
    78: dict(HIT="Clear the previous handful and seed distinct timers", LOAD="Select one to eight seeds on the next hit",
        EMPTY="Remove more energy at every bounce", GRAIN="Lengthen each click without adding events",
        TONE="Raise the centre of the decaying click", WIDTH="Spread initial times and subsequent intervals",
        SHAKE="Advance running timers without waking a spent grain", RAIN="Listen to the bounded collision sum",
        TICK="Mark occupied collision frames, merging adjacent pulses", CUP="DRY loses the full decrement. CUP restores a quarter of it",
        SIZE="Add to GRAIN at impact, leaving event times alone"),
    79: dict(HIT="Start the pair and restart the gap", VEL="Increase the strength of both impulses",
        PLACE="Move inward to shorten delay and bring out the low mode", TAIL="Lengthen both resonances",
        WOOD="Raise the edge component in the body blend", TUNE="Raise the lower resonator frequency",
        GAP="Stretch the separation most strongly at the rim", PAIR="Mix the two strokes", LATE="Monitor the chronologically second voice",
        SWAP="RIM sends the edge first. DEEP sends the blended body first", RETURN="Break the normal and gate external sound on the delayed stroke"),
    80: dict(HIT="Restart at tap one", CUT="Cancel the sequence and dump every contour while high",
        GAP="Spread all four attacks", TAIL="Extend the diffuse decay after tap four", AIR="Brighten the common noise",
        CLAP="Hear taps plus trailing room", BURST="Hear just the four early attacks",
        FLAM="Compress the intervals as positive voltage rises", PAN="Reduce opposite-side bleed for alternating taps",
        L="Odd taps direct, even taps across PAN, shared tail", R="Even taps direct, odd taps across PAN, shared tail",
        **{n:"Set the peak of tap "+str(i)+" independently" for i,n in enumerate("ONE TWO THREE FOUR".split(),1)})
}
GATES = {"GATE","TOE","CUT","HIT"}
NORMALS = {"SKIN":"SHELL via 1.5 kΩ", "RETURN":"contact sense selects full bodyMix decay when empty"}


def panel(b):
    s,v,ids=b.s,b.v,b.ids
    routes=defaultdict(list)
    for c in ids:
        p,n=c[0],c[1:]
        block="hands"
        target="time" if n in GATES or p=="t" or s==78 and p!="o" else "path"
        fn=FUNCTION[s][n]
        if n=="GATE" and v!="A":
            fn+=". Falling edge requests the second strike"
        if n=="GATE" and v=="A":
            fn+=". Fall does nothing"
        states=[]
        lamp=None
        priority="patch" if p in "io" else "setup" if p=="t" else "live" if p=="s" or n in ("GAP","SPAN","PAN") else "secondary"
        recipe=None
        args={}
        if p=="i":
            normal=NORMALS.get(n,"0 V")
            if n=="RETURN":
                # Detect the contact itself. Tip voltage never decides whether an inserted plug is silent.
                args=dict(normal=normal,reason="Separate plug detection keeps the natural unpatched decay outside the external window")
                for key,val,ends in (
                    ("returnSense","R1M","RETURN TN to plugPlus"),
                    ("returnBiasA","R100","+REF to plugBias"),
                    ("returnBiasB","R100","plugBias to plugPlus"),
                    ("returnFilter","C10","plugPlus to GND"),
                    ("returnTop","R4","+REF to plugMinus"),
                    ("returnFoot","R100","plugMinus to GND"),
                    ("returnPull","R10","5V to plugSense")):
                    stress={"returnSense":20,"returnFilter":12}.get(key,6)
                    b.rc(key,val,ends,stress,"hands")
                b.job("cmp","plugSense open collector, + plugPlus and − plugMinus","hands")
                routes["hands","time","5 V contact sense"].append("plugSense")
            elif n=="SKIN":
                src="SHELL"
                b.rc(n+"safe","R15",src+" to "+n+" normal feed",24)
                routes["path","hands","isolated normal"].append(n+"TN")
                args=dict(normal=normal,reason="Plug insertion must replace "+src+" even for a silent cable")
            recipe="gate" if n in GATES else "input"
            span=("0/5 V, low ≤0.8 V, high ≥2.2 V" if recipe=="gate" else
                  "±3 V audio peak" if n in NORMALS else "0…5 V")
            load="100 kΩ shunt plus 100 kΩ receiver arm" if recipe=="gate" else "1 MΩ nominal"
            routes["hands",target,"5 V gate" if recipe=="gate" else "buffered input"].append(n)
        elif p=="o":
            block,recipe="send","audio"
            pulse=n in ("UP","TICK")
            span=("0/5 V nominal" if pulse else "±5 V peak design ceiling")
            normal="Low between events" if pulse else "Decay to silence, TN isolated"
            load="1.5 kΩ source to ≥100 kΩ, ≤1 nF"
            routes["time" if n=="UP" else "path","send","pulse" if pulse else "audio"].append(n)
        elif p=="t":
            states=SWITCH[n]
            span="Maintained, two positions"
            normal="As set, open then grounded"
            load="10 kΩ pull to "+("3V2" if s==78 else "5 V")
            if s==78:
                recipe="toggle"
            else:
                b.front(c,"C908280","2 sense, 1 GND, 3 open")
                b.rc(n+"pull","R10","5V to "+n+" sense",block="hands")
                b.rc(n+"debounce","R100",n+" sense to "+n+"RC",block="time")
                b.rc(n+"filter","C100",n+"RC to GND",block="time")
                b.gate(n+"RC",n+"RC",n+"On")
            routes["hands","time","contact"].append(n if s==78 else n+" sense")
        else:
            track=POTS.get("TUNE79" if s==79 and n=="TUNE" else n, ("GND","+REF") if p=="k" else None)
            normal="As set, upward increases" if p=="s" else "As set, clockwise increases, no detent"
            span="0…5 V continuous"
            load="High impedance wiper follower"
            if track:
                lo,hi=track
                b.front(c,"C5830005",f"1 {lo}, 2 wiper, 3 {hi}")
                for signal in track:
                    if signal not in ("GND","+REF"):
                        routes["path","hands","driven track"].append(signal)
                span=lo+" → "+hi+" continuous"
                b.amp(n,n+" wiper",block="hands")
            else:
                recipe="slider" if p=="s" else "knob"
                if p=="s":
                    lamp="Red tracks manual setting from dark to 2.3 mA, independent of patch offsets"
                    b.amp(n,n+" wiper",block="hands")
            routes["hands",target,"buffered track"].append(n)
        if recipe:
            b.call(recipe,block,c,control=c,**args)
        b.controls.append(dict(id=c,label=LABELS.get(c,n),role=ROLES[p],role_alias=None,
            reason="Shorten for the printed face" if c in LABELS else None,function=fn,priority=priority,
            range=span,normal=normal,load=load,states=states,lamp=lamp,centre_zero=False,block=block,instance="pending"))
    for (a,z,kind),signals in routes.items():
        for j in range(0,len(signals),2):
            b.cross(a,z,kind,signals[j:j+2]+["GND"])
    finish(b,ids)
