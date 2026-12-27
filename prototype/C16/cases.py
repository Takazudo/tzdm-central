"""Each witness specifies one patch and one observable rejection, with its feature isolated."""
CASES={
"P076-Core":(
"Hold GATE for half a second with LIFT on. Listen for a dry heel followed by a higher, softer answer at release.",
"Fall samples elapsed time once. With LIFT off at entry there is no answer.",
"Residual charge from a long hold could flatten the next short interval.",
"Alternate 20, 100, 500 and 1000 ms gates, then 1.5 s. Set SPAN full and CLICK low. Repeat with LIFT off.",
"One UP per enabled release, none disabled. Require increasing reply frequency through 500 ms, under 5% difference between 1.2 and 1.5 s and a smaller reply peak."),
"P076-A":(
"Raise GATE for 100 ms, then send TOE at 800 ms. The second pitch should describe the wait since the first edge.",
"TOE substitutes for falling GATE. It needs a fresh rise to arm. Later TOE events do nothing until rearmed.",
"A short gate may accidentally stop timing or produce two secondary hits.",
"With LIFT on, keep the 100 ms gate fixed and move TOE to 50, 200 and 800 ms. Repeat TOE 30 ms later. Try TOE before GATE.",
"One UP at the first eligible TOE only, no UP at gate release or while disarmed. Reply frequency rises across all three timings."),
"P076-B":(
"Play a 350 ms note with FALL high. Raise DAMP during the answer and listen to its remaining ring shorten.",
"DAMP subtracts from the loss control only in secondary mode. A new heel isolates it immediately.",
"A brake applied to the common integrators may shorten the heel as well.",
"Record equal gates with DAMP at both ends and a third run moving it 12 ms after UP. Estimate the slope from successive peaks.",
"At full FALL the answer time constant decreases by at least 20% with full DAMP. Heel peak and decay stay within 5%, UP count unchanged."),
"P077-Core":(
"Loop HIT, monitor SHELL separately, and ease WIRE upward until only the strongest crests open the snare.",
"The detector listens only to the buffered shell. SNAP changes the noise opening, never the threshold.",
"Too much positive feedback latches the detector and suppresses later wire bursts.",
"Hold BEND flat, SNAP and RING high. Sweep WIRE in ten steps and count burst strobes over 100 identical isolated hits.",
"Median count never increases and falls at least once. Shell decay varies less than 5%. Require above low again after silence."),
"P077-A":(
"Send a recorded drum into SKIN while the internal shell keeps its own beat. Let the outside accents shake only the wires.",
"The shell reaches TN through 1.5 kΩ. Plug insertion breaks it. A grounded plug must suppress all shell-driven wire events.",
"Normal bleed can make SKIN behave like an unintended mixer.",
"Compare open, grounded and 2 V decaying SKIN with HIT running at another rate. Then remove HIT.",
"After settling, no bursts on grounded SKIN. Only outside crests above threshold open the wires when patched. SHELL continues unchanged until HIT stops."),
"P077-B":(
"With the wires barely responding, raise RASP. A longer wash should survive the brief snap without extending the shell.",
"RASP returns a second envelope and VCA to the final summer. Its level knob follows the cell.",
"The slow contour could bleed into the fast path at zero RASP.",
"Adjust WIRE for a single crest, log both envelope nodes and compare at 0 and 100% RASP after 30 ms.",
"Slow node retains over 60% and fast node under 2% of initial voltage at 30 ms. No audible long branch at zero, verify below −40 dB relative to full."),
"P078-Core":(
"Strike once at minimum LOAD, then repeat with eight grains. Move EMPTY up as the second handful spills.",
"LOAD is latched on entry. EMPTY affects each next energy update. SHAKE can advance existing events only.",
"Timer collisions could serialize voices, steal energy or keep a grain alive indefinitely.",
"Compare slot traces for one and eight, arrange all eight due in one frame, then sweep SHAKE after the deadline.",
"Service every due slot in that frame, keep the sum within the digital limit, and produce no new event at or after 2 s. Require silence after filter settling."),
"P078-A":(
"Play two equal handfuls at mid EMPTY. Flip CUP before the second and count how long faint collisions continue.",
"CUP restores one quarter of energy lost on the current collision. The ceiling uses time since HIT, independent of the return.",
"Repeated refunds could bypass the hard deadline.",
"Log the first three updates of grain zero dry and wet, then keep CUP high and SHAKE moving through 2.2 s.",
"Third energy near 0.64 dry and 0.7225 wet within 0.002, never rising. No event at 2 s or later without a new hit."),
"P078-B":(
"Feed a rising envelope to SIZE at fixed SHAKE and LOAD. Listen for longer clicks over the same rhythm.",
"SIZE adds to GRAIN only when rendering a new click. It never enters the interval or energy recurrences.",
"Long impulses might move future deadlines or obscure TICK.",
"Repeat the same seed with GRAIN at one quarter and SIZE at 0 then 2.5 V, first one grain then eight.",
"20 then 44 samples for isolated clicks within one sample. Identical event timestamps and TICK traces, including overlaps."),
"P079-Core":(
"Set GAP almost closed. Move PLACE toward the centre and monitor LATE beside PAIR as the second hit grows lower.",
"Rim fires first. Moving inward raises low gain and attenuates the short woody component of the delayed stroke.",
"Closely spaced opposite phases may leave a hole in the attack.",
"At full WOOD repeat HIT across PLACE in 10% increments, with GAP at both ends. Compare PAIR to the isolated edge contribution.",
"Latency decreases monotonically and stays positive. Within 5 ms require at least half the isolated edge peak and one delayed event."),
"P079-A":(
"Set PLACE inward and separate the strokes. Select DEEP and listen for body first and edge alone on LATE.",
"Capture SWAP on HIT. Reverse both the excitation order and the monitored voice, preserving chronological LATE.",
"Switching the excitation alone would leave the early voice on the late jack.",
"At PLACE 4 V and GAP 1 V, reverse SWAP between notes, then during a note. Identify the first peak by its spectrum.",
"First mode reverses, LATE follows the second within 0.2 ms of its excitation and a mid-pair switch affects only the next pair."),
"P079-B":(
"Patch a sustained tone to RETURN. Move PLACE inward until a short slice of that tone just follows the edge.",
"Empty RETURN selects the full internal decay. A plug replaces it with a softened seven millisecond external slice. TUNE and WOOD then lose influence.",
"External DC or a switching click may mask the intended slice.",
"Mute for insertion and allow 100 ms. Compare empty LATE to Core at full TAIL and TUNE through 27 ms. Try ground, 1 V DC and a 1 V peak 1 kHz tone at four phases. Scope both sides of closure while sweeping WOOD and TUNE.",
"Empty decay matches Core within 5% with no step at 7 ms. Ground silences the knock. Require one 5…9 ms command, <10 mV step in 1 µs on DC at closure and tone below −40 dB after 1 ms."),
"P080-Core":(
"Set ONE and THREE high and mute the others. Listen to BURST before bringing up the room decay in CLAP.",
"Restart discards old contours. The diffuse gate occurs one spacing after FOUR even if FOUR is silent.",
"Retriggering a decoded count could lose tap one or replay the tail.",
"Trigger every 300 ms then add a hit between taps two and three. Compare individual contours, BURST and CLAP. Assert CUT during the last run.",
"Two high early contours per uninterrupted burst. Restart at ONE without an old THREE. CUT suppresses all five within 2 ms and release alone is quiet."),
"P080-A":(
"Feed FLAM from a slow envelope. Hold GAP halfway and let the four strokes bunch together.",
"Positive FLAM increases clock charging current continuously. It also compresses the wait before the room starts.",
"The first interval omits the discharge dwell and may collapse near the lower limit.",
"Measure successive tap starts at 0, 2.5 and 5 V FLAM, then sweep GAP to minimum. Repeat with two muted taps.",
"All three spacings and the room delay shrink at mid GAP. At the shortest setting require ordered distinct strobes without overlap or extra attacks."),
"P080-B":(
"Listen in stereo. Set equal tap heights and raise PAN until the elbows of the rhythm alternate across the speakers.",
"ONE and THREE go left, TWO and FOUR right. PAN attenuates the opposite feeds. Both sides share the same tail and BURST stays mono.",
"Shared noise and the centred tail may conceal an incorrect side assignment.",
"Solo each fader with TAIL low. Compare early L and R energy, then the isolated room response, at both PAN endpoints.",
"Within 2 dB between sides at zero PAN, at least 30 dB separation in the correct order at full PAN, room difference below 2 dB. BURST level stays within 1 dB.")
}
