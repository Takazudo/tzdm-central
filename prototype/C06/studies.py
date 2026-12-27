"""Playing tests and operational contracts, independent of the population builder."""

CASES={
 'P026-Core':(
 'Hold ROOT at 110 Hz. Pull RATIOA up and RATIOB down, then move BLEND through centre. Listen for a repeating two-cycle accent. Select ALL to remove that alternation.',
 'An opposite-polarity tail at pin 6 can reset a voice twice.',
 'Probe ROOT wrap, two pin-6 excursions and both triangles over 1000 wraps at 28, 110 and 350 Hz. Change both ratios at the limits. Repeat with ALL.',
 'Exactly 500 positive reset events per slave in ALT and 1000 each in ALL. No restart on the tail.',
 'A reset interval','2 × 1000 / 110',2000/110,'ms','ALT, steady root'),
 'P026-A':(
 'Patch a gate across the third root wrap in ALT. Listen for A to drift through its turn while B keeps the fourth. Keep SKIP high to hear the following assignment return.',
 'A level gate can accidentally delete several turns or change parity.',
 'Scope six wraps starting at A. Assert SKIP before wrap 3 and keep high through 5. Repeat in ALL. Re-arm with a sampled low.',
 'A B silent B A B in ALT. In ALL omit only the third pair. Assert within ±5 µs of Beat separately and reject any double strike.',
 'A interval across skipped assignment','4 × 1000 / 110',4000/110,'ms','ALT with one skipped A'),
 'P026-B':(
 'Set both voices above ROOT, patch oppositely moving A-CV and B-CV and lift CROSS. Compare the sidebands of A and B separately before bringing PAIR up.',
 'Linear current reversal can stall one oscillator and conceal the sync pattern.',
 'Measure current at each linear leg from zero to full CROSS. Scope free sections between resets at opposing ratio extremes, then repeat in ALL.',
 'Both modulation currents below 25% of nominal bias, no reversal, each voice restarts only on its assigned edge.',
 'Peak linear fraction','100 × (11.3 / 6) / 1 MΩ ÷ (11.3 / 1.2 MΩ)',20,'percent','Ideal centred triangle at unity cell gain'),
 'P027-Core':(
 'Hold BASE near 55 Hz, open LENGTH and sweep VOWEL. Raise ATTACK until the sharp beginning becomes a rounded vowel.',
 'Resetting a nonzero carrier before the gain closes may make an audible tick.',
 'Record 64 BASE cycles, BURST and Shape at 55 Hz. Sweep VOWEL over one octave with LENGTH at half, ATTACK low. Repeat with maximum length and pitch.',
 'One window per 18.18 ms at 55 Hz, dominant packet energy moves upward, no residual above 50 mV at the end of clear.',
 'Half length threshold','(2.5/51 + 5/499)/(1/51 + 1/200 + 1/499 + 1/100)',(2.5/51+5/499)/(1/51+1/200+1/499+1/100),'V','L-CV grounded, resistances in kΩ'),
 'P027-A':(
 'Set a sharp 55 Hz pulse train. Insert a sustained external voice into INSERT, then stretch LENGTH and move VOWEL. The internal pitch should now be inaudible.',
 'An interrupted normal can leave the original carrier audible or load the external source.',
 'Compare empty jack, grounded plug and a ±4 V sine at 1 kHz. Use ATTACK low and a long window, sample settled mid-packet into 100 kΩ. Move VOWEL through both ends and record internal carrier, BASE and BURST for 64 cycles.',
 'Grounded plug gives less than 20 mV peak after settling. With INSERT driven, expect inverted BURST, signed gain about −0.903 V/V. Require magnitude within 10% of 0.903 and BASE shift under 1%.',
 'Loaded normal transfer','1000 / (1000 + 1.5)',1000/1001.5,'V/V','1 MΩ tip shunt, 1.5 kΩ isolator'),
 'P027-B':(
 'Hold a 55 Hz BASE. Select ODD with a long vowel and compare the gaps against the unbroken BASE. Return to ALL without changing tuning.',
 'A suppressed window may reopen during the clear transition.',
 'In ODD, release RUN with raw timing high and low. Include a rise during reset and release late in the high half. Probe Phase, Clear, Shape and BASE for 32 accepted cycles, then reset and repeat. Return to ALL, then switch near a wrap with ATTACK low.',
 'No clear or launch on release. Launch on the first fresh wrap after ready and low, then every second wrap for 16 launches, followed by one per cycle in ALL. Even-cycle residual below 50 mV after clear. No extra edge at the lever.',
 'Odd repeat period','2000 / 55',2000/55,'ms','Continuous divider phase'),
 'P028-Core':(
 'Lift only H4. Listen to DRAW against RAMP as you lower the filter bandwidth with EDGE. Restore the bright end to see where the terrace begins.',
 'A binary carry can momentarily read the wrong height.',
 'Set H4 high and all others low. Probe the scanner common and RAMP at 55 and 350 Hz. Walk the high sample over all six positions. Sweep EDGE separately.',
 'At 350 Hz only slot four exceeds half scale for H4, within 5% of an ideal slot. No other excursion above half scale lasting 2 µs.',
 'Fourth terrace onset','1000 × 3 / (6 × 350)',500/350,'ms','Saw wrap is time zero'),
 'P028-A':(
 'Raise H4, select BACK and listen for two crests between RAMP wraps. Play the other heights as symmetric pairs in time, then return to FWD.',
 'Unequal triangle and saw spans can hide the outer sample.',
 'At 350 Hz record 60 forward and mirrored cycles, checking H4 alone, then H1 and H6 separately. Trigger a RESET partway through a mirrored descent.',
 'Two H4 visits per unbroken triangle, one per forward saw, every height reachable. No mode change at a reset.',
 'Interior mirrored dwell','1e6 / (12 × 350)',1e6/(12*350),'µs','Equal triangle slopes. End visits join at turns'),
 'P028-B':(
 'Draw six unequal heights. Centre MARK in sector four, patch a slow 0–5 V sweep to WRITE and leave H4 still. Listen for a single moving terrace.',
 'Two settling binary codes can falsely agree during a carry.',
 'Probe the replacement switch before DC removal. Scan all six sector centres at 350 Hz, then hover at a MARK boundary. Set MARK to sector 4 and all six faders to 2.5 V. Compare WRITE empty, grounded and driven to 2.5 V.',
 'Only the selected interior changes by more than 50 mV outside an 8 µs edge allowance. Empty and grounded both give a periodic dip at slot 4. Matching WRITE restores a constant stream within 50 mV. Record chatter width.',
 'Half sector margin','5000 / (2 × 6)',5000/12,'mV','Ideal centred MARK wiper'),
 'P029-Core':(
 'Send a steady 110 Hz sine into AUDIO. Start near centre with full RANGE. Change X3 while extending GLIDE, then step the input to 165 Hz.',
 'Extra rising edges can lock to a partial. The slow filter may hunt.',
 'Log comparator edges, ERROR and TRACK. Repeat 110 to 165 Hz in both settings, then add a second harmonic and remove AUDIO at zero and full RANGE. Sweep GLIDE and G-CV across both thresholds.',
 'Reach 220/330 Hz then 330/495 Hz within 1% in 2 s on clean notes. Log overshoot and first failed amplitude ratio. With continuing feedback in silence ERROR heads positive toward +2.5 V. Check free tuning at zero RANGE and reacquisition at full RANGE.',
 'Fastest target','3 × 165',495,'Hz','One clean rising edge per input period'),
 'P029-A':(
 'Lock to the third harmonic of 110 Hz, raise HOLD before a rest and remove AUDIO. Restore the source before releasing HOLD. Follow ERROR while the tuning is frozen.',
 'The filter can wind down behind the open switch. Leakage moves TRACK during the rest.',
 'Capture 330 Hz at full RANGE. Measure Store, pin 9, TRACK and ERROR over 250 ms silence at room temperature and warm. Repeat with HOLD low and high at each RANGE stop, then move RANGE under HOLD. Release with a 165 Hz note present.',
 'Held drift below 5 mV and pitch change below 1%. With feedback continuing ERROR tends to +2.5 V even under HOLD. Released, zero RANGE follows CENTER, full RANGE follows the filter. Reacquire 495 Hz at full RANGE within 2 s. Reject an uncontrolled rail hit.',
 'Leakage ceiling','95 nF × 5 mV / 0.25 s',1.9,'nA','Minimum capacitance, negligible charge step'),
 'P029-B':(
 'Lock to 220 Hz and move BLEND fully wet. Raise FOLD to hear the corners turn back. Compare the unaffected TRACK separately.',
 'A clipped square alone changes level and has no fold. The integrated slope must cross both knees.',
 'After 1 s at each of 110, 220, 330 and 495 Hz probe TrackLogic, Slope, Limited, Bent, MIX and TRACK. Sweep 4.75…5.25 V, log actual swing and duty. Separately inspect startup and recovery from stalled tracking. Sweep FOLD with fixed input and then change X3.',
 'After settling cross both ±0.65 V trial knees each cycle, negative central and positive outer transfer slopes. TRACK period changes under 1% during the FOLD sweep at fixed ratio.',
 'Settled Slope peak','25 × 0.1/(0.1−0.0100022) × [tanh(1/(1980 × 0.0100022)) − tanh(1/198)]',1.261159,'V','495 Hz, 50% duty, 5 V swing. Only the Slope branch blocks the TRACK mean'),
 'P030-Core':(
 'Tune ONE, TWO and THREE slightly apart. Engage LOOP, advance PULL until the beating narrows and nudge B while holding C still. Drop PULL.',
 'An injection current larger than the restoring current can stall a ramp.',
 'Record the three rates and phase slips for 10 s at zero and rising PULL with free rates within 1%. Nudge B, then release PULL.',
 'Find a region with no phase slip for 5 s. No stalled slope. Return within 1% of the individual free rates within three cycles after release.',
 'Loaded centre frequency','62 µA / (2 × 2.245618 V × 100 nF)',138.04666,'Hz','Nominal steering with loaded collector high 4.691 V and low 0.2 V'),
 'P030-A':(
 'Patch a near-unison outside triangle into BREAK. Alternate LINE and LOOP. In LOOP pull A towards the outside signal and listen for B and C to follow.',
 'An overlarge external signal can dominate the weakest A bias.',
 'Measure A slope with ±5 V BREAK, A at minimum, negative A-CV, maximum TUG and PULL. Compare grounded plug, unplugged and LINE.',
 'Require at least 20% restoring current reserve at both reversals. Degraded rail stress misses this target. Grounded plug suppresses C return and LINE rejects the external drive. Reconnecting C recovers the original pulling direction.',
 'Degraded rail reserve','100 × [1 − (5 × 1.43 × 1.04 / 209.88) / (0.95 × 8.195 / 202)]',8.072144,'percent','Illustrative ±10 V stress fails 20% target, unqualified. kΩ, minimum isolation and input'),
 'P030-B':(
 'Patch each individual voice. Switch the middle path to NEG with LOOP active and compare the B–C phase against POS. Keep C unchanged.',
 'Both switch channels can overlap or an unintended second polarity can change.',
 'At equal free rates inspect all three injected currents, then switch under detuning. Log phase difference and release PULL.',
 'At identical source voltages only B to C changes sign. Record phase slip or anti-phase capture, reject any latched DC after switching.',
 'Overlap current ceiling','2 × 1.5 V / (2 × 9.9 kΩ)',3/19.8,'mA','Opposite sources, two minimum isolators, zero switch resistance')
}

STATES={
 26:('Beat follows the first fresh saw wrap after arming and each wrap thereafter. Delayed trigger about 10 µs later, reset strobe about 26 µs.',
     'RUN low clears parity, mode and Armed. Require a low after Ready before accepting a rise. A held high cannot launch. First accepted Beat selects A in ALT.',
     'Apply the sampled mode to the current assignment. Continue parity even in ALL.',
     'Out-of-range summed pitch can lose calibration or saturate the exponential core.',
     'The unselected oscillator plays freely. The dry outputs ignore BLEND.'),
 27:('Every accepted BASE wrap starts clear after a short delay. Discharge for about 0.7 ms then compare age continuously.',
     'RUN low clears Armed, Seen and any divider. Require low after Ready and a fresh wrap. Inhibit playback until the first Clear ends. A high across release never counts.',
     'A new wrap truncates an unfinished window. CV and panel commands add continuously.',
     'Threshold below residual age suppresses the packet. Excess length can fill the period.',
     'Close to about 2.5 V loss bias. BASE and internal carrier continue.'),
 28:('Six forward intervals per cycle, address changes asynchronously. RESET ignores another rise during the 26 µs one-shot.',
     'RUN low disarms RESET. Require low after Ready and a fresh rise. Holding RESET high across startup neither triggers nor stops playback.',
     'Read live heights even during RESET. Discard the partial slot during restart.',
     'Reject overrange at the scanner. DRAW can move by a full height on a large step.',
     'RAMP runs continuously. Only equal effective heights after any replacement give a constant stream and settled DC silence on DRAW.'),
 29:('AUDIO and divided positive edges command the three-state filter. Compare over 55…165 Hz first.',
     'STOP inhibits VCO, presets the filter near middle and clears divider 00. First clock goes to 01.',
     'X3 changes the successor of 01. State 10 or 11 always returns to 00. Summed GLIDE and G-CV select three filter regions. Chatter and capture are unqualified.',
     'Loop authority saturates at the selected range. Excess dry level can overload the blend.',
     'Without AUDIO edges and with feedback still running, comparator II pulls LoopReturn down and ERROR toward +2.5 V. At full RANGE with live tuning, tracking can stop.'),
 30:('Continuous current reversal at both thresholds. Allow lever filters 50 ms before judging phase.',
     'No clock or digital state. Even at exact equilibrium the comparator offset should initiate motion. Check cold starts.',
     'Combine bias and injection algebraically. LINE disconnects only the return. TUG acts on all gains.',
     'Overdrive can reverse net current. Do not infer capture from a stationary DC level.',
     'Individual outputs continue with no return. COLOR does not enter any feedback path.')
}

DELTA={
 'P026-A':'Sample SKIP on Beat. Inhibit a low-to-high sample once, including both destinations in ALL. A sampled low re-arms it. A high at start cancels A.',
 'P026-B':'Cross-feed centred triangles even in ALL. Turn CROSS down to recover nearly free slopes. BLEND never controls FM depth.',
 'P027-A':'A plug opens CarrierTN. A plugged zero is silence. The unused carrier still syncs. Allow a switching click.',
 'P027-B':'Phase starts low, toggles high on the first qualified Clear and keeps toggling regardless of Thin. In ODD play when Phase is high. An omitted packet still clears age and syncs the carrier.',
 'P028-A':'BACK selects the triangle. A change mid-cycle may skip a height. Neither mode changes RAMP.',
 'P028-B':'A comparison match overrides the local height. Empty WRITE replaces it with zero, so even six equal nonzero settings give a periodic dip. MARK is continuous. About 50 mV of positive feedback steadies each sector boundary.',
 'P029-A':'STOP overrides HOLD for initialization. High HOLD freezes only pin 9 after acquisition. ERROR continues to show the live filter. Release can jump.',
 'P029-B':'AC couple only the Slope input. Add the bent-minus-clean difference in proportion to cell gain. At zero FOLD the wet source is effectively the clean square. TRACK is upstream.',
 'P030-A':'BREAK breaks the last normal even at zero volts. LOOP selects the replacement. LINE wins over an inserted source.',
 'P030-B':'SPLIT acts in either chain state. Ground reference and the two other currents retain polarity. Allow a transient during reversal.'
}
