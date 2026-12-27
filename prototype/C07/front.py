"""D07: legends follow stable IDs, electrical meanings travel with the part."""
from prototype.shared.contract import ROLES

FUNCTIONS={
    "FREQ":"Set free-running pitch before fine tune", "TUNE":"Trim pitch above or below the centre note",
    "PITCH":"Add pitch before the oscillator", "EXT":"Replace internal pulse with an external square",
    "DRY":"Set undivided square level independently", "START":"Hold counters clear high, release on falling edges",
    "CHOP":"Remove more of DIV5 and DIV7 during the low half of DIV2", "CV":"Average with CHOP to control the cut",
    "MIX":"Listen to all five registers", "LOW":"Listen to the deep pair alone after any cut",
    "ANGLE":"Rotate from SIN toward COS", "DEPTH":"Scale the bipolar MOVE excursion",
    "MOVE":"Sweep the angle around its setting", "HALF":"Keep both signs or invert both basis waves",
    "SIN":"First oscillator phase","COS":"Second phase, leads SIN by a quarter cycle",
    "TURN":"Bow-corrected blend of the two phases","FOLLOW":"Multiply TURN by an external carrier",
    "PROD":"Signed product of TURN and FOLLOW divided by 10 V",
    "SPARKS":"Lower the peak threshold","REST":"Lengthen quiet time after the last burst",
    "WIDTH":"Lengthen each open window","COLOR":"Move the burst from low-pass to bright noise",
    "S-CV":"Average with SPARKS before threshold conversion","R-CV":"Average with REST before quiet timing",
    "SOURCE":"Use positive recording peaks to trigger internal noise","PAIR":"Set the gap after the first crack",
    "TICKS":"One high gate per open window","GRAIN":"Coloured noise within each window",
    "BASE":"Raise both carrier frequencies together","GAP":"Raise right carrier alone",
    "TRIM":"Move right carrier through unison","DRIVE":"Scale the right product input",
    "LEAK":"Add both carriers to the low product","G-CV":"Offset right frequency","B-CV":"Average with BASE",
    "RAW":"Unfiltered multiplier output","DIFF":"Low product plus deliberate carrier spill",
    "ALT":"Substitute external carrier for right sine","SUM":"High-pass product branch",
    "INDEX":"Raise signed modulation sensitivity","BACK":"Set reverse-only voice gain",
    "BIAS":"Move reversal threshold about nominal bias","AC":"Pass DC or block steady modulation",
    "MOD":"Push instantaneous frequency through zero","I-CV":"Average with INDEX",
    "FULL":"Continuous centred triangle","REV":"Smoothed reverse-only triangle scaled by BACK",
    "SIGN":"High during backward travel","BAL":"Feed REV back subtractively or additively",
    "FREEZE":"Hold the post-coupling MOD sample while high"
}
FUNCTIONS.update({"DIV"+str(n):"Set the voice at source frequency divided by "+str(n) for n in (2,3,5,7)})
SWITCH={"HALF":["NORM","INV"],"AC":["DC","AC"]}
GATES={"START","EXT","FREEZE"}
NORMAL={"EXT":"INT","SOURCE":"WHITE","ALT":"RIGHT","CV":"CHOP","S-CV":"SPARKS",
        "R-CV":"REST","B-CV":"BASE","I-CV":"INDEX"}
OUTPUTS={"LOW":"±5","MIX":"±5","TICKS":"0 or 5","GRAIN":"±2.5","RAW":"±1.25",
         "DIFF":"±4.5","SUM":"±1.25","FULL":"±3.19","SIGN":"0 or 5","REV":"±3.19","PROD":"±2.5"}

def panel(b,s,ids):
    routes={}
    def route(a,z,kind,signal):
        routes.setdefault((a,z,kind),[]).append(signal)
    for c in ids:
        p,name=c[0],c[1:]
        fn=FUNCTIONS[name]
        states=[]
        lamp=None
        block="hands"
        priority="secondary" if name in ("TUNE","DRY","COLOR","LEAK","BACK") else "live"
        attrs={}
        if p=="i":
            priority="patch"
            gate=name in GATES
            recipe="gate" if gate else "input"
            span=("0/5 V, low ≤0.8 high ≥2.2" if gate else "0…5 V" if name in ("CV","I-CV","B-CV","R-CV","S-CV")
                  else "0…2 V, nominal octave/V within combined range" if name=="PITCH" else "±5 V")
            load="100 kΩ shunt + 100 kΩ hysteresis input" if gate else "1 MΩ"
            normal=NORMAL.get(name,"0 V")
            if name in NORMAL:
                attrs.update(normal=normal,reason="Break "+normal+" when patched, even at zero volts")
                if normal in ("WHITE","RIGHT","INT"):
                    route("path","hands","normal feed",normal)
                else:
                    b.rc(name+"normal","R1",normal+" buffer to "+name+" normal",6,"hands")
                    normal=normal+" via 1 kΩ"
                    attrs["normal"]=normal
            route("hands","time" if name in GATES else "path","logic" if gate else "buffered input",name)
        elif p=="o":
            priority="patch"
            block="send"
            recipe="audio"
            normal="Driven, TN open"
            span=OUTPUTS.get(name,"±5")+" V target before series loss"
            load="1.5 kΩ source to ≥100 kΩ, ≤1 nF"
            route("time" if name in ("SIGN","TICKS") else "path","send",
                  "logic" if name in ("SIGN","TICKS") else "audio",name)
        elif p=="t":
            recipe=None
            states=SWITCH[name]
            priority="setup"
            normal="As set, open then grounded"
            span="Two maintained positions"
            load="10 kΩ to +5 V"
            b.front(c,"C908280","2 sense, 1 GND, 3 isolated")
            b.rc(name+"pull","R10","5V to "+name+" sense",block="hands")
            b.rc(name+"limit","R100",name+" sense to "+name+"RC",block="hands")
            b.rc(name+"filter","C100",name+"RC to ground",block="hands")
            b.gate(name+"RC",name+"RC",name)
            route("hands","time","filtered contact",name+"RC")
        else:
            recipe={"k":"knob","s":"slider","b":"signed"}[p]
            normal="As set, up increases" if p=="s" else "As set, clockwise increases"
            span="±5 V, zero at click" if p=="b" else "0…5 V, continuous"
            load="High impedance follower"
            if p=="s":
                lamp="Red follows physical setting, 0…2.3 mA. External CV does not move the indication"
                b.amp(name,name+" wiper",block="hands")
            route("hands","time" if name in ("WIDTH","PAIR") else "path","buffered control",name)
        if recipe:
            b.call(recipe,block,c,control=c,**attrs)
        b.controls.append(dict(id=c,label=name,role=ROLES[p],role_alias=None,reason=None,
            function=fn,priority=priority,range=span,normal=normal,load=load,states=states,
            lamp=lamp,centre_zero=p=="b",block=block,instance="pending"))
    for (a,z,kind),signals in routes.items():
        # A return beside every pitch crossing. Keep cable returns explicit.
        for i in range(0,len(signals),2):
            b.cross(a,z,kind,signals[i:i+2]+["GND"])
