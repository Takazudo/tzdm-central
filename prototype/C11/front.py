"""Electrical meanings and editable panel legends for both arrangements."""
from prototype.shared.contract import ROLES
from prototype.C01.interface import finish

LABELS = {}
SWITCH = {"INVERT":["NORM","INV"],"LAST":["NOW","LAST"],"REPEAT":["ONCE","LOOP"],"WAIT":["AUTO","WAIT"]}
DESCRIPTIONS = {
51:dict(RISE="Time to the common crest",HAND="Lengthen the handoff",TAIL="Return the shared level to silence",
        SHAPE="Move transfer onset later on the rising contour",DEPTH="Signed MOVE contribution to hand time",
        GATE="Hold both voices under one key",MOVE="Stretch HAND with positive CV at positive depth",
        TAKE="Arm the handoff on a fresh cue under the key",GAP="Delay only the bowed contour",
        HIT="Struck share",BOW="Bowed share",BOTH="Sum of the two actual shares"),
52:dict(STEP="Charge per accepted edge",LEAK="Raise the bleed conductance",CAP="Upper level",
        KNEE="Widen the soft approach to CAP",TRIG="Add one packet",CLEAR="Drain the store and inhibit packets",
        SUB="Remove one packet",MARK="Lower boundary of the high register",ENV="Leaking accent",
        LIMIT="High near the ceiling",HIGH="Positive excess above MARK"),
53:dict(RISE="Attack time",BASE="Release at zero effective age",EXTRA="Depth of age contribution",
        LIMIT="Cap the combined time command",GATE="Measure held duration",RESET="Clear age, selection memory and envelope",
        INVERT="Use elapsed age or its complement",LAST="Choose current duration or the preceding completed gate",
        AGE="Current age, retained during release",ENV="Level with age-dependent decay"),
54:dict(FALL="Lengthen descent to the dip",AMT="Signed BEND influence on stage time",RISE="Time to crest",
        DIP="Depth below REST",RETURN="Time to recover",REST="Settled level",TAIL="Release time from any stage",
        GATE="Hold through the dip and recovery",BEND="Stretch active slews at positive AMT",
        ENV="Complete breathing contour",LOW="At the low turnaround",REPEAT="Settle or breathe again",
        WAIT="Recover freely or await a cue",LIFT="Fresh cue at the low point starts recovery"),
55:dict(UP="Lengthen climb",TOP="Extend upper plateau",DOWN="Lengthen descent",FLOOR="Extend lower plateau",
        SPEED="Shorten both dwell thresholds",AMT="Signed time modulation of the rests",RESET="Park at zero then climb",
        PACE="Shift both dwell thresholds",HI="Shift only the high timer",LO="Shift only the low timer",
        NEXT="Advance the active plateau on a fresh edge",WAVE="Unipolar cycle",FLAT="High on either plateau")}
CV = {"MOVE","PACE","HI","LO","BEND"}


EVENT_TIMING={
    (51,"GATE"):"Allow ≥20 ms low to clear steering before the next key",
    (51,"TAKE"):"Fresh rise while keyed",
    (52,"TRIG"):"Space successive rises ≥10 ms, low when CLEAR lifts",
    (52,"SUB"):"Space successive rises ≥10 ms, low when CLEAR lifts",
    (52,"CLEAR"):"Hold high ≥5 ms to drain the bucket",
    (53,"GATE"):"Allow ≥40 ms high and ≥20 ms low to measure each note",
    (53,"RESET"):"Hold high ≥20 ms, release with GATE low",
    (54,"GATE"):"Hold through the descent to reach LOW",
    (54,"LIFT"):"Fresh rise sampled with LOW already high and still active at acceptance",
    (55,"RESET"):"Hold high ≥20 ms before restarting the climb",
    (55,"NEXT"):"Fresh rise sampled during the current rest"
}


def surface(b):
    ids=b.ident["controls"]
    outbound,events,returns,sends=[],[],[],[]
    # A signal divider reports the actual contribution with its own lamp.
    tracks={51:{"DEPTH":("negMove","MOVE")},52:{"LEAK":("GND","ENV"),"KNEE":("error","soft")},
            53:{"EXTRA":("GND","effectiveAge")},54:{"DIP":("GND","REST")}}.get(b.idx,{})
    for cid in ids:
        k,n=cid[0],cid[1:]
        block,priority="hands","live"
        normal,span,load="Up or clockwise increases","0…5 V","Local high impedance follower"
        label=LABELS.get(cid,n)
        lamp,states=None,[]
        op=dict(i="input",o="cv",s="slider",b="signed",k="knob",t=None)[k]
        if k=="i":
            normal,priority="0 V","patch"
            if n in CV:
                span,load="−5…+5 V","1 MΩ, 4.7 kΩ series"
                if n=="MOVE":
                    b.resistor("moveIn",51,"MOVE","moveNull",6,"hands")
                    b.resistor("moveFb",51,"negMove","moveNull",6,"hands")
                    b.rc("moveCf","C22p","negMove to moveNull",6,"hands")
                    b.amp("negMove","GND","moveNull","hands")
                else:
                    outbound.append(n)
            else:
                op,load="gate","100 kΩ tip, 100 kΩ sense"
                span="0/5 V detection target ≥5 ms each level. "+EVENT_TIMING[b.idx,n]
                events.append(n)
        elif k=="o":
            block,priority="send","patch"
            normal,load="Zero inactive after settling","≥100 kΩ, ≤1 nF"
            if n in ("LIMIT","LOW","FLAT"):
                span="0/5 V gate"
            if n=="AGE":
                normal="Retained during tail, zero after reset"
            if n=="WAVE":
                normal="Free running after reset"
            sends.append(n)
        elif k=="t":
            states=SWITCH[n]
            normal,span,priority,load="Maintained","Open then grounded","setup","10 kΩ pull-up, filtered"
            b.front(cid,"C908280","2 sense, 1 ground, 3 isolated")
            b.resistor(n+"pull",10,"5V",n+"sense",6,"hands")
            b.resistor(n+"debounce",100,n+"sense",n+"RC",6,"hands")
            b.rc(n+"filter","C100",n+"RC to ground",6,"hands")
            b.job("nand",n+" high when grounded, tie both inputs to "+n+"RC","hands")
            events.append(n)
        else:
            if k=="b":
                normal,span="Click targets zero","−1…+1 via ±5 V track"
            if k=="k":
                priority="secondary"
            if n in tracks:
                op=None
                lo,hi=tracks[n]
                returns.extend(s for s in (lo,hi) if s not in ("GND","REST","MOVE","negMove"))
                b.front(cid,"C17590043" if k=="s" else "C5440403" if k=="b" else "C5830005",
                        f"1 {lo}, 3 {hi}, 2 {n} wiper"+(", B anode E cathode L open" if k=="s" else ""))
                b.amp(n,n+" wiper",block="hands")
                span="−1…+1 times MOVE" if k=="b" else "0…100% between "+lo+" and "+hi
                if k=="s":
                    b.amp(n+"B",n,n+"E","hands")
                    b.resistor(n+"lamp",2,n+"E","GND",6,"hands")
                    b.part(n+"return","hands","C2500","discrete","Reverse lamp return","1 "+n+"E, 3 "+n+"B, 2 open")
                    lamp="Red follows actual "+n+" contribution, dark when its source is zero"
            elif k=="s":
                b.amp(n,n+" wiper",block="hands")
                lamp="Red indicates manual setting, independent of modulation"
            outbound.append(n)
        if op:
            b.call(op,block,"front"+cid,control=cid)
        b.controls.append(dict(id=cid,label=label,role=ROLES[k],role_alias=None,
            reason="Short legend for both panels" if label!=n else None,function=DESCRIPTIONS[b.idx][n],
            priority=priority,normal=normal,load=load,range=span,states=states,lamp=lamp,centre_zero=k=="b",
            block=block,instance="pending"))
    b.cross("hands","path","buffered CV",outbound)
    b.cross("hands","time","conditioned logic",events)
    b.cross("path","hands","buffered track ends",returns)
    b.cross("path","send","CV or gate to matching driver",sends)
    finish(b,ids)
