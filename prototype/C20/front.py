"""Electrical interface and editable printing copy. Keys remain stable across both fronts."""
from prototype.shared.contract import ROLES

# Function and calibrated operating span. All audio magnitudes are peak.
CONTROLS = {
    96: {
        "GAIN":("Raise pickup drive before both filters","0…11× selected pickup"),
        "KNOCK":("Fade high band into HIT without changing the detector","0…100%"),
        "SCRAPE":("Fade low band into RUB","0…100%"),
        "SPLIT":("Raise crossover clockwise","145 Hz…1.59 kHz"),
        "GUARD":("Reject lighter positive hits","0.45…5 V high-band threshold"),
        "PAD":("Select direct pickup or attenuate before GAIN","direct / about −21 dB"),
        "PIEZO":("Passive contact pickup","±5 V intended, reduce on hard impacts"),
        "HIT":("High band after KNOCK","±5 V"),
        "RUB":("Low band after SCRAPE","±5 V"),
        "GATE":("One positive pulse per accepted hit","0/5 V, about 7 ms"),
        "BODY":("Raw buffered tap ahead of PAD, GAIN and crossover","±5 V"),
        "MUTE":("Blank GATE high, leave both audio bands live","0/5 V, low ≤0.8 high ≥2.2 V")},
    97: {
        "SEND":("Raise pedal excitation","0…1/11 of IN"),
        "BACK":("Bring filtered return to rack level","0…11× RET"),
        "THROW":("Move MAIN toward wet and CUE toward comparison","0…5 V"),
        "HPF":("Raise return bass cutoff","14.5…159 Hz"),
        "PHASE":("Keep or invert return","positive / negative"),
        "IN":("Dry source and pedal feed","±5 V"),
        "RET":("AC-couple pedal output","±0.45 V nominal, ±5 V at reduced BACK"),
        "MOVE":("Average external position with THROW","0…5 V"),
        "PED":("AC send to high impedance pedal","±0.455 V nominal"),
        "MAIN":("Dry to return bus","±5 V nominal"),
        "CUE":("Return to comparison bus","±5 V nominal"),
        "TAIL":("Cut pedal excitation and force return to MAIN","play / tails"),
        "CLEAN":("Replace only the comparison branch of CUE","±5 V")},
    98: {
        "RESID":("Raise monitored error, trim down before patching","0…11× small signal"),
        "REF":("Scale A independently at MATCH","0…100%"),
        "LEVEL":("Match test B against A","0…2× B"),
        "FINE":("Trim B around a real zero correction at the click","−2…+2% of B"),
        "FLIP":("Keep or invert scaled B","positive / negative"),
        "A":("Reference path","±2 V calibration, ±5 V max"),
        "B":("Path under test","±2 V calibration, ±5 V at reduced gain"),
        "NULL":("Limited monitor of A minus adjusted B","±5 V working ceiling"),
        "MATCH":("Reference monitor from A via REF","±5 V"),
        "PHASE":("Delay B with a unity all-pass","0…1.58° lag at 1 kHz"),
        "PEAK":("Trace absolute error before RESID and limiter","0…5 V, 100 ms nominal decay")},
    99: {
        "LEVEL":("Raise injected source independently of through audio","0…100%"),
        "SPACE":("Stretch burst cycle and gaps together","0.20…0.40 s nominal"),
        "LISTEN":("Raise probe monitor without changing SEEN","0…100%"),
        "FREQ":("Raise triangle frequency toward and through detector band","49.3 Hz…3.33 kHz nominal, 796 Hz near clockwise end"),
        "GATE":("Increase burst duty fraction","about 18…82%"),
        "BURST":("Select continuous excitation or timed bursts","steady / bursts"),
        "THRU":("Keep existing path audible during gaps","±3 V"),
        "PROBE":("Listen to return and test near 796 Hz","±5 V"),
        "SEND":("Combine THRU and gated injection","±5 V target with summed levels limited"),
        "MON":("Rack monitor after LISTEN","±5 V, no headphone drive"),
        "SEEN":("Report sustained energy near 796 Hz","0/5 V"),
        "EXT":("Substitute external noise or other test signal","±2 V"),
        "SILENT":("Monitor continuously or during injection gaps only","all / gaps")},
    100: {
        "OPEN":("Raise first acceptable delay","0…50 ms"),
        "CLOSE":("Raise last acceptable delay","0…50 ms, clamped up to OPEN"),
        "WAIT":("Extend final deadline","1…100 ms, at least CLOSE + 1 ms"),
        "THR":("Raise the live input switching threshold","about 0.96…3.59 V rising"),
        "START":("Tap the outgoing launch, one outstanding test","0/5 V"),
        "BACK":("Classify first return edge","0/5 V"),
        "EARLY":("Before OPEN","0/4.8 V, 2 ms"),
        "GOOD":("Within inclusive window","0/4.8 V, 2 ms"),
        "LATE":("After CLOSE through deadline","0/4.8 V, 2 ms"),
        "MISS":("No return through WAIT","0/4.8 V, 2 ms"),
        "HOLD":("Allow or freeze last valid delay without stopping events","track / freeze"),
        "CV":("Smoothed last delay, updated on a valid return","0…4.8 V for 0…100 ms"),
        "CLEAR":("High aborts and inhibits the timer, no MISS","0/5 V")},
}
STATES = {"PAD":["DIR","PAD"],"PHASE":["NOR","INV"],"TAIL":["RUN","CUT"],"FLIP":["NOR","INV"],
          "BURST":["ON","GAP"],"SILENT":["ALL","GAP"],"HOLD":["RUN","FIX"]}
NORMAL = {"MOVE":"THROW via 1 kΩ","CLEAN":"IN via 1.5 kΩ","EXT":"voice via 1.5 kΩ"}
DC = {"GUARD","THROW","GATE","THR"}
LIVE = {"GAIN","KNOCK","SCRAPE","THROW","RESID","FINE","LISTEN","SPACE","OPEN","CLOSE","TAIL","SILENT","HOLD"}


def panel(b,s,ids):
    for c in ids:
        p,name=c[0],c[1:]
        fn,span=CONTROLS[s][name]
        block="send" if p=="o" else "hands"
        priority="live" if name in LIVE else "setup" if p=="t" else "secondary"
        lamp=None
        if p=="i":
            priority="patch"
            normal=NORMAL.get(name,"0 V")
            load="1 MΩ"
            if name=="PIEZO":
                load="5 MΩ plus cable and clamp capacitance"
            elif s==100:
                load="100 kΩ shunt plus 100 kΩ into biased comparator network, drive from ≤1 kΩ"
            elif name=="MUTE":
                b.call("gate",block,c,control=c)
                load="100 kΩ shunt and 100 kΩ comparator input"
            else:
                extra=dict(normal=normal,reason="Plug replaces internal feed even at zero") if name in NORMAL else {}
                b.call("input",block,c,control=c,**extra)
        elif p=="o":
            priority="patch"
            if name!="PED":
                b.call("cv" if name in ("PEAK","CV") else "audio",block,c,control=c)
            normal="Low when idle" if name in ("GATE","SEEN","EARLY","GOOD","LATE","MISS") else (
                "Zero at reset, retain on MISS" if name=="CV" else "Decay toward zero" if name=="PEAK"
                else "Driven, silent without excitation")
            if name=="SEND":
                normal="Internal tone plus through audio, turn LEVEL down for through only"
            load="1.5 kΩ series, ≥100 kΩ and ≤1 nF cable"+(", DC feedback at tip" if name in ("PEAK","CV") else "")
        elif p=="t":
            load="10 kΩ pull to 3V2" if name=="HOLD" else "1 MΩ break return plus high impedance receiver"
            normal="As set, throw 3 then 1"
        else:
            normal="As set, up increases" if p=="s" else "As set, clockwise increases"
            load="10 kΩ linear" if p in "sb" else "100 kΩ continuous"
            if p=="k" and name in DC:
                b.call("knob",block,c,control=c)
            if p=="s":
                if s==100 or name=="THROW":
                    b.call("slider",block,c,control=c)
                    b.amp(name,name+" wiper",block="hands")
                    lamp="Red follows setting up to 2.3 mA, before arbitration"
                elif name=="SPACE":
                    lamp="Red on during clock high, about 2.3 mA, shows period"
                else:
                    lamp="Red follows positive wiper peaks at 1 mA per 2.2 V, dark on negative swings"
        b.controls.append(dict(id=c,label=name,role=ROLES[p],role_alias=None,reason=None,
            function=fn,priority=priority,range=span,normal=normal,load=load,
            states=STATES[name] if p=="t" else [],lamp=lamp,centre_zero=p=="b",block=block,instance=c))
