"""Numerical design screens. Values are limits to qualify, not measured operation."""
from collections import Counter
from math import log, exp

START = "Apply both rails, leave clocks low and allow 500 ms. "
RESET = {
    6:"Mute reads, stop tracking, assert STOP for 3 ms and erase the index. First fresh clock starts capture.",
    7:"Drop replay and all writes, park and discharge both detectors and clear MEM1…4 for 3 ms. First clock opens beat one. No closing write on that first edge.",
    8:"Clear requests, jump and both address bits. Mute selectors while reset is high. Reopen at V1 on release without HIT.",
    9:"CLEAR drops requests, four bits and registered results. Compare the next shift even if fewer than four samples have arrived.",
    10:"Reset both counters to Q0. Suppress selections until release. Clear requests, reports and any gate. No HOME on reset."
}
TIMING = {
    6:"20…250 ms per beat for the drift study. On beat one break all reads, set sources for 20 µs, track all four for 2 ms then wait 0.5 ms. Scan and order by 3.1 ms. Make the new selection at 3.2 ms on every clock, after a 10 µs break. At 5.2 ms pulse HIT and any TOP for 2 ms.",
    7:"50…250 ms per beat. Hand off detectors at CLK, mute the old read then select the next gain after 20 µs. Settle the outgoing write source for 0.7 ms, save for 2 ms, isolate for 10 µs then discharge the retired detector for ≥3 ms. Pulse BEAT and any BAR at +2.1 ms for 2 ms.",
    8:"Latch the old branch on the conditioned rising CLK. START blanks both banks, COMMIT updates both bits, OPEN releases the selected pair. JUDGE and REPORT delay HIT and qualifiers until decoding settles.",
    9:"Shift on the conditioned rising CLK. JUDGE clocks agreement after propagation through four comparisons. REPORT starts SETTLE. Only its natural expiry clocks ready and opens WINDOW for MATCH. Qualify each shot at 3…10 ms and keep the weights steady through the leading edge.",
    10:"START freezes requests and blanks both axes. COMMIT clocks each armed counter once. Q3 extends its own reset. OPEN restores the two levels. JUDGE samples both Q0s and any threshold before REPORT."
}
INACTIVE = {
    6:"No clock leaves the previous analog note drifting. Before first capture all reads are off.",
    7:"Without CLK the current accent stays selected, memory drifts and recording cannot advance. An unarmed detector is parked.",
    8:"The selected note stays live, the other faders await selection. PATH motion alone cannot move the address.",
    9:"Weights stay live on set bits. A zero bit disconnects its source. Switch edits do not shift history.",
    10:"Axes hold address with live voltages. Moving a fader does not count or issue HOME."
}
CPU = """RP2354B on 3V2 with 1V1 core, 12 MHz crystal and proposed 48 MHz clock. Reserve 256 KiB of 2 MB flash and 16 KiB of 520 kB SRAM including 64 timestamps of 16 bytes. Capture edges to 1 µs. Budget 480 cycles per 10 µs service period, scan levers at 1 kHz with eight identical reads. Overflow or deadline miss must mute, clear and rearm. Hold STOP high through boot. RUN resets, BOOT held through reset requests ROM recovery. Use target-rated SWD and verify readback. No USB power or program supplied. """
ACQ = "Use low then high after reset. A timing exception requires a new reset."
HARD = "Minimum interval 25 ms (40 Hz), logic pulse target 7 ms, qualify 3…12 ms. Request inhibition ends after WINDOW. "
PRE = "Reset or clear dominates. "
MODES = {
    6:"Use only already stable lever states at capture. A simultaneous change waits one lap. Equal measured ranks preserve panel order.",
    7:"The old interval closes first. Sample stable HOLD at bar start, keeping the prior state for any unsettled throw. A peak in the aperture has uncertain ownership.",
    8:"Require PATH and active CUT stable ±0.5 ms about CLK. Equality intends a single step. Avoid the comparator uncertainty band.",
    9:"Require DATA stable ±100 µs at CLK and levers settled 50 ms beforehand. In the aperture allow an indeterminate bit and repeat from CLEAR.",
    10:"Merge axis requests within 5 µs. Later arrivals before START may join. After START no second movement is valid until recovery."
}


def behavior(s,v,pins):
    cpu=s<=7
    extra=""
    if s==8 and v=="B": extra=" RETURN within ±5 µs wins. Later arrivals outside that window violate the minimum interval."
    if s==7 and v=="A": extra=" Retain the mode from opening the beat through its closing conversion."
    converter = ("ADC 12 nominal bits at 20 ksamples/s aggregate, discard first of each pair. No DAC."
        if s==6 else "Use no ADC. "+("PWM at 187.5 kHz reconstructs duration, no discrete DAC." if v=="A" else "No DAC, analog replay."))
    hard = HARD.replace("3…12","3…10") if s==9 else HARD
    reset = " Hold CLEAR ≥15 ms so any independent SETTLE expires with ready cleared. " if s==9 else " Hold reset ≥10 ms. "
    if s==8 and v=="B":
        reset += "RUN low clears the arrival register. Neither clearing the address nor releasing reset issues HOME. "
    return dict(timing=("" if cpu else hard)+TIMING[s],
        startup=START+("Wait for reference soak and stable controls before enabling reads." if cpu else "POR holds registers clear. Require an explicit reset or clear pulse after uncertain power."),
        reset=RESET[s]+reset+ACQ, simultaneous=PRE+MODES[s]+extra,
        inactive="Empty inputs ground, inactive pulses low. "+INACTIVE[s],
        clipping=("Use unipolar 0…5 V. Outside that range amplifier overload or ADC clamp current invalidates capture." if s==6 else
                  "Negative ENV cannot write a positive peak. Above 5 V invalidates gain and lamp limits. Analog paths can saturate at the protected rails." if s==7 else
                  "Keep unipolar sources within 0…5 V. Signed bias uses ±5 V internally. Overdrive can violate comparator range." if s==8 else
                  "Logic limits the stored state. Nominal levels span 0…5 V, subject to rail, reference and switch errors. Ignore overloaded tips."),
        failure="Invalid on a missing rail, out-of-window event or short. Beware "+{6:"stale ranks",7:"handoff error",8:"branch chatter",9:"false matches",10:"intermediate sums"}[s]+".",
        recovery="Remove fault, power down to discharge if rails failed, restore both supplies, reapply reset or clear with clocks low and repeat the patch.",
        impedance="Keep raw wipers, jack sense and lamp feedback on front. Engine owns storage, comparisons beyond gate conditioning and timing nodes. Verify common return, connector pickup and guarded nodes.",
        depth_with_cable="Two boards. 10 mm front offset and 12 mm posts, about 43.3 mm to plug and 53 mm with cable bend. Reserve 5 mm more pending mechanical test.",
        processing=CPU+converter+" "+pins if cpu else None)


def calculate(row,s,v,worked):
    result=[]
    def add(title,formula,number,unit,basis):
        result.append(dict(subject=title, formula=formula, result=round(number,5), units=unit, assumptions=basis))
    add(*worked,"Ideal patch at the stated settings before errors unless noted")
    if s<=7:
        r=1515+350+(350 if s==6 and v=="B" else 0)
        add("Store settling",f"ln(1000) × {r} Ω × 105 nF",log(1000)*r*.105,"µs","To 0.1%, conditioned on 350 Ω per closed switch")
        for a,temp in ((1.18,"Room"),(16.4,"Warm")):
            seconds=1 if s==6 else 4
            add(temp+" memory error",f"{a} nA × {seconds} s / 95 nF",1000*a*seconds/95,"mV","Conditional leakage screen, hot insulation unverified")
        if s==6:
            add("Rank conversion","4 channels × 2 / 20000",400,"µs","One discarded sample each")
            add("Worst divider difference","5 × (0.505 − 0.495)",50,"mV","At ADC before calibration, two opposing 1% resistor pairs")
        else:
            add("Detector droop","(5 + 1.18) nA × 0.25 s / 95 nF",1000*6.18*.25/95,"mV","Illustrative rectifier leakage plus room budget")
            if v=="A": add("Duration quantum","3.2 × 1.5 / 256",18.75,"mV","256 PWM counts, regulate and calibrate endpoints")
    else:
        add("Window nominal","0.7 × 100 kΩ × 100 nF",7,"ms","4.5 V approximation transferred to 5 V, verify under bias")
        add("Closed level error","5 × 1865 / (990000 + 1865)",5000*1865/991865,"mV","High series resistance, low bleed, conditional Ron")
        if s==8:
            factor=4 if v=="A" else 1
            add("Input equivalent offset",f"{factor} × 2.5 mV",factor*2.5,"mV","Room comparator term alone before switch and divider errors")
        if s==9:
            add("Premature report error","2500 × exp(−150 / 100)",2500*exp(-1.5),"mV","1010 to 0101, two full weights turning off at 1 MΩ and 100 pF")
            add("Discharge to 40 mV","100 × ln(2500 / 40)",100*log(2500/40),"µs","Nominal two-weight lower bound before output settling")
            add("Earliest MATCH","5 × 30 + 3000",3150,"µs","Qualified minimum phases and independent SETTLE shot")
            add("CV timing reserve","3150 − 50 − 126.25 × ln(5.01 / 0.005) − 2000",3150-50-126.25*log(5.01/.005)-2000,"µs","All-off bound at 1.01 MΩ and ≤125 pF, 50 µs switching, 5 mV tail then 2 ms tip settling")
            add("Longest busy time","5 × 0.2 + 10 + 10",21,"ms","Request fall must reach REPORT low in under 2 ms inside WINDOW. Verify rearm before 25 ms.")
            add("Single high bit","5 × 1.001 / (1.001 + 3 × 0.999)",5*1.001/(1.001+3*.999),"V","Maximum weight from 0.1% resistor ratios alone")
        if s==10:
            add("Counter reset target","0.7 × 10 kΩ × 1 nF",7,"µs","Must clear Q3 and recover before OPEN")
            add("Half-sum resistor error","5 × (0.5005 − 0.5)",2.5,"mV","Opposite ±0.1% errors with a 5 V spread")
    counts=Counter()
    for line in row["population"]["lines"]: counts[line["order_code"]]+=line["qty"]
    lamps=counts["C17590043"]
    gates=sum(n["role"]=="gate load" for n in row["population"]["needs"])
    pulls=sum(n["terminals"].startswith("5V to ") and n["id"].endswith("pull") for n in row["population"]["needs"])
    ref=counts["C194571"]
    signed=counts["C5440403"]
    tracks=0 if s==7 else lamps
    continuous=counts["C5830005"]
    pot=tracks*.627+continuous*.063+signed*1.26+.1*ref+(.25 if s==8 and v=="A" else 0)
    # SPAN and RANGE draw their bank currents through a follower, included once in pot.
    light=lamps*2.31
    packages=sum(counts[code] for code in ("C132995","C6761","296-8376-2-ND","C11349","C133954"))
    supply=9+gates*1.13+pulls*.54+packages*.16
    amp=counts["C2057327"]*6+counts["C2673384"]*.05
    extra=counts["C39843328"]*18+counts["C2869777"]+ref*1.2+5
    add("Track and reference network",f"{tracks} × 0.627 + {continuous} × 0.063 + {signed} × 1.26 + {round(pot-tracks*.627-continuous*.063-signed*1.26,3)}",pot,"mA","Includes any bank followers, inverter and bias networks. Peak Loop memory-driven tracks use the signal reserve.")
    add("Integral LEDs",f"{lamps} × 2.31",light,"mA","5.01 V across 2178 Ω, verify actual wiper maxima")
    add("Logic regulator feed",f"7 + 2 + {gates} × 1.13 + {pulls} × 0.54 + {packages} × 0.16",supply,"mA","Overhead, dynamic and threshold allowance, receiver pulls, local pulls and fixed logic IC reserves")
    add("Positive rail",f"{amp} + {pot:.3f} + {light:.2f} + {supply:.2f} + {extra:.2f}",amp+pot+light+supply+extra,"mA","Quads and switches, tracks, LEDs, logic, then comparator, CPU, reference IQ and signal allowance")
    add("Negative rail",f"{amp} + 8",amp+8,"mA","Quads and switches plus sink allowance including signed loads")
    return result
