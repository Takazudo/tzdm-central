"""Clock control and guarded analog stores. No firmware."""
from prototype.C01.parts import Build


def cpu(b, modes, triggers):
    b.call("processor","time","cpu")
    b.rc("safe","R10","3V2 to STOP, high during boot",block="time")
    for key in ("CLK","RESET"):
        b.rc(key+"in","R10",key+" collector to GPIO",block="time")
        b.rc(key+"down","R20",key+" GPIO to ground",block="time")
        clamp(b,key)
    for key in triggers:
        b.rc(key+"idle","R10",key+" GPIO to ground",block="time")
    return ("GP4 CLK, GP5 RESET, GP6 STOP. "+
            ", ".join(f"GP{i} {name}" for i,name in enumerate(modes+triggers,7))+".")


def clamp(b, key):
    b.part(key+"clamp","time","C47546","discrete","GPIO clamp",
           "1 ground, 2 3V2, 3 "+key+" GPIO")


def memory(b, name, src, track):
    b.rc(name+"limit","R15",src+" to "+name+" feed",24)
    b.mux(name+" feed",track,name+" node")
    b.rc(name+"dump","R15",name+" drain to GND",12)
    b.mux(name+" drain","STOP",name+" node")
    b.part(name+"cap","path","laneStore","passive","Guarded voltage memory",
           name+" node to GND",limits={"V":50},stress=12)
    b.amp(name,name+" node")


def sort(b: Build,v):
    ext = v=="B"
    pins=cpu(b,["DESC"]+(["SOURCE"] if ext else []),["HIT","TOP"])
    io=["SAMPLE"]+(["FADERS","JACKS"] if ext else [])
    for n in "1234":
        src="NOTE"+n
        if ext:
            src="CHORD"+n
            b.mux("NOTE"+n,"FADERS",src)
            b.mux("CV"+n,"JACKS",src)
            b.rc(src+"idle","R1M",src+" to ground")
        key="HELD"+n
        memory(b,key,src,"SAMPLE")
        b.rc(key+"hi","R10",key+" to "+key+" GPIO",12,"time")
        b.rc(key+"lo","R10",key+" GPIO to ground",block="time")
        b.rc(key+"filter","C10",key+" GPIO to ground",block="time")
        clamp(b,key)
    for out in (["CV","OPP"] if v=="A" else ["CV"]):
        for n in "1234":
            io.append(out+n+"sel")
            b.mux("HELD"+n,io[-1],out+" bus")
        b.rc(out+"idle","R1M",out+" bus to ground")
        b.amp(out,out+" bus")
    b.edge("time","path","STOP, "+", ".join(io),"3.2 V control")
    b.edge("path","time","HELD1…4","pre-divider volts")
    return pins+" GP40…43 ADC in HELD order. "+pin_list(io)


def pin_list(io):
    return ", ".join(f"GP{i} {x}" for i,x in enumerate(io,12))+"."


def peak(b: Build,v):
    pins=cpu(b,["HOLD"]+(["WIDTH"] if v=="A" else []),["BEAT","BAR"])
    io=[]
    for lane in ("odd","even"):
        io.extend([lane+"Track",lane+"Dump",lane+"Read",lane+"Park"])
        # Two series diodes, single external package. Isolate the rectifier during transfer.
        b.mux("ENV",lane+"Track",lane+"Sense")
        b.rc(lane+"zero","R100",lane+"Sense to GND",12)
        b.rc(lane+"parkR","R15",lane+"Drive to "+lane+"ParkFeed",24)
        b.mux(lane+"ParkFeed",lane+"Park",lane+"Error")
        b.amp(lane+"Drive",lane+"Sense",lane+"Error")
        b.rc(lane+"dc","R100",lane+"Peak to "+lane+"Error",12)
        b.rc(lane+"fast","C10",lane+"Drive to "+lane+"Error",24)
        b.part(lane+"standby","path","C155248","discrete","Negative excursion feedback",
               lane+"Error to first anode, first cathode midpoint to "+lane+"Drive, second cathode open")
        b.part(lane+"diode","path","C155248","discrete","Peak rectifier",
               lane+"Drive to series pair anode, midpoint open, far cathode to "+lane+"Charge")
        b.rc(lane+"R","R15",lane+"Charge to "+lane+"Feed",24)
        b.mux(lane+"Feed",lane+"Track",lane+"Cap")
        b.part(lane+"C","path","laneStore","passive","Peak accumulator",
               lane+"Cap to ground",limits={"V":50},stress=12)
        b.amp(lane+"Peak",lane+"Cap")
        b.rc(lane+"drain","R15",lane+"Reset to ground",12)
        b.mux(lane+"Reset",lane+"Dump",lane+"Cap")
        b.mux(lane+"Peak",lane+"Read","write bus")
    if v=="A":
        io+=["durationRead","PWM"]
        b.job("cmp","ABOVE open collector, + ENV and − THRESH")
        b.rc("abovePull","R10","3V2 to ABOVE",block="time")
        b.edge("path","time","ABOVE to GP30","3.2 V collector")
        b.rc("width1","R4","PWM to low1")
        b.rc("widthC1","C10","low1 to ground")
        b.amp("pwm1","low1")
        b.rc("width2","R4","pwm1 to low2")
        b.rc("widthC2","C10","low2 to ground")
        b.rc("widthFeedback","R10","duration to scale")
        b.rc("widthGround","R20","scale to ground")
        b.amp("duration","low2","scale")
        b.mux("duration","durationRead","write bus")
        pins+=" GP30 ABOVE."
    b.rc("writeIdle","R1M","write bus to ground",12)
    b.amp("WRITE","write bus")
    out="REPLAY" if v=="B" else "ACC"
    for n in "1234":
        io+=["save"+n,"play"+n]
        memory(b,"MEM"+n,"WRITE","save"+n)
        b.mux("GAIN"+n,"play"+n,"gain bus")
    b.rc("gainIdle","R1M","gain bus to ground")
    b.amp(out,"gain bus")
    b.edge("time","path","STOP, "+", ".join(io),"3.2 V control")
    return pins+" "+pin_list(io)
