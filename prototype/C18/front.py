"""Interface semantics. Keep source IDs separate from editable legends."""
from prototype.C01.interface import finish
from prototype.shared.contract import ROLES

FUNCTIONS = {
86:dict(FLOOR="Raise minimum level|0…5 V", ROOF="Raise maximum level|0…5 V",
        HOLD="Lengthen detector averaging|10…110 ms", SOFT="Blend toward slow gain transitions|1…22 ms endpoints",
        FOLLOW="Translate both tests by one sixth of tip voltage|±3 V",
        PASS="Listen through the shaped window|±3 V", MASK="Unsmoothed admission gate|0/5 V",
        OUTER="Choose inside or both outside regions|BAND / OUT"),
87:dict(FAST="Stretch the immediate contour|10 µs…1.01 ms", SLOW="Stretch the reference contour|2…12 ms",
        EDGE="Set extracted level|0…1", BODY="Set complementary level|0…1",
        BIAS="Offset the selected difference|±0.455 V", TIP="Extracted signal after EDGE|±3 V",
        REST="Complement after BODY|±3 V", SUM="Combine both level returns|±3 V nominal",
        RELS="Select onset or decay before BIAS|ATK / REL", THR="Raise independent HIT threshold|0.041…0.854 V",
        HIT="High while selected difference exceeds THR|0/5 V"),
88:dict(SQUASH="Increase attenuation per volt of excess|0…5.46 dB/V",
        MEMORY="Increase the slow contribution|0…1", THRESH="Raise the compression start|0…5 V",
        FAST="Lengthen early release|10…110 ms", SLOW="Lengthen stored release|300…600 ms",
        MAKE="Raise final audio gain|0…2", OUT="Makeup after reduction|±6 V",
        LOSS="Positive weighted reduction command|0…3 V", CLEAR="Hold slow store discharged|0/5 V gate",
        LOWCUT="Raise detector high-pass corner only|15…339 Hz"),
89:dict(SPLIT="Raise the crossover|152…3386 Hz", TILT="Weight HIGH against LOW for WIN|−1…+1",
        SMOOTH="Lengthen averaging in three steps|0.90 / 9.09 / 100 ms",
        SENSE="Lower the silence veto|0.974…0.089 V", HIGH="Upper level|0…4 V",
        LOW="Lower level|0…4 V", WIN="Upper weight wins above inhibit|0/5 V",
        CENTRE="Raise the lower edge of the middle band|152…3386 Hz",
        MID="Independent mid-band level|0…4 V", LATCH="Freeze both levels together while high|0/5 V gate"),
90:dict(LOWCUT="Reject slower waveform motion|15…339 Hz", FLOOR="Raise the minimum mean level|0.089…0.974 V",
        BLANK="Lengthen the interval after CLEAN|about 2.53…9.46 ms", HYST="Separate crossing levels|0.0235…0.259 V span",
        CLEAN="Accepted cycle pulse|0/5 V", EXTRA="Rejected cycle pulse|0/5 V",
        ACTIVE="Signal clears FLOOR|0/5 V", LOCK="Lengthen BLANK with positive CV|±2 V",
        FALL="Choose the crossing direction|RISE / FALL")}
SIDE = {"KEY","SENSE"}
STATES = {"OUTER":["BAND","OUT"],"RELS":["ATK","REL"],"FALL":["RISE","FALL"]}
TRACKS = {
 86:{"SOFT":("quick","rounded")},
 87:{"EDGE":("GND","extracted"),"BODY":("GND","remainder")},
 88:{"MEMORY":("GND","SLOW"),"SQUASH":("GND","winner"),"MAKE":("GND","reduced")},
 89:{"TILT":("negativeLow","HIGH")},
 90:{"HYST":("GND","feedback")}}
LOCAL = {86:{"HOLD"},87:{"FAST","SLOW"},88:{"FAST","SLOW","LOWCUT"},89:{"SPLIT","CENTRE"},90:{"LOWCUT"}}
SELECT = {"OUTER":("INSIDE","OUTSIDE","choice"),"RELS":("attack","release","difference"),
          "FALL":("positive","negative","direction")}


def surface(b):
    idx = b.idx
    ids = b.ident["controls"]
    for c in ids:
        kind, n = c[0], c[1:]
        normal,priority,load = "Live, clockwise increases","live","Local high impedance follower"
        states,lamp,block,op,params = [],None,"hands",None,{}
        if kind=="i" and n in SIDE|{"IN"}:
            desc = "Replace the internal detector source" if n in SIDE else "Supply the waveform"
            span = "±3 V peak, DC coupled"
        else:
            desc,span = FUNCTIONS[idx][n].split("|")
        if n=="BLANK" and b.v=="A":
            span="1.33…8.64 ms including ±2 V LOCK"
        if kind=="i":
            priority, normal, op, load = "patch","0 V","input","1 MΩ tip, 4.7 kΩ series"
            if n in SIDE:
                normal = "buffered IN via 1.5 kΩ"
                params.update(normal=normal,reason="Use the playing signal until a separate key is inserted")
                b.resistor("normal",15,"IN",n+" TN",24,"hands")
            if n in ("CLEAR","LATCH"):
                op,load = "gate","100 kΩ shunt and 100 kΩ sense"
        elif kind=="o":
            op = "cv" if n in ("LOSS","HIGH","MID","LOW") else "audio"
            priority,block = "patch","send"
            load = "≥100 kΩ, ≤1 nF. 1.5 kΩ "+("in split feedback" if op=="cv" else "outside feedback")
            normal = "Unpatched tip driven, TN isolated"
            if idx==87 and n!="HIT" or idx==88 and n in ("LOSS","OUT"):
                b.edge("hands","send",n,"buffered signal")
        elif kind=="t":
            left,right,out = SELECT[n]
            b.front(c,"C908280",f"1 {left} via stop, 3 {right} via stop, 2 {out}Raw")
            for s in (left,right):
                b.resistor(s+"stop",15,s,s+" via stop",12,"hands")
            b.resistor(n+"pull","1M",out+"Raw","GND",8,"hands")
            b.amp(out,out+"Raw",block="hands")
            priority,states,load,normal="setup",STATES[n],"1 MΩ return, 1.5 kΩ each source","Maintained, change between phrases"
        else:
            if kind=="s":
                normal,lamp = "Live, up increases","Red follows the manual fraction"
            if kind=="b":
                normal = "Centre click for neutral, check offset"
            if n in ("THR","MAKE","SENSE","HOLD","FLOOR") and kind=="k":
                priority = "secondary"
            if n in LOCAL[idx]:
                load = "100 kΩ variable resistance, wiper strapped"
            elif n in TRACKS[idx]:
                lo,hi = TRACKS[idx][n]
                code = dict(s="C17590043",b="C5440403",k="C5830005")[kind]
                b.front(c,code,f"1 {lo}, 3 {hi}, 2 {n} tap"+(", B positive E negative L free" if kind=="s" else ""))
                b.amp(n,n+" tap",block="hands")
                if kind=="s":
                    lamp = "Red meters positive wiper voltage, reverse excursions bypass the lamp"
                    b.amp(n+" B",n,n+" E","hands")
                    b.resistor(n+"lamp",2,n+" E","GND",7,"hands")
                    b.part(n+"protect","hands","C2500","discrete","Reverse lamp return","1 "+n+" E, 3 "+n+" B, 2 open")
            else:
                op = dict(s="slider",k="knob",b="signed")[kind]
                if kind=="s":
                    b.amp(n,n+" wiper",block="hands")
        if op:
            b.call(op,block,"port"+c,control=c,**params)
        b.controls.append(dict(id=c,label=n,role=ROLES[kind],role_alias=None,reason=None,function=desc,
            range=span,priority=priority,normal=normal,load=load,states=states,lamp=lamp,
            centre_zero=kind=="b",block=block,instance="pending"))
    finish(b,ids)
