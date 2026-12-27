"""Audio interface, conditioning, throughput and bounds. No firmware."""
from math import pi
from .analog import cv

FS=46875
BANK={93:"SPAN HEAD BLEND FADE SPEED POS",94:"LAG DEPTH MIX RATE DAMP CV",95:"EARLY LATE DUCK SIZE MIX"}
OUTS={93:["LOOP","wetTrim"],94:["SUM","SHIFT"],95:["LEFT","RIGHT"]}


def scan(b):
    names=BANK[b.idx].split()
    if b.idx==94 and b.v!="Core":
        names.append("RETURN" if b.v=="A" else "ANCHOR")
    for i,n in enumerate(names):
        k=f"GPIO{40+i}"
        signed=n in ("CV","POS","ANCHOR")
        b.resistor(n+"src",20 if signed else 10,n,k)
        if signed:
            b.resistor(n+"zero",20,"+REF",k)
        b.resistor(n+"shunt",10,k,"GND")
        b.rc(n+"pool","C10",k+" to GND",6)
        b.part(n+"catch","path","C47546","discrete","ADC guard","1 GND 2 3V2 3 "+k)
    b.number("Scan bank","5 kΩ × 10 nF × ln(8192)",450.55,"µs",
             "Worst nominal ½ LSB step for 12 bits. GPIO40 onward in order "+", ".join(names)+". 1 kHz repeat. Verify aperture, injection and ADC reference.")
    b.number("GPIO capacity",f"8 − {len(names)}",8-len(names),"free ADC","Single ended. Wipers /2, signed (CV + 5)/4, both nominal 0…2.5 V.")


def process(b):
    scan(b)
    b.chip("stereo","codec","1 FMT 2 DEMP 27 IFMD low. 28 MODE pulled up via 220 kΩ. 3 DOUT to GPIO3, 12 DIN from GPIO4. "
           "6/9 MCLK GPIO0, 5/10 BCLK GPIO1, 4/11 LRCK GPIO2, 15 reset GPIO5. 7 3V2, 24 VA. "
           "8,16,22,23 ground, 21 VCOM decoupled only, 13/14 zero flags open, 17/19 open.",
           [("25","Left IN capture"),("26","Right filtered key" if b.idx==95 else "AC grounded right input"),
            ("20","Left "+OUTS[b.idx][0]),("18","Right "+OUTS[b.idx][1] )],
           ["VA","3V2"])
    if b.idx in (93,94):
        a=b.plan["local"][-1]["allocation"]
        a["unused"]=[a["used"].pop(1)]
    for net in ("VA","3V2","VCOM"):
        b.raw(net+"bulk","C13585",net+" to ground at codec",6)
    b.rc("common","C100","VCOM to ground",6)
    for j,(a,d,r) in enumerate([("3V2","ma",100),("ma","mb",100),("mb","MODE",20)]):
        b.resistor("mode"+str(j),r,a,d,4)
    b.resistor("codecReset",10,"RESET","GND",4)
    for side,src in [("VINL","IN"),("VINR","KEYHP")]:
        if side=="VINR" and b.idx!=95:
            b.raw("quietRight","C13585","VINR to ground",6)
            continue
        b.resistor(side+"in",20,src,side+"tap")
        b.resistor(side+"foot",10,side+"tap","GND")
        b.rc(side+"rf","C1",side+"tap to ground",12)
        b.raw(side+"ac","C13585",side+"tap to "+side,12)
        b.part(side+"guard","path","C47546","discrete","Converter clamp","1 ground 2 VA 3 "+side)
    for side,n in zip(("L","R"),OUTS[b.idx]):
        b.raw(n+"ac","C13585","VOUT"+side+"+ to "+n+"high",6)
        b.invert(n,[(n+"high","R10")],"R22")
        for j in range(3):
            b.rc(n+"f"+str(j),"C22p",n+" across feedback",12)
    if b.idx==93:
        cv(b,"dryVC",[("BLEND",10),("GND",10)])
        b.cell("direct","IN","dryVC","MIXsum")
        b.resistor("loopWet",51,"wetTrim","MIXsum")
        b.transimpedance("MIX")
        if b.v=="B":
            b.edge("clock","path","GPIO10 wrap","3V2 pulse")
            b.resistor("endG",20,"endSense","GND",6)
            b.resistor("endF",10,"END","endSense",6)
            b.resistor("endIdle",100,"GPIO10","GND",4)
            b.amp("END","GPIO10","endSense")
    if b.idx==95:
        b.edge("clock","path","GPIO10 level","PWM")
        b.resistor("envIdle",100,"GPIO10","GND",4)
        b.lowpass("env1","GPIO10",10,"C100")
        b.lowpass("env2","env1",10,"C100")
        b.resistor("envG",20,"envSense","GND",6)
        b.resistor("envF",10,"ENV","envSense",6)
        b.amp("ENV","env2","envSense")
        if b.v=="B":
            b.edge("clock","path","GPIO11 taps","PWM")
            b.resistor("tapIdle",100,"GPIO11","GND",4)
            src="GPIO11"
            for i in range(3):
                src=b.lowpass("tap"+str(i),src)
            b.rc("tapAC","C1u",src+" to tapAudio",6)
            b.invert("TAPS",[("tapAudio","R10")],"R22")
    b.number("Converter path","3 × .2 / 1.5 × 1.7 × 2 × 2.2",2.992,"V peak",
             "Nominal midband at unity patch gain. 10 kΩ ADC loads 20/10 kΩ. Negate digital DAC words before inverting output.")
    b.number("Codec and buffering","1000 × (17.4 + 20 + 32)/46875",1000*69.4/FS,"ms",
             "Filter estimate plus two 16-frame DMA windows. Excludes deliberate delay, analog filters and clock startup.")
    b.number("Scheduling","120e6 × 16 / 46875",40960,"cycles/block",
             "One core, 30720 cycle processing ceiling. Reserve 10240 for interrupts, scanning and contention. Measure worst paths.")
    if b.idx==93:
        b.number("History","32768 / 46875",32768/FS,"s","Float mono. Double-read old and new addresses during scrubs.")
        b.number("Read safety horizon","3 × (16 + 32 + 64 + 64) + 2",530,"frames",
                 "Worst closing speed, prediction cadence, scheduling, prior and new fades, interpolation neighbors. Guard both ends of every active window.")
        b.number("Relocation reserve","640 − 530",110,"frames",
                 "Trigger on projected entry into the 640-frame exclusion zone. Admit new windows with ≥1024 frames on both sides.")
        b.number("Dry at half","3 × 10^(−1.25/.66)",3*10**(-1.25/.66),"V peak",
                 "Exponential dry taper, digital wet complement. Check gain law at protected rails.")
        if b.v=="A":
            b.number("Reverse seam","(1024 − 256)/(2 × 46875)",768/(2*FS),"s","Shortest period, highest speed and longest overlap.")
        if b.v=="B":
            b.number("Wrap separation","1000 × 768/(2 × 46875)",8192/1000,"ms","Shortest period versus 1 ms END.")
    elif b.idx==94:
        b.number("Null interval","46875 / 96",FS/96,"Hz","LFO off, unity pole, mix half. First positive-sum minimum at half interval.")
        if b.v=="A":
            b.number("Regeneration norm","1/(1 − .55)",1/.45,"gain","Convex interpolation and damping. Scale injection by 1 − g.")
        if b.v=="B":
            b.number("Crossing","12 × (0 + 5)/10",6,"ms","After calibration, centre ANCHOR and LAG at the same 281.25-frame offset before the common guard.")
            corner=(5/19.8)/(1/20.2+1/19.8+1/10.1)
            b.number("Raw crossing error","(5/19.8 / (1/20.2 + 1/19.8 + 1/10.1) − 1.25) × 4800",
                     (corner-1.25)*4800,"µs","Uncalibrated adverse divider at 0 V. Reject nominal decoding.")
            b.number("Anchor code step","3.208/4096 × 4800",3.208/4096*4800,"µs",
                     "Typical code exceeds the 1 kHz null allowance. Use measured three-point map and ±2-code centre lock.")
            b.number("Null residual","π × 1000 × .075/46875 + 2 × .001 + .001",
                     pi*1000*.075/FS+.003,"relative",
                     "1 kHz, ≤0.075 frame mismatch, MIX within .001 of half, .001 residual reserve. Require <.01 relative to POS.")
    else:
        b.number("Second attack","1 − .9 × 1 × .8",.28,"early multiplier","DUCK full, envelope .8. No late gain change.")
        if b.v=="A":
            b.number("Frozen loop","4 × (1/2)²",1,"column energy","Orthogonal sign matrix. Freeze lengths, bypass damping, bound state on entry.")
        if b.v=="B":
            b.number("Tap carrier","120e6/256",468750,"Hz","10 PWM periods per sample. 8-bit resolution, three buffered 15.9 kHz poles.")
    samples={93:32768,94:2048,95:4*8192+4096+2*512}[b.idx]
    b.number("SRAM use",f"{samples} × 4 + 196608",samples*4+196608,"bytes",
             "520 KiB target. Reserve 128 KiB hot code and tables, 32 KiB stacks, 16 KiB DMA, 16 KiB control and scratch.")
