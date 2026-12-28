"""Physical interface, including the endpoints of each analog control."""
from prototype.shared.contract import ROLES

ACTIONS={
"PLAY":"Move the filter and excite the direction detectors.",
"DECAY":"Raise the discharge destination toward zero for longer tails.",
"SENSE":"Scale both rates before the dead band.",
"BIAS":"At positive settings favour downward strokes. Click targets equal response.",
"POS":"Continuous position, independent of speed.",
"UP":"Positive envelope of an ascent.",
"DOWN":"Positive envelope of a descent.",
"CLEAR":"High cancels both peak memories. Movement outputs stay live.",
"LAST":"Peak speed of the last completed stroke, either direction. Hold through the next stroke and update on release.",
"DWELL":"Increase the fraction of the rest ramp required for stillness.",
"STILL":"Low on either stroke after detection. Go high only after a fresh DWELL interval below the release threshold.",
"LEFT":"First finger position.","RIGHT":"Second finger position before remote adjustment.",
"WIDTH":"Scale the gap alone.","SHIFT":"Add a common transpose to MID.",
"MID":"Average the effective finger positions and add SHIFT.",
"GAP":"Scaled separation.","LEAD":"High for right above left outside the hysteresis band.",
"SIGN":"Choose absolute or right minus left.","AMT":"Apply bipolar gain to RCV before adding it to RIGHT.",
"RCV":"Move the right voice electronically.",
"SCAN":"Move the common position through four centres.",
"OVER":"Widen every window and increase peak level.",
"SOFT":"Lower the common diode knee to compress tall peaks.",
"DEPTH":"Bipolar gain on TRAVEL before addition.",
"TRAVEL":"Offset the hand position via DEPTH.",
"WRAP":"Include the fourth region in A.",
"X":"First operand.","Y":"Second operand.","XA":"Shift X before multiplication.",
"YB":"Shift Y before multiplication.","AMOUNT":"Level of the shaped product.",
"ROUND":"Blend from linear to symmetric diode compression.",
"PROD":"Signed depth output.","MASK":"Magnitude after depth, excluding any dry path.",
"SQUARE":"Replace biased Y with biased X.",
"BASE":"Add a fraction of buffered X, ahead of XA, to PROD alone.",
"NOTE":"Direct pitch and source of reflected motion.",
"ROOT":"Add equally to both outputs after determining the pivot.",
"AXIS":"Set the manual pivot contribution within RANGE.",
"RANGE":"Supply the upper end of AXIS.",
"FINE":"Offset the pivot by about ±59 cents, click targets zero.",
"SET":"Sample NOTE once on a rising edge. Keep NOTE stable until the aperture closes.",
"PAIR":"Reverse the NOTE coefficient while retaining the pivot intercept."
}
STATES={"SIGN":["ABS","R−L"],"WRAP":["OFF","ADD D"],"SQUARE":["XY","XX"],"PAIR":["MIR","PAR"]}
# output driver sources in the engine, before optional front processing
SOURCES={61:dict(POS="POS",UP="UP",DOWN="DOWN",STILL="STILL",LAST="LAST"),
         62:dict(MID="MID",LEAD="LEAD",GAP="WIDTH"),
         63:{n:n+"Zone" for n in "ABCD"},
         64:dict(PROD="PROD",MASK="MASK"),65:dict(UP="UP",DOWN="reflected")}
RANGES={61:dict(POS="0…5",UP="0…8",DOWN="0…8",STILL="0/5",LAST="0…8"),
        62:dict(MID="−2…7",LEAD="0/5",GAP="0…5"),
        63:dict(A="0…3.5",B="0…3.5",C="0…3.5",D="0…3.5"),
        64:dict(PROD="±3.2",MASK="0…3.2"),65:dict(UP="−1…3",DOWN="−3.1…5.1")}
INPUT={"SHIFT":"±1","RCV":"±2","TRAVEL":"±5","X":"±3","Y":"±3","NOTE":"0…2","ROOT":"±1"}


def panel(b,s,v,ids):
    sources=SOURCES[s].copy()
    spans=RANGES[s].copy()
    routes={}
    def route(a,z,kind,net):
        bucket=routes.setdefault((a,z,kind),[])
        if net not in bucket:
            bucket.append(net)
    # Front-mounted dividers stay next to their followers.
    ends={"SENSE":("GND","slope"),"WIDTH":("GND","SIGN" if v=="A" else "absolute"),
          "DEPTH":("backwards","TRAVEL"),"AMT":("opposite","RCV"),
          "ROUND":("dry","soft"),"AMOUNT":("GND","ROUND"),"BASE":("GND","X"),
          "AXIS":("GND","RANGE")}
    contacts={"SIGN":("absolute","difference"),"SQUARE":("Ydrive","Xdrive"),
              "WRAP":("AZone","wrapped"),"PAIR":("reflected","parallel")}
    if s==63 and v=="A":
        sources["A"]="WRAP"
    if s==63 and v=="B":
        for letter in "ABCD":
            ends["L"+letter]=("GND",letter+"Zone")
            sources[letter]="L"+letter
    if s==65 and v=="B":
        sources["DOWN"]="PAIR"
        spans["DOWN"]="−3.1…7.1"
    if s==62 and v!="Core":
        spans["GAP"]="±5" if v=="A" else "0…7"
    if s==64 and v=="B":
        spans["PROD"]="±6.2"
    local={c[1:] for c in ids if c[0]!="o"}
    def feed(name):
        if name!="GND" and name not in local:
            route("path","hands","buffered track or switch source",name)

    for c in ids:
        prefix,name=c[0],c[1:]
        role=ROLES[prefix]
        action=ACTIONS.get(name)
        if s==61 and v!="Core":
            event="LAST" if v=="A" else "STILL"
            if name=="PLAY":
                action+=f" Raw speed drives {event} at every SENSE setting."
            if name in ("SENSE","BIAS"):
                action+=f" UP and DOWN only. {event} reads speed before this control."
        lamp=None
        states=[]
        block="hands"
        priority="secondary" if name in {"SENSE","BIAS","DWELL","SOFT","ROUND","RANGE","FINE"} else "live"
        if prefix=="i":
            priority="patch"
            gate=name in ("CLEAR","SET")
            b.call("gate" if gate else "input",block,c,control=c)
            load="100 kΩ shunt and 100 kΩ summing arm" if gate else "1 MΩ, source ≤100 Ω"
            span="0/5 V, low ≤0.8 high ≥2.2" if gate else INPUT[name]+" V"
            normal="0 V"
            route("hands","time" if gate else "path","gate" if gate else "buffered CV",name)
        elif prefix=="o":
            block="send"
            priority="patch"
            source=sources[name]
            if source in local:
                b.edge("hands","send",source+" wiper" if source.startswith("L") else source,"local control to "+name)
            else:
                route("path","send","CV to "+name,source)
            b.call("cv",block,c,control=c)
            load="≥100 kΩ, ≤10 nF, 1.5 kΩ within slow feedback"
            span=spans[name]+" V target"
            normal="Driven, TN isolated"
            if s==65:
                action="NOTE plus ROOT." if name=="UP" else "Twice the pivot minus NOTE plus ROOT."
                if v=="B" and name=="DOWN":
                    action+=" PAR adds NOTE instead."
            if s==63:
                action="Window "+name+" at "+dict(A="0",B="5/3",C="10/3",D="5")[name]+" V."
                if name=="A" and v=="A":
                    action+=" ADD D also passes the upper peak."
            if v=="B" and name=="PROD":
                action+=" Includes BASE."
            if v=="A" and name=="GAP":
                action+=" R−L preserves sign."
        elif prefix=="t":
            priority="setup"
            states=STATES[name]
            span="Maintained SPDT"
            normal="As set, terminal 1 then 3"
            for j,src in zip("13",contacts[name]):
                feed(src)
                b.rc(name+j,"R15",src+" to "+name+" throw "+j,24,block)
            b.front(c,"C908280","1 "+states[0]+", 2 "+name+" common, 3 "+states[1])
            count=10 if name=="PAIR" else 1
            load=f"Two 1.5 kΩ arms, {count} MΩ bleed"
            for j in range(count):
                b.rc(name+"bleed"+str(j),"R1M",(name+" common" if not j else name+"B"+str(j))+
                     " to "+("GND" if j==count-1 else name+"B"+str(j+1)),12,block)
            b.amp("operand" if name=="SQUARE" else name,name+" common",block=block)
            if name=="SQUARE":
                route("hands","path","second operand","operand")
        else:
            normal="Physical setting, up increases" if prefix=="s" else "Physical setting, clockwise increases"
            load="Buffered track, 100 kΩ" if prefix=="k" else "Buffered track, 10 kΩ"
            span="±5 V, zero at click" if prefix=="b" else "0…5 V"
            if name in ends:
                lo,hi=ends[name]
                feed(lo)
                feed(hi)
                span="−1…+1, zero at click" if prefix=="b" else "0…100% of "+hi
                if name=="ROUND":
                    span="Dry to rounded, continuous"
                if prefix=="s":
                    b.front(c,"C17590043","Bottom GND, top "+hi+", 2 wiper, B anode, E cathode, L free")
                    b.rc(name+"sense","R2",name+" E to ground",9,block)
                    b.part(name+"reverse",block,"C2500","discrete","Return on negative swing",name+" 1 E, 3 B, 2 open")
                    b.amp(name+" B",name+" wiper",name+" E",block)
                    if name.startswith("L"):
                        action="Scale "+name[1]+" after detection."
                else:
                    b.front(c,"C5440403" if prefix=="b" else "C5830005","1 "+lo+", 2 wiper, 3 "+hi)
                if name not in ("LA","LB","LC","LD"):
                    b.amp(name,name+" wiper",block=block)
            else:
                b.call({"k":"knob","b":"signed","s":"slider"}[prefix],block,c,control=c)
                if prefix=="s":
                    b.amp(name,name+" wiper",block=block)
            if prefix=="s":
                lamp="Red follows positive wiper volts / 2.2 kΩ. Dark at zero or negative."
            if name not in {"WIDTH","RANGE","ROUND","LA","LB","LC","LD"}:
                route("hands","path","control voltage",name)
        assert action, c
        b.controls.append(dict(id=c,label=name,role=role,role_alias=None,reason=None,function=action,
            priority=priority,range=span,load=load,normal=normal,states=states,lamp=lamp,centre_zero=prefix=="b",
            instance="pending",block=block))
    for (a,z,kind),signals in routes.items():
        for j in range(0,len(signals),2):
            b.cross(a,z,kind,signals[j:j+2]+["GND"])
