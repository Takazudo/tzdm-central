"""Each addition changes its own event contract. Times below are design targets."""


def study(n, a, b):
    switches = {}
    if n == 21:
        name = "Near Unison"
        inputs = dict(
            A="Left strike rise",
            B="Right strike rise",
            CLEAR="High flushes both queues and truncates outputs",
        )
        outputs = dict(
            MATCH="One pulse on a pairing, at the later strike",
            SOLOA="Expired A only",
            SOLOB="Expired B only",
        )
        if a:
            outputs.update(LEAD="A arrived before B in a match", LAG="A arrived after B in a match")
        settings = (
            dict(sWINA=("Wait after A", "1–100 ms"), sWINB=("Wait after B", "1–100 ms"))
            if b
            else dict(sWINDOW=("Wait after either strike", "1–100 ms"))
        )
        settings["sWIDTH"] = ("Duration on every result including direction if fitted", "1–20 ms")
        job = "Consume opposite strikes once"
        logic = "Two timestamp FIFOs, earliest eligible strike wins"
        patch = (
            "Send two drum patterns to A and B and patch MATCH to a rim. Let the solo outputs play the original drums. "
            + (
                "Pan the LEAD and LAG replies to hear which drummer pushed."
                if a
                else (
                    "Shorten WINA while leaving WINB long to reward late A."
                    if b
                    else "Raise WINDOW until the flams become rim hits. Keep WIDTH fixed."
                )
            )
        )
        reset = (
            "CLEAR level outranks arrivals, matches and due solos. Release and require fresh edges."
        )
        simultaneous = (
            "Expire deadlines strictly before this tick, pair old eligible opposites first, then pair remaining same-tick A and B, finally expire equality. "
            + ("Ties give MATCH alone." if a else "Each strike is consumed once.")
        )
        states = [
            (
                "Unmatched rise",
                "Snapshot "
                + ("the struck side’s WINA or WINB" if b else "WINDOW")
                + " into that entry. Enqueue only after checking the opposite FIFO.",
            ),
            (
                "Eligible opposite",
                "Remove oldest eligible entry, cancel its expiry and emit MATCH. "
                + (
                    "Emit LEAD for positive B−A time or LAG for negative."
                    if a
                    else "Do not enqueue the completing hit."
                ),
            ),
            (
                "Deadline without partner",
                "Remove and pulse the corresponding SOLO. Scan all 16 slots per side because deadlines need not be monotonic.",
            ),
            (
                "Output already high",
                "Union overlapping intervals on the same jack, using WIDTH at each decision. Distinct rises need WIDTH plus one tick of separation.",
            ),
        ]
        timing = "1 ms minimum high and low. Require ≥8 ms between accepted rises on each side. Store 16 entries × 16 bytes × 2 = 512 bytes. At most floor(100/8)+1 = 13 live per side."
        risk = (
            "A changed deadline can strand a newer entry behind a long wait."
            if b
            else (
                "A simultaneous pair can reverse the indicated leader."
                if a
                else "A second strike could consume an already matched event."
            )
        )
        procedure = (
            "Set 20 ms on both waits and WIDTH to 2 ms. A at 0 and 10, B at 15 ms. Swap the sources. "
            + (
                "Then set WINA 5, WINB 25 and run each order 12 ms apart."
                if b
                else (
                    "Repeat with a common source on both jacks."
                    if a
                    else "Sweep the window past a fixed 15 ms separation."
                )
            )
        )
        criterion = (
            "One MATCH at 15, SOLOA at 30 ms and mirrored SOLOB on swap, at the decision ticks. Separately check the held 150 µs command target. "
            + (
                "A first expires alone, B first pairs."
                if b
                else (
                    "LEAD then LAG on swap, neither on a tie."
                    if a
                    else "Width stays 2 ms within one tick."
                )
            )
        )
        calc = (
            "Peak live events per lane",
            "floor(100/8) + 1",
            13,
            "events",
            "100 ms maximum residence with 8 ms spacing",
        )
        reject = "A retriggerable monostable forgets the first of two A strikes."
    elif n == 22:
        name = "Downbeat Request"
        inputs = dict(
            ASK="Request on rise, no refresh while pending",
            BEAT="Sample pending on rising edge",
            CANCEL="High clears pending and stops playback",
        )
        outputs = dict(
            PEND="High while waiting" + (" including a second beat" if a else ""),
            PLAY="Timed gate on an accepted beat",
            LATE="Short pulse when an unused request expires",
        )
        if b:
            inputs["PASS"] = "Prepared source under PLAY control"
            outputs["SEND"] = "Positive polarity, softened entry and exit"
        settings = dict(
            sLENGTH=("PLAY duration", "19–349 ms nominal"),
            sEXPIRE=("First beat deadline", "65–1163 ms nominal"),
        )
        switches = {"ARM": ("Manual request only on upward transition", "ASK", "REST")}
        if a:
            switches["TWICE"] = ("Read at first acceptance", "TWO", "ONE")
        job = "Turn a pending fill into " + (
            "two beat opportunities" if a else "one beat opportunity"
        )
        logic = "BEAT samples eligibility before clearing the stored request"
        patch = "Raise ARM between kick pulses, leave it up and listen on PLAY. " + (
            "Set TWO for two replies on successive beats."
            if a
            else (
                "Feed a held tone into PASS and hear its softened entrance on SEND."
                if b
                else "Patch LATE to a quieter voice so a missed cue becomes audible."
            )
        )
        reset = "CANCEL holds run low, asynchronously clearing request, capture and PLAY. Return ARM down to rearm. Leave ≥8 ms after release."
        simultaneous = "CANCEL overrides. ASK and ARM edges coalesce. Require 1 ms separation from BEAT and expiry including propagation. Inside that aperture PLAY versus LATE is indeterminate, reject double indications on test."
        states = [
            (
                "Idle to pending",
                "Separate ASK and debounced ARM edge pulses are ORed into request. D high latches PEND. Holding either cannot generate a new edge. Duplicate requests leave the ramp charging.",
            ),
            (
                "BEAT rising",
                "Capture PEND AND playIdle. A delayed self-clear makes sample a short edge, take starts PLAY and "
                + (
                    "clocks second from TWICE AND first. Delay acknowledgement until the count settles. Keep PEND only on the first of two. Hold expiry discharged through the second wait."
                    if a
                    else "clears PEND."
                ),
            ),
            (
                "While playing",
                "LENGTHDone clears PLAY. A beat inside PLAY is ignored. "
                + (
                    "Second opportunity survives until accepted or cancelled. Set length below the beat interval."
                    if a
                    else "A fresh request may pend while playing."
                ),
            ),
            (
                "No beat",
                "EXPIREDone clears PEND and clocks lateEdge. LATE is masked by run. Wait for full discharge before another ASK.",
            ),
        ]
        if b:
            states.append(
                (
                    "Gain",
                    "playIdle high closes the cell. PLAY high drives VC toward zero. CANCEL starts the same soft close.",
                )
            )
        timing = "Hold each gate level ≥1 ms. Allow 8 ms recharge margin after a timer clears, and 25 ms between lever moves. LENGTH and EXPIRE are live thresholds. Nominal edge pulse 0.7 × 37.4 kΩ × 10 nF = 262 µs."
        risk = (
            "The count might release PEND before the second beat."
            if a
            else (
                "The closing edge can leak a click through VC."
                if b
                else "Setup or reset time at a beat may admit two fills."
            )
        )
        procedure = (
            "Calibrate EXPIRE to 500 ms and LENGTH to 50 ms. ASK at 0 and 100 ms, beats at 200 and 400. ASK at 600, CANCEL at 650, beat at 800. ASK at 900 and wait 600 ms. "
            + (
                "Select TWO throughout."
                if a
                else (
                    "Apply a continuous 2 V peak 1 kHz sine."
                    if b
                    else "Repeat first request with ARM held up."
                )
            )
        )
        criterion = (
            ("PLAY at 200 and 400 only." if a else "PLAY at 200 only.")
            + " One LATE near 1400 ms within ±5% after calibration. "
            + (
                "SEND at 10 ms into PLAY within 1 dB of input and below −55 dB after 12 ms off."
                if b
                else "PEND low at the end."
            )
        )
        calc = (
            "Expiry threshold at 500 ms",
            "5 × (1 − exp(−0.5/1))",
            1.96735,
            "V",
            "1 MΩ, 1 µF nominal, 5 V source",
        )
        reject = "ORing sustained ARM with ASK masks later requests. Each source needs its own edge detector."
    elif n == 23:
        name = "Choke Latch"
        inputs = dict(
            A="Strike voice one",
            B="Strike voice two",
            KILL="High drops gates and cancels delayed starts",
        )
        outputs = dict(
            OPEN1="Voice one sustain",
            OPEN2="Voice two sustain",
            CUT="2 ms pulse when an attack cuts an open gate",
        )
        switches = {"AWINS": ("Same-tick priority", "A", "B")}
        settings = {
            "sLIFE" + str(i): ("Upper limit for voice " + str(i), "10–2000 ms") for i in (1, 2)
        }
        settings["sGAP"] = ("Silence before a replacement", "1–100 ms")
        if a:
            settings["kFADE"] = ("Release time captured at each closure", "5–500 ms")
            outputs.update(E1="Voice one envelope", E2="Voice two envelope")
        if b:
            switches["LOCK"] = ("Protect any open voice", "HOLD", "FREE")
            outputs["LOST"] = "2 ms pulse for rejected attacks, coalesce overlaps"
        job = "Break one sustain before making the next"
        logic = "One pending winner and two mutually exclusive open states"
        patch = "Hold the bass with A and interrupt it with a snare on B. " + (
            "Use E1 and E2 on two attenuators and lengthen FADE to let the tails overlap."
            if a
            else (
                "Select HOLD and send rejected strikes to a quiet click via LOST."
                if b
                else "Change AWINS with a shared trigger, listening for silence between gates."
            )
        )
        reset = "KILL level wins, zeros all outputs including any envelopes, removes pending starts and requires fresh rises. Preserve an existing break or start GAP if KILL closes an open gate."
        simultaneous = (
            "KILL first. Natural expiry closes into GAP before strikes, then "
            + ("reject all if locked and still open, then " if b else "")
            + "select AWINS on same-tick A and B. An arrival at gap expiry replaces before opening."
        )
        states = [
            (
                "Idle",
                "With no break pending, open the winner immediately. Sample LIFE at every opening.",
            ),
            (
                "Open",
                "Before LIFE expires, an accepted strike including a repeat closes the gate now, emits CUT and starts a sampled GAP.",
            ),
            (
                "Natural expiry",
                "Close without CUT and start a sampled GAP even without a strike. Both gates stay low. A strike at expiry queues either voice, including the one just closed.",
            ),
            (
                "In gap",
                "Overwrite pending winner on a later strike without restarting GAP. At deadline open only the last winner. With none, return to idle.",
            ),
        ]
        if a:
            states.append(
                (
                    "Independent releases",
                    "Set own envelope full on opening. On closure ramp from full to zero over sampled FADE. The other release continues. Reopening interrupts only its own tail.",
                )
            )
        if b:
            states.append(
                (
                    "LOCK high",
                    "Do not close, retrigger or enqueue while open. Emit LOST instead. LOCK has no effect in a gap.",
                )
            )
        timing = (
            "Inputs ≥1 ms high and low. CUT merges overlapping 2 ms requests. Minimum commanded dead time 1 ms. Opening is forbidden from closure through the tick before closure + sampled GAP."
            + (" Recompute both ramps every 100 µs, minimum 50 steps." if a else "")
        )
        risk = (
            "A fading tail might follow the wrong retrigger."
            if a
            else (
                "A denied attack might emerge after timeout."
                if b
                else "An obsolete winner could open for one tick."
            )
        )
        procedure = "Set both lives to 500 ms and gap to 20 ms. A at 0, B at 100, A at 110 ms. " + (
            "Set FADE to 100 ms. Repeat without the last A."
            if a
            else (
                "Try FREE, then HOLD, then strike again at 510."
                if b
                else "Finally tie the inputs and reverse AWINS."
            )
        )
        criterion = (
            "In free operation A drops at 100 and reopens at 120, B stays shut, no high overlap. "
            + (
                "E1 about half at 150 ms without retrigger, E2 sustained."
                if a
                else (
                    "HOLD gives LOST at 100 and 110. A closes at 500. A fresh request at 510 opens at 520."
                    if b
                    else "Tie winner reverses. Compare decision ticks separately from the held 150 µs command target."
                )
            )
        )
        procedure += (
            " In separate trials set both lives to 10 ms, GAP to 1 ms. Open either voice at tick 0. "
            "Request the same or opposite voice at tick 99, 100 or 101. Repeat with KILL high on ticks 100–109."
            + (" Use FADE 5 ms for these boundary trials." if a else "")
        )
        criterion += " At 99 an accepted cut reopens at 109. Natural expiry at 100 keeps both gates low through 109. " "A request at 100 or 101 opens at 110 without CUT. KILL cancels the start." + (
            " With HOLD, 99 gives LOST only and no restart. LOCK admits 100 and 101 into GAP."
            if b
            else ""
        ) + (
            " At 110 only the opening envelope jumps to full. KILL must silence both." if a else ""
        )
        calc = (
            "Residual gap on last change",
            "20 − (110 − 100)",
            10,
            "ms",
            "Fixed break deadline survives winner changes",
        )
        reject = "Two free-running gate timers can overlap on crossed attacks."
    elif n == 24:
        name = "Ordered Key"
        inputs = dict(
            A="Enter A on rise", B="Enter B on rise", RESET="Hold matcher and outputs clear"
        )
        settings = dict(
            sLIMIT=("Sequence deadline", "50–1500 ms"), sOPEN=("PASS duration", "5–500 ms")
        )
        switches = {"KEY" + str(i): ("Required symbol " + str(i), "A", "B") for i in (1, 2, 3)}
        outputs = dict(
            PASS="Timed gate after the third correct symbol",
            MISS="2 ms error or timeout pulse",
            BUSY="High during partial progress",
        )
        if a:
            inputs["ACC"] = "Accent level at final edge"
            switches["HARD"] = ("Snapshot final requirement", "ACC", "ANY")
        if b:
            outputs.update(
                STEP="Progress voltage held at third level through PASS",
                CLEAR="2 ms on RESET rise or timeout, including manual reset from idle",
            )
        job = "Remember three ordered symbols"
        logic = "Capture the whole key on first success and keep one absolute deadline"
        patch = "Set A–B–A and use PASS to open a fill, with MISS marking broken attempts. " + (
            "Select ACC to demand a strong last hit."
            if a
            else (
                "Raise a filter from STEP and trigger a fall with CLEAR."
                if b
                else "Change only KEY2 between phrases."
            )
        )
        reset = "RESET high cancels PASS, MISS and progress and ignores entry." + (
            " CLEAR pulses once on RESET assertion and self-terminates even if held. Overlapping CLEAR requests merge."
            if b
            else ""
        )
        simultaneous = (
            "Reset first. RESET suppresses a coincident timeout and all symbols. Ignore symbols during PASS. Timeout wins at equality. Consume the entire deadline tick once. Simultaneous symbols otherwise count as a single miss."
            + (" Require ACC stable for 1 ms before and after final edge." if a else "")
        )
        states = [
            (
                "Idle",
                "Test first symbol against stable levers. Snapshot keys and LIMIT on success"
                + (" including HARD" if a else "")
                + ". Start BUSY.",
            ),
            (
                "Partial",
                "Advance one per correct edge. Ignore mid-word lever changes. Wrong input or elapsed deadline drops BUSY, consumes the edge and emits MISS.",
            ),
            (
                "Deadline",
                "Without RESET, issue one MISS and discard all symbols at equality. Only later edges may start a fresh word."
                + (" Emit one CLEAR on timeout or RESET assertion, never twice." if b else ""),
            ),
            (
                "Third correct",
                "Require "
                + (
                    "ACC high if HARD was set, else MISS. Then sample OPEN."
                    if a
                    else "strictly earlier than the deadline and sample OPEN."
                )
                + " Drop BUSY, open PASS and inhibit entry until it ends.",
            ),
        ]
        if b:
            states.append(
                (
                    "Voltage memory",
                    "Codes 64, 128, 192 after successive hits, zero on failure, reset or end of PASS. Wrong hits alone do not pulse CLEAR.",
                )
            )
        timing = "Inputs ≥1 ms high and low. MISS pulses union on overlap. Latest valid tick is LIMIT minus 100 µs."
        risk = (
            "Accent setup could qualify an early accent."
            if a
            else (
                "CLEAR may be confused with any miss."
                if b
                else "An edit might reinterpret partial progress."
            )
        )
        procedure = (
            "LIMIT 300 ms and OPEN 50 ms. Try A–B–A at 0,100,250 ms, A–A at 500,600 and A–B–A at 1000,1100,1400. "
            + (
                "Select ACC and hold the accent from 248 to 252 ms. After the fresh word expires repeat A–B–A at 1800,1900,2050 ms without accent. Observe through 2100 ms."
                if a
                else (
                    "Probe STEP and CLEAR. Assert RESET at 1450 and release at 1460 ms. Observe through 1750 ms."
                    if b
                    else "Flip KEY2 twice during the first word, returning it before the next attempt. Observe through 1750 ms."
                )
            )
        )
        criterion = "PASS at 250 only. MISS at 600 and 1300. The A at 1400 starts a fresh word. " + (
            "Expect another MISS at 1700 and a missing-accent MISS at 2050 ms."
            if a
            else (
                "First word steps to 2.4 V nominal. CLEAR at 1300 and 1450 only. RESET cancels the pending 1700 ms timeout."
                if b
                else "Expect another MISS at 1700 ms. Edits do not disturb the snapshot."
            )
        )
        procedure += (
            " Separately try A–B at 0 and 100 ms. At 300 ms apply A, B, both, or RESET with A. "
            "Observe through 601 ms. Repeat with the last A one tick early and one tick late."
            + (" Keep ACC high for these trials." if a else "")
        )
        criterion += (
            " At equality expect one MISS and no restart, or no MISS under RESET. An early A passes. "
            "A late A starts a new word after timeout and times out at 600.1 ms."
            + (" CLEAR once at 300 ms on timeout or RESET assertion." if b else "")
        )
        calc = ("First word slack", "300 − 250", 50, "ms", "Deadline starts at first accepted A")
        reject = "A continuously evaluated switch bank would rewrite the word in flight."
    else:
        name = "Gate Vote"
        inputs = {"G" + str(i): "Vote " + str(i) + " high level" for i in range(1, 5)}
        switches = {"USE" + str(i): ("Mask voter " + str(i), "IN", "OUT") for i in range(1, 5)}
        settings = dict(
            sDWELL=("Continuous qualification", "19–349 ms nominal"),
            sHANG=("Hold after a drop", "19–349 ms nominal"),
            kNEED=(
                "Choose required count, boundaries 20%, 50%, 80%",
                "1 / 2 / 3 / 4 marked regions",
            ),
        )
        outputs = dict(
            COUNT="Average of four enabled logic decisions",
            GROUP="Qualified gate with delayed release",
            JOIN="Short pulse only on GROUP rise",
        )
        if a:
            switches["EXACT"] = ("Accept excess votes or veto them", "ONLY", "MIN")
        if b:
            inputs["POLL"] = "Rising edge captures all four raw levels together"
        job = "Require uninterrupted quorum"
        logic = "Four masked levels feed an equal-weight analog mean and separate attack and release timers"
        patch = "Route four held gates to a chorus and watch COUNT as USE3 drops out. " + (
            "Select ONLY and add a fourth vote to close a three-part chorus."
            if a
            else (
                "Strike POLL on the bar to freeze the voters while the masks remain live."
                if b
                else "Raise NEED from two to three without changing the four masks."
            )
        )
        reset = "Power-on holds GROUP low and discharges both timing nodes." + (
            " All four captures clear to zero until a new POLL."
            if b
            else " Already-high enabled votes qualify only after readiness."
        )
        simultaneous = "Masks remain live. " + (
            "Require each data level stable ±1 ms about POLL. A violation can split the snapshot, repeat a clean poll."
            if b
            else "Near-simultaneous changes settle as a new level. Check transient losses at the dwell boundary."
        )
        states = [
            (
                "Count",
                "Average "
                + ("latched" if b else "live")
                + " enabled highs. Qualify when COUNT exceeds the dial threshold"
                + (" and, on ONLY, is below threshold plus one vote" if a else "")
                + ".",
            ),
            (
                "Below quorum",
                "Dump DWELL immediately. If open, charge HANG until expiry drops GROUP.",
            ),
            (
                "Valid",
                "Charge DWELL from empty. At the crossing set GROUP and pulse JOIN. Recovery during HANG cancels release without a second JOIN.",
            ),
        ]
        timing = "Require ≥8 ms invalid to erase charge and ≥8 ms recovery to reset release. Allow ≥25 ms for a lever. JOIN nominal 262 µs. Keep NEED away from boundaries."
        risk = (
            "An excess vote could start a new dwell."
            if a
            else (
                "POLL skew might latch a mixed vote."
                if b
                else "Residual charge could shorten the second dwell."
            )
        )
        procedure = (
            "Use all voters, NEED 3, DWELL calibrated to 100 ms, HANG 50 ms. Three highs 0–90 ms, two to 110, three to 300. "
            + ("Change to four at 300 with ONLY." if a else "Drop to two at 300.")
        )
        criterion = (
            "No early GROUP. JOIN once and GROUP high at 210 ms, off at 350 ms within ±5% of calibrated intervals. "
            + (
                "COUNT still rises to full."
                if a
                else (
                    "Unpolled movement leaves COUNT unchanged."
                    if b
                    else "Toggling USE3 changes COUNT by one vote."
                )
            )
        )
        if b:
            procedure = (
                "USE1–4 IN, NEED 3, DWELL calibrated to 100 ms and HANG to 50 ms. "
                "After startup hold G1 and G2 high, G4 low and G3 initially low. "
                "Change G3 at −2, 88, 108, 240, 260 and 298 ms, alternating high and low. "
                "Give POLL 2 ms pulses rising only at 0, 90, 110 and 300 ms. "
                "Data are stable for at least 2 ms before and after each rising edge. "
                "Observe through 360 ms. The transitions at 240 and 260 are unpolled."
            )
        calc = ("First permitted opening", "90 + 20 + 100", 210, "ms", "Fully reset dwell timer")
        reject = "A single smoothed count can retain the first 90 ms and qualify too soon."
    return locals()
