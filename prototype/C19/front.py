"""Stable source keys, editable legends and electrical assignments."""
from prototype.C01.interface import finish
from prototype.shared.contract import ROLES

FIELDS = {
91:{
"IN":"Excite both lines and supply the dry mix","XCV":"Bias PASS toward crossing with positive CV",
"A":"First recovered delay","B":"Second recovered delay","MIX":"Blend dry with the damped pair",
"TIME1":"Set first VCO resistance","TIME2":"Set second VCO resistance",
"PASS":"Move returns from local to opposite line","RETURN":"Raise both loop gains",
"DAMP":"Turn from bright to filtered repeats at MIX only","WET":"Fade MIX from dry to repeats",
"KILL":"RUN recirculates. CUT opens both feedback paths and blocks injection",
"PAUSE":"High blocks fresh excitation only","FLIP":"POS preserves both paths. ALT reverses B into A on each crossing"},
92:{
"HPF":"Remove bass from excitation","OPEN":"Lengthen the strike window",
"THRU":"WET removes dry from MIX. ADD includes it","HIT":"Raise drive current",
"WASH":"Raise recovered level","BRAKE":"Pull down to close the return",
"IN":"Audio to the strike and dry branches","FIRE":"Trigger one slice",
"PICK":"Receive isolated tank output","DRIVE":"Feed isolated tank input only",
"WET":"Gated recovery","MIX":"Half wet plus optional half dry",
"KICK":"Trigger a fixed internal thump even without IN","ROOM":"Independent recovery before WASH and BRAKE"},
93:{
"SPAN":"Lengthen the active slice","HEAD":"Scrub its starting address",
"BLEND":"Crossfade dry toward the loop","FADE":"Widen overlap at the seam",
"SPEED":"Increase read rate","HOLD":"REC writes continuously. FIX stops writes",
"IN":"Record and feed dry VCA","GRAB":"High holds the tape even in REC",
"POS":"Offset the starting address","MIX":"Analog dry and loop blend","LOOP":"Loop alone before blend",
"REV":"High reads toward the lower boundary","END":"Pulse once on forward wrap"},
94:{
"LAG":"Increase delay relative to the fixed reference","DEPTH":"Increase sinusoidal excursion",
"MIX":"Fade from reference to signed moving tap","RATE":"Speed up modulation",
"DAMP":"Darken moving tap","INVERT":"POS adds. NEG subtracts the moving branch",
"IN":"Source for both digital branches","CV":"Offset moving delay","SUM":"Comb mix",
"SHIFT":"Signed delayed sound in isolation","RETURN":"Raise limited regeneration","ANCHOR":"Move reference through the swept tap"},
95:{
"EARLY":"Raise the ducked taps","LATE":"Raise the diffuse tail","DUCK":"Deepen attack attenuation on early field",
"SIZE":"Stretch late delay lengths","KEYHP":"Reject lows from the detector","MIX":"Fade dry to combined room",
"IN":"Excite both fields and normal the key","KEY":"Replace detector input only",
"LEFT":"Left room mix","RIGHT":"Right room mix","ENV":"Filtered detector level before DUCK",
"FREEZE":"High recirculates bounded late state without injection","TAPS":"Mono early signal after duck and level, before MIX"}}
STATES={"KILL":["RUN","CUT"],"FLIP":["POS","ALT"],"THRU":["WET","ADD"],"HOLD":["REC","FIX"],"INVERT":["POS","NEG"]}
SPANS={"TIME1":"≈156…256 ms","TIME2":"≈156…256 ms","OPEN":"≈7…77 ms","HPF":"145 Hz…1.59 kHz",
       "KEYHP":"145 Hz…1.59 kHz","SPAN":"1024…16384 samples","HEAD":"0…one capture","SPEED":"0.5…2×",
       "FADE":"16…256 samples","LAG":"0.2…8 ms","RATE":"0.05…5 Hz","DEPTH":"0…3 ms",
       "RETURN":"0…0.55","SIZE":"0.5…1×","PICK":"±30 mV target","DRIVE":"≈12 mA peak at 1 kHz",
       "POS":"±5 V for ±½ capture","CV":"±5 V for ±3 ms","ANCHOR":"±5 V for 0…12 ms","XCV":"±5 V",
       "END":"0…4.8 V, 1 ms","ENV":"0…4.8 V"}
GATES={"PAUSE","FIRE","KICK","GRAB","REV","FREEZE"}
LEGENDS={}


def surface(b):
    idx=b.idx
    ids=b.ident["controls"]
    assert {x[1:] for x in ids}<=set(FIELDS[idx])
    analog, digital, states, outs = [], [], [], []
    gates = [i[1:] for i in ids if i[1:] in GATES]
    if gates:
        if b.digital:
            b.resistor("tripTop",20,"+REF","TRIP",6,"hands")
            b.resistor("tripFoot",10,"TRIP","GND",6,"hands")
            b.rc("tripC","C100","TRIP to ground",6,"hands")
        else:
            b.call("threshold","rack","trip")
            b.cross("rack","hands","threshold",["CREF","GND"])
    for c in ids:
        p,n=c[0],c[1:]
        block="hands"
        role=ROLES[p]
        op=dict(i="input",o="audio",t="toggle",s="slider",k="knob")[p]
        kwargs={}
        lamp=None
        priority="secondary" if p=="k" else "live"
        span=SPANS.get(n,"0…1")
        normal="Live, clockwise increases"
        load="Buffered wiper, no detent"
        if p=="i":
            normal="0 V"
            load="1 MΩ, 4.7 kΩ sense limit"
            priority="patch"
            span=SPANS.get(n,"±3 V audio")
            if n=="KEY":
                normal="buffered IN"
                kwargs=dict(normal=normal,reason="Switch to external detector on insertion")
            if n in gates:
                span="0…5 V, ≥1 ms"
                load="100 kΩ load plus 100 kΩ sense"
                if b.digital:
                    op=None
                    b.part("port"+n,"hands","C56407603","front",role,"S ground, TN ground, T "+n,
                           control=c,normal=normal)
                    for k,r,src,dst in [("load",100,n,"GND"),("series",100,n,n+"sense"),
                                        ("rise","1M",n+"sense",n+"Q"),("pull",10,n+"Q","3V2")]:
                        b.resistor(n+k,r,src,dst,12,"hands")
                    b.part(n+"clamp","hands","C47546","discrete","Gate protection","1 GND 2 VCC 3 "+n+"sense")
                    b.job("cmp",n+"Q to GPIO, + "+n+"sense − TRIP","hands")
                    digital.append(n+"Q")
                else:
                    op="gate"
                    states.append(n)
            elif n=="PICK":
                op=None
                b.part("pickupTip","hands","C56407603","front",role,"S ground, TN ground, T PICK",
                       control=c,normal=normal)
                b.rc("pickLoad","R100","PICK to GND",12,"hands")
                b.rc("pickLimit","R15","PICK to protected coil",12,"hands")
                b.part("pickClamp","hands","C155248","discrete","Pickup clamp","1 VEE, 2 VCC, 3 protected coil")
                load="100 kΩ, 1.5 kΩ series. Tank only"
                analog.append("RECOVER")
            elif n!="KEY":
                analog.append(n)
        elif p=="o":
            priority,block="patch","send"
            load="1.5 kΩ to ≥100 kΩ, ≤1 nF"
            normal="Idle low" if n in ("ENV","END") else "Quiet after settling"
            span=SPANS.get(n,"±6 V ceiling")
            if n=="DRIVE":
                op=None
                load="250 Ω ballast into 8…10 Ω at 1 kHz, isolated"
                b.front(c,"C56407603","S ground, T ballast output, TN isolated","send")
                for i in range(6):
                    b.rc("ballast"+str(i),"R15","DRIVE power buffer to tip, parallel branch",24,"send")
                b.part("driveCatch","send","C2500","discrete","Inductive clamp","1 VEE 3 tip 2 VCC")
            if idx==91 and n=="MIX":
                b.edge("hands","send","MIX","audio")
            else:
                outs.append(n)
        elif p=="t":
            normal="Maintained, open then grounded"
            load="10 kΩ pull-up"
            span="Two positions"
            if b.digital:
                digital.append(n)
            else:
                op=None
                b.front(c,"C908280","2 "+n+"pin, 1 ground, 3 open")
                b.rc(n+"pull","R10","5V to "+n+"pin",6,"hands")
                b.rc(n+"r","R100",n+"pin to "+n+"rc",6,"hands")
                b.rc(n+"c","C100",n+"rc to ground",6,"hands")
                b.job("nand",n+" from tied "+n+"rc, grounded selects second state","hands")
                states.append(n)
        elif n.startswith("TIME"):
            op=None
            normal="Up lengthens"
            load="10 kΩ rheostat, no detent"
            lamp="Meter VCO divider voltage. Brightness is qualitative"
            b.front(c,"C17590043","1 ground, 2 strapped to 3 at "+n+"tap, B anode E cathode L open")
            b.amp(n+"B",n+"tap",n+"E","hands")
            b.rc(n+"light","R2",n+"E to ground",6,"hands")
            b.part(n+"catch","hands","C2500","discrete","Lamp return","1 "+n+"E, 3 "+n+"B, 2 open")
            analog.append(n+"tap")
        elif n in ("HPF","KEYHP"):
            op=None
            span="145 Hz…1.59 kHz"
            src="IN" if n=="HPF" else "KEY"
            b.front(c,"C5830005","1 and 2 ground, 3 to "+n+"foot. Resistance falls clockwise")
            b.rc(n+"cap","C10",src+" follower to "+n+"node",12,"hands")
            b.rc(n+"floor","R10",n+"node to "+n+"foot",12,"hands")
            b.amp(n,n+"node",block="hands")
            load="10…110 kΩ high-pass leg"
            analog.append(n)
        elif n=="OPEN":
            op=None
            b.front(c,"C5830005","1 to OPEN, 2 and 3 to 5V")
            load="0…100 kΩ timing resistance"
            analog.append(n)
        elif idx==91 and n in ("DAMP","WET"):
            op=None
            lo,hi,out=("BRIGHT","DARK","DAMP") if n=="DAMP" else ("IN","DAMP","MIX")
            b.front(c,"C5830005",f"1 {lo}, 3 {hi}, 2 {n}tap")
            b.amp(out,n+"tap",block="hands")
        else:
            if p=="s":
                normal="Live, up increases"
                lamp="Red follows manual travel, excludes modulation"
                b.amp(n,n+" wiper independent of lamp",block="hands")
            if n=="RETURN" and idx==91:
                span="0…full limited feedback"
            analog.append(n)
        if c=="iPOS":
            b.part("posJack","hands","C56407603","front",role,"T position, TN and S grounded",control=c,normal=normal)
            b.rc("posLoad","R1M","position to ground",12,"hands")
            b.rc("posLimit","R4","position to posSense",12,"hands")
            b.part("posGuard","hands","C155248","discrete","Position guard","1 VEE 2 VCC 3 posSense")
            b.amp("POS","posSense",block="hands")
            op=None
        if op=="knob" and b.digital:
            b.front(c,"C5830005","1 GND 3 +REF 2 "+n+"wiper")
            b.amp(n,n+"wiper",block="hands")
            op=None
        if op=="audio" and (b.digital or idx==91):
            b.front(c,"C56407603","T "+n+" tip, S ground, TN open","send")
            b.amp(n+"drive",n,block="send")
            b.rc(n+"limit","R15",n+"drive to tip",24,"send")
            op=None
        if op:
            b.call(op,block,"f"+c,control=c,**kwargs)
        label=LEGENDS.get(c,n)
        b.controls.append(dict(id=c,label=label,role=role,role_alias=None,
            reason=None if label==n else "Abbreviate panel legend",function=FIELDS[idx][n],
            priority=priority,range=span,normal=normal,load=load,states=STATES.get(n,[]),
            lamp=lamp,centre_zero=False,block=block,instance="allocate"))
    b.cross("hands","path","signal or control",analog)
    b.cross("hands","clock","3V2 logic",digital)
    b.cross("hands","time","5 V events",states)
    b.cross("path","send","analog drive",outs)
    if idx==91:
        b.cross("path","hands","wet audio",["BRIGHT","DARK"])
    finish(b,ids)
    if idx==92:
        for k,desc,q in [("tank","Accutronics 9AB2D1B isolated external tank, TAD Z-9AB2D1B",1),
                         ("cables","Separate shielded 3.5 mm TS to RCA leads",2)]:
            b.plan["extras"].append(dict(id=k,category="lead" if q==2 else "mechanical",description=desc,qty=q,controls=[]))
