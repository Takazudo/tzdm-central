"""Performance intent, distinct failure hypotheses and signal-level drawings."""
# Each tuple gives patch, decision, risk, procedure and rejection threshold.
CASES = {
    "P131-Core": (
        "Drive TRIG from a gate sequencer. Alternate low and high ACC while raising TAIL and keeping BASE at 55 Hz.",
        "BASE selects the settled pole. A limited switch returns inverted output at the T junction. PUNCH changes shunt duty for 4 ms. TONE filters a parallel edge.",
        "A long return may sustain itself or a second pulse may cancel the first peak.",
        "Sweep TAIL at both BASE limits, compare 0 and 5 V ACC, then inject a second hit 2 ms (near the initial peak) and separately 4.5 ms after the first at 55 Hz with PUNCH zero. Inspect tank and OUT independently.",
        "At full TAIL require 80…170 ms fitted time constant, no growth after the pair, full accent first peak ≥1.4× low, both injection pulses present and |Y| below 5 V."),
    "P131-A": (
        "Set BASE to 48 Hz. Step PITCH from zero to +5 V between triggers and push SPAN to half travel.",
        "A latched bipolar control adds octaves before the onset multiplier. Unplugging PITCH returns BASE. There is no brake or follower jack.",
        "Divider error or limited conductance could move the landing pitch when SPAN is closed.",
        "Step −5, 0 and +5 V at zero and half SPAN. Repeat at full SPAN and both BASE limits. Change CV halfway through the tail.",
        "Calibrated settled pitch within 3% of the clamped law, including 57.08 Hz at half span and +5 V. No change above 1% during the same tail."),
    "P131-B": (
        "Send ENV to a high impedance CV input. Strike at maximum TAIL, then raise DAMP while the tank still rings.",
        "DAMP disables regeneration and physically shunts the bridge. The follower measures the captured tank even while the main return fades.",
        "A software mute could hide sustained energy, a brake chirp or a stuck envelope.",
        "Probe Y, ENV and OUT at 50 Hz, then assert DAMP for 100 ms, first after the peak and then with TRIG. Release it under a held trigger and strike again after a new low.",
        "Y envelope falls below 5% in 15 ms, ENV below 5% in 85 ms, no strike while high or on bare release. Next isolated peak within 10%."),
    "P132-Core": (
        "Monitor OUT. Set BASE to 52 Hz and BEND to two octaves. Alternate short and long FALL while holding DEC high and ATT down.",
        "A reset phase ramp produces the triangle. FALL shapes only the pitch control voltage equivalent. DEC sets body loudness.",
        "A shared decay multiplier could move the landing pitch or the loudness contour.",
        "Capture phase increments and zero crossings on 8 and 90 ms FALL. Compare 900 ms after the same hit, then shorten DEC without changing FALL.",
        "Initial target 208 Hz. Both terminal frequencies within 1 cent of 52 Hz and of each other in phase telemetry, fitted loudness time changes less than 2% between FALL settings."),
    "P132-A": (
        "Patch BODY and OUT to separate channels. Turn DRIVE from minimum to maximum, then alternate ATT extremes.",
        "Drive changes the normalized soft knee ahead of DEC. BODY omits the parallel attack even at maximum drive.",
        "Extra harmonics could alias or the attack could enter the isolated body.",
        "Hold BEND zero and BASE 80 Hz. Compare BODY third harmonic at both drive stops, then subtract synchronized BODY takes with ATT changed. Repeat the maximum bend sweep.",
        "Third to fundamental rises by ≥3 dB. ATT-dependent BODY residual below −50 dB relative to peak, no DAC clip and folded lines below −45 dBFS."),
    "P132-B": (
        "Route a bipolar envelope to BENDCV and monitor CLICK separately. Keep BEND halfway and strike at opposite modulation peaks.",
        "CV changes only initial depth. CLICK follows ATT and accent before the mix. DRIVE remains fixed.",
        "A negative depth or attack bleed could mask the body or alter final pitch.",
        "Apply −5 and +5 V at BASE 50 Hz. Compare the first increment and the 900 ms landing. Sweep DEC at identical noise state, then close ATT.",
        "Initial targets 50 and 200 Hz within 1%, both settle within 1 cent of 50 Hz, CLICK changes by <0.5 dB with DEC and is below 5 mV RMS at closed ATT."),
    "P133-Core": (
        "Trigger a slow roll. Pull SNAP down and sweep TONE between the two shells. Raise SNAP again while shortening WIRE.",
        "Two physical tanks have a fixed target ratio of 1.50. TONE blends just the shells. Noise has an independent decay and multiplier.",
        "A shared crossfade could mute the other path at either endpoint.",
        "Set TUNE 160 Hz. Test TONE 0 and 1 at SNAP zero. Then enable wires at both ends. Compare wire energy above 2 kHz with shell terms muted in service observation.",
        "Peaks near 160 and 240 Hz within 3%, each >0.25 V peak at OUT, and wire level changes by <1 dB with TONE for identical noise state."),
    "P133-A": (
        "Patch SKIN to a separate processor. Hold TONE halfway while opening RATIO, then add wires on OUT.",
        "The second bridge has its own calibration curve. SKIN takes the weighted pair before the wire addition.",
        "The upper mode might run out of conductance or SNAP might load SKIN.",
        "Sweep both TUNE endpoints and RATIO stops with otherwise identical hits. Compare SKIN while alternating SNAP and WIRE.",
        "Upper/lower ratio within 4% of the command including 306 Hz upper target. Lower drift <1%, wire-dependent SKIN change below 5 mV RMS."),
    "P133-B": (
        "Patch an external noise source, then a grounded lead, into NOISE. Sweep HP with WIRE long and TONE halfway.",
        "A right-DAC local source feeds the switched contact. The selected signal passes through the auxiliary converter and the same variable high-pass.",
        "Normal leakage or sampling images might replace a deliberately silent wire.",
        "Compare empty jack, grounded plug and ±1 V alternating 200 Hz and 4 kHz test tones. Sweep HP. At SNAP zero inspect both shells again. Sweep 45…100 kHz at reduced level for folds.",
        "Grounded wire residual below −45 dB relative to normal, skin changes <1 dB. At 4500 Hz HP require ≥18 dB less 200 Hz than 4 kHz, aliases below −40 dBFS."),
    "P134-Core": (
        "Strike alternating accents. Sweep SNAP upward with DEC short, then move TONE to isolate the shorter bright wire.",
        "Two reset phase paths share BEND and independent loudness slopes. SNAP sets total wire gain, TONE weights filtered branches.",
        "Near-coincident commands may reset only one oscillator or advance the noise twice.",
        "Use two edges within one qualification window, then two with a full 1 ms low. Compare oscillator start indices and the noise counter. Sweep DEC at both SNAP stops.",
        "Exactly one then two starts, zero frame skew, uninterrupted noise sequence. Wire decay varies <2% with DEC, no residual wire above −50 dBFS at SNAP zero."),
    "P134-A": (
        "Patch WIRE alone and sweep SPLIT. Compare TONE endpoints before opening the shell level downstream.",
        "SPLIT moves both cutoffs apart. WIRE taps their weighted sum without either triangle.",
        "Both filters might move together or a shell component may leak into the wire tap.",
        "Use repeated noise state for transfer estimates. Compare branch coefficients and −3 dB crossings at both SPLIT limits. Sweep TUNE with ACC held.",
        "Measured cutoffs within 10% of commanded 2400/3000 and 900/6500 Hz pairs. No coherent shell line above −50 dBFS on WIRE."),
    "P134-B": (
        "Feed ACC high. Insert a grounded lead at ACC2, then a separate accent pattern. Move GRAIN slowly through its range.",
        "The switched normal follows ACC until insertion. GRAIN varies the continuous shift clock without reseeding.",
        "A jack transition could generate a false hit or the changing step rate could cause a persistent whistle.",
        "Test empty, grounded and +5 V ACC2 including a coincident TRIG. Compare shell and wire peak ratios at 6, 18 and 30 ksteps/s. Inspect the noise bus over 10 seconds.",
        "Empty and high match within 2%, grounded wire gain 0.55 ±0.03 of high, shell change <1%. No extra hit or narrow spur >15 dB above the local 200 Hz median."),
    "P135-Core": (
        "Pulse TRIG slowly. Raise BASE with RATIO halfway. Hear the first drop before moving EDGE across the pair.",
        "Two free phases share transposition. Each square has its own two-slope gate. EDGE acts after summing.",
        "One phase may drift independently or a running carrier may leak through closed gates.",
        "Measure both periods in service observation at three BASE positions and both ratio stops. Verify individual envelopes and capture idle OUT after ten slow time constants.",
        "Interval error <5 cents after calibration, early drops 8 and 12 ms within 5%, idle below 5 mV RMS into 100 kΩ."),
    "P135-A": (
        "Listen to PAIR through an external gate. Sweep RATIOCV with TRIG idle, then strike and compare EDGE on OUT.",
        "The pre-gate pair runs continuously. CV moves the upper frequency ratio while BASE transposes both.",
        "Modulation could saturate early or the raw tap might accidentally follow the gates.",
        "Set BASE 500 Hz and RATIO midpoint. Sweep ±5 V slowly. Compare PAIR amplitude and periods with and without TRIG while varying EDGE. Check coherent and opposite PAIR extrema before the limiter.",
        "Upper frequency 625…825 Hz within 1% and lower steady within 0.5%. Absolute interval error ≤0.002. PAIR bounded by 0.70 FS with no limiting. Gate-dependent PAIR level variation <0.5 dB, silent idle OUT below 5 mV RMS."),
    "P135-B": (
        "Hold DEC high. Use CHOKE between hits, then open ATT to stretch the first drop and repeat.",
        "CHOKE takes priority and clears both shaped carriers and the band-pass after a short ramp. It does not restart the phase clocks.",
        "A stale filter state could click on release or suppress the next valid strike.",
        "Assert CHOKE during the first 2 ms, during the tail and coincident with TRIG. Release under held TRIG. Re-arm and check both ATT limits against equal-phase trials.",
        "OUT below 5 mV RMS after 5 ms, no release strike. First rearmed hit within 1 dB of reference. First-drop constants 2/3 and 24/36 ms within 5%."),
}

# The logical drawing complements the package and connector graph.
ROUTES = {
    131: [("TRIG + ACC", "pulse and 4 ms timer"), ("BASE + PUNCH", "shunt duty"),
          ("pulse and 4 ms timer", "shunt duty"), ("shunt duty", "Bass T"),
          ("pulse and 4 ms timer", "Bass T"), ("Bass T", "inverter × TAIL"),
          ("inverter × TAIL", "Bass T"), ("Bass T", "ADC L"), ("ADC L", "mix"),
          ("pulse and 4 ms timer", "TONE low-pass"), ("TONE low-pass", "mix")],
    132: [("TRIG + ACC", "reset"), ("reset", "BEND × FALL"), ("BEND × FALL", "BASE + sweep"),
          ("BASE + sweep", "triangle VCO"), ("triangle VCO", "shaper"), ("shaper", "DEC body"),
          ("reset", "DEC body"), ("reset", "ATT pulse + filtered noise"), ("DEC body", "mix"),
          ("ATT pulse + filtered noise", "mix")],
    133: [("TRIG + ACC", "dual pulse"), ("dual pulse", "Low T"), ("dual pulse", "High T"),
          ("TUNE", "Low T"), ("TUNE", "High T"), ("Low T", "ADC L"), ("High T", "ADC R"),
          ("ADC L", "TONE skin"), ("ADC R", "TONE skin"), ("TONE skin", "mix"),
          ("TRIG + ACC", "SNAP × WIRE"), ("HP", "SNAP × WIRE"), ("SNAP × WIRE", "mix")],
    134: [("TRIG + ACC", "common reset"), ("common reset", "TUNE + BEND"),
          ("TUNE + BEND", "low phase"), ("TUNE + BEND", "upper phase"),
          ("low phase", "DEC shell"), ("upper phase", "DEC shell"), ("DEC shell", "mix"),
          ("shift noise", "LP long"), ("shift noise", "HP short"),
          ("common reset", "wire envelopes"), ("wire envelopes", "LP long"),
          ("wire envelopes", "HP short"), ("LP long", "TONE × SNAP"),
          ("HP short", "TONE × SNAP"), ("TONE × SNAP", "mix")],
    135: [("BASE", "lower square"), ("BASE", "RATIO product"), ("RATIO product", "upper square"),
          ("TRIG + ACC", "two DEC contours"), ("two DEC contours", "gate 1"), ("two DEC contours", "gate 2"),
          ("lower square", "gate 1"), ("upper square", "gate 2"), ("gate 1", "mix"), ("gate 2", "mix")],
}

EXTRA = {
    "P131-A": [("PITCH × SPAN", "BASE + PUNCH")],
    "P131-B": [("DAMP", "Bass T"), ("ADC L", "follower"), ("follower", "PWM to ENV")],
    "P132-A": [("DRIVE", "shaper"), ("DEC body", "DAC R to BODY")],
    "P132-B": [("BENDCV", "BEND × FALL"), ("ATT pulse + filtered noise", "DAC R to CLICK")],
    "P133-A": [("RATIO", "High T"), ("TONE skin", "DAC R to SKIN")],
    "P133-B": [("local noise", "DAC R to TN"), ("DAC R to TN", "NOISE switch"),
               ("NOISE switch", "aux ADC"), ("aux ADC", "HP")],
    "P134-A": [("SPLIT", "LP long"), ("SPLIT", "HP short"), ("TONE × SNAP", "DAC R to WIRE")],
    "P134-B": [("ACC normal or ACC2", "wire envelopes"), ("GRAIN", "shift noise")],
    "P135-A": [("RATIOCV", "RATIO product"), ("lower square", "raw pair"),
               ("upper square", "raw pair"), ("raw pair", "DAC R to PAIR")],
    "P135-B": [("CHOKE", "two DEC contours"), ("ATT", "two DEC contours"), ("CHOKE", "EDGE band-pass")],
}


def routes(key):
    n = int(key[1:4])
    result = ROUTES[n] + EXTRA.get(key, [])
    if n == 133 and key != "P133-B":
        result.append(("local noise", "HP"))
    if n == 135:
        result.extend([("mix", "EDGE band-pass"), ("EDGE band-pass", "DAC L to OUT")])
    else:
        result.append(("mix", "DAC L to OUT"))
    return result
