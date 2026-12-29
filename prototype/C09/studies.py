"""Performance contracts, independent rejection criteria and limiting calculations."""

PATH = {
41: ("Choose which source occupies each part of a cycle",
    "Lift the crossing detector above ground. Store the old ramp, compare the next ramp to its scaled copy and slew a complementary gain command. An independent ramp deadline switches JOIN to buffered A on loss.",
    "LM393B → READ → TMUX sample → ZERO → ramp comparator → AD633 error integrator → paired 2164 servos → VALID selector → JOIN",
    "Allow two complete arrivals after reset. READ ≈26 µs, ZERO ≈70 µs. Use 80…250 Hz with single clean crossings. Ignore transitions in the strobes.",
    "STOP discharges ramp and memory. Allow the 100 ms nominal POR and discard the first interval. Before VALID the insert is shut.",
    "Source motion continues through both strobes. WIDTH plus W-CV is live, so fast modulation can split a window. SHIFT moves the trigger independently.",
    "Overwidth can span the entire period. FRESH falls near 7.89 V ramp, before saturation. LOST clears VALID and ARMED. The first returning READ skips acquisition, ZERO clears LOST, the second arrival arms and the third edits.",
    "Zero width inhibits the window apart from comparator and product errors. With no arrivals the independent bypass returns A within the proposed 19 ms limit, even if the threshold remains high."),
42: ("Resolve upward and downward shifts",
    "Delay the audio branches unequally. Multiply the leading branch by cosine and the lagging branch by sine. Subtract for UP and add for DOWN.",
    "Four first-order all-pass cells → two AD633 products with OTA quadrature → sum and difference → two-ended BLEND",
    "Continuous analog multiplication. Allow 1 s for carrier buildup. Check 350…2500 Hz input before extrapolating to a wider spectrum.",
    "Both 100 nF oscillator states start near ground. Noise and offsets start regeneration. Reject startup into a static or clipped state.",
    "RANGE and RATE add continuously with the scaled R-CV. Moving BLEND does not change the two dedicated outputs.",
    "An excessive carrier drives the products beyond the cancellation budget. Reduce both sources and check residual sidebands again.",
    "With IN silent, only offsets and carrier breakthrough should remain. A centre blend cancels the quadrature term."),
43: ("Interfere dry sound with selected phase copies",
    "Integrate the sum of the input and the negative low-pass result. Recover minus input minus twice that result, then take each even stage through its own buffer.",
    "Six 2164 integrators and subtractors → three tap buffers → independent audio faders → attenuated wet and dry sums",
    "Continuous sweep. Each pole settles to 1% in about 4.6/(2πf). Allow at least 50 ms after a corner step before evaluating cancellations.",
    "Six local feedback paths establish the capacitor states. Start with taps down, settle at mid sweep and then raise one at a time.",
    "F-CV changes every pair, SPREAD offsets the second and third pair. DRY never enters WET.",
    "A large sweep or coherent transient can overload a subtractor. Reduce signal and sweep range, then check unity through each tap.",
    "Closed returns remove that tap from both sums without breaking the phase chain. DRY alone remains available on MIX."),
44: ("Transfer four contours onto an independent carrier",
    "Separate voice and carrier with corresponding filters. Detect positive peaks, smooth each, scale with the fader, map to a destination and servo its gain.",
    "Two four-band filter banks → four precision rectifiers with level-shifted comparison and attack/release stores → faders → adjacent switch matrix → four linear 2164 pairs",
    "Nominal clock about 13 kHz. Charge only above the stored voltage. Discharge continuously through the selected resistance.",
    "STOP isolates eight sense inputs, inhibits all attack switches and discharges the live envelopes. Require at least 15 ms of STOP after valid rails. Lower faders until references settle.",
    "A positive band exceeding its buffered live store by about 0.15 V enables charge as decay continues. Negative and zero crossings leave the decay path alone. SHIFT moves all destinations together and drops any contour that falls outside the bank.",
    "Overlapping bands can add in phase. Reduce CARR first. A silent voice should release all channels.",
    "Closed faders suppress their contour. Silence on CARR still permits a positive ENV."),
45: ("Extract edges the tracking capacitor cannot follow",
    "Select bias from the sign of target minus tracking result. Compare target to MOVE ahead of the stability resistor and steer one current-limited OTA.",
    "GAIN → steering amplifier → LM13700 and 100 nF store → ROUND. Target minus ROUND → EDGES → RASP → MIX",
    "Continuous response. A current-limited segment ends with a 220 µs nominal tracking tail. Use plateaux longer than the step time plus five tails.",
    "Start at zero GAIN and allow the steering loop to centre. No stored digital mode. An initial charge can produce a transient.",
    "U-CV and D-CV add independently to their tracks. Positive error selects UP, otherwise DOWN. Tiny errors may commute the bias near equality.",
    "A fast reversal can arrive before tracking completes. Reduce frequency to recover the plateau. Limit the target to ±3 V.",
    "At rest EDGES tends toward zero. Lowering RASP leaves the attenuated tracking path on MIX."),
}

# Playing event, variant state, principal uncertainty, proposed stimulus, rejection boundary.
CASES = {
"P041-Core": ("Patch a sustained tone to A and a quieter second voice to B. Move WIDTH with SOFT low, then round the join.",
    "A supplies timing and the surviving dry interval. A new rising crossing replaces the old timing estimate.",
    "Several zero crossings in one period fracture the edit.",
    "Drive A with a 3 V peak 100 Hz sine, B with 1 V DC, LEVEL full, SHIFT centred and WIDTH at one quarter. Double frequency and wait three periods.",
    "One EDGE per period. Window high for 2.5 ±0.35 ms then 1.25 ±0.25 ms at minimum SOFT."),
"P041-A": ("Let a third pulse train on TRIG cut a held A tone into a DC-marked B insert.",
    "An empty TRIG follows A. A plug carrying zero prevents arrivals even while A sounds.",
    "Contact interruption can make an extra crossing or leave a stale long period.",
    "With A at 200 Hz and B at 1 V, apply 100 Hz to TRIG, then ground TRIG and finally unplug it.",
    "At quarter width require 100 inserts/s of 2.5 ±0.35 ms, none after grounding and settling, then 200/s after unplugging."),
"P041-B": ("Pan JOIN and SWAP apart and move the seam across a pair of sustained sounds.",
    "SWAP restores A plus the level-scaled B less the selected JOIN, including bypass. No independent second window can drift.",
    "Unequal output phase spoils the reconstruction around a soft edge.",
    "Drive A at 100 Hz and B at 310 Hz, 2 V peak each. Sum both loaded outputs while changing SOFT with WIDTH halfway.",
    "After accounting for 100/101.5 output attenuation require sum error under 0.15 V peak against A + LEVEL × B and one EDGE per cycle."),
"P042-Core": ("Monitor UP and DOWN separately. Turn RATE toward a 100 Hz offset and bring BLEND to centre.",
    "Both internal phases stay live. Centring the two outputs leaves just the in-phase ring product.",
    "Quadrature and oscillator amplitude errors leak the rejected image.",
    "Set 1 kHz IN, 100 Hz measured carrier and DEPTH down. Sweep IN from 350 to 2500 Hz and record both images.",
    "UP peaks at 1100 Hz, DOWN at 900 Hz within 3 Hz. Reject under 15 dB opposite-image suppression at 1 kHz or under 10 dB over the sweep."),
"P042-A": ("Tune two external phases together, patch I then Q and listen to the direction reverse when Q changes sign.",
    "Each jack independently replaces its normal. One plug leaves hybrid phases of unknown coherence. Both plugs bypass the internal carrier audibly.",
    "Swapped leads or phase drift exchange the image labels.",
    "Use 3 V cosine and lagging sine at 100 Hz with 1 kHz input. Invert Q then remove both plugs.",
    "Require 1100 and 900 Hz with ≥18 dB image rejection before inversion. Dominant outputs exchange on inversion. Internal pair resumes when unplugged."),
"P042-B": ("Raise LOOP on a 1 kHz note and listen above the first upward sideband.",
    "UP returns before the all-pass pair through a fader and a fixed 10/51 path. LOOP at zero opens the return.",
    "Carrier harmonics can masquerade as rising repeats or sustain a parasitic oscillation.",
    "Set a 100 Hz carrier, increase LOOP fully and compare the 1200 Hz bin to LOOP closed. Disconnect IN.",
    "Second rung should rise and remain 15…35 dB below the first at full return. No growing tone after disconnect over 10 s."),
"P043-Core": ("Bring TAP4 alone into WET, then pair DRY with TAP2 on MIX to sweep a cancellation.",
    "The three tap contributions remain in phase order. Matched DRY and TAP2 cancel at the first common corner.",
    "Integrator excess phase makes the later all-pass copies change amplitude.",
    "With SPREAD zero sweep a 3 V tone over 100 Hz…4 kHz. Check TAP4 alone, then set equal DRY and TAP2 and move SWEEP.",
    "WET stays within 1.5 dB of 0.65 V peak. Require a ≥15 dB moving notch near 1.1 kHz at half SWEEP."),
"P043-A": ("Set equal DRY and TAP2 and throw FLIP during a held note.",
    "NORM passes all three. FLIP reverses TAP2 and TAP6 while TAP4 keeps its sign.",
    "Temporary simultaneous connections during polarity change can overload a buffer.",
    "Find the DRY plus TAP2 null with SPREAD at zero. Change mode and check each wet return separately.",
    "The old null fills by ≥12 dB. TAP4 changes less than 0.5 dB. No persistent oscillation after 50 ms."),
"P043-B": ("Hold IN at 600 Hz, feed SPLIT at 1.5 kHz and move between TAP2 and TAP6.",
    "Open SPLIT passes stage 3. Insertion leaves 1…3 running and gives stages 4…6 a separate source.",
    "An imperfect switched contact leaks the first source into the second group.",
    "Record TAP2, TAP4 and TAP6 individually before insertion, with both tones present and after removal.",
    "While inserted the unwanted tone is at least 35 dB down in each tap. Removing SPLIT returns 600 Hz to all taps."),
"P044-Core": ("Patch speech and sustained noise. Lower LOWMID as HIMID comes up, then move SHIFT one band.",
    "SHIFT has a central direct zone. Clockwise sends contour n to carrier n+1. Counterclockwise selects n−1.",
    "Loaded middle filters may overlap enough to erase the intended articulation.",
    "Use 65, 340, 1550 and 8000 Hz bursts in sequence against noise, check the four individual faders and ENV, then change DECAY.",
    "At each centre the expected contour must lead its strongest neighbour by ≥2 dB. Require the isolated ENV tail to lengthen at least 5×."),
"P044-A": ("Open BASS and listen for high noise shaped by a low burst when FLIP is thrown.",
    "NORM uses direct order. FLIP sends 1→4, 2→3, 3→2 and 4→1 before the adjacent shift. ENV remains in source order.",
    "Direction changes can momentarily join two charged outputs.",
    "Hold SHIFT centred and compare the carrier spectrum with each source fader isolated for both switch positions.",
    "Require every destination to exchange with its mirror and ENV change below 5% after settling."),
"P044-B": ("Catch a vowel with HOLD, remove VOICE and carve the captured spectrum with the faders.",
    "STOP clears memory. Low tracks live followers, high opens all four switches. Live followers keep running. Starting high retains zero until release.",
    "Leakage and charge injection disturb weak consonants first.",
    "Capture each steady band, remove the source and compare held values for 1 s at room and warm temperatures. Release into silence.",
    "Each store must drift under 50 mV in 1 s and rejoin live within 2 ms of release. Repeat at power-up with HOLD already high."),
"P045-Core": ("Slow UP, keep DOWN fast and add back only a little RASP on a square wave.",
    "The direct residual stays accessible even when its mix fader is closed.",
    "Loop ringing can make a frequency-dependent slope appear constant on a single trace.",
    "Use 5 V steps at 20 and 80 Hz, GAIN full. Measure the first 60% of each edge and the last millisecond of each plateau.",
    "Slopes at each setting agree within 10% across rates. EDGES falls below 50 mV on a long plateau."),
"P045-A": ("Lock the two ramps to UP. Use DOWN to cut the rasp tail without changing the main rise.",
    "FREE keeps both rates. LOCK sends UP to both and passes EDGES to RASP only outside the DOWN window. EDGES itself remains uncut.",
    "Near the threshold the window can chatter and add clicks.",
    "With LOCK set and UP full, alternate ±2.5 V. Sweep DOWN while watching RASP feed and both slopes.",
    "Slopes agree in magnitude within 10%. At full DOWN expect release around 0.60 ±0.12 V absolute error with no sustained chatter."),
"P045-B": ("Clock a second voice from SIGN while listening to the blunted rise.",
    "SIGN senses near-maximum positive drive. A downward step and a settled plateau both leave it low.",
    "Offsets can produce a false gate near tracking equilibrium.",
    "Compare positive and negative 5 V steps. Follow with a 0.1 V/ms triangle and then ground IN.",
    "One pulse above 4 V on each hard rise. Below 0.8 V on falls, slow tracking and after 5 ms at rest.")
}


def path_view(key):
    """Signal order within the engine and the front loops on either side."""
    family,variant = key.split("-")
    a,b = variant=="A",variant=="B"
    if family=="P041":
        lines = [
            ("TRIG (TN ← A)" if a else "A")+" + SHIFT → crossing → READ → EDGE",
            "READ → store ramp → ZERO → restart ramp",
            "period × (WIDTH + W-CV) → threshold vs half ramp → WINDOW",
            "WINDOW − wet → product with reversed SOFT → integrator → wet",
            "A × (1 − wet) + LEVEL(B) × wet → edited",
            "half ramp > deadline → LOST → clear VALID → select A instead of edited → JOIN",
        ]
        if b:
            lines.append("A + LEVEL(B) − JOIN → SWAP")
    elif family=="P042":
        lines = [
            "RATE + RANGE + DEPTH(R-CV) → common OTA bias → cosine, sine",
            ("I (TN ← cosine), Q (TN ← sine)" if a else "cosine, sine")+" → product carriers",
            ("IN + 10/51 × LOOP(UP)" if b else "IN")+" → C1 → C2 × first carrier → real",
            "same source → S1 → S2 × second carrier → imag",
            "real − imag → UP     real + imag → DOWN",
            "DOWN ↔ BLEND ↔ UP → wiper → BOTH",
        ]
    elif family=="P043":
        lines = [
            "SWEEP + F-CV → common pole control → SPREAD offsets for pairs 2, 3",
            "IN → stages 1, 2 → stage 3 → "+("SPLIT (TN ← stage 3) → " if b else "")+"stage 4 → stages 5, 6",
            "2, 4, 6 → buffers → "+("FLIP signs (− + − or + + +) → " if a else "")+"TAP2, TAP4, TAP6",
            "numbered returns → wet sum → WET",
            "IN → DRY → scaled dry + wet sum → MIX",
        ]
    elif family=="P044":
        lines = [
            "ATTACK, DECAY vs CLOCK ramp → fast charge and discharge duty",
            "VOICE → four filters → four peak detectors → gated charge → four RC followers",
            "band vs live store → isolated, lifted comparison → RUN-qualified charge gate",
            "STOP → isolate comparator paths and discharge all four live stores",
            ("HOLD → four track switches and stores → " if b else "live followers → ")+"BASS, LOWMID, HIMID, AIR",
            "scaled envelopes → 0.22 × sum → ENV",
            "scaled envelopes → "+("FLIP order → " if a else "")+"SHIFT destination → four servo commands",
            "CARR → four filters → four controlled gains → sum → OUT",
        ]
    else:
        lines = [
            "IN → GAIN → target − MOVE → steer → current → lead resistor → state → ROUND",
            "UP + U-CV, DOWN + D-CV → "+("LOCK and " if a else "")+"polarity select → OTA bias",
            "target − ROUND → EDGES → "+("LOCK window from DOWN → " if a else "")+"RASP",
            "ROUND + RASP → 0.51 × sum → MIX",
        ]
        if b:
            lines.append("steer above positive limit threshold → SIGN")
    return "```text\n"+"\n".join(lines)+"\n```"
