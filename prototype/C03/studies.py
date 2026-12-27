"""Playing events and separate falsification targets."""

# Action, mechanism, timing, initialization, reset, priority, limits, idle.
BASE = {
11: ("Displace the second drum while maintaining the first",
     "Integrate a tempo current, sample a displaced threshold and remember its first crossing.",
     "After a boundary, hold the new target during erase. UP fires once between the floor and ceiling. PAIR combines the two pulses.",
     "POR holds reset. Start with a DOWN after the RUN delay.",
     "RESET parks integrator and latches, mutes both hits and starts a new phrase on release.",
     "Reset wins. Changes inside the aperture can belong to either beat. Set RATE independently of MOVE.",
     "Limit the held target to 4.49…95.51% using two extra comparators. Excess input can saturate the adder.",
     "Empty MOVE contributes zero. At rest UP is low."),
12: ("Pull a square wave toward a reference and hold its tuning",
     "Phase II drives a series resistance into storage. A follower isolates the oscillator. ERROR subtracts the rate setting.",
     "Track reference rises at 4…5 Hz. Wait for acquisition before selecting HOLD. Switch filter time constant 10 ms.",
     "Allow the loop to precharge from RATE. Hold RESET for 1 s at a central setting before enabling the divider.",
     "RESET inhibits VCO, clears dividers and connects RATE to storage even in HOLD. Hold for at least 1 s.",
     "Reset overrides HOLD. HOLD isolates corrections after debounce. Coincident phase edges should shorten the correction pulse.",
     "Control is limited by detector rails. End settings can stall the oscillator. ERROR can approach either 5 V polarity.",
     "Without REF the detector can pull low. Enter HOLD before interrupting the reference."),
13: ("Order four independent attacks from a common stroke",
     "The falling edge of a discharge window arms a slope. Four crossing memories reject subsequent recrossings.",
     "Allow 2 ms between strokes and ≥0.5 ms high and low. One 0.7 ms pulse per voice. END starts about 70 µs after the fourth flag.",
     "Keep sweep at zero until a fresh STRIKE rise.",
     "KILL immediately clears voices, timing, sweep and END. Release requires another stroke.",
     "KILL wins. A new STRIKE cancels pending events, ending any pulse still high so the same voice can fire again. Equal delays may start together.",
     "The sweep stops at +5 V. Endpoint resistors keep all four thresholds inside the ramp. Live moves can advance a pending event.",
     "No repeated events at the top. Moving a fired control does not rearm it."),
14: ("Copy the last complete width onto a new articulation",
     "Integrate high time up to a ceiling, save on release, then play a separate ramp against a snapshot on the next rise.",
     "Use ≥5 ms highs and ≥5 ms gaps. After a 1.54 ms loading interval the copied duration starts. CUT flags an interrupted copy.",
     "Until the first completed interval, select FIRST. The first width still passes through SCALE.",
     "RESET clears both ramps and memories. A level already high on release cannot complete a note without a new attack.",
     "Reset wins over attack. Sample old busy before discharging playback. At the exact expiry boundary CUT is indeterminate.",
     "Record at most CEIL. Playback extends to 300 ms with a minimum comparator floor near 4.3 ms.",
     "The last LEN remains available between strokes subject to drift. A stuck high reaches the ceiling but does not save."),
15: ("Turn coincident divisions into weighted accents",
     "Advance four independent residues, present one flag word, average the live weights and read the settled comparator.",
     "Accept 0.5…100 Hz with ≥1 ms high and low. Update flags within 10 µs, sample 200 µs later and emit 1 ms BASE and any hit together.",
     "Hold all enables low through boot and reference settling. Initialise every residue to zero.",
     "RESET clears residues, pending work, switches and gates at the next service tick. A new rising CLK is beat one.",
     "RESET beats CLK, including during settle. BASE marks a completed decision. A weight changing in the last 200 µs can affect either decision.",
     "Each term contributes at most 1.25 V nominal. The strict comparison is undefined inside the analog error band.",
     "ACC remains live under the last flag mask. Stopping CLK does not repeat the gates.")
}

CHANGES = {
"P011-A": (2,"Cycle one reads LATE plus signed MOVE. Cycle two reads EVEN minus signed MOVE. Toggle parity after sampling, reset to odd."),
"P011-B": (2,"SYNC replaces the internal clock. A DOWN freezes elapsed time for capture. RAMP and UP share the resulting normalized phase. A shortened cycle cancels an unfired UP. If a clock is missing the sweep reaches full scale and only one UP may sound."),
"P012-A": (5,"ONE returns LOCAL, TWO returns HALF. Move DOUBLE only under reset and allow 50 ms for settling. A live change can inject an extra feedback edge."),
"P012-B": (2,"Measure each phase-low interval. Three successive returns below tolerance assert LOCK. Any prolonged error, reset or HOLD clears the history. The first interval after reset must start with phaseOK high."),
"P013-A": (5,"VALUE should follow the last voice to fire. Give the highest number priority only on a tie. A restrike cancels pending voices and keeps the last actual selection. KILL clears it."),
"P013-B": (5,"Capture MIRROR at the strike, with 50 µs setup and hold. High reverses every live delay before comparison for this stroke only."),
"P014-A": (5,"Sample REST about 69 µs into loading. END mode suppresses COPY until natural expiry, then sends a 0.7 ms marker. An interruption emits CUT alone."),
"P014-B": (2,"At release transfer old LEN to prior before storing the new width. CHANGE can visit zero during transfer. Read the signed difference after 4 ms."),
"P015-A": (5,"SHIFT rises coalesce into one bit. Apply it before the ordinary increment on the next CLK, including the same timestamp. Reset cancels the bit."),
"P015-B": (5,"Read both comparators in one word. A hard decision inhibits SOFT. LOW at or above THRESH disables the soft window.")
}

# Patch, risk, experiment, criterion, calculation and its scope.
CASES = {
"P011-Core": ("Patch DOWN to a kick and UP to a rim. Sweep LATE with MOVE empty.",
    "A live threshold could lose a stroke or retrigger a drum.",
    "Tune DOWN to 2 Hz. Hold LATE at a quarter, half and three quarters, then move across the running ramp.",
    "One UP per interval near 125, 250 and 375 ms within 5 ms after calibration. DOWN interval changes by less than 1 ms.",
    "Midpoint delay","1.54 + (500 − 1.54) × 0.5",250.77,"ms","Nominal erase, stopped ramp during erase"),
"P011-A": ("Put alternating snares ahead of and behind centre. Set both positions halfway and patch a steady +1 V MOVE.",
    "A parity race could select the same lane twice.",
    "Use full positive DEPTH at 2 Hz. Reset after an even beat and repeat while reversing DEPTH.",
    "Expect 70% then 30% within two percentage points, always restarting with the late stroke for positive depth.",
    "Even target","(2.5 − 1) / 5 × 100",30,"%","Positive unity depth and settled wipers"),
"P011-B": ("Drive a swept filter from RAMP and a drum from UP. Follow a 400 ms clock with a 500 ms interval.",
    "A saturated previous ramp loses its timing information.",
    "Set 75% LATE, zero depth. Move RATE while patched. Test 400, 500 and 200 ms intervals, a 3 s gap and RESET. Repeat with both leakage signs and observe all five height switches during the returning DOWN.",
    "After 400 ms get one UP near 300 ms within 8 ms at 3.75 V ±0.10 V on RAMP. After 500 ms cancel the pending UP at 200 ms. Verify one sweep through a gap, no write at the returning edge, then acquisition on the next complete valid period.",
    "RAMP at UP","5 × [(.30077175 − .003087) / (.400 − .003087)]",3.75,"V","Zero modulation, shared phase, ideal hold and divider"),
"P012-Core": ("Clap a 4 Hz reference into REF. Listen to LOCAL and watch ERROR while changing inertia.",
    "Tuning spread or loop oscillation can prevent capture.",
    "Step 4 to 5 Hz at both inertia ends. Enter HOLD before a 1 s gap, then restore tracking.",
    "Require 1:1 within 1% for eight periods by 15 s, faster settling at minimum inertia, and less than 5% drift in HOLD.",
    "VCO request","5 × 64",320,"Hz","ONE feedback at the faster endpoint"),
"P012-A": ("Follow a drum at twice its speed while HALF marks the original beat.",
    "The faster demand may exceed the upper VCO range.",
    "Select TWO during reset, feed 4 then 5 Hz and repeat with ONE. Include a missing beat in HOLD.",
    "After 15 s count 16 LOCAL rises per eight reference periods in TWO and eight in ONE, with no extra HALF pulse on reset.",
    "Required upper frequency","5 × 2 × 64",640,"Hz","Half-rate feedback"),
"P012-B": ("Patch LOCK to an accent enable and make the drummer drift at the edge of tolerance.",
    "Acquisition glitches can masquerade as consecutive good comparisons.",
    "At 4 Hz use half TOL. Insert two 2 ms phase errors, one 8 ms error then three 2 ms errors. Repeat through COAST.",
    "At the detector, only the final third good return asserts LOCK. Clear within 7 ms of a prolonged error and immediately upon debounced HOLD.",
    "Half tolerance","−100 ln(1 − (2.5 / 11) / 5)",4.652,"ms","100 ms RC with full 5 V logic swing"),
"P013-Core": ("Place four percussion strokes at 10, 40, 20 and 60 ms and patch END as a cue.",
    "An old pending crossing or a delayed END might survive a second strike.",
    "Tune using a 100 ms sweep and strike once. Strike again 30 ms into a new run. Repeat the restrike during END and with all four flags held high well beyond END.",
    "Hear ONE, THREE, TWO, FOUR within 2 ms of each setting then one END. No old event at 40 or 60 ms in the interrupted run. No END after reload until the new fourth voice.",
    "New fourth event","30 + 60",90,"ms","Measured from the original strike, settings include reload"),
"P013-A": ("Patch VALUE to a filter. Set the third knob to 3 V and the fourth to 4 V.",
    "Overlapping winner windows might bridge two knob outputs.",
    "Use the four reference delays, then tie THREE and FOUR. Sweep the separation through ±250, ±20, ±2 and ±0.5 µs. Fire FOUR, THREE and TWO 0.5 µs apart. Repeat all voice orders at 0.05 µs spacing and check for a missing or early selection. Move the winner, restrike just before and after completion, during END and after END. Assert KILL during selection.",
    "VALUE follows 3 V after THREE and 4 V after FOUR within 30 mV after 2 ms. An exact tie chooses FOUR. Every distinct group must leave its last voice selected even on restrike. The three-way test must select TWO. No old END may return after reload. KILL returns to zero.",
    "Loaded fourth knob","4 × 1000 / (1000 + 2.2 + 0.35)",3.9898,"V","kΩ, provisional switch resistance"),
"P013-B": ("Drive MIRROR every other stroke. Use a quarter-travel DLY2 and a 100 ms sweep.",
    "A moving direction gate could invert pending delays mid-stroke.",
    "Toggle MIRROR halfway through a stroke and hold through the next. Repeat with equal delays and restrike during END and after the completed sweep.",
    "The first TWO stays near 25.6 ms and the next near 74.7 ms within 2 ms. Exactly four voices fire per uninterrupted run. No repeated END on the next reload release.",
    "Reflected delay","0.154 + 100 × (0.75 + 0.01) / 1.02",74.664,"ms","At maximum RANGE"),
"P014-Core": ("Play 40, 120 and 80 ms gates spaced 300 ms apart. Set FIRST to 60 ms at unity scale.",
    "A short gap can corrupt the held width or miss CUT.",
    "Use maximum CEIL. On a separate run shorten the third input to 20 ms at 600 ms, release at 620 and attack again at 630. Also raise CEIL from 40 to 120 ms after 60 ms of a 90 ms gate.",
    "Widths 60, 40 and 120 ms within 12 ms, allowing acquisition latency. The extra attack ends COPY and gives exactly one CUT. The ceiling test must retain 40 ms until release.",
    "Second stored voltage","0.120 × 5 / (2 MΩ × 100 nF)",3,"V","Before comparator and hold errors"),
"P014-A": ("Turn a 120 ms held articulation into a rest at 1.5× scale.",
    "An interrupted rest could falsely announce its natural end.",
    "Select END, store 120 ms then wait through one rest. In a separate run play a 20 ms input to start that rest and attack again at 90 ms, after 70 ms low.",
    "One short COPY near 181 ms within 20 ms on the full rest. Only CUT at 90 ms for the interrupted one.",
    "Playback threshold","120 × 0.025 × 1.5",4.5,"V","Matched nominal ramp slopes"),
"P014-B": ("Use CHANGE to accent the jump from 40 to 120 ms and soften the fall back to 80 ms.",
    "Transfer overlap can make both stores equal.",
    "Measure CHANGE 5 ms after each fall with high CEIL. Repeat at a 100 ms ceiling and after reset.",
    "At high CEIL see +1, +2 then −1 V within 0.2 V. With limiting see +1, +1.5 and −0.5 V. Reset both memories.",
    "Last difference","(80 − 120) × 0.025",-1,"V","Latest minus prior, input widths in ms"),
"P015-Core": ("Listen to BASE and HIT with equal full weights and a 1.875 V threshold.",
    "Transient sums at a mask change could add an extra beat.",
    "Reset, count fifteen edges and compare ACC before and after the sampling point at 100 Hz.",
    "HIT only on 6, 10, 12, 14 and 15. Fifteen BASE pulses. No early decision during settling.",
    "Beat six","(5 + 5 + 0 + 0) / 4",2.5,"V","Residues for 2 and 3 both zero"),
"P015-A": ("Advance the two longest accents just before beat four. Keep DIV2 and DIV3 playing.",
    "An extra increment can leak into the short divisions.",
    "At full weights pulse SHIFT twice between beats three and four. Compare with no shift and a simultaneous reset.",
    "Both requests coalesce. Beat four has 2 and 5. Beat six has 2, 3 and 7. Reset restores unshifted numbering.",
    "Shifted sixth beat","3 × 5 / 4",3.75,"V","One queued extra count"),
"P015-B": ("Send single divisions to a soft drum and coincidences to the main drum.",
    "Window overlap can double-trigger the drums.",
    "Set LOW to 0.625 V and THRESH to 1.875 V with full weights. Count fifteen beats then raise LOW above THRESH.",
    "Soft only on 2, 3, 4, 5, 7, 8 and 9. Hard on 6, 10, 12, 14, 15. Never both. Raising LOW silences SOFT.",
    "Soft margin","5 / 4 − 0.625",0.625,"V","Beat seven, equal nominal weights")
}


def story(key):
    values = list(BASE[int(key[1:4])])
    if key in CHANGES:
        i, extra = CHANGES[key]
        values[i] += " "+extra
    if key=="P011-B":
        values[1] = "Time each interval with fixed current. Divide elapsed voltage by the last valid height, then compare that normalized sweep to a held position."
        values[3] = "Reset loads 0.902 V and parks the sweep. After RUN qualification wait for a fresh SYNC rise or the first internal tick."
        values[7] = "MOVE defaults to zero. Without a cable RATE sets the internal clock. A static patch supplies no new DOWN."
    if key.startswith("P013"):
        values[2] += " On reload clear playback, retire the previous flags, then sample quiescent. If anything remains pending, suppress the new sweep and retry with a fresh strike."
    return values

DETAIL = {
11: """The RATE voltage adds to 0.5 V through 100 kΩ and 1 MΩ legs with 51 kΩ feedback. The resulting −0.51(RATE + 0.5 V) drives 1 MΩ into the virtual earth of a 100 nF integrator. Slope is 2.55…28.05 V/s, so the full crossing takes 1.961…0.178 s before overhead. The full detector removes drive. A 22 kΩ / 100 nF shot discharges through 1.5 kΩ and a switch while three parallel limited arms charge the common 300 nF target from the buffered sum. Sample at the end of this aperture. At 2 Hz, set RATE near 1.47 V, then trim by ear or count periods. For the free pair DOWN fires before erase. In the synchronized version this RATE path only generates the normal clock, with a separate period integrator described below. UP lasts about 700 µs.

The DEPTH track runs between inverted and direct MOVE, so its wiper nominally gives (2p − 1)MOVE. A 1% travel error at centre adds 40 mV for a 2 V input. The internal sum spans −2…7 V. Add equal +5 V legs to both comparison inputs, keeping them near 1.5…6 V. Independent 100 kΩ / 4.7 kΩ dividers set the earliest and latest crossings. A latched event prevents a second crossing from refiring UP. Hold leakage still moves the crossing, particularly below 1 Hz.""",
12: """Use phase comparator II at 5 V. Connect 100 kΩ from R1 to ground, leave R2 open and use 10 nF C0G between the timing pins. Read the 5 V centre curve as an order-of-magnitude estimate around 500 Hz. Six positive-edge toggles divide by 64, then one more gives HALF. Feeding 4…5 Hz straight into the VCO tuning problem would require a much larger timing product. Here the loop asks for 256…320 Hz at the oscillator. In the absence of offset or a direct feed from RATE during tracking, the fader sets the initial frequency on reset. ERROR reports control displacement relative to RATE.

Pin 13 sources or sinks through 4.7 kΩ, the strapped 10 kΩ track and the isolation switch to sense. Put another 4.7 kΩ from sense to the four parallel 10 µF reservoirs. The follower reads sense, giving immediate correction I × 4.7 kΩ as well as the integrated change. At assumed 350 Ω switch resistance and zero detector resistance the driven time constants are 390 and 790 ms. When floating, sense follows the stored voltage. HOLD disconnects the detector and retains this slower term. Engaging during correction drops the instantaneous step. Engage at settled phase before losing REF.

A 2.2 kΩ preset path with 350 Ω switch needs about 705 ms for 0.1% at nominal capacitance. At 44 µF, 2.222 kΩ plus 350 Ω needs 782 ms. A 1 µA leak loses 25 mV/s at 40 µF and 50 mV/s at 20 µF. At 4 Hz and ÷64 that latter loss gives 3.91% drift at 200 Hz/V and 5.86% at 300 Hz/V. See [loop evidence](evidence.md#flywheel-loop) for the simulated edge states and failed tuning corners. Capture, float leakage and HOLD remain conditional.""",
13: """A difference stage forms RANGE − 5 V. Add the −0.5 V equivalent through a 1 MΩ leg before restoring polarity. Through 1 MΩ into 10 nF the negative drive makes a full sweep in 50/(5.5 − RANGE) ms with RANGE in volts. Reload is 0.7 × 22 kΩ × 10 nF ≈ 154 µs. Each 10 kΩ setting arm meets two 1 MΩ legs to reference and ground, giving (p + 0.01)/1.02 of full scale. Set p = 1.02(t − 0.154)/100 − 0.01 for a desired t in ms at the slow end. Use about 9.04%, 39.64%, 19.24% and 60.04%.

On reload immediately clear active shots and inhibit play. After about 35 µs the 51 kΩ / 1 nF retirement guard clears the old flags. Before starting a fresh sweep require all four flags and both completion requests and timer outputs low. Each fresh crossing sets its own flag even if the control moves back. Only a fresh all-four edge starts the resettable 10 kΩ / 10 nF delay. Its falling edge requests END with play and all four flags high. Both timers reset when play stops. See [restrike evidence](evidence.md#fan-selection). Verify Schmitt delay with the actual thresholds. At minimum sweep a 49 mV margin above zero gives about 89 µs after reload before the first crossing. Independent resistor and capacitor tolerances can move absolute times by over 6% before drive error. Calibrate the timing experiment from the observed slope.""",
14: """Charge from −5 V through two 1 MΩ resistors into 100 nF. The recording and playback slopes are each 25 V/s nominal. The first falling within edge sets capped, removing charge until opened goes low. Raising CEIL again cannot resume integration. A lower CEIL reached mid-note freezes the existing value without discharging it. CEIL through 4.7 kΩ with 100 kΩ to +5 V gives (100 CEIL + 23.5)/104.7 V. At the next rise, use the chosen basis voltage across SCALE and add half the basis via a buffered divider. Store the result before starting playback. The playback peak is 7.5 V, leaving 3.8 V to the assumed rail. At 7.5 V into 1 kΩ peak dissipation is about 56.3 mW. The minimum of 5 × 2.2/102.2 V gives 4.31 ms. Triggering COPY directly from the live LEN would let the end of a short note change its own playback.

A 100 kΩ / 1 nF extension keeps record erase off across save handoffs. Reject any overlap at the fastest guard corner. The 22 kΩ / 100 nF attack lasts 1.54 ms nominal and also clears playback. Its 1.448 ms short corner exceeds the 1.353 ms required by the 1.5 kΩ playback erase. The 1 kΩ width store needs only 0.980 ms at the same assumed switch corner. An early attack samples busy before the short clear interval and reports CUT. The two independent RC products can scale duration by (1.01 × 1.05)/(0.99 × 0.95) = 1.128 before offsets. Reject a unit missing the width targets and measure both slopes before choosing a tighter capacitor grade. An attack arriving during save is outside the gap limit.""",
15: """Emit one latched 4-bit mask. Each high connects its buffered 0…5 V fader through a switch and 100 kΩ to the inverting summer. Four parallel 100 kΩ feedback resistors give 25 kΩ. A second inversion restores positive ACC. With 350 Ω on-resistance one full term becomes 1.246 V. The 22 pF feedback capacitors give 0.55 and 2.2 µs time constants. Nine slow time constants cost 19.8 µs before comparator delay. A 10 kΩ pull to 3.2 V into an assumed 50 pF adds about 2.3 µs to 99%. Scope both collectors before relying on the 200 µs sample.

Bias each comparator input toward +5 V through equal 100 kΩ legs. A ±5 mV comparator allowance becomes ±10 mV referred to ACC. Allocate another 15 mV for the two divider errors, 20 mV for two resistor ratios, 18 mV for switch loss and 10 mV for other offsets. Require ≥75 mV decision margin and avoid endpoints for silence or full-scale guarantees. Holding the flags until the next beat leaves the faders audible as a live ACC change without generating an extra HIT. The [controller budget](evidence.md#controller-startup) treats boot current and reservoir charging as separate physical holds."""
}

def detail(key):
    return DETAIL[int(key[1:4])]


LIMITS = {
"P011-Core":"At 2 Hz a 65.7 mV/s warm leakage screen gives 372.95…377.85 ms at 75% before other errors. Hot insulation remains unknown. Discharge, threshold and switch errors add separately. A 1 ms change in DOWN while sweeping LATE points to coupling into RATE.",
"P011-A":"Delay parity by 10 kΩ × 1 nF after erase release to isolate the finished sample. Limit complementary-switch contention with two 10 kΩ paths. A 5 V difference then drives at most about 0.25 mA. Check for a race between hold opening and parity change.",
"P011-B":"Send a 1.54 ms tick through 1.5 kΩ to TN. With SYNC patched, RATE no longer sets time. Use 100 kΩ over 10 kΩ to divide −REF by eleven. The 2 MΩ and 100 nF elapsed integrator rises at 2.273 V/s. Freeze on DOWN for 1.54 ms, isolate for about 7 µs then erase for 1.54 ms. The 100 kΩ / 1 nF DOWN extension must bridge the handoff. Sample only with history and a height between 0.224 and 5 V, nominally about 102…2203 ms total. The first timeout clocks expired high. Both live timeout and expired block capture. Clear expired only on reset or in the trailing window after erase falls (10 kΩ / 1 nF). A downward leak cannot make an expired interval valid. The retained voltage still drifts. At reset or below the safe denominator floor select 5 × 22/122 V. Ground the sweep throughout blanking. AD734 forms 5 × min(elapsed, height)/height while elapsed itself keeps counting up to 5 V. With no MOVE the next UP is at 3.087 ms + p × (Tprevious − 3.087 ms) within the limits. For 400 ms that is 300.772 ms at 75%. A later SYNC starts fresh even if the previous UP was cancelled. Reject bounce, clamp glitches and slow recovery after a gap. See [period evidence](evidence.md#elastic-storage-and-period) for transfer and hot limits.",
"P012-Core":"A 50% lower centre frequency would put 320 Hz above centre. Do not extrapolate a linear 5 V characteristic from the 10 V curves. Map tuning before interpreting settling. A static reference can drive the control to an endpoint.",
"P012-A":"HALF feedback requests 512…640 Hz. Even the approximate centre estimate cannot establish the upper boundary. Reject a unit that stalls or slips during a 4→5 Hz step. Logic selection under reset avoids a fractional feedback cycle.",
"P012-B":"Pin 1 low charges 100 nF through 1 MΩ toward logic high. Compare against TOL/11. Delay discharge by a nominal 69 µs so a rejected interval still holds all three registers clear at its return. Allow at least 1 ms between comparisons for discharge. A 25 nA comparator current through 1 MΩ could move the threshold equivalent by 25 mV, about 0.53 ms near mid-setting. At zero TOL do not infer lock. Loss of both clocks can leave stale history until reset.",
"P013-Core":"Four crossing flags must all clear before the new sweep. At 30 ms the old ONE and THREE have sounded. The replacement ONE and THREE land near 40 and 50 ms. Probe TWO and FOUR separately to reject false positives at similar times.",
"P013-A":"Six pair latches sample the slightly delayed higher-numbered flag on each lower-numbered rise. If already high the lower voice fired later. Otherwise the higher wins once present. The 4.7 kΩ / 22 pF paths delay these comparisons about 72 ns at half supply before logic and load. Compare ONE against TWO, THREE against FOUR, then the two selected voices. A lone fired voice advances automatically. The two-stage choice selects exactly one fired voice for settled comparison bits even in a cycle. Sample after the last overlapping 3.26 µs window falls with about 0.69 µs extra delay. Require the four window delays, three comparison delays, pending and freeze low too before rearming. Keep selection until another hit or KILL. Each 2.2 kΩ arm limits a two-source conflict to ≈1.15 mA. All distinct voices still require last-event behavior. At 0.05 µs the model still selects an earlier voice in 26 of 60 orders. The [bounded arbitration proposal](evidence.md#fan-selection) needs an owner decision. Physical resolution remains open.",
"P013-B":"Select the buffered live level or +REF minus that level with complementary switches and 10 kΩ guards. Mirror is sampled at strike, ahead of the 154 µs discharge. A 0.1% pair mismatch near full scale can cost 10 mV, about a fifth of the endpoint margin. Qualify both ends and the sampling aperture.",
"P014-Core":"For 120 ms at unity the adverse RC ratio alone permits 135.3 ms. The proposed ±12 ms test can reject a tolerance corner. At high CEIL measure the clipping knee independently from the playback slope.",
"P014-A":"A separate end latch triggers only the first qualified expiry after load. Interrupt at 90 ms to test that dropping busy cannot produce an end marker. The maximum nominal 300 ms copy can reach 338 ms under the independent RC screen.",
"P014-B":"Two successive 1.4 ms shots copy old LEN to prior then save the record. A 7 µs nominal transfer gap and 69 µs trailing guard leave roughly 2.12 ms nominal in a 5 ms gap for record discharge. At both long RC corners and 0.2 ms total guard allowance, 1.83 ms remains versus 1.353 ms required. Inspect the handoff for charge loss. Two opposite 12.43 mV/s drifts can add 24.86 mV in a second. At a 100 ms limit choose CEIL ≈2.38 V.",
"P015-Core":"The 210-beat cycle repeats only after all four residues return to zero. At beat 210 all weights contribute. At 100 Hz the 200 µs wait consumes 2% of the period. A 1 ms pulse still leaves 9 ms before the next decision.",
"P015-A":"Advance the long residues by two modulo five and seven on the queued clock. A decoded zero skipped during that extra advance never creates an intermediate pulse. Scope BASE around coincident SHIFT and reset to detect accidental double evaluation.",
"P015-B":"A single read makes hard and soft mutually exclusive. LOWOK alone routes SOFT. A reversed window disables SOFT when the hard comparator is monotonic. Use at least 150 mV separation to avoid ambiguous reversed ordering near equal knob settings."
}
