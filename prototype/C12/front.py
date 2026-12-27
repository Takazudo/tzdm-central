"""Editable D12 labels with the stable input keys kept separately."""
from prototype.shared.contract import ROLES

ACTIONS = {
    56: dict(ROUND="Blend the two soft knees into the orbit", LEAN="Shear Y from the unscaled horizontal state",
             RATE="Set angular speed", WIDTH="Scale X independently", HEIGHT="Scale the sheared Y",
             SPEED="Add to the common bias", SYNC="Hold the orbit at positive X", REV="Reverse both rotation terms while high",
             X="Horizontal voltage", Y="Vertical voltage", DIAG="Half the sum of both scaled axes"),
    57: dict(KICK="Set velocity injected on each strike", RATE="Set spring frequency",
             DAMP="Increase proportional loss", DRAG="Increase loss above the velocity knee",
             FORCE="Scale and invert PUSH about zero", TRIG="Strike on the rising edge", PUSH="Continuous signed force input",
             POS="Spring displacement", VEL="Signed velocity state", BRAKE="Freeze position and bleed velocity",
             WALL="Raise the rebound threshold", HIT="Mark a rebound"),
    58: dict(RATEA="Speed of A", RATEB="Speed of B", OVER="Extend motion of the outgoing wave",
             ROUND="Blend toward low-pass corners", RESET="Seed both endpoints and ownership",
             PLAY="High permits travel", A="First parked wave", B="Second parked wave",
             PASS="Pulse at each ownership transfer", LEAD="Select the first owner during RESET",
             OPPOSE="Invert B downstream of smoothing while high"),
    59: dict(FAST="Initial speed", SLOW="Final speed", WAIT="Delay before the transition",
             OPEN="Lengthen the common transition", DEPTH="Increase final vibrato span", SKEW="Bias rising versus falling slope",
             GATE="Define the note", TIME="Add to the waiting threshold", VIB="Pitch modulation",
             RAMP="Depth progress", OFF="Choose onset or release as the starting edge",
             TAIL="Lengthen the release fade", RATE="Lengthen only the speed transition", SPAN="Lengthen only the depth transition"),
    60: dict(BRAKE="Widen the stationary band", DRIVE="Add signed manual motion", SPEED="Multiply travel rate",
             PEAK="Set the far endpoint level", KNEE="Raise the centre shoulder", MOVE="Add signed external motion",
             HOME="Hold at the origin", SHAPE="Bent contour", POS="Linear travel", END="High at either limit",
             BACK="Replace the shoulder for reverse travel", TURN="Select repeated reflection at the limits"),
}
GATES = set("SYNC REV TRIG BRAKE RESET PLAY OPPOSE GATE HOME".split())
LOGIC = {"PASS", "HIT", "END"}
THROWS = dict(LEAD=["A", "B"], OFF=["ON", "OFF"], TURN=["MAN", "AUTO"])
OUTPUTS = {
    56:dict(X="±2", Y="±3", DIAG="±2.5"),
    57:dict(POS="±5", VEL="±5", HIT="0/5"),
    58:dict(A="0…5", B="0…5", PASS="0/5"),
    59:dict(VIB="±0.25", RAMP="0…5"),
    60:dict(POS="0…5", SHAPE="0…5", END="0/5"),
}
def panel(b, s, ids):
    groups = {}
    for cid in ids:
        p, name = cid[0], cid[1:]
        fn = ACTIONS[s][name]
        states, lamp = [], None
        block, dest, signal = "hands", "path", name
        kind = "buffered setting"
        priority = "secondary" if name in ("ROUND","DRAG","SKEW","BACK") else "live"
        if p == "i":
            gate = name in GATES
            recipe = "gate" if gate else "input"
            priority, normal = "patch", "0 V"
            load = "100 kΩ shunt and 100 kΩ sense" if gate else "1 MΩ"
            span = ("0/5 V, low ≤0.8 high ≥2.2" if gate else
                    {"SPEED":"±2 V", "TIME":"0…5 V"}.get(name,"±5 V"))
            dest, kind = ("time","0/5 V") if gate else ("path","DC voltage")
        elif p == "o":
            logic = name in LOGIC
            recipe = "audio" if logic else "cv"
            block, priority = "send", "patch"
            normal = "Output, TN open"
            span = OUTPUTS[s][name]+" V nominal"
            load = "≥100 kΩ, ≤1 nF" if logic else "≥100 kΩ, ≤10 nF"
            kind = "logic pulse or level" if logic else "slow CV"
        elif p == "t":
            recipe = None
            states, priority = THROWS[name], "setup"
            normal, span, load = "As set", "Open then grounded", "10 kΩ pull to 5 V"
            b.front(cid, "C908280", "2 common sense, 1 ground, 3 open")
            b.rc(name+"pull", "R10", "5V to "+name+" sense", block=block)
            b.rc(name+"series", "R100", name+" sense to "+name+" debounce", block=block)
            b.rc(name+"cap", "C100", name+" debounce to ground", block=block)
            # Keep the unbuffered contact local even in the mixed-signal versions.
            b.job("nand", name+" = NAND("+name+" debounce, same)",block)
            dest, kind = "time", "5 V mode"
        else:
            recipe = None
            # The local meter and its control follower share low-current quads.
            if p=="s":
                b.front(cid,"C17590043","1 ground, 3 +REF at 0°, exchange 1 and 3 at 180°, 2 wiper, B anode, E cathode, L isolated")
                b.rc(name+"meter","R2",name+" E to ground",5.1,block)
                b.part(name+"return",block,"C2500","discrete","Meter reverse return",name+" 1 E, 3 B, 2 isolated")
                b.amp(name+" B",name+" wiper",name+" E",block)
            else:
                b.front(cid,"C5830005" if p=="k" else "C5440403",
                        ("1 ground" if p=="k" else "1 −REF")+", 2 wiper, 3 +REF")
            b.amp(name,name+" wiper",block=block)
            span = "±5 V, click at zero" if p=="b" else "0…5 V, continuous"
            normal = "As set, up increases" if p=="s" else "As set, clockwise increases"
            load = "Wiper into high impedance buffer"
            if p=="s":
                lamp = "Red meter follows local travel, dark to 2.3 mA. L isolated"
        if recipe:
            b.call(recipe,block,cid,control=cid)
        src, dst = (("time" if name in LOGIC else "path"),"send") if p=="o" else (block,dest)
        groups.setdefault((src,dst,kind),[]).append(signal)
        b.controls.append(dict(id=cid,label=name,role=ROLES[p],role_alias=None,reason=None,
            function=fn,priority=priority,range=span,normal=normal,load=load,states=states,
            lamp=lamp,centre_zero=p=="b",block=block,instance="pending"))
    for (src,dst,kind), signals in groups.items():
        for i in range(0,len(signals),2):
            b.cross(src,dst,kind,signals[i:i+2]+["GND"])
