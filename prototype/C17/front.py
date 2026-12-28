"""Editable front semantics keyed by the registered input identifiers."""
from collections import defaultdict
from prototype.shared.contract import ROLES

ACTIONS = {
81: dict(IN1="Voice one", IN2="Voice two", IN3="Voice three", REJECT="Raise the shared subtraction",
         TRIM="Scale the chosen reference before REJECT", AVG="Local average before trim and rejection",
         REF="Break the local cancellation feed only", OMIT="Exclude C from AVG and cancellation",
         **{"DIF"+str(i):"Residual of lane "+n for i,n in enumerate("ABC",1)}),
82: dict(BASS="Open lower side", AIR="Open upper side", SPLIT="Raise the side crossover",
         LEAN="Steer mid toward LEFT at negative settings and RIGHT at positive",
         WIDTH="Positive voltage narrows both side bands", TRIM="Attenuate after band summation, before width CV",
         MONO="Listen to mid only", CROSS="Reverse upper placement", SIDEIN="Substitute for the high residual alone",
         L="Left programme", R="Right programme", SIDE="Processed side before mono and lean",
         LEFT="Mid plus selected spread", RIGHT="Mid minus selected spread"),
83: dict(IN="Dry source and loop drive", RETA="First return", RETB="Second return", SEND="Raise common drive",
         SEND1="Feed processor A", SEND2="Feed processor B", ALEV="Trim first send", BLEV="Trim second send",
         FXA="Bring back loop A", FXB="Bring back loop B", DRY="Direct contribution", SUM="Fixed reserve mix",
         INVA="Change first return polarity", INVB="Change second return polarity",
         ORDER="Drive second processor from first return", DUCK="Key wet attenuation with either peak polarity"),
84: dict(IN="Main point source",ANGLE="Sweep clockwise starting at NW",SPILL="Raise quieter antipodal copy",
         DEPTH="Reverse or scale the orbit excursion",ORBIT="Move azimuth by signed depth",
         CURVE="Round fast trajectory changes with a longer glide",REAR="Replace only opposite source",
         FOLD="Enable stereo audition",L="Half sum of west corners",R="Half sum of east corners",
         NW="Front left",NE="Front right",SE="Rear right",SW="Rear left"),
85: dict(BED="Raise non-winning tracks toward unity",HOLD="Extend each request after release",
         FADE="Select a longer suppression and recovery time",ORDER="Choose priority direction",
         SUM="Sum of audible portions",REST="Sum of removed portions", BUSY="High while any request owns the mix",
         LOCK="Keep current arbitration including silence",**{"IN"+n:"Track "+n for n in "ABC"},
         **{"KEY"+n:"Request priority for "+n for n in "ABC"})
}
SWITCH = dict(OMIT=["ALL","AB"],MONO=["ST","MONO"],CROSS=["NORM","REV"],INVA=["NOR","INV"],INVB=["NOR","INV"],
              ORDER=["PAR","SER"],FOLD=["OFF","ON"])
NORMAL = dict(REF="AVG",SIDEIN="high",REAR="IN")
# Wipers with a signal instead of a reference require a local follower.
TRACK = {(81,"TRIM"):("GND","REF"),(82,"TRIM"):("GND","sideMix"),(82,"LEAN"):("mid","negMid"),
         (83,"ALEV"):("GND","drive"),(83,"BLEV"):("GND","driveB"),(84,"DEPTH"):("reverseOrbit","ORBIT")}

def panel(b,s,ids):
    routes=defaultdict(list)
    for c in ids:
        p,n=c[0],c[1:]
        desc="Fader for lane "+n if len(n)==1 and p=="s" else ACTIONS[s][n]
        pri="live" if p in "st" else "secondary"
        block="hands"
        states=[]
        lamp=None
        attrs={}
        op=None
        if p=="i":
            pri="patch"
            digital=n.startswith("KEY") or n=="LOCK"
            op="gate" if digital else "input"
            load="100 kΩ shunt and 100 kΩ series" if digital else "1 MΩ shunt"
            span="0/5 V, low ≤0.8 high ≥2.2" if digital else "0…5 V" if n=="WIDTH" else "±5 V peak"
            if s==82 and n!="WIDTH":
                span="±2 V peak working limit including transients. Attenuate ±5 V sources upstream"
            normal="0 V"
            if n in NORMAL:
                src=NORMAL[n]
                normal=src+" via 1.5 kΩ"
                attrs=dict(normal=normal,reason="A plug opens the internal "+src+" path even when its voltage is zero")
                if n!="REAR":
                    routes["path","hands","normal"].append(src)
                b.rc(n+"TN","R15",src+" buffered to "+n+" TN",24,"hands")
            if s==85 and n.startswith("KEY"):routes["hands","path","gate"].append(n)
            if not (s==84 and n=="ORBIT" or s==81 and n=="REF" or s==85 and n.startswith("KEY")):
                routes["hands","time" if digital else "path","gate" if digital else "audio or CV"].append(n)
        elif p=="o":
            block="send"
            op="audio"
            if s==85:
                op=None
                b.front(c,"C56407603","T "+n+" isolated output, S ground, TN open","send")
                b.rc(n+"protect","R15",n+" driver to tip",24,"send")
                b.amp(n+" driver",n,block="hands")
                b.edge("hands","send",n+" driver","protected source")
            pri="patch"
            load="1.5 kΩ to ≥100 kΩ and ≤1 nF"
            span="0/5 V" if n=="BUSY" else "±5 V nominal, keep below ±9 V"
            if s==82:
                span="Within ±9 V after TRIM and WIDTH" if n=="SIDE" else "Within ±9 V subject to decode limit"
            normal="Driven, TN isolated"
            if n in ("L","R"):normal+=". Quiet with FOLD off"
            if n in ("SEND1","SEND2"):
                b.edge("hands","send","ALEV" if n=="SEND1" else "BLEV","send level")
            else:
                routes["time" if n=="BUSY" else "path","hands" if s==85 else "send","logic" if n=="BUSY" else "audio"].append(n)
        elif n=="FOLD":
            states=SWITCH[n]
            normal="Maintained, open then +REF"
            span="Two positions"
            load="51 kΩ pull-down"
            b.front(c,"C908280","2 FOLD, 1 +REF, 3 open")
            b.rc("foldPull","R51","FOLD to GND",block="hands")
            routes["hands","path","audition enable"].append("FOLD")
        elif p=="t":
            states=["ABC","CBA"] if s==85 else SWITCH[n]
            normal="Maintained, open then grounded"
            span="Two positions"
            load="10 kΩ pull to local 5 V"
            b.front(c,"C908280","2 "+n+" sense, 1 ground, 3 open")
            b.rc(n+"pull","R10","5V to "+n+" sense",block="hands")
            b.rc(n+"series","R100",n+" sense to "+n+"RC",block="hands")
            b.rc(n+"cap","C100",n+"RC to ground",block="hands")
            b.gate(n+"RC",n+"RC",n)
            routes["hands","time","filtered contact"].append(n+"RC")
        else:
            span="±5 V, zero at click" if p=="b" else "0…5 V"
            load="High impedance wiper follower"
            normal="As set, up increases" if p=="s" else "As set, clockwise increases"
            if (s,n) in TRACK:
                lo,hi=TRACK[s,n]
                if s==81 and "iREF" not in ids:hi="AVG"
                if s==83 and "tORDER" not in ids:hi="drive"

                if n=="DEPTH":
                    b.amp("reverseOrbit","GND","inverting ORBIT junction","hands")
                    b.rc("orbitIn","R51","ORBIT to inverting ORBIT junction",12,"hands")
                    b.rc("orbitFB","R51","reverseOrbit to inverting ORBIT junction",12,"hands")
                    b.rc("orbitComp","C22p","reverseOrbit across feedback",12,"hands")
                b.front(c,"C5440403" if p=="b" else "C5830005","1 "+lo+", 2 "+n+" tap, 3 "+hi)
                b.amp(n,n+" tap",block="hands")
                span="−1…+1, centre click zero" if p=="b" else "0…1 continuous"
                for src in (lo,hi):
                    if src not in ("GND","ORBIT","reverseOrbit","REF"):
                        routes["path","hands","track drive"].append(src)
            elif n=="CURVE":
                b.front(c,"C5830005","1 glide feed, 2 tied to 3 at glide tap, CW increases resistance")
                b.rc("glideFeed","R4","position to glide feed",12,"hands")
                b.rc("glideStore","C1u","glide tap to GND",12,"hands")
                b.amp("CURVE","glide tap",block="hands")
                routes["path","hands","position CV"].append("position")
                span="Nominal 4.7…104.7 ms time constant"
            else:
                op=dict(k="knob",s="slider",b="signed")[p]
                if p=="s":
                    if s in (84,85):
                        op=None
                        b.front(c,"C17590043","Lower GND, upper +REF, 2 "+n+" wiper, B anode E cathode L open")
                        b.rc(n+"lamp","R2",n+" E to GND",5.1,"hands")
                        b.part(n+"reverse","hands","C2500","discrete","reverse lamp path","1 "+n+" E, 3 "+n+" B, 2 open")
                        b.amp(n+" B",n+" wiper",n+" E","hands")
                    lamp="Integral red LED tracks travel, 0…2.31 mA, independent of patch and arbitration"
                    b.amp(n,n+" wiper",block="hands")
                if s==85 and p=="k":
                    op=None
                    b.front(c,"C5830005","1 GND 2 "+n+" wiper 3 +REF")
                    b.amp(n,n+" wiper",block="hands")
                if n=="FADE":span="0…5 V, two sectors at mid travel with hysteresis"
            if n not in ("ALEV","BLEV"):
                routes["hands","path","buffered track"].append(n)
        if op:b.call(op,block,c,control=c,**attrs)
        b.controls.append(dict(id=c,label=n,role=ROLES[p],role_alias=None,reason=None,function=desc,priority=pri,
            range=span,normal=normal,load=load,states=states,lamp=lamp,centre_zero=p=="b",block=block,instance="pending"))
    for (a,z,k),signals in routes.items():
        signals=list(dict.fromkeys(signals))
        for i in range(0,len(signals),2):
            b.cross(a,z,k,signals[i:i+2]+["GND"])
