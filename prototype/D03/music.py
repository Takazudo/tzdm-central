"""Playing notes, paired hand trials and listening decisions."""
NAMES = dict(P011="Elastic Offbeat", P012="Clock Flywheel", P013="Trigger Fan",
             P014="Gate Tailor", P015="Divider Chords")
SKETCH = {m+"-"+v: size for m, sizes in zip(NAMES, ((10,10,12), (10,10,10), (12,18,12),
                                                   (10,10,10), (12,12,12)))
          for v, size in zip(("Core", "A", "B"), sizes)}
LIGHT = {
    "P011": "Read the red faders as settings. They dim near the foot. Listen to the drums for the actual offset after modulation and limiting.",
    "P012": "RATE glows with its setting. The INERT lamp means TRACK even at the foot and goes dark in HOLD. Check capture by comparing the clocks.",
    "P013": "The four red lamps follow slider positions and dim near zero. Use the drum strikes to judge order. No lamp confirms that a voice has fired.",
    "P014": "FIRST lights with its setting. SCALE lights with the selected duration times wiper fraction. A short source can make a high setting look dim.",
    "P015": "The four lamps indicate weights, fading near zero. A bright track can be silent for several beats. Watch ACC to see which terms are contributing.",
}

# Patch and action, rejection, musical distinction and risk, then the two reaches.
GUIDES = {
"P011-Core": (
    "Send DOWN to a kick and UP to a rim. Set RATE to two beats a second. Leave MOVE empty and step LATE from a quarter through halfway to three quarters. Listen for one rim about 125, 250 then 375 ms after the next kick. Push almost to the next kick, then bring DEPTH to its click before adding MOVE.",
    "Ride LATE and turn DEPTH with another finger. Check both extremes with RAMP and PAIR patched too. Reject a brushed RATE or a calibrated DOWN interval that shifts by 1 ms or more.",
    "Choose Core to rehearse a repeatable two-hit feel before introducing A’s alternation. A late edit can miss the sampling window. Listen through the next cycle before correcting.",
    "Slide down the right lane from LATE to DEPTH. The high left RATE stop keeps the short return stroke away from tempo.",
    "Approach DEPTH from the right while holding LATE halfway. The lower sockets free the space between the hands for a long sweep."),
"P011-A": (
    "Patch DOWN to a low drum and UP to a snare. At 2 Hz put LATE and EVEN halfway, feed +1 V to MOVE and turn DEPTH fully positive. Expect the snare at 70% then 30% of successive cycles. Reset to hear the late stroke first. Reverse DEPTH to exchange the two pushes.",
    "Spread two fingers over LATE and EVEN. Trade heights while watching RATE. Return to equal heights and reset after an even beat. Reject a tempo nudge, wrong first side or repeated UP.",
    "Pick A when two consecutive bars need opposite answers to the same modulation. Core moves both alike. Check the handoff between sampling and the parity change.",
    "Keep the two lower tracks level above a shared DEPTH. Find PAIR above DOWN so the two individual drums remain neighbours.",
    "Pin EVEN with the right finger and slide LATE with the left. DEPTH sits beyond the pair so a turn can continue straight into an EVEN edit."),
"P011-B": (
    "Clock SYNC at 400 ms, send DOWN and UP to separate drums and RAMP to a filter. Set LATE to three quarters and centre DEPTH. Lengthen one cycle to 500 ms. Listen for UP about 301 ms into it as RAMP crosses 3.75 V. Shorten the next cycle to 200 ms to cancel its pending hit.",
    "Hold the SYNC lead down, turn DEPTH as LATE travels and check that RATE is undisturbed. Unpatch SYNC to check free speed. Reject a second hit or a fresh period learned from a long timeout.",
    "Choose B over the free pair to borrow a drummer’s preceding interval. A connected silent clock can leave the ramp at maximum. RATE only sets the unpatched speed.",
    "Enter SYNC just below RESET. Follow LATE down to the modulation dial and return to the distinct upper RATE lane after unplugging.",
    "Gather the three incoming leads at lower left. Keep one hand on the remote DEPTH knob while the other follows LATE through a tempo jump."),
"P012-Core": (
    "Set RATE near centre and hold RESET for a second. Send 4 Hz to REF, LOCAL to a hat and ERROR to a meter. In TRACK, step to 5 Hz and compare both INERT stops. After capture select HOLD before a one-second silence, then restore REF and TRACK.",
    "Flip COAST and pull INERT down without moving RATE. Watch ERROR and compare LOCAL against HALF. Reject a tempo touch, a slower catch at minimum inertia or 5% drift through the gap.",
    "Start with Core to hear the return to a single beat without A’s octave choice. Allow up to 15 seconds to settle. The tuning extremes may stall.",
    "Follow the right track straight down to COAST. The nearby left column makes it easy to follow LOCAL down to HALF.",
    "Hold INERT from above and operate COAST from the side with the free hand. The feedback meter plugs in below that hand."),
"P012-A": (
    "With RATE central and RESET held for one second, set DOUBLE to TWO and let the switch settle for at least 50 ms before release. Feed REF at 4 Hz and send LOCAL to hats and HALF to a drum. In TRACK allow 15 seconds. Count 16 hats and eight drum beats over eight reference periods.",
    "Move COAST through a short gap, then pull down INERT. Reject accidental DOUBLE movement. Repeat in ONE under reset and count eight LOCAL edges in eight periods. Watch for a stray HALF on reset.",
    "Choose A for double-time with the original beat still available. A live ratio change risks a false edge. Verify the higher tuning range before depending on it.",
    "Set DOUBLE below RATE first. Return only to the right lever under INERT during the phrase. Check the two switch names before a blind return.",
    "Leave DOUBLE on the far left under its setup fader. Operate COAST beside INERT without passing over the ratio lever."),
"P012-B": (
    "Centre RATE and TOL, reset for a second, then send a 4 Hz pulse to REF. Clock a drum from LOCAL and enable an accent with LOCK. In TRACK compare two small phase errors, a large one and three small ones. At the detector try 2, 2, 8, 2, 2, 2 ms. Expect the accent only on the last return.",
    "Monitor ERROR. Move COAST to HOLD while touching TOL and verify LOCK clears after debounce. Return to TRACK and lower INERT without brushing RATE. Reject a cue before three fresh good comparisons.",
    "Pick B for a visible entrance cue instead of judging Core by ear. Zero tolerance is unreliable and loss of both clocks can leave history stale. Reset before counting again.",
    "Set TOL below RATE, then reach right for COAST. The final LOCK plug sits below ERROR so the qualification cue has its own lead.",
    "Set the high right TOL before starting. Reach down to COAST while keeping a finger on INERT. Trace ERROR and LOCK at the right end of the row."),
"P013-Core": (
    "Cable ONE through FOUR to four distinct drums and END to a cue. With RANGE near 100 ms, set DLY1 through DLY4 for 10, 40, 20 and 60 ms. Tap STRIKE. Listen for ONE, THREE, TWO, FOUR then END. Strike again 30 ms into another run.",
    "Slide DLY3 past DLY2 with two fingers and name the swapped drums without tracing leads. On the original settings reject an old TWO at 40 ms or FOUR at 60 ms. A new ONE near 40 ms belongs to the replacement stroke.",
    "Keep Core for a readable flam without A’s pitch settings. An interrupted stroke must retire its old completion flag before the next END.",
    "Set RANGE above the middle pair. Cross the heights of tracks two and three with a short pinch, then follow each slot down to its own drum.",
    "Stretch from the two middle tracks to the right for RANGE. The wider lanes leave space to hold one attack still during the other sweep."),
"P013-A": (
    "Drive four drums and patch VALUE to filter cutoff. Set RANGE near 100 ms and delays to 10, 40, 20 and 60 ms. Set CV3 to 3 V and CV4 to 4 V. Strike and listen for the filter to follow THREE and then reach FOUR after TWO. Read each winning voltage after 2 ms.",
    "Trade DLY2 and DLY3 without touching CV2 or CV3. Trace each knob to the correct drum with all eight leads fitted. Tie THREE and FOUR, then separate them. Reject a missing selection or an earlier winner. KILL should return VALUE to zero.",
    "Consider A for a melody shaped by strike order. Defer timing-critical use. FOUR should win an exact tie with THREE. At 50 ns spacing the circuit model still selects an earlier voice in 26 of 60 orders. Every distinct last event remains required.",
    "Set the staggered CV knobs from above before playing. Follow the common vertical axes through the tight bank to the drums. Check the longer reach up to CV2 and CV4.",
    "Reach down from each delay to a straight line of four CV knobs before the plugs. This supports retuning during a repeated roll. RANGE is separate at far right."),
"P013-B": (
    "Set RANGE to 100 ms and DLY2 to one quarter. Drive MIRROR on alternate strikes, stable at least 50 µs either side of STRIKE. Listen for TWO near 25.6 ms then 74.7 ms. Change MIRROR mid-stroke and wait for the next attack to reverse.",
    "With all four leads in, slide DLY3 past DLY2. Call the next order with MIRROR low and then high. Reject confusion between the two drums or more than one END per completed run.",
    "Choose B for a reversible fill while keeping Core’s four settings intact. The gate direction is captured but the faders remain live. Test both extremes for lost crossings.",
    "Patch MIRROR at the top before STRIKE and KILL. Move the inner pair beneath RANGE while checking the two outer lamps for accidental movement.",
    "Keep the direction cable on the left and change the timebase on the right. Sweep from FOUR back to ONE for the reversed phrase."),
"P014-Core": (
    "Patch GATE from a sequence of 40, 120 and 80 ms notes 300 ms apart. Set FIRST to 60 ms, SCALE halfway and CEIL high. Reset. Send COPY to a voice and LEN to a meter. Expect 60, 40 then 120 ms after loading. Lower CEIL before the next long note.",
    "Turn CEIL while holding SCALE and reset without touching FIRST. Reject a changed opening note. On another run interrupt a long copy with a new rise after a valid gap. Expect exactly one CUT.",
    "Choose Core for articulation one note behind the fingers. Raising CEIL after recording has stopped cannot lengthen that note. Leave at least 5 ms high and 5 ms low for the handoff.",
    "Set FIRST in the lower of the two lanes and lift the right finger from SCALE to CEIL. Read COPY, LEN and CUT down the left.",
    "Park FIRST high on the left. Turn CEIL from the right while riding SCALE in the centre. The full record and playback group sits over the output row."),
"P014-A": (
    "Send COPY to a rim and CUT to a contrasting tick. Set CEIL high, raise SCALE fully and select END on REST. Start each run by recording a 120 ms note at GATE. Wait 300 ms after its release. Send a 20 ms gate and time the rest from its rising edge. In the first run leave GATE low after that pulse and listen for the rim at about 181 ms. In a separate run follow the 20 ms gate with 70 ms low and attack again at 90 ms. Expect CUT alone at that attack and no rim from the interrupted rest.",
    "Hold SCALE, switch REST between phrases and lower CEIL for the next recording. Return to GATE mode and reset. Reject a shifted FIRST, a marker on an interrupted rest or a double strike.",
    "Choose A to play the silence left by the preceding note. Core sustains the borrowed gate instead. Leave REST settled across loading to avoid an ambiguous mode.",
    "Reach from CEIL through SCALE to REST below it. Leave FIRST on the other side and verify the lower throw with CUT patched.",
    "Set REST above CEIL before playing. The lever is clear of the bottom leads, useful for alternating full gates and delayed ticks."),
"P014-B": (
    "Send COPY to a voice and CHANGE to a bipolar accent input. Set CEIL high. With GATE low, pulse RESET to clear both memories before each run. Play 40, 120 and 80 ms gates with attacks 300 ms apart. Read LEN and CHANGE 5 ms after each release. Expect +1, +2 then −1 V on CHANGE. Set CEIL to 100 ms, reset both memories again and repeat the sequence for +1, +1.5 and −0.5 V.",
    "Ride SCALE while lowering CEIL before the long gate. Trace the signed output separately from CUT and reset both memories. Reject a changed FIRST or an old difference surviving reset.",
    "Choose B to accent a jump in length even when Core would play the same final width. The first reading subtracts zero. Ignore the brief transfer through zero at release.",
    "Reach for CEIL above SCALE while CHANGE leaves at the very foot of the stack. Locate its long label below FIRST before inserting the lead.",
    "Hold the length multiplier with the left hand and trim capture with the right. Compare LEN and CHANGE across the lower row with CUT between them."),
"P015-Core": (
    "Reset, clock CLK and number beats from one. Send BASE to a click, HIT to a drum and ACC to a meter. With all weights full and THRESH at 1.875 V expect hits on 6, 10, 12, 14 and 15. Drop DIV7 and bring it back until beat 14 returns.",
    "Turn THRESH while raising DIV7. Keep DIV5 still and count fifteen BASE pulses. Reject an obscured seventh track, a moved fifth weight or an extra HIT between beats even if ACC moves.",
    "Pick Core to hear coincidences over a repeating 210-beat cycle. Keep the sum at least 75 mV from the trip point for a clear comparison. A move during settling can land on either decision.",
    "Pull down from DIV7 to THRESH. Stagger the plugs below the turn so each label can be read past the next cord.",
    "Approach THRESH from beyond DIV7. The left column keeps both outgoing rhythm leads away from the moving hand."),
"P015-A": (
    "Use equal full weights with THRESH at 1.875 V. Patch BASE to a click and HIT to a low drum. Reset and count the next CLK rise as beat one. Send both SHIFT pulses between beats three and four, with a low gap between them. Expect one queued move. Beat four combines 2 and 5. Beat six combines 2, 3 and 7. Listen for the earlier accent.",
    "Raise DIV7 while turning THRESH and watch ACC. Verify DIV5 stays put. Queue another move then reset before CLK. Reject a carried shift or an extra BASE pulse.",
    "Choose A to roll the slow accents over an unchanged two and three. The skipped phase does not make an intermediate strike. Leave time to distinguish a queued request from the clock edge.",
    "Find SHIFT as the third jack from the left on the lower zigzag. Keep the two slow faders visible while turning the dial underneath.",
    "Follow the third socket down from CLK for SHIFT. Leave the cable hand there while fading the long divisions towards the right-side threshold."),
"P015-B": (
    "Patch SOFT to a quiet drum and HIT to a loud one. Reset and clock fifteen beats with full weights, LOW at 0.625 V and THRESH at 1.875 V. Hear soft strokes on 2, 3, 4, 5, 7, 8 and 9. Expect hard strokes on 6, 10, 12, 14 and 15.",
    "Watch ACC while turning THRESH and raising DIV7 without bumping DIV5. Raise LOW clearly above THRESH. Reject a surviving soft hit, a simultaneous pair or confusion between the two drum leads.",
    "Pick B when single divisions deserve a second voice. Core leaves these beats silent. Keep at least 150 mV between the two settings when testing the reversed window.",
    "Pinch the two thresholds beneath opposite ends of the bank. Trace SOFT to the last upper jack of the zigzag before sweeping DIV7.",
    "Move down from THRESH to LOW on the right. Use the two adjacent output names at the foot of the left stack to check the split by ear."),
}
