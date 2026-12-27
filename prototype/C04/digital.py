"""Processor boundaries. Each user signal has its own pad and bias path."""
CPU = """Rack-only RP2354B with internal flash. From 12 MHz target 48 MHz, 1 µs timestamps,
10 µs arbitration bins (480 cycles), 32-bit modular deltas with 64-bit epochs. Reserve 256 KiB of
2 MB flash and 16 KiB of 520 kB SRAM including a 64 × 16 byte edge queue. Flush and mute on
overflow of that queue, watchdog or missed scheduling budget. Qualify interrupt latency under
all edges. No DAC. Use 12-bit ADC, filtered 3.2 V full scale, 20 ksamples/s aggregate, throw
away the first conversion after switching. Calibrate endpoints, saturate fractions to 0…1 and
use a 16-code dead band on changes. Scan contacts at 1 kHz, retain the last state until eight
identical reads. Grounded is the second caption. SWD is for target-level service, RUN resets
and BOOT held during reset enters ROM. No USB supply or executable image. Set unused GPIO
inputs with pulls, leave them externally open."""


def controller(b,s,v,io):
    gates,dials,modes,outs=io
    pads={}
    def pad(num,n):
        assert num not in pads
        pads[num]=n
    for j,n in enumerate(gates):
        pad(4+j,n)
        b.rc(n+"upper","R10",n+" collector to "+n+" GPIO",block="time")
        b.rc(n+"lower","R20",n+" GPIO to ground",block="time")
        b.part(n+"diodes","time","C47546","discrete","Edge protection","1 GND 2 3V2 3 "+n+" GPIO")
    for j,n in enumerate(modes):
        pad(8+j,n)
    for j,n in enumerate(outs):
        pad(12+j,n)
        b.rc(n+"idle","R10",n+" pad to ground",block="time")
    adc=[n for n in dials if n!="LOSS"]
    for j,n in enumerate(adc):
        pad(40+j,n)
        b.rc(n+"upper","R10",n+" to "+n+" ADC",block="path")
        b.rc(n+"lower","R10",n+" ADC to ground",block="path")
        b.rc(n+"filter","C10",n+" ADC to ground",block="path")
        b.part(n+"clamp","path","C47546","discrete","ADC clamp","1 GND 2 3V2 3 "+n+" ADC")
    b.edge("path","time",", ".join(adc),"0…2.5 V ADC")
    b.edge("time","path","3V2","clamp return")
    if s==16:
        for j,n in enumerate(["prime","copy","retain","erase"]+(["inject"] if v=="A" else [])):
            pad(20+j,n)
            b.rc(n+"default","R10",n+" to "+("3V2" if n=="erase" else "GND"),block="time")
        pad(25,"enough")
        b.edge("time","path","store enables on GP20 onward","3.2 V")
        b.edge("path","time","enough","open collector to 3.2 V")
        for n,signal,enable in (("M","LOSS","retain"),("ACC","M","copy")):
            b.rc(n+"limit","R1",signal+" to "+n+" source",8)
            b.mux(n+" source",enable,n+" memory")
            b.part(n+"cap","path","laneStore","passive","Rebound memory",
                   n+" memory to GND",limits={"V":50},stress=8)
            b.rc(n+"clear","R1","GND to "+n+" initial source",8)
            b.mux(n+" initial source","erase",n+" memory")
            b.amp(n,n+" memory")
        b.amp("launch","+REF")
        b.rc("launchR","R1","launch to sourcePrime",6)
        b.mux("sourcePrime","prime","M memory")
        if v=="A":
            b.rc("injection","R10","launch to sourceBoost",6)
            b.mux("sourceBoost","inject","M memory")
        b.rc("floorTop","R20","+REF to cutoff")
        b.rc("floorFoot","R1","cutoff to GND")
        b.job("cmp","enough collector, plus M, minus cutoff")
        b.rc("collector","R10","3V2 to enough")
    assert max(pads)<=47
    return CPU+"\n\nPad functions in addition to supply, boot, clock and SWD. "+", ".join(
        f"GP{i} {v}" for i,v in sorted(pads.items()))+"."
