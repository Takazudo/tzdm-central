"""The ID is immutable. Short legends and function wording can be edited independently."""
from .parts import ROLES, finish

FUNCTION = {
    41: {"A":"Listen between windows. Also time the edits",
         "B":"Supply the insert before LEVEL", "W-CV":"Add to WIDTH before the period product",
         "WIDTH":"Increase B time from none to a full stored period", "SOFT":"Lengthen both seam transitions",
         "LEVEL":"Raise insert gain from silence to unity", "SHIFT":"Move the rising threshold through zero",
         "JOIN":"Emit the splice", "EDGE":"Pulse at the accepted arrival, even at zero width",
         "TRIG":"Take timing from a third waveform", "SWAP":"Emit the other edit at the same LEVEL"},
    42: {"IN":"Supply the spectrum to shift", "R-CV":"Bend the common carrier rate through DEPTH",
         "RATE":"Move both carrier biases together", "RANGE":"Lift the continuous coarse bias",
         "BLEND":"Crossfade DOWN to UP. Centre retains their common product",
         "DEPTH":"Scale external rate modulation", "UP":"Difference of quadrature products",
         "DOWN":"Sum of quadrature products", "BOTH":"Listen to the BLEND wiper",
         "I":"Replace the cosine carrier", "Q":"Replace its lagging sine partner",
         "LOOP":"Send more UP into the next shift"},
    43: {"IN":"Excite all six sections", "F-CV":"Raise the common corner",
         "DRY":"Bring the original into MIX", "SWEEP":"Raise all six corners together",
         "SPREAD":"Lower the last four corners in two steps", "SPLIT":"Replace the signal entering stage four",
         "FLIP":"Normal or invert taps 2 and 6", "MIX":"Sum dry and active taps",
         "WET":"Sum the three numbered returns alone",
         **{"TAP"+n:"Raise the buffered stage "+n+" return" for n in "246"}},
    44: {"VOICE":"Supply articulation", "CARR":"Supply the sound to articulate",
         "SHIFT":"Move the destination one band down, straight, or one up. No wrap",
         "ATTACK":"Reduce charge duty to soften the onset", "DECAY":"Reduce discharge duty for a longer tail",
         "FLIP":"Preserve or reverse the four envelopes before SHIFT",
         "HOLD":"High freezes all four contours upstream of their faders",
         "ENV":"0.22 times sum of four scaled source contours before remapping", "OUT":"Sum the four opened carrier bands",
         **{n:"Allow more of the "+n+" contour through" for n in ("BASS","LOWMID","HIMID","AIR")}},
    45: {"IN":"Source before GAIN", "GAIN":"Raise tracking target from zero to the input",
         "UP":"Raise positive slope ceiling", "DOWN":"Raise negative slope magnitude",
         "U-CV":"Add to UP", "D-CV":"Add to DOWN", "RASP":"Return more of the lost edge to MIX",
         "LOCK":"Separate rates or use UP for both with gated rasp",
         "ROUND":"Tracking result", "EDGES":"Target less ROUND before any gating",
         "MIX":"Sum ROUND and the RASP return at half level",
         "SIGN":"High on positive current limiting only"},
}
NORMALS = {"TRIG":"buffered A", "I":"internal cosine", "Q":"internal sine", "SPLIT":"buffered stage 3"}
SWITCH = {"FLIP":["NORM","FLIP"], "LOCK":["FREE","LOCK"]}
SPANS = {41:{"SHIFT":"±108 mV nominal", "W-CV":"±5 V, 1 V adds 20 points", "SOFT":"44…1000 µs nominal"},
         42:{"RATE":"about +20 Hz", "RANGE":"about +40 Hz", "R-CV":"±2 V, fine modulation",
             "LOOP":"0…0.20 return", "I":"±3 V cosine", "Q":"±3 V sine"},
         43:{"SWEEP":"about 458 Hz…2.62 kHz", "SPREAD":"0…about 1.7 octaves", "F-CV":"±2 V"},
         44:{"ATTACK":"2…100 ms RC", "DECAY":"20…1000 ms RC", "SHIFT":"−5…+5 V, centre direct"},
         45:{"UP":"about 0.9…1.9 V/ms", "DOWN":"about 0.9…1.9 V/ms", "U-CV":"±2 V", "D-CV":"±2 V"}}
TRACKS = {
    41: {"LEVEL":("GND","B")},
    42: {"BLEND":("DOWN","UP"), "DEPTH":("GND","R-CV"), "LOOP":("GND","UP")},
    43: {"DRY":("GND","IN"), **{"TAP"+n:("GND","branch"+n) for n in "246"}},
    44: {label:("GND","contour"+str(i)) for i,label in enumerate(("BASS","LOWMID","HIMID","AIR"),1)},
    45: {"GAIN":("GND","IN"), "RASP":("GND","raspFeed")},
}


def surface(b):
    idx, v = b.idx, b.v
    controls = b.ident["controls"]
    cross, returns, outputs, digital = [], [], [], []
    if b.logic:
        b.cross("rack","hands","logic supply",["5V"]+(["CREF"] if "iHOLD" in controls else [])+["GND"])
    for c in controls:
        prefix, name = c[0], c[1:]
        what = FUNCTION[idx][name]
        if c == "iA" and "iTRIG" in controls:
            what += " unless TRIG replaces that duty"
        if c == "iIN" and "iSPLIT" in controls:
            what += " unless split"
        span = SPANS[idx].get(name,"0…1 travel")
        label = name
        normal, priority, lamp, states = "Live position, clockwise increases", "live", None, []
        load, block = "High impedance wiper follower", "hands"
        op = dict(i="input", o="audio", k="knob", b="signed", s="slider", t=None)[prefix]
        params = {}
        if prefix == "i":
            normal = NORMALS.get(name, "0 V")
            if name == "TRIG":
                b.resistor("normalA",15,"A","buffered A",12,"hands")
            if name in NORMALS:
                params.update(normal=normal, reason=what+" only while a plug opens TN")
                if name != "TRIG":
                    returns.append(normal)
            priority, load = "patch", "1 MΩ tip, 4.7 kΩ protection"
            span = SPANS[idx].get(name,"±3 V audio, DC coupled")
            if name == "HOLD":
                op, load, span = "gate", "100 kΩ load and 100 kΩ sense", "0…5 V logic"
                digital.append(name)
            elif name not in {"B","R-CV"} and not (idx==45 and name=="IN"):
                cross.append(name)
        elif prefix == "o":
            priority, block = "patch","send"
            load = "1.5 kΩ source into ≥100 kΩ, ≤1 nF"
            span = "0/5 V logic" if name in ("SIGN","EDGE") else ("0…5 V envelope" if name=="ENV" else "±6 V design ceiling")
            normal = "Low at rest" if name in ("SIGN","EDGE") else "Zero for silence after settling, allow offset"
            if name == "BOTH":
                b.edge("hands","send","BLEND","buffered audio")
            else:
                outputs.append(name)
        elif prefix == "t":
            priority, span, states = "setup","Open then grounded", SWITCH[name]
            normal, load = "Maintained position", "10 kΩ pull-up"
            b.front(c,"C908280","2 contact, 1 ground, 3 isolated")
            b.resistor(name+"pull",10,"5V",name+"contact",6,"hands")
            b.resistor(name+"filter",100,name+"contact",name+"RC",6,"hands")
            b.rc(name+"smooth","C100",name+"RC to ground",6,"hands")
            b.job("nand",name+" active high from tied "+name+"RC inputs","hands")
            digital.append(name)
        else:
            if prefix == "s":
                normal, lamp = "Live position, up increases","Red tracks manual wiper. External modulation excluded"
            if prefix == "b":
                normal = "Centre click targets zero, verify click error"
            if name in TRACKS[idx]:
                op = None
                lo, hi = TRACKS[idx][name]
                b.front(c,"C17590043" if prefix=="s" else "C5830005",
                        f"1 {lo}, 3 {hi}, 2 {name} wiper"+(", B anode, E cathode, L isolated" if prefix=="s" else ""))
                if hi.startswith(("branch","contour","rasp")):
                    returns.append(hi)
                b.amp(name,name+" wiper",block="hands")
                if prefix=="s":
                    lamp = "Red follows positive wiper excursions, dark without a positive contribution"
                    b.amp(name+" B",name,name+" E","hands")
                    b.resistor(name+"lamp",2,name+" E","GND",8,"hands")
                    b.part(name+"return","hands","C2500","discrete","Lamp reverse return",
                           "1 "+name+" E, 3 "+name+" B, 2 open")
                if name in ("BLEND","LOOP"):
                    b.edge("send","hands",hi+(" and DOWN" if name=="BLEND" else "")+" pre-limit","audio")
            elif prefix=="s":
                b.amp(name,name+" wiper independent of lamp",block="hands")
            if name != "BLEND":
                cross.append(name)
            if name in ("LEVEL","GAIN","SPREAD","RANGE","SHIFT","ATTACK","DECAY"):
                priority="secondary"
        if idx==45 and v=="A" and name in ("DOWN","D-CV"):
            what += ". In LOCK this raises the release threshold"
            span += ", LOCK threshold scales by 0.119"
        if op:
            b.call(op,block,"front"+c,control=c,**params)
        b.controls.append(dict(id=c,label=label,role=ROLES[prefix],role_alias=None,reason=None,
            function=what,priority=priority,range=span,normal=normal,load=load,states=states,
            lamp=lamp,centre_zero=prefix=="b",block=block,instance="pending"))
    b.cross("hands","path","buffered input or wiper",cross)
    b.cross("hands","path","5 V state",digital)
    b.cross("path","hands","buffered returns",returns)
    b.cross("path","send","pre-driver",outputs)
    finish(b, controls)
