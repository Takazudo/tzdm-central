"""The contact names also label the directed block paths."""
from prototype.shared.contract import ROLES
from prototype.C01.interface import finish

SWITCH = {
    "DESC": (["UP", "DN"], "Read low first / high first, sampled at lap start"),
    "SOURCE": (["FDR", "EXT"], "Capture NOTE bank / CV jacks at the next lap"),
    "HOLD": (["REC", "FRZ"], "Replace after playback / inhibit writes for the coming lap"),
    "WIDTH": (["PK", "DUR"], "Write peak / duration fraction for the interval just opening"),
    "SELF": (["EXT", "CV"], "Compare PATH / pre-edge CV plus signed bias"),
    "BIT": (["LO", "HI"], "Target absent / present for age "),
    "INVERT": (["OFF", "ON"], "Pass DATA / complement DATA on the clock after agreement"),
}
ACTION = {
    "SPAN":"Set full fader voltage for the next capture",
    "NOTE":"Tune note ", "GAIN":"Scale the stored peak or duration of beat ",
    "THRESH":"Count only positive envelope time above this point",
    "LIVE":"Crossfade replay at bottom to live ENV at top",
    "CUT":"Decision threshold while departing stage ", "V":"Level for stage ",
    "BIAS":"Add signed voltage in SELF only, centre tick at nominal zero",
    "NOW":"Weight newest sample", "AGE":"Weight sample of age ",
    "MIN":"Set a continuous threshold between SCORE levels. At JUDGE, NEAR goes high if SCORE exceeds MIN.",
    "ROW":"Set Y offset ", "COL":"Set X melody ", "RANGE":"Set ceiling for both banks",
    "LIMIT":"Sample SUM against this threshold on moves",
    "RESET":"Priority reset while high", "CLEAR":"Asynchronous history and result clear",
    "DATA":"Bit captured at the CLK rise", "PATH":"Route request compared with active CUT",
    "RETURN":"Jump directly to V1 on rise", "ENV":"Positive envelope to peak detector",
    "CVIN":"External chord tone ", "XCLK":"Advance column", "YCLK":"Advance row",
    "DIAG":"Advance both axes once", "OPP":"Voltage at complementary rank",
    "TOP":"Pulse on highest rank including first descending hit",
    "ACC":"Current trimmed accent", "RAW":"Independent unity copy of ENV",
    "BEAT":"Pulse on every interval start", "BAR":"Pulse at beat one including first",
    "LEAP":"Pulse on two-stage advance", "MATCH":"Pulse for all four agreements",
    "SCORE":"Continuous fraction of agreeing bits times logic supply",
    "NEAR":"Registered score above MIN, held to next evaluation",
    "XCV":"Selected column", "YCV":"Selected row", "SUM":"Half of XCV plus YCV",
    "MOVE":"Pulse once on accepted DIAG", "HIGH":"SUM above LIMIT at last move",
}
CLOCK = {6:"Advance rank or capture a new lap", 7:"Close old interval and start the next",
         8:"Judge the present route", 9:"Shift in DATA"}
CV = {6:"Captured rank voltage", 8:"Live destination voltage", 9:"Quarter sum of active weights"}


def track(b, key, bottom, top):
    c = "s"+key
    b.front(c, "C17590043", f"1 {bottom}, 3 {top}, 2 wiper. B anode, E cathode, L open. Swap 1 and 3 on rotated tracks")
    b.rc(key+"lamp", "R2", key+" E to ground", block="hands")
    b.part(key+"rev", "hands", "C2500", "discrete", "Reverse LED protection",
           key+" 1 E, 3 B, 2 open")
    b.amp(key+" B", key+" wiper", key+" E", "hands")
    b.amp(key, key+" wiper", block="hands")


def driver(b, key, source):
    """The common CV recipe fixes the + input text. Bind each source locally."""
    b.front(key,"C56407603",f"T {key} tip, S ground, TN isolated","send")
    b.rc(key+"Limit","R15",f"drive {key} to {key} tip",24,"send")
    b.rc(key+"Sense","R100",f"{key} tip to {key}FB",24,"send")
    b.rc(key+"Fast","C1",f"drive {key} to {key}FB",24,"send")
    b.amp("drive "+key, source, key+"FB","send")


def surface(b, s, v, ids):
    cpu = s in (6,7)
    analog, gates, modes, outputs, digital = [], [], [], [], []
    for c in ids:
        p, key = c[0], c[1:]
        stem = key.rstrip("01234")
        n = key[len(stem):]
        block, lamp, states = "hands", None, []
        priority = "live"
        normal = "As set, clockwise increases"
        load = "Wiper follower"
        span = "0…5 V"
        recipe = None
        if p=="i":
            normal, priority = "0 V", "patch"
            if stem in ("CV","PATH","ENV"):
                recipe, load = "input", "1 MΩ, source ≤100 Ω"
                analog.append(key)
            else:
                recipe, span = "gate", "0/5 V, ≤0.8 low, ≥2.2 high"
                load = "100 kΩ shunt plus 100 kΩ sense"
                gates.append(key)
            fn = CLOCK[s] if key=="CLK" else ACTION["CVIN" if stem=="CV" else stem]+n
        elif p=="o":
            block, priority = "send", "patch"
            mix = {"ACC":"LIVE","RAW":"ENV"} if s==7 and v=="B" else {}
            driver(b,c,mix.get(key,key))
            load = "≥100 kΩ, 0…10 nF"
            if key in ("CV","OPP","ACC","RAW","XCV","YCV","SUM","SCORE"):
                outputs.append(key)
                normal = "Zero through reset"
                if s in (8,10): normal = "First position live after reset"
                if key=="RAW": normal = "Continuous even during reset"
                if key=="SCORE": normal, span = "Live including cleared word", "0…5 V logic rail ±5%"
                if key=="ACC" and v=="B": normal = "Replay zero, LIVE still passes"
                if key=="ACC" and v=="A": span = "0…5 V peak or 0…4.8 V duration"
            else:
                digital.append(key)
                span = "0/3.2 V" if cpu else "0/5 V"
                normal = "Low until asserted"
            if key=="CV": fn=CV[s]
            elif key=="HIT":
                fn="Pulse per rank" if s==6 else "Pulse per accepted clocked move"
                if s==8 and v=="B": fn="Pulse per accepted move including forced return"
            elif key=="HOME": fn="Pulse on arrival at "+("V1" if s==8 else "row 1 and column 1 together")
            else: fn=ACTION[key]
            if key=="ACC" and v=="B": fn+=" crossfaded with ENV"
            if key=="MATCH" and v=="A": fn+=" and arm next-bit inversion when enabled"
        elif p=="t":
            states, fn = SWITCH[stem]
            fn += n
            span, normal, load = "Open / grounded sense", "Mechanical position", "10 kΩ pull-up"
            priority = "setup" if s==6 else "live"
            if cpu:
                recipe="toggle"
                modes.append(key)
            else:
                b.front(c,"C908280","2 "+key+" contact, 1 ground, 3 open")
                b.rc(key+"pull","R10","5V to "+key+" contact",block="hands")
                b.rc(key+"filter","R100",key+" contact to "+key+"RC",block="time")
                b.rc(key+"C","C100",key+"RC to ground",block="time")
                b.gate(key+"RC",key+"RC",key)
                modes.append(key+" contact")
        else:
            fn=ACTION[stem]+n
            if p=="s":
                lamp="Red tracks local wiper volts, dark near zero"
                normal="Up increases, bottom zero"
                if stem=="LIVE": normal="Up increases live share, bottom replay"
                if stem in ("NOTE","ROW","COL","GAIN","LIVE"):
                    top={"NOTE":"SPAN","ROW":"RANGE","COL":"RANGE","GAIN":"MEM"+n,"LIVE":"ENV"}[stem]
                    track(b,key,"REPLAY" if stem=="LIVE" else "GND",top)
                    load="10 kΩ track, meter and unity buffer"
                    if stem!="LIVE": span="0…"+top+" (≤5 V)"
                else:
                    recipe="slider"
                    load="10 kΩ track, LED servo plus independent wiper follower"
                    b.amp(key,key+" wiper",block="hands")
            else:
                recipe="signed" if p=="b" else "knob"
                if p=="b": span="−5…+5 V, centre detent"
                if key in ("SPAN","RANGE","THRESH","MIN","LIMIT"): priority="secondary"
            if key not in ("RANGE","SPAN","LIVE"): analog.append(key)
        if recipe: b.call(recipe,block,c,control=c)
        b.controls.append(dict(id=c, label=key, role=ROLES[p], role_alias=None, reason=None,
            function=fn.strip(), priority=priority, range=span, normal=normal, load=load,
            states=states, lamp=lamp, centre_zero=p=="b", block=block, instance=c))

    b.cross("rack","hands","protected power",["VCC","VEE","GND","5V","CREF"])
    if cpu: b.cross("time","hands","switch supply",["3V2"])
    if s==8 or (s==7 and v=="A") or (s in (9,10) and v=="B"): b.cross("hands","path","bias reference",["+REF"])
    b.edge("hands","send","VCC, VEE, GND","supply")
    b.cross("hands","time","logic 5 V",gates)
    b.cross("hands","time","contact",modes)
    b.cross("hands","path","buffered volts",analog)
    if s==7:
        b.cross("path","hands","stored levels",["MEM"+n for n in "1234"])
        if v=="B":
            b.cross("path","hands","accent",["REPLAY"])
            b.edge("hands","send","LIVE","accent mix")
            b.edge("hands","send","ENV","raw envelope")
            outputs=[]
    b.cross("path","send","analog volts",outputs)
    b.cross("time","send","logic level",digital)
    finish(b,ids)
