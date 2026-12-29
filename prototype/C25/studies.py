"""Playing contracts and numerical witnesses. Values are scenarios for rejection tests."""

from collections import Counter


def study(n, v):
    a, b = v == "A", v == "B"
    timing = (
        "First qualified rise reads position 1. Subsequent rises advance modulo "
        + str({121: 5, 122: 5, 123: 4, 124: 4, 125: 6}[n])
        + "."
    )
    if n == 121:
        name = "Shoreline"
        gesture = "Sweep TIDE between two faders while RATE stays fixed."
        patch = "Put the high contour on snare, low contour on kick and CV on pitch. " + (
            "Pan with the polarity and size of DEPTH."
            if a
            else (
                "Raise REST3 to remove a drum stroke without losing its pitch."
                if b
                else "Move SEA with a slow triangle to exchange drum accents."
            )
        )
        tracks = {"V": "Set pitch and drum-test level at"}
        purpose = "Choose one side of the waterline"
        route = "DEPTH = CV − TIDE − SEA. Capture sign once after settling." + (
            " Drive signed distance continuously."
            if a
            else " Suppress both events under a raised REST." if b else " A close tie favours HIGH."
        )
        topology = "5:1 selector, weighted difference, biased comparator and D capture"
        outputs = "CV, HIGH, LOW" + (", DEPTH" if a else "")
        states = [
            ("Reset", "V1 live, both drums silent"),
            ("Arrival at or above", "HIGH only"),
            ("Below", "LOW only"),
            ("Mid-beat TIDE change", "Next decision changes, no retrigger"),
        ]
        calc = (
            "Comparator bias",
            "10 × 51 / (3 × 4000 + 51) × 1000",
            42.3201,
            "mV",
            "Input referred, nominal ratio. Negative trip favours ties.",
        )
        example = "1,4,2,5,3 V against 3 V gives L H L H H. The 3 V step is inside the positive preference band."
        risk = (
            "A moving threshold during capture can violate setup. Comparator drift can move a near tie."
        )
        procedure = "At 10 Hz use 1,4,2,5,3 V, TIDE 3 V, SEA grounded. Sweep the last step through ±100 mV around the boundary."
        criterion = "Require L H L H H at the set points and one pulse per arrival during the sweep. Accept either destination within 80 mV of equality."
        if a:
            states.append(("Between events", "DEPTH follows all three terms without a latch"))
            example += " At CV 2 V and SEA +0.5 V the pan control is −1.5 V."
            procedure += " Move SEA from 0 to +0.5 V at V3 and measure DEPTH."
            criterion += " At V3 require −1.50 ±0.06 V after 2 ms and no additional stroke."
            calc = (
                "Signed limit",
                "5 − 0 − (−2.5)",
                7.5,
                "V",
                "Reverse extreme is −7.5 V, 3.3 V rail margin before load.",
            )
        if b:
            states.append(("REST up", "Override both comparator destinations, keep CV"))
            example += " REST3 and REST5 give L H silence H silence with all five voltages."
            procedure += " Repeat with REST3 and REST5 raised before the lap."
            criterion += " In the second run require exactly three strokes, no pulse at 3 or 5, CV within 30 mV throughout settled steps."
            risk = "Contact bounce near the snapshot can admit a supposedly silent beat."
            calc = (
                "MASK discharge",
                "100 kΩ × 100 pF × ln(5/0.8)",
                18.33,
                "µs",
                "Provisional stray cap. Check Schmitt low before delayed capture.",
            )
    elif n == 122:
        name = "Bookends"
        gesture = "Change SPAN through four while playing HIT3 and keep RATE still."
        patch = (
            "Listen to HEAD and TAIL as two pitches. Drop HIT3 and let MEET articulate the centre. "
            + (
                "Send BACK to a hat and compare the reversed holes."
                if a
                else (
                    "Send a lone SHIFT between clocks, then reset the duet."
                    if b
                    else "Shorten the next phrase to remove that strike."
                )
            )
        )
        tracks = {"V": "Set common reading for position"}
        purpose = "Read the same row from two ends"
        timing = "At start or wrap commit the stable SPAN sector. Step both addresses on CLK, with independent enables."
        route = "HEAD = h + 1, TAIL = 1 + ((N−1−h−offset) mod N). Compare addresses, never voltages."
        topology = "Two dedicated 5:1 banks share five followers, with one return buffer per bank"
        outputs = "HEAD, TAIL"
        states = [
            (
                "Reset or first edge",
                "Opposite endpoints at the accepted length. Only an edge fires events",
            ),
            ("Ordinary edge", "Advance h modulo N. At h=0 commit length before decoding"),
            ("Events", "GO iff forward HIT, MEET iff indices coincide even with HIT off"),
        ]
        example = "At five, (1,5) (2,4) (3,3) (4,2) (5,1). Request four on beat 3. Each next lap reads (1,4) (2,3) (3,2) (4,1)."
        risk = "A span transition applied before wrap could index an inactive fader."
        procedure = "Request four during beat 3 of five. Log both readers and triggers for 13 clocks with HIT3 off and all faders distinct."
        criterion = "Only beat 3 meets. No forward strike at HEAD 3. No 5 after the first lap. Voltages within 30 mV after 2 ms."
        calc = (
            "Meet count",
            "solutions of 2h=N−1 for N=5,4,4",
            1,
            "event",
            "No offset across 13 clocks.",
        )
        if a:
            states.append(("Reverse visit", "BACK iff reverse HIT, independently of GO"))
            example += " With HIT2 alone, reverse accents land on clocks 4,8,12."
            procedure += " Set only HIT2 on."
            criterion += " Require GO at 2,7,11 and BACK at 4,8,12."
            calc = (
                "Independent reverse events",
                "one enabled contact × 3 laps",
                3,
                "pulses",
                "Every reverse address participates.",
            )
        if b:
            states.append(
                ("SHIFT", "Increase offset mod N and update only TAIL. No trigger without CLK")
            )
            example += " After reset at N=5, CLK then SHIFT gives (1,4). Next CLK gives (2,3)."
            procedure += " Separately restore five, reset, clock, shift and clock. Then apply RST with both requests."
            criterion += " Require 1/5 → 1/4 → 2/3 → 1/5, no SHIFT-only event, no reset trigger."
            risk = "Two simultaneous updates could pulse a transient meeting or defeat reset."
            calc = (
                "Extra reverse index",
                "1 + ((5−1−1−1) mod 5)",
                3,
                "position",
                "Second clock after an intervening SHIFT.",
            )
    elif n == 123:
        name = "Margins"
        gesture = "Pinch a pair closed and exchange which tip is higher."
        patch = (
            "Clock through four intervals while a slow triangle drives IN. Send FIT to cutoff and EDGE to an envelope. "
            + (
                "Raise FLIP to reverse the motion between the limits."
                if a
                else (
                    "Let GAP open a second voice in wide intervals."
                    if b
                    else "Use FLOOR and CEIL as the two outer voices."
                )
            )
        )
        tracks = {"LO": "First movable bound in column", "HI": "Second movable bound in column"}
        purpose = "Keep the incoming voltage between two movable limits"
        route = "FLOOR=min(U,V), CEIL=max(U,V), limited=min(max(IN,FLOOR),CEIL). EDGE follows strict outside."
        topology = "Dual selectors and four two-input diode servos, plus a translated window"
        outputs = "FLOOR, CEIL, FIT, EDGE" + (", GAP" if b else "")
        states = [
            ("Below / above", "Nearest endpoint, EDGE high"),
            ("Inside including exact endpoints", "Pass IN, EDGE low ideally"),
            ("Equal tips", "Fixed FIT. EDGE high unless IN equals both"),
            ("Crossed", "Exchange numerical roles without swapping labels"),
        ]
        example = "IN=3 V. With (1,4), (2,2), (4,1), FIT gives 3,2,3 V and EDGE low, high, low."
        risk = "Near the crossing the two independent servos may exchange late. Offset or ripple can chatter EDGE."
        procedure = (
            "At IN 3 V move the first pair through (1,4), (2,2), (4,1) V. Include −5 V and +5 V at IN."
        )
        criterion = "Require sorted endpoints and FIT within 30 mV of ideal after 2 ms. Reject any inversion larger than 5 mV. Require correct EDGE beyond 60 mV from either boundary."
        calc = ("Worst bus pull", "(12+5)/21.78", 0.7805, "mA", "22 kΩ at −1%, before standby feedback.")
        if a:
            states.append(
                ("FLIP high", "FIT = FLOOR + CEIL − limited. EDGE stays on unreflected comparison")
            )
            example += " With FLIP high the same sequence gives 2,2,2 V."
            procedure += " Repeat with FLIP held and alternate its level on a stopped clock."
            criterion += " Require the reflected series within 45 mV. EDGE must stay unchanged."
            calc = ("Mirror transfer", "1 + 4 − 3", 2, "V", "First interval with FLIP high.")
        if b:
            states.append(("Any IN", "GAP = CEIL − FLOOR, live even when stopped"))
            example += " GAP gives 3,0,3 V."
            procedure += " Monitor GAP while changing only IN."
            criterion += " GAP must follow 3,0,3 V within 40 mV with ≤5 mV variation due to IN."
            calc = (
                "Gap after reversal",
                "max(4,1) − min(4,1)",
                3,
                "V",
                "Unchanged by the order of faders.",
            )
    elif n == 124:
        name = "Cross Stitch"
        gesture = "Align two heights in a column by eye and listen for JOIN."
        patch = "Drive two filters with LEFT and RIGHT and sweep X slowly. " + (
            "Hear SUM as a third stationary centre voice."
            if a
            else (
                "Hold STAY high halfway through a sweep and keep stepping."
                if b
                else "Match one column to add a pulse before the voices exchange."
            )
        )
        tracks = {"A": "Starting LEFT height in column", "B": "Starting RIGHT height in column"}
        purpose = "Trade voltage between the outputs"
        route = "W=(B−A)X/10 V, trade=2W, LEFT=A+trade, RIGHT=B−trade. JOIN samples unblended equality."
        topology = "Two banks, one differential multiplier, shared ×2 stage, sum and difference drivers"
        outputs = "LEFT, RIGHT, JOIN" + (", SUM" if a else "")
        states = [
            ("X=0 V", "A on LEFT and B on RIGHT"),
            ("X=5 V", "B on LEFT and A on RIGHT"),
            ("Clock", "JOIN when |A−B| <100 mV nominal before exchange"),
        ]
        example = (
            "A=1 V, B=4 V, X=2.5 V. W=0.75 V, trade=1.5 V. Both tips give 2.5 V and the total stays 5 V."
        )
        procedure = "Set 1 and 4 V, sweep X through 0, 2.5, 5 V. Then clock offsets of 0, 50 and 150 mV between the rows."
        criterion = "After 2 ms require each tip within 0.25 V of ideal and total within 60 mV of 5 V on the sweep. JOIN only at 0 and 50 mV in the second run."
        risk = "Multiplier offset affects individual endpoints even when the shared error cancels in the sum."
        calc = (
            "Trade error scenario",
            "2 × 10 V × 0.02",
            0.4,
            "V",
            "Rated-rail error scale alone can exceed target. Lower supply needs measurement.",
        )
        if a:
            states.append(("SUM", "Always (A+B)/2 independently of X"))
            example += " SUM reads 2.5 V even with X at either stop."
            procedure += " Check SUM at both stops and midpoint."
            criterion += " Require 2.50 ±0.03 V and ≤5 mV X feedthrough."
            calc = (
                "Mean mismatch",
                "(4−1) × 0.001 / 2 × 1000",
                1.5,
                "mV",
                "Opposite 0.1% midpoint arms, excluding offsets.",
            )
        if b:
            states.append(("STAY high", "Use captured X until low. Address and JOIN continue"))
            example += " Freeze X=2.5 V, change X to zero. A later 0/4 pair still gives 2/2 V."
            procedure += (
                " Hold at 2.5 V over the next 0/4 V pair for one second with X unplugged, then release."
            )
            criterion += " Require ≤30 mV change from drift in one second and return to 0/4 within 0.25 V after 2 ms."
            risk = "Charge leakage can change blend while both tracks keep stepping."
            calc = (
                "Hold drift",
                "0.5 nA / 19 nF × 1000",
                26.316,
                "mV/s",
                "Assumed combined leakage. For 5 V row difference this reaches both tips.",
            )
    else:
        name = "Footnotes"
        gesture = "Insert one bass event without slowing the six-note melody."
        patch = "Route LINE to cutoff, NOTE to bass and BACK to a hat. " + (
            "Hear the last two marked pitches on separate voices."
            if a
            else (
                "Promote a passing step with READ without moving its lever."
                if b
                else "Raise SET5 alone to hear a long held note."
            )
        )
        tracks = {"V": "Tune LINE and possible memory at"}
        purpose = "Write only on an underlined arrival"
        route = "Selected SET determines MARK versus BACK. Keep LINE independent of the write switch."
        topology = (
            "Six-way level bank, diode mask, captured choice and two-switch memory per held output"
        )
        outputs = "LINE, NOTE, MARK, BACK" + (", PREV" if a else "")
        states = [
            ("Reset", "LINE at 1, all memories discharged"),
            ("Marked", "MARK writes current LINE to NOTE, BACK quiet"),
            ("Ordinary", "BACK, retain memory, advance LINE"),
        ]
        example = "SET5 only, V5=4 V. Clocks 5 and 11 emit MARK, ten others emit BACK. NOTE at zero before clock 5, then at 4 V."
        risk = "Leakage or late acquisition may store a departing pitch."
        procedure = "Set only SET5, V5 4 V and all other steps zero. Run two laps at 10 Hz. Stop immediately after a mark."
        criterion = "Require 2 MARK and 10 BACK, always exclusive. NOTE within 30 mV of 4 V after 3 ms and drift below 30 mV over a second."
        calc = (
            "Minimum 0.1% acquisition",
            "ln(1000) × (1010+210) × 21 nF",
            176.98,
            "µs",
            "Provisional Ron, high C and R.",
        )
        if a:
            states.append(("Marked", "Copy NOTE to PREV first, open both, then sample LINE"))
            example += " PREV stays zero at 5 and becomes 4 V at 11."
            procedure += " Add SET1 at 1 V in a fresh run and inspect both writes."
            criterion += " After step 5 require PREV 1 V and NOTE 4 V within 40 mV. Reset both to within 10 mV of zero."
            risk = "Overlap can make both memories identical. PREV also inherits the old droop."
            calc = (
                "End of write",
                "0.7 × (37.4 + 100 + 37.4 + 100) kΩ × 10 nF",
                1.9236,
                "ms",
                "Nominal including blank and separation.",
            )
        if b:
            states.append(
                ("READ high at capture", "Treat as marked. Return to SET on next capture after release")
            )
            example += (
                " READ across clock 3 adds one MARK. Releasing before 4 immediately restores BACK at 4."
            )
            procedure += " Repeat, driving READ only over clock 3."
            criterion += (
                " Require 3 MARK and 9 BACK. NOTE reads V3 until V5. No off-clock pulse on READ changes."
            )
            risk = (
                "READ can arrive in the decision aperture. A late edge must never cause a second write."
            )
            calc = (
                "Recovery interval",
                "1000/10 − 0.262",
                99.738,
                "ms",
                "Time between nominal decision and next clock at 10 Hz.",
            )
    experiment = dict(procedure=procedure, criterion=criterion, risk=risk)
    return dict(
        name=name,
        patch=patch,
        gesture=gesture,
        timing=timing,
        tracks=tracks,
        purpose=purpose,
        route=route,
        topology=topology,
        outputs=outputs,
        states=states,
        example=example,
        calc=calc,
        experiment=experiment,
    )


ANALOG = """RESET combines cold start or RST with Qn wrap. The 100 kΩ × 1 µF READY ramp has a nominal 100 ms time constant. Discharge into the falling rail via the steering diode. The cross-coupled Schmitt NAND pair arms only after both raw and delayed CLK are low. Delay the rising step with 10 kΩ × 1 nF. WAIT rises for nominal 0.7 × 37.4 kΩ × 10 nF = 262 µs. Only WAIT AND VALID clocks pin 14. A D register sets SEEN on the falling WAIT edge via SAMPLE. The 10 µs VALID network prevents a first-event race. Hold Q0 on the first accepted rise, advance on the next one. Qn through a Schmitt RC resets the wheel but leaves SEEN set. Each lane requires Q and its own delayed copy. Deassert directly, assert after delay.

For each 10 µs RC, assuming thresholds between 0.25 and 0.75 of supply and ±1% R, ±5% C, rising delay spans 2.70–14.71 µs. Require <2 µs disable plus decode skew, wrap including reset within 60 µs, final bank valid by 100 µs and WAIT 200–350 µs. Verify all limits at actual temperature and rail including CD4017 drive resistance. Counter reset and the flip-flop clear must release ahead of another rise. Cold startup, short outages and coincident edges need bench testing. A transition during reset can truncate the current output."""

WINDOW = """The falling WAIT edge generates SAMPLE locally to clock the decision register and starts OPEN (100 kΩ, 10 nF, nominal 700 µs). WINDOW = OPEN AND RC-delayed OPEN. Require 0.50–0.90 ms effective pulse and stable register before opening. Validate recovery at both edges. True timer outputs are pins 13 and 5. Low RUN clears timers and state. For each falling-edge trigger drive A directly and Schmitt B through its own 10 kΩ and 1 nF from the same source. B rises only after A is high, stays high through the falling edge and returns low before reset release. Check B setup and hold, and require no event on release of clear (SCHS166F p. 2). Schmitt NAND equations use Y = NOT(A AND B). A register's unused complement stays open. Controls must be steady for 0.5 ms either side of arrival, and levers must finish bouncing ≥5 ms beforehand. Other arrivals can resolve either way. Reject a runt, double selection or extra event."""

PROCESS = """Use the rack processor recipe with internal flash and no USB load. At 12 MHz crystal drive each 15 pF leg contributes 7.5 pF in series. Allow 2.5 pF stray for a 10 pF target. Verify startup and drive with the 1 kΩ series part. TPS562208 gives 0.765(1+48.7/10)=4.49 V. After isolation AP7365 targets 0.8(1+3.01/1)=3.208 V. Keep the separate filtered ADC rail, per-pin bypass and internal 1.1 V power stage. Test dropout, inrush and sequencing including GPIO clamp backfeed. RUN has a 10 kΩ pull and 1 kΩ button path. BOOT pulls QSPI_SS low through 1 kΩ during service reset. Verify internal flash through SWCLK, ground and SWDIO with a target-compatible probe and powered rack. Verify cold reset after readback. No firmware provided.

Allocate GPIO0 CLK, 1 RST, 2 optional SHIFT, 3 local square, 4–8 HIT1–5 active low, 9–13 H1–5, 14–18 T1–5, 19 GO, 20 MEET, 21 optional BACK. Bias unassigned pads internally low. Use ≥4 mA drive for H. GPIO40/41 read RATE/SPAN. With 30 kΩ maximum source, series 1.01 kΩ and 10.5 nF, τ≤326 µs. Read each at 250 Hz with an initial discard and four conversions. Budget 20 µs per pair at 500 ksample/s (48 MHz / 96), 2500 conversions/s aggregate. Nominal code 3.2/4096=0.781 mV. Normalize between measured endpoints and clamp travel. Check ADC kickback, reference droop and nine effective bits. No DAC, both contours remain analog.

At 48 MHz use 2400 cycles per 50 µs service interval. Reserve 600 for input qualification, 800 for transitions, 500 for outputs, 500 margin. DMA collects ADC frames. Require two stable edge observations, a timestamp queue of 32 × 16 bytes in 16 KiB reserved SRAM out of 520 kB, and ≤256 KiB out of 2 MB flash. Reject missing frames over 12 ms or overflow. Watchdog to cold state. A stalled high GPIO may persist until reset. Qualify switches for eight consecutive 1 ms samples. Confirm SPAN after two frames with 0.02 hysteresis on either side of 1/3 and 2/3. Commit only at wrap or reset. Free oscillator frequency = 0.5+11.5×RATE Hz at 50% duty. Feed its GPIO through the normal and use only the comparator return, so a plugged zero stops the row.

Disable the changing bank for 10 µs, then set one new gate. Require edge-to-address ≤200 µs and send 2 ms events 1 ms after the clock, with ≤50 µs jitter. Catch coincident events in a single 100 µs window. After reset request a low before rearming. Test watchdog recovery and silent boot with any RATE phase."""

NOTES = {
    121: """The 100 kΩ RATE rheostat has wiper tied to end 1 for open-wiper fallback. The buffered square drives the ramp through 10 kΩ plus the remaining resistance to end 3. The comparator sees (5+square)/3 on plus, ramp on minus. Thus T = 2 ln(2) × (10–110 kΩ) × 4.7 µF or 65–717 ms nominal. Confirm actual timing under capacitor bias, rail and rheostat tolerance. Hard switching at TN can add one clock. Keep RST high while repatching. Sweep the separate TIDE control to check accidental tempo change.

One 51 kΩ arm from buffered CV and two equal arms to ground set DEPTHP = CV/3. At DEPTHM the equal TIDE, SEA and feedback arms impose (TIDE + SEA + DEPTH)/3 = DEPTHP. Thus DEPTH = CV − TIDE − SEA. With SEA grounded and TIDE at 3 V the sequence 1,4,2,5,3 V yields −2,+1,−1,+2,0 V before sign capture. In particular the 2 V visit is LOW. Taking a second CV feed instead of a ground arm would incorrectly make it HIGH.

With each of the six arms independently at ±0.1%, the most positive input corner (+5,0,−2.5 V) gives 7.4816 to 7.5184 V. The negative corner (0,+5,+2.5 V) gives −7.5151 to −7.4850 V. For the signed output option even 7.519 V × (1 + 1515/100000) < 7.634 V at the driver, leaving over 3.16 V to an assumed 10.8 V rail before offsets. For the other options only the internal difference is required. Control end error, bias, sampling and thermal shift remain bench questions.

Both comparison nodes see two +REF feeds and one signal through 0.1% 51 kΩ. Use ground as the reference signal with an extra four series megohms to ground. Decision voltage is (10+DEPTH)/3 between 0.83 and 5.83 V. The opposite node is 10/(3+51/4000) V. Budget 7.5 mV input-referred comparator offset, 2.6 mV for two 25 nA input currents, about 14 mV divider mismatch and up to 30 mV summer error at the extremes. Check the true crossover with a differential sweep before marking a calibrated tie. External settings alone cannot guarantee exact ties.""",
    122: """With an odd length a mirrored meeting solves 2h=N−1. An even length cannot satisfy it with zero offset. Equal voltages on different faders are irrelevant. Both banks see a separate 1 kΩ arm from the same source follower. The two sets of five switches occupy separate pairs of packages, keeping the three remaining channels of each second package grounded. HEAD alone lights the row. Duplicating a lamp indication would obscure which reader controls GO. At 3.4 V and Vf=1.6 V one H output supplies 1.82 mA plus bias. Check VIH ≥2 V at the selector. A divided gate sees a 20 kΩ upper and 30 kΩ lower plus the 4.7 kΩ pull. Nominal GPIO high = 5 × 30/54.7 = 2.74 V. Verify roughly 2.58–2.91 V at corners against pad thresholds and temperature. Check pull leakage and reset behavior.""",
    123: """For each extreme two amplifiers sense the candidates at plus. Each minus returns to the common bus through 22 kΩ with 47 pF local compensation from its own drive. The conducting diode connects drive to bus in MAX, reversed in MIN. The other diode closes local feedback for the losing input. Pull MAX toward VEE and MIN toward VCC with 22 kΩ and buffer the bus. A losing 10 V difference adds ≤0.46 mA through its 22 kΩ path. Budget 1.25 mA per active cell and verify stability at crossings. The local RC is 1.03 µs per arm. Allow recovery through both levels of limiting. Compare three translated levels (signal+10)/3, so −5 V stays at 1.67 V. The window is live without hysteresis. Each 0.1% ladder can move by about 4.5 mV before comparator offset and bias. Do not infer a noiseless switching point. Test four fader columns with cables on all outputs.""",
    124: """The SOIC multiplier takes B and A at differential X1/X2 and the blend voltage at Y1 relative to ground. Z is zero. Doubling its output in a noninverting stage permits a 0–5 V weight without a 10 V drive. LEFT doubles the mean of A and trade. RIGHT subtracts trade from B via B/2 on plus. Use four equal nominal 51 kΩ ratios where a difference is needed. For |trade|≤5.4 V, independent 0.1% weights can perturb each output by about 22 mV before offset. Cancellation requires the same product and matched paths. Measure both sum and individual errors. Reject excessive feedthrough even with perfect sum. The valid endpoints are input limits. Beyond them the multiplier extrapolates and can saturate, with no guaranteed sum.

For the match detector, compare (A+0.02×5)/1.02 with B/1.02, then exchange A and B. Both must pass. The 20 kΩ and 1 MΩ ratio gives 100 mV nominal with about ±2 mV ratio tolerance per bias, plus common-mode ratio mismatch, bias current and comparator offset. Capture before the weight changes can affect the output. Verify over the whole common range.""",
    125: """Only the selected lane can raise the diode mask. SET connects its diode anode to the active line or ground. The 100 kΩ cathode return discharges between positions. At 100 pF stray, decay from 5 to 0.8 V takes 18.33 µs. Test dry contacts and Schmitt high after one diode drop before assuming this threshold. A registered choice drives complementary outputs. The memory tracks LINE through a resistor and analog switch while MARK is active unless the extra copy interval delays its write. A second switch discharges each memory on CLEAR. Low leakage is essential for a slow lap.""",
}

HOLD = """Hold two parallel 10 nF C0G capacitors at the drain, then follow locally. With a 1 kΩ series arm, 210 Ω assumed switch and high tolerances, τ≤25.62 µs. Allow ≥177 µs to settle to 0.1%. A 5.25 V step across 990 Ω peaks at 5.31 mA and 27.9 mW. A 1 pC injection step on 19 nF is 53 µV. Two off switches, board contamination and amplifier bias must total below 0.57 nA to retain 30 mV for one second. At 15 nA amplifier bias alone the error can reach 0.79 V/s. No indefinite storage or hot pitch accuracy is assumed. Verify during the longest actual pause, including temperature and humidity. A separate 1 kΩ in the reset leg gives the same settling bound. Check overlap with write at reset entry."""


def table(headers, rows):
    def line(items):
        return "| " + " | ".join(str(x).replace("|", "&#124;") for x in items) + " |"

    return "\n".join([line(headers), line(["---"] * len(headers))] + [line(row) for row in rows])


def chips(p):
    ic = {a["instance"] for a in p["channels"]}
    return Counter(l["mpn"] for l in p["lines"] for i in l["instances"] if i in ic)


def report(row, b):
    d = b.details
    p = row["population"]
    ch = chips(p)
    n = b.num
    paired = n in [123, 124]
    amps = ch["OPA4197IPWR"]
    dual = amps * 6 + ch["TMUX6112PWR"] * 0.05 + ch["AD633ARZ"] * 6
    logic = (13.8 if b.b else 12.7) if b.cpu else 20
    ref = round(b.n * (2 if paired else 1) * 5.1 / 8 + 1.5 + (1.5 if n == 121 else 0), 3)
    cpu = 33 if b.cpu else 0
    comp = ch["LM393BIPWR"]
    load = 7 if n == 123 else 4
    plus = round(dual + comp + logic + ref + load + cpu, 3)
    minus = round(dual + load, 3)
    margin = round(96 - plus - 12 / 1.485, 3)
    assert margin > 0, (row["key"], plus)
    timing = (
        d["timing"]
        + " Accept ≤50 Hz, each level ≥1 ms. Hold RST ≥2 ms and allow 5 ms low before restart."
    )
    sim = "RST wins. Consider the last stable control at the decision. Do not hot insert a clock during a performance."
    if n == 122 and b.b:
        sim += " Apply length on wrap, reduce offset mod new N, then add SHIFT, then compare on CLK. SHIFT alone never produces GO or MEET. Ignore before the first clock. Keep separate requests ≥5 ms apart."
    reset = {
        123: "Select column 1. FIT tracks the sorted first bounds",
        124: "Select column 1, no JOIN. Blend remains live unless held",
    }.get(n, d["states"][0][1]) + (
        ". Reset phase and offset, rescan controls."
        if b.cpu
        else ". Suppress further clock actions while high."
    )
    if n == 124 and b.b:
        reset += " Clear weight to zero. Held-high STAY keeps zero until released."
    if n == 123:
        reset += " EDGE remains live."
    row["behavior"] = dict(
        timing=timing,
        startup="Require established supplies and 500 ms quiet with RST high. Rewind before play. Rail ramps and short outages unqualified.",
        reset=reset,
        simultaneous=sim,
        clipping="Respect the stated spans. Overdrive can rail the driver, invalidate thresholds and distort pulse length. No pitch or overvoltage guarantee.",
        inactive="No advance on a stopped clock. The selected analog row remains live. "
        + (
            "Stored outputs can drift."
            if n == 125 or (n == 124 and b.b)
            else "Only the specified level outputs may change."
        ),
        failure=d["experiment"]["risk"],
        recovery="Return within range, clear RST only after supplies stabilize, then test the first two arrivals. Power cycle after a latched fault.",
        impedance="One load ≥100 kΩ, ≤500 pF per output. Sources ≤100 Ω. Gate tips 100 kΩ plus hysteresis path, analog tips 1 MΩ.",
        depth_with_cable="Two boards, estimate 43.3 mm to socket plus 10 mm bend, allow 53–60 mm. Confirm jack shoulder, connector engagement and ribbon bend.",
        processing=PROCESS if b.cpu else None,
    )
    data = [
        d["calc"],
        (
            "Positive rail",
            f"{dual} + {comp} + {logic} + {ref} + {load} + {cpu}",
            plus,
            "mA",
            "Dual supply devices, comparators, 5 V including overhead, reference, drive and processor input",
        ),
        ("Negative magnitude", f"{dual} + {load}", minus, "mA", "Dual supply devices and drive"),
        (
            "Hot margin",
            "96 − positive − 12/1.485",
            margin,
            "mA",
            "One saturated grounded short at 50 °C",
        ),
    ]
    if b.cpu:
        pulls = 3 if b.b else 2
        full = 5.25 * ((1 + pulls) / (4.7 * 0.98) + 1 / (30 * 0.98))
        assert full + 9 < logic
        data.extend(
            [
                (
                    "Output load floor",
                    "4.75/(4.7×1.02) + 4.75/(30×1.02) − 0.005",
                    1.141,
                    "mA",
                    "Fixed load plus CREF, ±2% screen, 5 µA injection allowance. No credit for gate pulls or regulator bias.",
                ),
                (
                    "Output load ceiling",
                    f"5.25 × ({pulls+1}/(4.7×0.98) + 1/(30×0.98))",
                    round(full, 4),
                    "mA",
                    "All collectors sinking, including the additional load resistor in the arm count. Add 9 mA bias on input only.",
                ),
                (
                    "Minimum regulator input",
                    f"10.8 − 102 × {logic}/1000",
                    round(10.8 - 0.102 * logic, 4),
                    "V",
                    "Protected bus minimum less worst 100 Ω feed drop.",
                ),
                (
                    "Regulator rise ceiling",
                    f"115 × 12 × {logic}/1000",
                    round(115 * 12 * logic / 1000, 3),
                    "°C",
                    "SOIC D screen charging all input power to the regulator. Verify at 50 °C ambient.",
                ),
            ]
        )
    row["calculations"] = [
        dict(zip(("subject", "formula", "result", "units", "assumptions"), x)) for x in data
    ]
    extra = {
        "P121-A": "DEPTH is tapped ahead of the decision through its own compensated driver. A simultaneous TIDE sweep may change DEPTH without changing the latched drum.",
        "P121-B": "The REST diode mask uses L-selected throws and 100 kΩ release. Capture its inverse as ALLOW beside the sign, then gate both paths. Check high contact margin and discharge before SAMPLE.",
        "P122-A": "BACK reads the same five contacts through the reverse index. Coincident GO and BACK use distinct GPIO and jack drivers. Do not suppress either at MEET.",
        "P122-B": "Maintain the reverse offset through ordinary wraps and reduce modulo the next length before accepting another SHIFT. Test an extra step coincident with wrap. RST alone forces zero offset.",
        "P123-A": "Derive mirror by doubling the endpoint mean and subtracting limited. Two complementary switches select direct or mirror. The 1 kΩ feeds protect brief overlap. Confirm transient excursion and ≤6.1 mV steady loading at full scale.",
        "P123-B": "GAP uses a unity difference stage, four 51 kΩ weights. With opposite 0.1% errors the gain ratios can err by 0.201%. Test residual near zero. The analog output may go slightly negative there.",
        "P124-A": "SUM is a unity follower on the two 51 kΩ averaging arms. Reading the sources directly keeps product offset out of the mean.",
        "P124-B": "STAY opens the weight switch asynchronously. Allow 1 ms track before taking a snapshot and test a rise coincident with CLK. "
        + HOLD,
        "P125-A": "MARK tracks the old buffered NOTE into PREV. Its falling edge starts GAP, whose falling edge starts UPDATE. All three clear together. Verify GAP ≥200 µs and UPDATE 0.5–0.9 ms, with both memories settled before the next visit. Do not change the fader until 3 ms after arrival.",
        "P125-B": "NAND of the two inverted mask and READ levels promotes before the decision register. READ does not directly gate either output. Hold it stable through SAMPLE.",
    }.get(row["key"], "")
    e = d["experiment"]
    lines = [
        "# " + row["key"] + " · " + d["name"],
        "**Proposal · physical hold · hardware NOT RUN**\n\n[Detailed physical ledger]("
        + row["key"]
        + ".csv) · [Evidence and operating envelope](evidence.md) · [Interface manifest](interfaces.csv)",
        d["patch"],
        d["gesture"],
        "## Playing states",
        table(["Condition", "Action"], d["states"]),
        d["example"],
        "## Signal flow",
        "Input and output names below refer to the control table. Each connection carries its signal and domain. Numbered links identify the mated pair in the population.",
        "```text\n"
        + "\n".join(
            f'{x["source"]} -- {x["signal"]} ({x["kind"]}) --> {x["destination"]} {x["link"] or ""}'.rstrip()
            for x in b.edges
        )
        + "\n```",
        table(
            ["Block", "Board", "Purpose", "Behavior", "Circuit"],
            [[x[k] for k in ("id", "board", "purpose", "behavior", "topology")] for x in b.blocks],
        ),
        "## Hands and ports",
        table(
            ["Key", "Legend", "Role", "Use", "Range", "Normal or idle", "Load", "Up / down or lamp"],
            [
                [
                    c["id"],
                    c["label"],
                    c["role"],
                    c["function"],
                    c["range"],
                    c["normal"],
                    c["load"],
                    " / ".join(c["states"]) or c["lamp"] or "—",
                ]
                for c in row["controls"]
            ],
        ),
        "## Operating limits",
        table(
            ["Condition", "Proposed behavior"],
            [[k.replace("_", " "), v] for k, v in row["behavior"].items() if k != "processing"],
        ),
        PROCESS if b.cpu else ANALOG,
        (
            (
                "The comparator pull-ups alone cannot assure regulation. With CLK, RST and any SHIFT high, the loaded collectors plus CREF draw only about "
                + ("0.441" if b.b else "0.349")
                + " mA nominal before the change. Add logicLoad across the regulator output on Rear. Keep both recipe bypass capacitors. "
                "The local processor rail and integral lamps do not load +5 V. Check all inputs at both levels during reset, startup and playback. "
                "Reject a settled rail outside 4.75–5.25 V, less than 1 mA output load, more than "
                + str(logic)
                + " mA total regulator input or a hot margin at or below zero. See the supply screen in evidence.md."
            )
            if b.cpu
            else ""
        ),
        WINDOW if n not in (122, 123) else "",
        NOTES[n],
        HOLD if n == 125 else "",
        extra,
        "## Calculations for one instrument",
        table(["Constraint", "Calculation", "Result", "Unit", "Basis"], data),
        f"Use {amps} quad packages at 6 mA each, {ch['TMUX6112PWR']} switches at 0.05 mA per package and {ch['AD633ARZ']} multiplier at 6 mA. Add 1 mA per comparator package to VCC. The {ref} mA reference allowance includes {b.n*(2 if paired else 1)} tracks at 5.1 V / 8 kΩ, reference overhead and bias. Reserve {load} mA per rail for signal drive. The {logic} mA regulator envelope bounds dissipation by {12*logic:g} mW at 12 V. Check hot current and acceptable cable load as detailed in the evidence.",
        "## Rejection test · NOT RUN",
        e["risk"],
        e["procedure"],
        e["criterion"],
        "## Channel audit",
        table(
            ["Package", "In service", "Parked", "Bypass"],
            [
                [a["instance"]]
                + [
                    " · ".join(s["slot"] + " " + s["function"] for s in a[k]) or "—"
                    for k in ("used", "unused")
                ]
                + [", ".join(a["bypass"])]
                for a in p["channels"]
            ],
        ),
    ]
    return "\n\n".join(x for x in lines if x) + "\n"


def summary(rows):
    body = []
    for r in rows:
        k = r["key"]
        p = r["population"]
        ch = p["channels"]
        gaps = sorted(
            {
                l["order_code"]
                for l in p["lines"]
                for g in l["gaps"]
                if g["field"] not in ["application", "assembly", "lamp", "programming", "error"]
            }
        )
        body.append(
            [
                f"[{k}]({k}.md)",
                len(r["controls"]),
                p["fitted"],
                len(p["lines"]),
                sum(x["assembly"] == "unresolved" for x in p["lines"]),
                len(p["links"]),
                "/".join(
                    map(
                        str,
                        [len(ch)] + [sum(len(a[t]) for a in ch) for t in ("used", "unused", "bypass")],
                    )
                ),
                ", ".join(gaps),
                "/".join(str(c["result"]) for c in r["calculations"][1:4]),
                r["calculations"][0]["subject"],
            ]
        )
    return (
        """# Companion lines

**Physical hold. Hardware tests NOT RUN.** Select an instrument below for its playing states, constraint, bench rejection test and visible parts table. Each proposal is one complete instrument with either Compact or Play. A and B are independent options.

"""
        + table(
            [
                "Version",
                "Front",
                "Fitted",
                "Lines",
                "Assembly open",
                "Pairs",
                "IC / used / parked / bypass",
                "Identity and pin questions",
                "Positive / negative magnitude / hot margin mA",
                "Witness",
            ],
            body,
        )
        + """

[Panel manifest](interfaces.csv) gives stable keys and editable legends. Use the up and down captions in order. At 0° use terminal 3 high on the faders, swapping ends at 180° to preserve upward action. The lamps are integral. The SUM legend denotes the average. Preserve every source key if the print changes.

[Candidate evidence and limits](evidence.md) · [Requirements and rollups](records.json) · [Independent recipe plans](recipes.json). Each version CSV expands to one row per instance. Never multiply by the repeated group quantity. Only the proposed installed items count. No sockets, DNP, alternates or light rods. Hardware, finishing and leads are separate. No part or process reservation.

Regenerate with `python3 prototype/C25/build.py`. Use `--check` to compare, then run `python3 prototype/C25/test.py` and `python3 prototype/shared/check.py --circuit C25`. The calculations exercise ideal behavior and bounded scenarios. They do not qualify hardware.
"""
    )
