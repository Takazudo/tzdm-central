"""Listening prompts, hand trials, choices and failure cases."""
# Each version has its own patch, hand sequence, rejection and curation decision.
MUSIC = {
    "P126-Core": (
        "Feed CV to a pitch input through an attenuator. Send RIGHT to a closed hat and LEFT to a low drum. Start with every TURN lever down. Clock to 3, then raise TURN2 and TURN6 together. Keep both up for eight moves. Listen for three hats, four drum hits and a hat as the lamps visit 4, 5, 6, 5, 4, 3, 2, 3.",
        "Pause on the first visit to 6. R should stay on until the next move. On the next trip back from 6, lower only TURN6. Leave TURN2 up and listen for the next climb to wrap from 7 to 1.",
        "With LEFT and RIGHT patched, start with every TURN lever down, raise TURN2 and TURN6 together, then lower only TURN6. TURN2 must stay up and TURN5 must stay down. Reject any unintended lever change, any movement of V6 or a second reversal during the pause.",
        "Start here for a walking bass. Unlike Cut Map, the two walls reflect the phrase and each journey can play a different drum."),
    "P126-A": (
        "Take CV to a resonant filter, RIGHT to a click and LEFT to a tom. From 5 moving right, raise TURN6 and send the same sharp edge to CLK and KICK from separate buffered outputs. Expect two clicks at 6 and 7.",
        "Put a single KICK between beats after 7. The first tom should coincide with 6. Watch R until that move. Two kicks in the gap should cancel.",
        "Leave KICK, LEFT and RIGHT connected. Set TURN2 and TURN6 together, then release just TURN6 between kicks. Reject an accidental change at 5 or a direction pulse from KICK alone.",
        "Keep for syncopation. Core needs an edited wall to reverse inside the phrase. Here a gate can do it, subject to the coincident-edge timing check."),
    "P126-B": (
        "Run CV to a voice, LEFT and RIGHT to two short percussion sounds and BOUNCE to a long decay. Raise TURN2 and TURN6 once the row is inside. The long tail should mark arrival at either wall.",
        "Pause on 6, resume, then take TURN6 down. Listen through 7 to 1. The R lamp can remain bright over the wrap without another tail.",
        "Patch all three rhythms and raise both stops. Lower just TURN6 without moving TURN7. Reject a hidden BOUNCE legend or a second accent on departure.",
        "Prefer B for a third rhythm. The catch can trigger a decay even when the next move is far away. Core only reports travel."),
    "P127-Core": (
        "Feed CV to a voice and JUMP to an accent. Use separate triggers for CALL and BACK. Tune 3 low and 5 high. While 2 sounds, call HOME5. Call again during 5, then send BACK at 6 and again at 3.",
        "Expect 5, 6, 3, 4 with accents at 5 and 3. Raise HOME2 as well and call again to hear the earlier anchor win. With no anchor raised the target is 1.",
        "With CALL and BACK fitted, lower HOME4 as HOME5 rises between beats. Reject a slip on V4 or V5, a stale HOME4 or a nested call that loses 3.",
        "Choose this for solos of uncertain length. Unlike Pendulum, the landing point and the saved next note are independent."),
    "P127-A": (
        "Set HOME5, patch a sustained gate to AUTO, CV to a lead and JUMP to a bell. Call on 2 and leave BACK alone. Two high notes at 5 and 6 should deliver the bell back to 3 on the wrap.",
        "Lower AUTO and repeat. Let the solo wrap manually into 1, then touch BACK to resume at 3. Watch the lit fader to tell a wrap from a return.",
        "Leave both command cables and AUTO in place. Swap HOME4 and HOME5 together without nudging either voltage. Reject a three-note fill or a second jump on the following 4.",
        "Keep A for fills from a single trigger. Core asks the player to time the exit as well as the entrance."),
    "P127-B": (
        "Tune V5 to 1 V and V3 low. Feed CV and MAIN to separate oscillators with matching attenuation. Raise HOME5 and pulse CALL at 2. While 5 is lit, push the unlit V3 up to 4 V.",
        "Listen for only the MAIN voice bending. Take BACK after 6. Both lines should meet at the edited 3. The saved value is an address, so its fader stays live.",
        "Fit both voice leads and both commands. Exchange HOME4 and HOME5 without changing V4 or V5. Reject if an earlier anchor remains up or MAIN stays fixed during the V3 edit.",
        "Audition B for contrary motion. A gives an automatic exit, while B lets a second voice anticipate a manual return."),
    "P128-Core": (
        "Patch CLOCK under reset to CLK, CV to pitch, GATE to a pluck and TURN to a rim sound. From 1 send +2.55 V to FOOT for four clocks, 0 V for eight, then −5 V for two. Listen for 2, 3, silence, 2, 1 and one rim on the way back.",
        "Set WIDTH for a short pluck. Hold it there while raising V5 during a reversal near the end. Then remove CLK under reset and turn RATE to try the same gesture against the internal pulse.",
        "Leave FOOT and TURN plugged. Keep two fingers on WIDTH and V5 at opposite limits. Reject a blocked upper stroke, width drift or a TURN in the centre hold.",
        "Start with Core for tape-like phrasing. Pendulum changes direction at a location, while this row can slow to zero anywhere."),
    "P128-A": (
        "Feed half speed (+2.55 V) to FOOT and clock a short pluck from GATE. From reset take three clocks, then hold BRAKE high for eight. At 2 the light should stay put. Release before the next clock and listen for 3 immediately.",
        "Try a separate long gate at full speed. Apply BRAKE while GATE is high. Expect the tail to cut short without a TURN. Keep WIDTH still and tune the last note during the stop.",
        "Fit BRAKE, FOOT and TURN. Reverse near V5 while steadying WIDTH. Reject a snag on the brake lead, an extra release clock or a gate that survives the stop.",
        "Prefer A for a hard mute on an existing pulse. Parking Core at zero stops new travel but provides no brake command to cancel an active gate."),
    "P128-B": (
        "Patch DRIVE to filter cutoff and CV to a second pitch. Leave CLK patched low. Move FOOT from +2.55 through 0 to −2.55 and −5 V. Expect roughly 2.5, 0, 2.5 and 5 V at DRIVE while the note lamp stays still.",
        "Resume CLK, hold WIDTH and shade V5 as FOOT crosses zero. Use TURN for a short drum. A reversal should sound only on completed travel.",
        "Hang DRIVE beside the FOOT and TURN cords. Reject if a fingertip pushes WIDTH while sweeping V5, or if equal speeds brighten the filter differently.",
        "Choose B for a timbre that follows speed through a pause. Core exposes only note movement and timing."),
    "P129-Core": (
        "Route CV to a bass voice, HIT to its envelope, LAP to a click and CLASH to a cymbal. Put all five dials on 3 and reset. Two lone clicks should precede a five-note run. CV stays parked on the rests.",
        "Reset with divisions 1 through 5. Listen for 1 alone, then 1 and 2. The first natural five-way accent falls on lap 60. After it, turn STEP3 from 3 to 2 to bring the third pitch forward more often.",
        "Keep V3 fully high and LAP and CLASH fitted. Pinch STEP3 one sector left, release and read STEP2 and STEP4. Reject an ambiguous setting or an erased silent lap.",
        "Keep for shifting downbeats. Unlike Cut Map, each note competes on its own schedule, and skipped notes consume no clocks."),
    "P129-A": (
        "Set the five dials to 1 through 5. Clock HIT into a snare and CLASH into a crash. Take lap 1, then hold FILL high across the next LAP edge. Expect a five-stroke roll with no crash. Drop FILL and hear only stages 1 and 3 on lap 3.",
        "Repeat with a brief FILL entirely inside an active lap. The row should finish its snapshot unchanged. Take STEP3 down one sector for the next snapshot.",
        "With FILL, LAP and CLASH patched, steady V3 at the top and adjust STEP3 alone. Read 2 and 4 on the adjacent dials. Reject a false CLASH or a roll that resets the count.",
        "Select A for a deliberate burst over sparse divisions. Core waits for the arithmetic coincidence, and FILL leaves that coincidence intact."),
    "P129-B": (
        "Send COUNT to filter cutoff and HIT to an envelope. Set 1 through 5 and listen on lap 4 for notes 1, 2 and 4 at one brightness. COUNT should hold 3 V. Pause CLK during the lap and turn every dial to 3.",
        "Finish the captured lap. Expect 0 V over one silent beat on lap 5 and 5 V over all five notes on lap 6. COUNT reports participation for the entire lap.",
        "Fit COUNT, LAP and CLASH. Before changing the whole bank, hold V3 high and turn only STEP3 by one sector. Reject if STEP2 or STEP4 moves or COUNT drops on each HIT.",
        "Keep B for density accents. Core gives one all-or-nothing coincidence, while B distinguishes two, three and four participants."),
    "P130-Core": (
        "Send CV to a short voice, HIT to its envelope and LAST to a drum. Lift CUT3 and CUT5, set SEL near 2.5 V and listen for 4, 5. Lift CUT4 during 4. The old pair must finish on 5.",
        "Before the boundary set SEL near 1.9 V, inside the new second span’s band. The next visits should all be 4, with both HIT and LAST every time.",
        "With SEL and LAST attached and V4 down, exchange CUT3 and CUT4 together. Reject if CUT5 changes, a gap appears under a note centre or 5 vanishes from the old pass.",
        "Choose Core to resize a loop one note at a time. Unlike Bookmark, a fragment keeps repeating while it is selected."),
    "P130-A": (
        "Set ends at 3 and 5. Listen to the middle at SEL 2.5 V with CV on pitch and LAST on a drum. Pulse ONCE during 4. During the loan turn SEL to 0 V. Expect 4, 5, 6, 7, 8, 1 with accents on 5 and 8.",
        "Repeat with ONCE held after its rising edge. Look for one borrowed span only. The return should use the latest SEL rather than the old middle.",
        "Patch ONCE beside SEL and listen to LAST. Hold V4 low, swap CUT3 and CUT4 and leave CUT5 up. Reject a double loan or a missed adjacent cut.",
        "Use A for a passing fill. Bookmark saves a particular next address, while this loan comes home to a moving choice."),
    "P130-B": (
        "Cut after 3 and 5 and take the middle with SEL near 2.5 V. Send LAST to a bass drum and HIT to a bright voice. Start FWD. While 4 sounds, raise REV. Expect 4, 5 then 5, 4 repeatedly. The drum moves from 5 to 4.",
        "Reset while reversed. The lamp should preview 5 and the first clock should sound 5 once. Keep REV apart from the seven boundary switches.",
        "Fit SEL and LAST. With V4 low and REV up, move the break from CUT3 to CUT4 without lowering CUT5. Reject a direction change during the old pass or a mistaken eighth cut.",
        "Prefer B for turning the accent around without moving a wall. Pendulum rebounds on arrival, while each reversed fragment repeats from its right edge."),
}
