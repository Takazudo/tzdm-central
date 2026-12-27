"""The control names here follow the front, including both lever positions."""

LAMP_NOTES = {
    "P016-A": (
        "GAP and RATIO light with their settings. The LOSS lamp follows the ACC-driven wiper and dims as LOSS rises. "
        "ADD tops up the pending sample in a separate store, so expect no immediate change at 200 ms. "
        "The next rebound copies that sample to ACC. Lamp response still needs a physical check."
    ),
}

INSTRUMENTS = {
    "P016": (
        "Falling Echo", (14, 10, 10),
        "Read GAP and RATIO by the red wiper lights. LOSS reads the accent retained for the next bounce. "
        "Its light fades as you push up and can vanish with no stored accent.",
        ("Sweep the first two slots for timing. Drop from LOSS to the round FLOOR control to cut off the short intervals.",
         "Bring HIT and STOP in from below. Let their leads fall between the return labels. Keep the lower right free for LAST."),
        ("FLOOR moves under GAP and RATIO. A wider gap to LOSS separates time from energy.",
         "Run the leads down the left edge, with the returns below the launch inputs. Approach FLOOR from below the timing pair."),
        "The change from a slider to a dial identifies the minimum by touch. Play is easier to read when adjusting only timing."),
    "P017": (
        "Rested Voices", (12, 12, 12),
        "The four red fader lamps follow the settings. A bright lane requests a long rest. "
        "Check availability by listening to its drum or watching the patched output.",
        ("Follow a straight line from each REST to the matching numbered jack. WIDTH sits beneath the long-rest end of the bank.",
         "Hang the four destination cords straight down. Take the control and overflow cords through the gaps between voices."),
        ("The wider central space divides the drums into two pairs. WIDTH stays under the right pair. SPILL stands off to the left.",
         "Bring TRIG and RESET down the left past SPILL. Send each voice out below its fader, clear of the left cord bundle."),
        "The four direct sight lines survive a shorter hand span. Play makes overflow easier to distinguish by touch."),
    "P018": (
        "Charge Beats", (10, 10, 12),
        "AMTA and AMTB light with their settings. LEAK lights with drain demand, so the lamp can fade as LEVEL empties "
        "even while the slider stays high.",
        ("Keep the two packet weights together on the left. Reach down from the decay side for LINE before crossing the patch row.",
         "Bring A and B in under their faders. Route RESET down beside B and drop the output leads below the lower row."),
        ("A break in the upper bank marks the move from individual weights to common thresholds. LINE sits farther below that bank.",
         "Keep all plugs on the left and dress them downward in signal order. Reach for LINE from the open lower right."),
        "The A and B sockets give a short visual route back to each weight. Play leaves more room for repeated LINE sweeps."),
    "P019": (
        "Rest Punctuation", (10, 12, 10),
        "The red WAIT and WIDTH lamps show settings. Watch QUIET on the receiving device to see when a rest has actually begun.",
        ("Reach down the left side from WAIT to the centre click. The next fader sets pulse width independently.",
         "Route TRIG and EDIT below the dial and take GAP on the right. Let all three cords hang through the spaces by the lower row."),
        ("The left stack separates the patch from the threshold hand. Follow WAIT down to DEPTH, then reach across for pulse shape.",
         "Feed TRIG and EDIT from the left. Run the cue bundle down the same side, away from the top tick."),
        "Compact preserves the visible zero and the vertical WAIT gesture. Play keeps replugging farther from the dial."),
    "P020": (
        "Reverse Reply", (10, 12, 12),
        "Read TRIM and WIDTH from their red settings. Monitor FULL separately. It flags an extra capture attempt after 64 hits.",
        ("Move up from FREEZE to TRIM on the left. Leave the right hand at WIDTH for the next boundary.",
         "Run BAR, IN and CLEAR below the controls. Take REPLY, FIRST and FULL out at the foot, in that order."),
        ("Reach up between the slot heads to freeze. Descend left for TRIM, right for WIDTH.",
         "Bring the frame and capture leads down the left. Return the playback signals through the lower end of the same stack."),
        "The downward reach to freeze ends before the patch. Play suits a hand entering from above a populated row."),
}

# Patch, comparison, gesture, rejection, recommendation and two orientation cues.
MUSIC = {
"P016-Core": (
    "Strike HIT into a woodblock on TICK. Let ACC open its filter and LAST ring a bell. "
    "At GAP 160 ms, RATIO 0.5, LOSS 20% and FLOOR 30 ms, expect strokes at 160, 240 and 280 ms. "
    "Their accent targets are 5, 4 and 3.2 V. Only the third rings the bell.",
    "Choose this over the split version for a single, uninterrupted roll with a separate end accent.",
    "Set the loss once. Pinch RATIO down and lift LOSS to shorten successive tails. "
    "Then hold GAP for the next launch while turning FLOOR up for the current one.",
    "With TICK and LAST occupied, move GAP down, then raise FLOOR. Reject if LOSS moves, "
    "if 20 ms produces a fourth gap at the original settings, or if a restart inherits the old accent.",
    "Keep this as the first listening example. Compare the bell with the last block after a STOP and fresh HIT.",
    ("Read ACC beside STOP above the bell and block leads.", "Look below STOP for ACC before following TICK and LAST.")),
"P016-A": (
    "Send TICK to a drum and ACC to its brightness input. Use a 160 ms launch, half ratio, 30 ms floor and 50% loss. "
    "Set FEED to ADD and BOOST to 5 V. Strike once at zero for a reference, then repeat from idle with a second HIT at 200 ms. "
    "Listen to the 240 ms stroke in both runs. Expect a brighter drum on the repeat, with about 3.6–3.9 V on ACC compared with 2.5 V in the reference run.",
    "ADD restores some energy without moving a running deadline. NEW restarts the phrase and ignores BOOST, with the next stroke at 360 ms.",
    "Set BOOST before launching and keep the faders still through the comparison. Listen at 240 ms for the extra energy because the LOSS lamp cannot show the ADD boost at 200 ms. "
    "On a separate run, turn FLOOR while holding GAP steady, then pull RATIO and push LOSS.",
    "Patch both markers and BOOST. Reach past FEED for FLOOR without moving LOSS. Reject a shifted second stroke in ADD or a retained boost in NEW.",
    "Keep for players layering quiet rolls under harder hits. Hold for injection timing near an accent transfer.",
    ("FEED sits below GAP opposite FLOOR. BOOST ends the upper jack row.", "FEED is to the right of FLOOR. BOOST is the third input down.")),
"P016-B": (
    "Place TICK and ALT on opposite sides of a stereo pair and put LAST in the centre. "
    "Select ALT at SPLIT. With 160 ms, half ratio, 10% loss and a 15 ms floor, the fourth stroke at 300 ms should land on ALT with LAST.",
    "This version moves the final accent between voices. ALL leaves ALT silent and sends every bounce to TICK.",
    "Keep SPLIT on ALT, GAP at 160 ms, RATIO at 0.5 and LOSS at 10% for both launches. "
    "Rest a finger on GAP and raise only FLOOR to 30 ms before the second launch. Listen for TICK with LAST at 280 ms. "
    "The next 20 ms gap falls below the new floor. In a separate run, sweep RATIO and LOSS together to hear the spacing and fade change.",
    "Populate both voice leads and LAST. Reject if adjusting FLOOR catches LOSS, if both voices sound together or if switching to ALL resets the count.",
    "Offer as the spatial variation after parity and the single end cue survive switching on a rebound.",
    ("ALT sits between TICK and LAST below SPLIT and FLOOR.", "SPLIT sits over the open lower right. ALT precedes LAST in the stack.")),
"P017-Core": (
    "Clock TRIG every 50 ms into four tuned drums and a noise burst on SPILL. Start from RESET with all recoveries at 300 ms and WIDTH at 10 ms. "
    "Expect four ascending notes, two bursts, then V1 at 300 ms.",
    "Rotation gives a predictable order whenever several voices are free. The age option can change that order after unequal rests.",
    "Set WIDTH once. Compare the outer faders together, then raise REST4 to its top stop. Find SPILL with the other finger still on REST4.",
    "Cable all five destinations. Reject if SPILL reads as V5 or a live REST4 move changes a booking already made. Check the low gap between successive bursts.",
    "Lead with this version for drum kits. Hold if maximum pulse width hides a new hit.",
    ("SPILL is above the V3–V4 gap.", "SPILL is alone below RESET.")),
"P017-A": (
    "Patch V1 to a gong and V2 to a rim sound. Choose AGE on OLDEST. Set the four rests to 350, 100, 200 and 200 ms. "
    "Strike at 0, 50, 100, 150 and 400 ms. Listen for the rim on the fifth attack.",
    "AGE compares the time since recovery ended. V2 has had 250 ms free at the last strike. ROT would pick V1, free for only 50 ms.",
    "Fix WIDTH and select AGE before the run. Balance the two outer recoveries. Keep REST4 up as you point to SPILL, then return to ROT for the comparison.",
    "With all five destinations patched, check that the hand finds OLDEST without catching a jack. Reject if AGE uses launch order or suppresses a full-bank spill.",
    "Keep for mixes with very different tails. Label the listening exercise by recovery time so the rim choice makes sense.",
    ("OLDEST is below the first pair, across from WIDTH.", "The mode sits under drums one and two, apart from the overflow stack.")),
"P017-B": (
    "Run six hits 50 ms apart with 300 ms rests. Route CHOKE to a common mute and select CUT on STEAL. "
    "Expect 1 ms mutes at 200 and 250 ms, then V1 at 202 and V2 at 252 ms. In OUT expect two spills instead.",
    "Here the oldest start among busy drums wins. A free drum still takes precedence. CHOKE is shared and cannot identify the interrupted drum.",
    "Set a short WIDTH and CUT. Spread two fingers over REST1 and REST4, lift REST4 and locate SPILL beside the mute route without lifting the outer finger.",
    "Fill all six destinations. Reject a swapped CHOKE and SPILL, a mute that silences the replacement, or a V1 start surviving RESET at 201 ms.",
    "Keep conditional on mute release with the intended kit. A shared choke can also cut an unrelated cymbal.",
    ("CHOKE comes before SPILL on the upper row. The voice bank shifts right to clear both.", "CHOKE sits below SPILL with space before the numbered row.")),
"P018-Core": (
    "Feed two clocks to A and B. Monitor LEVEL and send FIRE to a low drum. With LEAK down and LINE at 2.5 V, "
    "calibrate A to 0.75 V per hit and B to 1.25 V. Two A hits and one B, 20 ms apart, should make just one beat.",
    "Both lanes add. Unlike the drain option, a second rhythm can only advance the beat at minimum leakage.",
    "Set LEAK once, balance both amounts together and then raise AMTB alone. Keep a finger there as you turn LINE until the beat moves.",
    "Patch both clocks and hold B high for one second. Reject an obscured LINE pointer, a repeated FIRE or LEVEL above 50 mV after the discharge interval.",
    "Keep as the simplest way to hear accumulation. Check for drift over widely spaced hits before judging small weights.",
    ("A and B sit within 1 mm of their amount axes.", "Follow A and B down the left before reaching right to LINE.")),
"P018-A": (
    "Take a syncopated clock to B and a steady pulse to A. Monitor LEVEL with FIRE sounding a click. "
    "With LEAK down, LINE at 2.5 V and A and B calibrated to 0.75 and 1.25 V per hit, start from a discharged, armed state. "
    "Select SUB, allow 50 ms to settle and play A, B, A, A, A at 20 ms intervals. "
    "The B packet clears the first A. Three more A hits should fall short.",
    "SUB lets B cancel an expected beat. In ADD the first A after B should fire because the three packets total 2.75 V.",
    "Stop both clocks low after the SUB run. Hold RESET high to empty the remaining charge, switch DRAIN to ADD and wait 50 ms. "
    "Release RESET, keep both inputs low for at least 8 ms and check LEVEL is near zero. "
    "Start the same pattern with a fresh A edge. "
    "For a separate reach test, start at 3.5 V on LINE. Balance the two amounts, raise AMTB and lower LINE toward its 2.5 V minimum with the other hand. Watch LEVEL.",
    "Patch both clocks. Reject if the switch catches the LINE grip, if a subtracting pulse leaves more than 60 mV after the zero clamp, or if a simultaneous A survives an active floor guard.",
    "Keep for rhythmic cancellation once the guard stays quiet near zero. Avoid promising independent lanes at the floor.",
    ("DRAIN sits above AMTB. Follow the B cable straight up past the slot to change sign.", "The lever is directly below AMTB. LINE stays to the right.")),
"P018-B": (
    "Use NEAR for a soft pickup and FIRE for a bass drum. Set LEAK at minimum, LINE at 2.5 V and WARN halfway. "
    "Start with the capacitor discharged and LEVEL near zero. Hold both inputs low for at least 8 ms after releasing RESET. "
    "Play two 0.75 V A packets and one 1.25 V B packet 20 ms apart. "
    "Expect the pickup on hit two and the downbeat on hit three.",
    "WARN moves the pickup between 25% and 75% of LINE without changing the final crossing. Its lamp follows the warning contribution.",
    "Keep LEAK at minimum and start discharged for the three-hit comparison. The second A takes LEVEL past the 1.25 V warning point. "
    "On a separate run, raise LEAK and listen for a delayed or missing beat as charge drains between hits. "
    "Return LEAK to minimum before balancing both weights, raising AMTB and trimming LINE. Adjust WARN alone to move the pickup.",
    "Patch both outputs alongside A and B. Reject if LINE is hidden or WARN moves LEAK. Overlap full packets and check the NEAR edge still precedes FIRE.",
    "Keep as a cue source, conditional on the receiving voice accepting a 700 µs pulse. Closely spaced cues may sound like one strike.",
    ("WARN ends the row. NEAR sits between LEVEL and FIRE.", "The right pair separates decay and warning from the two weights. NEAR precedes FIRE on the left.")),
"P019-Core": (
    "Use GAP for a stick click, QUIET for a sustained gate and BACK for a return accent. Calibrate WAIT to 200 ms. "
    "Play 100 ms intervals, then leave 450 ms. Expect a click 200 ms into the rest, 250 ms of gate and one accent on return.",
    "The first hit arms the timer. Startup silence produces no cue. Unlike the fill version the open rest stays empty between its two markers.",
    "Set WIDTH once. Patch a slow ±1 V change to EDIT. Hold WAIT near its lower stop while returning DEPTH to its top tick. Watch the receiver for the end of modulation.",
    "Connect all three returns. Reject a hidden tick, a shift of WAIT under the turning hand or a double BACK on a hit close to timeout.",
    "Keep as the reference rest detector. The first accent near the crossing needs a timing check.",
    ("Follow the EDIT cord left to the signed dial.", "The gap between faders marks the split between detection and reply.")),
"P019-A": (
    "Feed FILL to a shaker and GAP to a rim. At WAIT 200 ms and 100 ms between shaker strikes, leave 455 ms after a hit. "
    "Expect a rim at 200, shaker at about 293 and 393, then BACK. Only later cycles include the nominal 7 ms reload.",
    "RATE gives a repeating response during QUIET. Its red lamp tracks the fader. A pulse already sounding can finish when the next attack arrives.",
    "Set WIDTH and RATE first. With WAIT low, return DEPTH to zero under live EDIT. Release WAIT and push RATE up to shorten the spaces between fills.",
    "Patch the four cues and EDIT. Reject a hidden centre, a RATE move that catches WIDTH or an extra shaker onset after QUIET falls. Try a return near reload.",
    "Offer for fills once the first interval and the last pulse both survive return timing tests.",
    ("Find RATE above FILL at the right edge.", "RATE is rightmost. Take FILL from the bottom of the stack.")),
"P019-B": (
    "Patch STOP to mute a sustained tone while GAP marks a short rest. Set WAIT to 200 ms and LONG to 150 ms. "
    "Compare a return at 330 ms with one at 400 ms. Only the latter should allow STOP at 350 ms.",
    "The second timer starts inside QUIET. It gives one extra cue even through a long silence, whereas RATE would keep adding notes.",
    "Set WIDTH and LONG first. Hold WAIT low and find the DEPTH detent under EDIT. Bring WAIT back up, then turn LONG alone and listen for a later cut.",
    "Fill all cue sockets. Reject an obscured zero, a LONG adjustment that turns DEPTH, or a STOP that arrives in a new phrase after an early return.",
    "Keep if two distinct rest lengths are useful to the arrangement. Test just either side of the second timeout before using it as a final cut.",
    ("LONG sits under WIDTH and above STOP. Only the left dial has a zero.", "Turn LONG on the right, away from the left lead bundle.")),
"P020-Core": (
    "Take a one-second clock to BAR, taps to IN and REPLY to a drum. Strike at 100, 350 and 700 ms. "
    "At full TRIM listen for 300, 650 and 900 ms in the next bar. Mark the first with FIRST. A new BAR at 750 ms drops the last attack.",
    "Keep this for a fixed backward answer. TRIM cuts off late notes without compressing the earlier ones as SIZE would.",
    "Set WIDTH once. Let the first phrase become audible, then choose HOLD on FREEZE before a boundary. "
    "Keep a finger by the lever while sweeping TRIM. Listen on the next restart. REC resumes capture while repeating the held bar once.",
    "Patch BAR and REPLY. Reject a sweep that moves WIDTH or flips FREEZE. Try freezing before a valid list and check for silence. Watch FULL on hit 65 in REC.",
    "Lead with the uneven three-note example. Very close replies can merge, so try shorter WIDTH before judging a missing note.",
    ("Find FREEZE above BAR and below the left slot.", "The exposed lever above the bank leaves the entire lower reach open.")),
"P020-A": (
    "Use SYNC to open an effect and FIRST to mark the first note on REPLY. Record taps at 100, 350 and 700 ms in one second. "
    "Hold the playing list and set TRIM to 60%. FWD gives 100 and 350 ms. REV gives only 300 ms.",
    "SYNC marks restart even at zero window. FIRST requires an audible attack. The extra cue lets an effect lead the first note in either direction.",
    "Fix WIDTH. Select HOLD while reaching for TRIM, then flip FWD midway through a bar. Read the lever state for the next restart and listen for the gap after SYNC.",
    "Patch BAR, SYNC and REPLY. Reject confusing the direction and freeze switches, a mid-bar reversal or FIRST firing on a fully trimmed reply.",
    "Keep for effect timing. Check that the 1 ms SYNC reaches the receiving device even on muted repeats.",
    ("FREEZE is left and FWD right. SYNC sits above the playback row.", "FREEZE is high and FWD low. SYNC follows CLEAR on the left.")),
"P020-B": (
    "Record 100, 350 and 700 ms in a one-second bar. Set SIZE to one quarter and TRIM to full. "
    "With STRCH at zero expect 225, 487.5 and 675 ms. At 5 V expect 375 and 812.5 ms. The next one-second BAR cancels the 1125 ms request.",
    "The scale changes both the reversed timing and the window duration. TRIM alone would leave the first delay untouched.",
    "Set WIDTH and hold the playing list at a boundary. Sweep TRIM from FREEZE, then hold TRIM steady while turning SIZE. "
    "Watch FIRST for the new offset only after BAR.",
    "Patch STRCH, BAR and REPLY. Reject a lead crossing the SIZE grip, an accidental WIDTH change or a late attack crossing the next BAR. Step STRCH midway to check sampling.",
    "Keep for call and response across unequal lengths. Explain early cancellation before offering very long replies.",
    ("SIZE lies directly above the STRCH end of the input row.", "SIZE is below the bank opposite the upper freeze gesture. STRCH is fourth down.")),
}
