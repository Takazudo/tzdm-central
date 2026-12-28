"""Playing actions and proposed rejection tests, one per instrument option."""

# Display name, earlier widths in Core/A/B order and explanation of illuminated caps.
FAMILIES = {
    "P086": ("Ghost Window", (10, 10, 10),
             "FLOOR and ROOF glow with their manual positions. SOFT lights from the positive gain-control tap. Read the unsmoothed decision at MASK and listen for the slower tail at PASS. KEY replaces the buffered IN feed."),
    "P087": ("Attack Share", (14, 14, 10),
             "Both red caps respond to positive audio at their own taps. Negative swings bypass the lamps. Check SUM by ear. SENSE normally follows buffered IN. Subtraction comes before both level controls, so pulling EDGE down cannot restore anything to REST."),
    "P088": ("Tide Compressor", (10, 10, 14),
             "The MEMORY lamp follows the weighted slow store. SQUASH lights with positive reduction drive. Watch LOSS on a meter before makeup and listen to OUT after MAKE. An inserted KEY replaces the buffered program feed to the detector."),
    "P089": ("Spectral Balance", (12, 14, 14),
             "The two caps glow with manual position. SMOOTH selects three speeds with hysteresis. Raising SENSE lowers the silence threshold. TILT changes the vote while HIGH and LOW keep their original levels. Verify electrical balance at the click."),
    "P090": ("Cycle Evidence", (8, 10, 10),
             "BLANK lights with the manual setting. HYST responds to the positive feedback tap. Read level qualification on ACTIVE. An accepted crossing starts blanking and an extra crossing leaves its expiry alone. Keep clear of the proposed ±30 µs decision aperture. There is no pitch guarantee."),
}

# Patch, closest relative, watch and reject, recommendation, Compact, Play.
NOTES = {
"P086-Core": (
    "Put a held reed tone into IN and a pattern of brush strokes into KEY. Set HOLD short. Listen at PASS while bringing FLOOR up past the noise and ROOF down past the hard strokes. Only the middle strokes should let the reed through.",
    "Choose this over A for an accompaniment that should close when the drummer rests. Leave SOFT low until MASK follows the right strikes.",
    "Fit KEY and MASK. Place one finger on each boundary, draw them inward and keep SOFT fixed. Reverse the limits. Reject a third cap moving or a sustained PASS after the tail settles.",
    "Start here for a blind reach trial. A narrow band can chatter or vanish as the thresholds approach each other.",
    "Two high slots define the interval. Drop left to set HOLD. The delayed start of the right slot distinguishes SOFT by touch.",
    "Grip across the higher pair from above. Hold the lower right cap with the other hand while the left cable column carries the decision."),
"P086-A": (
    "Send sustained noise to IN and three alternating quiet, medium and loud bass notes to KEY. Set the limits on BAND, mute the return between phrases and switch OUTER to OUT. The holes in the middle should replace the middle notes at PASS.",
    "Unlike Core this can play through rests. A zero key is outside a raised floor. A crossed interval still vetoes either state.",
    "With KEY and MASK fitted, read BAND above and OUT below, then pinch both high caps with SOFT parked. Reject if the lever catches a finger or either state admits a crossed window after settling.",
    "Keep for negative-space rhythms. Check the quiet-key opening before putting a continuous sound on stage.",
    "Reach down between HOLD and SOFT to change regions. Both words stay below the interval.",
    "Set OUTER beside HOLD on the lower shelf. Return straight up to ROOF without crossing the response slot."),
"P086-B": (
    "Use a repeating clave at KEY and a pad at IN. Set HOLD, bracket a single accent with both caps, then feed a slow triangle within ±3 V to FOLLOW. Listen to PASS migrate from weaker to stronger hits as the voltage rises.",
    "Core needs two matched moves. FOLLOW moves the two tests by one sixth of the voltage, leaving the gap fixed even when it falls beyond the pattern.",
    "Cable KEY, FOLLOW and MASK. Stop the triangle at zero, pinch the boundaries, then release both and resume the sweep. Reject a hidden FOLLOW label, movement of SOFT or a change in the measured band width beyond the circuit allowance.",
    "Keep for slow modulation. Verify both trip directions and distinguish an out-of-range window from a closed one.",
    "FOLLOW sits between the detector input and MASK. A broad gap after ROOF keeps the modulated limits together.",
    "Trace the middle input on the left, then use a single hand across the interval. The other can reach down to SOFT."),
"P087-Core": (
    "Feed a plucked string to IN with SENSE empty. Centre BIAS, open both strips and send TIP through a short echo with REST dry. Set FAST once and lengthen SLOW. Bring EDGE down until only a small echo answers each pick.",
    "Where B would also send a clock, this split lets the two strips carry the whole attack and remainder. Compare SUM at full levels with the untreated string before adding echo.",
    "Plug TIP and REST. Brace FAST while turning SLOW, then ride EDGE alone. Reject a displaced FAST or BODY. Compare an impulse through SUM against IN for a residual spike.",
    "Shortlist for an effects send if the unity return survives the subtraction test. Phase and loading still matter.",
    "Read FAST and SLOW across the top. BIAS sits under FAST, leaving the lower pair directly above TIP and REST.",
    "Walk down FAST, SLOW and BIAS with the left hand. The right hand can stay across the two return slots."),
"P087-A": (
    "Hold a carrier at IN. Patch a sharply gated chord to SENSE and route TIP through reverb. Set BIAS to its click and compare ATK with REL on RELS between phrases. Listen for the wash to move from key press to key lift.",
    "Core responds to the leading difference. REL reverses the difference before bias, so the release can open a carrier even when the chord has ended.",
    "With both returns patched, set REL below ATK, extend SLOW with a finger on FAST, then pull EDGE. Reject an unreadable switch end, a disturbed time setting or a false burst on the opposite edge.",
    "Keep for key-off accents. Check switching transients with the return muted before trusting live changes.",
    "Set RELS below BIAS, left of EDGE. Travel down from SLOW to the right strip without touching the switch.",
    "Keep polarity at the foot of the detector column. The two return slots end well above the lever."),
"P087-B": (
    "Send a kick to IN and a rim pattern to SENSE. Set FAST short and BIAS neutral. Lower EDGE, listen to REST and raise THR until only hard rims at HIT trigger another drum. Fade TIP back in.",
    "The added gate sees the biased difference upstream of both returns. Its duration depends on the attack. Core cannot clock the second drum independently of the mix.",
    "Fit HIT before IN, then TIP and REST. Pin FAST, turn SLOW and check THR stays put. Sweep EDGE alone. Reject a masked input name, a second clock on one rim or a clock that follows EDGE.",
    "Prioritize as a rhythm bridge if the threshold holds. A positive bias above THR can leave HIT high between notes.",
    "THR sits below SLOW, opposite BIAS. HIT steps up and left from the audio row, so route its cable straight down between the two input names.",
    "Put the clock cable at the foot of the stack beside THR. Adjust it there before returning to the higher timing pair."),
"P088-Core": (
    "Put a sustained bass into IN. With THRESH low, raise SQUASH and compare one kick at KEY with a quick run of kicks at the same peak. Set MAKE once. Raise MEMORY to hear the bass stay down longer after the run.",
    "Compared with A the slow tail carries naturally across the gap. MEMORY down hides its contribution while the store keeps charging.",
    "Patch KEY, LOSS and OUT. Hold FAST, turn SLOW, then exchange fingers and repeat on FAST. Reject movement of MAKE or a gain difference after four seconds of quiet.",
    "Shortlist for the isolated-hit versus burst demonstration. Leakage could keep the last reduction audible.",
    "THRESH and MAKE form the top setup row. FAST and SLOW lead down to SQUASH and MEMORY, with the return at the far right.",
    "Move vertically between the two releases on the left of the slots. MAKE sits alone low on the right, away from the timing hand."),
"P088-A": (
    "Duck a chord at IN with a syncopated KEY. Set MAKE, raise MEMORY and hold CLEAR high over the bar line. The chord should return sooner there, yet a new kick can still duck it. Release CLEAR to rebuild the long response.",
    "Core can turn down the weight of the old tail. A discharges the slow store while high and keeps the fast path available.",
    "Plug CLEAR between KEY and LOSS. Adjust FAST and SLOW separately while watching MAKE and the LOSS trace. Hold CLEAR through a fresh hit. Reject an obscured gate, a makeup shift or an immediate old tail on release.",
    "Keep for phrased dynamics. Test isolation and residual charge under a simultaneous key hit.",
    "Locate CLEAR at the centre of the low row. Keep the phrase gate below the gap between the two release columns.",
    "Patch CLEAR halfway down the side loom. Reach right from SLOW to the MEMORY cap and leave the isolated makeup knob parked."),
"P088-B": (
    "Patch a bass-rich loop to IN and its kick stem to KEY. Park MAKE, set THRESH and raise LOWCUT until the kick ducks the loop less. Turn SQUASH down and sweep again. The low end of OUT should stay intact.",
    "Core cannot reject bass selectively in the detector. A shared ceiling before SQUASH also limits both the gain command and LOSS here. A large stored peak can still prolong recovery.",
    "Drive KEY in bursts and patch LOSS. Hold FAST and turn SLOW, then reverse. Check LOWCUT and MAKE after each pass. Reject any sympathetic turn or LOSS over 3 V on the fast key ramp.",
    "Hold for tolerance and transient review. The proposed ceiling is 2.924 V nominal. The upper calculation uses 51 kΩ and 100 kΩ at 0.1%, 20 kΩ at 1% and a 5.01 V reference. At 2.93535 V the extra 50 mV error budget leaves only about 15 mV. Test overshoot at 0 and 1 nF.",
    "LOWCUT sits in the diamond between the two setup knobs and two releases. Approach FAST and SLOW from the outside and check the central pointer afterwards.",
    "Move LOWCUT to the foot of the detector column and MAKE to the opposite corner. Use this version if the centre knob gets brushed."),
"P089-Core": (
    "Send a slowly brightening drone to IN. Patch HIGH and LOW to separate modulation depths and WIN to an accent gate. Set SMOOTH high and raise SENSE. Centre TILT, sweep SPLIT through the drone, then bias the accent toward the treble.",
    "Compared with B, both measured levels always follow the sound. Lower the input and check where the veto suppresses the accent.",
    "Fit HIGH, LOW and WIN. Park a finger on SPLIT and return TILT to its centre mark from both directions. Reject an obscured tick, a shifted split or a gate that stays high after silence settles.",
    "Start here for a level comparison. Hysteresis and click offset can move the apparent crossover.",
    "Set the crossover and vote together along the top. Move down either column to change averaging or sensitivity.",
    "Reach across the two high knobs above the deeper response bank. Read the tick from above with the level leads dropping left."),
"P089-A": (
    "Feed a sung vowel to IN. Let HIGH and LOW steer two effects while MID opens a third. Set SMOOTH, centre TILT and turn CENTRE. Listen for the third effect to find a different vowel without moving the WIN decision.",
    "Core has no third band. CENTRE raises the lower corner of a separate band with a fixed upper pole. MID shares the averaging speed and has no vote.",
    "Patch all four outputs. Turn CENTRE, brace SPLIT and re-centre TILT repeatedly. Reject a moved CENTRE, a hidden tick or a systematic WIN shift as the mid channel moves.",
    "Retain for vowel work if the extra detector does not load the pair. Check WIN with MID loaded.",
    "Find CENTRE below the gap between SPLIT and TILT, directly over the central MID socket. Leave the upper pair alone during vowel sweeps.",
    "Approach CENTRE from the right below TILT. Follow the three level labels down the left edge to find MID without tracing across the slots."),
"P089-B": (
    "Hold a bright syllable at IN, take HIGH and LOW to a pair of filter controls and send WIN to a gate monitor. Raise LATCH, darken the syllable and turn TILT. The filters should hold while the vote can still change. Release to catch up.",
    "Core follows continuously. This hold freezes the two measured votes together. TILT and SENSE remain live, so silence at IN alone need not clear a captured win.",
    "Fit LATCH, HIGH, LOW and WIN. Hold a bright pair, keep SPLIT fixed and re-centre TILT. Reject a covered mark, unequal release or a spurious decision flip with a strong lead.",
    "Keep for short freezes. Measure both channels for droop and charge steps over 500 ms before extending a hold.",
    "Find the hold gate beside IN below the smoothing slot. Return to the high right tick while keeping both hands above the cables.",
    "LATCH is second on the side rail. Follow it across to the vote row, then drop to SENSE to change the held veto."),
"P090-Core": (
    "Drive IN with a buzzy bass note. Send CLEAN to a kick, EXTRA to a short tick and ACTIVE to a gate monitor. Set LOWCUT and FLOOR for reliable activity. Keep HYST halfway and lower BLANK until the main beat passes.",
    "Unlike A this gives a fixed hand-set interval. A close echo should make a tick without delaying the next eligible kick.",
    "Fit every output, hold HYST midway and run BLANK to its lower stop. Reject a clipped stroke, a moved HYST or a first crossing that rejects itself. Compare echoes inside and beyond the interval.",
    "Try for splitting rough clocks. Confirm activity first and test the timing boundary before relying on the beat.",
    "Drag BLANK down the left slot. The short three-millimetre jack stagger keeps ACTIVE legible at the right.",
    "Bring the hand in from the right edge to BLANK. HYST shields the timing slot from the separate LOWCUT and FLOOR stack."),
"P090-A": (
    "Feed a repeated pair of clicks into IN with ACTIVE high. Centre BLANK and patch a slow ±2 V sweep to LOCK. Send CLEAN and EXTRA to two different drum triggers. The later click should change drums as positive voltage lengthens the interval.",
    "Core uses only the hand setting. LOCK changes the live threshold, so raising it during recovery may bring busy back. BLANK brightness alone cannot show the interval.",
    "Cable LOCK and all outputs. Lower BLANK with HYST fixed halfway, then repeat at both static CV limits. Reject a snag, a stray pulse from LOCK alone or a reversed timing shift.",
    "Keep for a voltage-steered rhythm test. Check the moving boundary separately from the three static CV settings.",
    "LOCK sits below the BLANK side of the bank. Pull its cable down before reaching for minimum time.",
    "Take LOCK to the second socket from the top. Sweep the exposed right slot with the other hand while watching the two clock returns."),
"P090-B": (
    "Patch an uneven square wave to IN. Compare CLEAN against a reference pulse. Silence IN, wait for ACTIVE low and switch FALL from RISE to FALL. Restore the wave and listen for the kick to move to the other edge. Monitor EXTRA for close echoes.",
    "Core reads rising events only. This choice shifts phase on a lopsided waveform without changing the timeout.",
    "With all returns plugged, verify both state words at rest. Set the lever in silence, hold HYST halfway and lower BLANK fully. Reject lever contact or a pulse caused by changing direction while inactive.",
    "Keep if phase selection matters. Never depend on a quiet transition while a live crossing is present.",
    "The switch sits in a wider channel between the slots. Start on the left edge to shorten BLANK without crossing the lever.",
    "Select direction low under FLOOR, then move to the far right edge for timing. All three output leads stay on the opposite side."),
}
