"""Musical cases, quantitative predictions and reproducible presentation."""

from collections import Counter

# Each experiment exercises the actual variation from an independent reset.
CASES = {
    101: [
        (
            "Send a snare to WAIT3 and HIT to the bass envelope. Leave the other cues empty.",
            "A high cue already in flight releases the bass on arrival.",
            "Enter 3 with WAIT3 high and V3 halfway. Count four master rises, then drop and raise WAIT3.",
            "Stay near 2.5 V within 40 mV through all four. Only the new rise advances to 4 with one HIT.",
            "Lowest midpoint in switch model",
            "2.5 × 1M/(1M+3000+210)",
            2.5e6 / 1003210,
            "V",
            "12 kΩ full track, 210 Ω switch",
        ),
        (
            "Hold a second voice open with PARK while the drummer delays the third note.",
            "Patched low can look like the empty normal, or two patched neighbours can notch PARK.",
            "Ground WAIT2 and WAIT3 with plugs. After two seconds at 2 force 3 with NEXT, then force empty 4.",
            "One continuous high above 4.7 V for both waits. For an isolated final NEXT drop below 0.2 V within 0.2 ms of that command. In a burst apply the same bound from playback of 4.",
            "Loaded PARK",
            "5 × 100000/100210 × 100/101.5",
            5 * 100000 / 100210 * 100 / 101.5,
            "V",
            "steady, 100 kΩ cable load",
        ),
        (
            "Make an absent snare cost exactly three beats with LIMIT. Try changing the deadline mid-note.",
            "Timeout and cue together consume two positions.",
            "Enter a patched 3 with LIMIT in sector 3. Move it to 8, raise WAIT3 on the third clock. Repeat at 8 with no cue.",
            "One advance on clock three, then exactly eight clocks in the silent repeat. Each emits one HIT.",
            "Longest wait at 120 BPM",
            "8 × 60/120",
            4,
            "s",
            "one master rise per beat, clock continues",
        ),
    ],
    102: [
        (
            "Mix noise into every second beat of a chord. Use LAP to restart a filter movement.",
            "A gain hump can masquerade as a new attack.",
            "Drive BED and IN2 together at +3 V, vary MIX2, then step to empty 3. Repeat with a 1 kHz sine.",
            "Loaded level 2.956 V within 0.15 V at DC and sine peak, midpoint within 0.1 V of endpoints. Scope the transition for overshoot over 0.25 V.",
            "Common source at half travel",
            "(3 + 0.5 × (3−3)) × 100/101.5",
            300 / 101.5,
            "V",
            "equal sources, one 100 kΩ load",
        ),
        (
            "Use OUT for percussion and REST for a delay return. Raise MIX5 to move the drum out of the delay.",
            "REST can jump at the source handoff even when OUT lands cleanly.",
            "Set BED to +2 V, IN5 to −2 V and MIX5 to 75%. Alternate with +2 V on 6. Record both outputs including the break.",
            "After 2.5 ms OUT −0.985 V and REST +0.985 V within 0.20 V each. Both approach BED within 0.25 V before switching.",
            "REST at three quarters",
            "(2 + (1−0.75) × (−2−2)) × 100/101.5",
            100 / 101.5,
            "V",
            "settled complementary gain only",
        ),
        (
            "Play sustained BED. Raise MIX5 all the way, unplug IN5 and switch DARK up for a rest.",
            "An empty feed can still leak dry audio into a cut, especially with another insert plugged.",
            "Run a 3 V peak tone, leave IN5 empty and IN4 driven. Flip DARK each lap, then plug the tone into IN5.",
            "After 3 ms expect under 0.15 V peak on CUT when empty. BED or plugged returns 2.96 ±0.2 V. Check bleed at 4.",
            "Half cut",
            "3 × (1−0.5) × 100/101.5",
            150 / 101.5,
            "V peak",
            "empty CUT with half MIX5",
        ),
    ],
    103: [
        (
            "Make a triangle land on ground at the downbeat. Patch FIX to the kick.",
            "A grounded landing can disappear from the trigger pattern.",
            "Set WAVE to +2 V and patch ground into LAND1. Raise all five amounts and clock at 4 Hz.",
            "Read 0,2,2,2,2 V within 0.15 V at 3 ms. FIX only at 1. Remove the plug and verify no FIX on the next lap.",
            "Grounded landing",
            "0 × 5/5",
            0,
            "V",
            "full AMT, zero source, pilot contact open",
        ),
        (
            "Keep the attack into LAND1 hard and let the return to WAVE smear with GLIDE.",
            "Slew left enabled can delay the next fixed note.",
            "Set WAVE to 2 V, LAND1 and LAND3 to zero, AMT full, GLIDE maximum. Measure the return at 2 and attack at 3. Repeat both attack polarities at 5 V with both end settings, 90–110 nF and 100 kΩ ∥ 500 pF on CV. Probe weighted, glideDrive, glideC and CV for ringing and measure both rail peaks. Include FIX with a 100 kΩ ∥ 500 pF load.",
            "At 10 ms on 2 expect 0.9–1.65 V. Within 2 ms of 3 settle below 0.15 V. A moving-to-moving step must also be sharp. For full steps require ≤0.15 V residual vs final at 2 ms, ≤0.15 V overshoot, no sustained ringing and ≤10.5 mA signal load on either rail.",
            "Return at 10 ms",
            "2 × (1−exp(−10/10.1))",
            1.25692,
            "V",
            "nominal 101 kΩ and 100 nF",
        ),
        (
            "Let FREE drive a second filter continuously while CV hits a fixed first step.",
            "Sharing the selected input instead of the amount imprints the landing on both voices.",
            "Hold WAVE at 4 V, LAND1 at 1 V and AMT1 and AMT2 halfway. Scope FREE across 1→2, then move AMT1.",
            "At 1 expect CV 0.50 and FREE 2.00 V within 0.18 V. No notch below 1.7 V through 2. Both respond to AMT1 on 1.",
            "FREE minus CV",
            "(4−1) × 0.5",
            1.5,
            "V",
            "half scale, fixed input present",
        ),
    ],
    104: [
        (
            "Mute all invitations. Use SKIP as a clock for a second pattern, then admit only lane four.",
            "Changing an unplayed fader corrupts the retained voltage during refusal.",
            "Win lane 1 at half. Ground every ASK, raise V1 to full, give eight clocks then raise ASK4 with V4 at 80%.",
            "Eight SKIPs, no HIT and CV 2.50 ±0.05 V throughout. Next edge yields 4.00 ±0.06 V and one HIT.",
            "Failed eligibility checks",
            "8 × 4",
            32,
            "tests",
            "four checks maximum per rise",
        ),
        (
            "Use WHO for a four-way timbre switch while all pitches match.",
            "Returning pitch or sorted order on WHO breaks the identity of a repeated note.",
            "Set all V halfway. Enable 4 alone, then none for two beats, then 2 alone.",
            "Read WHO 4,4,4,2 V within 0.04 V. CV remains 2.50 ±0.05 V. SKIP on beats two and three.",
            "Address 4",
            "2 × 2.5 × 52429/65536",
            5 * 52429 / 65536,
            "V",
            "ideal DAC, before validity switch",
        ),
        (
            "Hold ALL to fill the gaps between isolated permissions. Release it just after the third note.",
            "A hidden scan cursor restarts from the old winner after override.",
            "Start with 1 alone high. Assert ALL for two edges. Enable 1 and 4 then release ALL.",
            "Arrival lamps read 1,2,3,4. No SKIP. Repeat with ALL low and 4 patched low to verify wrap to 1.",
            "Next one-based candidate after 3",
            "1 + (3 mod 4)",
            4,
            "lane",
            "last actual winner, lane 4 high",
        ),
    ],
    105: [
        (
            "Send a drone to IN and a pluck to KEY2. Monitor OPEN while riding DEP2.",
            "A key beyond the endpoint can turn the gain back up.",
            "With DEP2 full and a 3 V peak tone, sweep KEY2 from zero to 6 V in 0.25 V steps. Hold each 20 ms.",
            "OPEN falls to ≤0.08 V by 5 V, stays there to 6 V and OUT remains below 0.15 V peak. Half depth at 6 V must leave 2.5 ±0.08 V OPEN.",
            "Overrange at half depth",
            "5 × (1−0.5 × min(6/5,1))",
            2.5,
            "V",
            "clip before depth",
        ),
        (
            "Let the sidechain open a slice against silence. Return LIFT down to duck the same phrase.",
            "A mode bounce or an empty key can invert the expected background.",
            "Set DEP3 halfway, patch KEY3 at 2 V. Throw LIFT up and down, then unplug KEY3 with LIFT up.",
            "After 12 ms OPEN reads 1,4,2.5 V within 0.08 V respectively. A grounded key with LIFT up mutes.",
            "Lifted gain monitor",
            "5 × 0.5 × 2/5",
            1,
            "V",
            "half DEP3, two volt key",
        ),
        (
            "Patch TAKE to a delay. Hear a reply exactly where the drone loses level.",
            "A subtraction after the jack would let a cable load modulate TAKE.",
            "Use 4 V peak at IN, KEY1 at 5 V and DEP1 at 75%. Load each output with 100 kΩ. Disconnect OUT and remeasure TAKE.",
            "Expect OUT 0.985 and TAKE 2.956 V peak within 0.25 V. Sum within 0.1 V of 3.94 V. Unloading OUT changes TAKE by <0.05 V.",
            "Removed audio",
            "4 × 0.75 × 100/101.5",
            300 / 101.5,
            "V peak",
            "internal subtraction before both drivers",
        ),
    ],
}


def study(n, v):
    patch, risk, procedure, criterion, *calc = CASES[n][["Core", "A", "B"].index(v)]
    a, b = v == "A", v == "B"
    if n == 101:
        gesture = "Interrupt the five live pitches with a cue or a manual override."
        topology = "One live wiper switch per stage and separate pilot comparators"
        route = "Play each reserved lane in order. SEL drives CV and each played arrival generates one HIT."
        outputs = "CV, HIT" + (", PARK" if a else "")
        timing = "One decision per qualified 20 µs word. Queue whole arrivals in order, with up to three pending. Space playback starts by at least 3.2 ms."
        states = [
            (
                "Ready",
                "No owner. First CLK or NEXT starts 1. Require low before a rise on each input after reset.",
            ),
            (
                "Reservation",
                "The tail is the last reserved lane, or the playing lane if nothing is pending. NEXT reserves its successor modulo five. CLK also reserves after an empty tail. Never replay a losing request.",
            ),
            (
                "Occupied lane",
                "WAIT can reserve a departure only for the playing owner with no pending departure. Require two low samples after playback starts and then a confirmed rise on that WAIT. Ignore earlier, held and off-lane cues.",
            ),
            (
                "Playback",
                "Start at the later of acceptance and previous start + 3.2 ms. At start change owner and lamp, blank SEL for 10 µs then connect its live wiper. Raise HIT from +1 to +3 ms relative to this start. No new clock is needed to drain reservations.",
            ),
            (
                "Repatch",
                "During disputed contact qualification inhibit affected WAIT and CLK decisions. Retain accepted lanes. NEXT remains live. On stable change sample occupancy anew and re-arm WAIT from low.",
            ),
            (
                "Full queue",
                "When three starts still lie ahead, reject the next winning request before reservation. Latch overload, ignore further requests and drain in order. After the last HIT falls hold that live lane, HIT low, and blink only its lamp at 4 Hz, 50% duty, until RST.",
            ),
        ]
        detail = (
            "TN carries a pilot. The controller provides the empty-jack clock action. Qualify each input on two equal samples and accept on the confirming read. "
            "A reservation fixes the lane only. The lamp, live CV and gate outputs follow the playing owner until the next playback start. "
            "For NEXT at 0 and CLK at 0.02 ms on empty 1, play 1 at 0 and 2 at 3.2 ms. Scope two HIT highs at 1–3 and 4.2–6.2 ms, each over its own CV. "
            "A fresh WAIT or NEXT at 5 ms after an isolated arrival starts the next lane at 5 ms with HIT at 6–8 ms. "
            "Reject merged, missing or extra edges. Require ≥1 ms low at the receiver after allowing 0.2 ms for release and timing scatter. "
            "The burst tradeoff is up to 9.6 ms of playback delay, then 1 ms to HIT. See the queue proof and overload test in the operating evidence. "
            "A 1 MΩ pull leaves the 12 kΩ worst midpoint low by 16 mV at most in the 210 Ω switch scenario at 5 V. Use as a modulation pitch proposal pending tracking tests."
        )
        if a:
            states.append(
                (
                    "PARK",
                    "High throughout a plugged playback. Update only at playback start or qualified contact change. Preserve high across adjacent plugged owners.",
                )
            )
            detail += " PARK has its own switch and 100 kΩ return. With at most 100 pF, fall to 1% takes 46 µs. Keep the pin independent of the selector break and HIT delay."
        if b:
            states.append(
                (
                    "Deadline",
                    "Latch LIMIT on playback of a plugged wait. Ignore earlier CLK and the start word. Count subsequent CLK rises even during cue high until departure is reserved. Clock N reserves one advance. LIMIT 1 at +5 ms plays the next lane immediately. Clear on departure. A stable new plug starts a new count.",
                )
            )
            detail += " Use 1 + floor(code/512), retaining the old sector within ±32 codes of a boundary. Refresh each 4 ms, require two matching sectors. At 120 kΩ full track the slow corner is (30+1.01) kΩ × 10.5 nF ≈326 µs, settling in 2.94 ms to 1/8192. Use the last stable setting during motion. No clock means no timeout."
    elif n == 102:
        gesture = "Separate six independent mixes from their common dry source."
        topology = (
            "Distinct insert and weight switches with two-phase handoff and differential product"
        )
        route = "OUT = BED + q × (insert − BED) with q = wetQ / 5."
        outputs = "OUT, LAP" + (", REST" if a else "")
        timing = "Advance 1 to 6. Defer insert change for 1 ms while steering the mix to BED."
        states = [
            (
                "Armed",
                "Set FADE high and PLAY low. Wait ≥1 ms at dry. First rise starts 1 without LAP.",
            ),
            (
                "Step",
                "Open PLAY, wait 10 µs and assert FADE. Change SEL during dry approach. Keep the old I selected for 1 ms.",
            ),
            (
                "Handoff",
                "Clear old I for 10 µs, assert new I and change lamp. On wrap start LAP for 2 ms. Wait 20 µs then exchange FADE for PLAY with 10 µs dead time.",
            ),
            (
                "Sustain",
                "PLAY tracks MIX continuously. With a 1 kΩ normal feed and 1 MΩ shunt the empty source loses about 0.1%.",
            ),
        ]
        detail = "An exponential gain cell would need a separate transfer correction. The differential product cancels equal inputs directly. The 10 kΩ plus switch into 10 nF gives ≤109 µs with 1% and 5% tolerances and assumed 210 Ω. After 1 ms the previous contribution is under 0.011% in that model. The 1 MΩ startup bleed costs about 1% at full wet. Measure end loss, DC thump and charge injection."
        if a:
            states.append(
                (
                    "Return",
                    "At FADE direct restQ toward +REF. At PLAY drive it with the same buffered weight as wetQ.",
                )
            )
            detail += " REST = BED + (1−restQ/5) × (insert−BED). Separate slew networks let both sides visit BED at the splice. Complementarity applies after settling. During the handoff the sum intentionally tends toward twice BED. The opposite 1 MΩ pull to +REF parks REST dry on reset. At 210 Ω the two bleeds reduce the total insert fraction by about 1%. For an 8 V source difference allow 81 mV of sum error before product and tolerance terms."
        if b:
            states.append(
                (
                    "DARK",
                    "Up CUT grounds the six switch feeds. Down BED connects them to the dry follower. Occupied inputs override both.",
                )
            )
            detail += " The switch carries only the empty bus. Its low-current contact and hot switching clicks require testing. A 1% residual at a 3 V peak cut is 30 mV before multiplier errors."
    elif n == 103:
        gesture = "Scale a replacement instead of losing an amount control to a fixed note."
        topology = "Independent one-hot source and AMT banks, analog product and plug pilot"
        route = (
            "CV follows the buffered glide of selected × amount / 5."
            if a
            else "CV = selected × amount / 5."
        )
        outputs = "CV, FIX" + (", FREE" if b else "")
        timing = "Sample contact state at entry and advance modulo five. On a stable mid-step replacement reroute without a new FIX."
        states = [
            (
                "Entry",
                "First rise enters 1. Select WAVE when empty, otherwise that LAND. Keep one source and one weight.",
            ),
            (
                "Transition",
                "Open both banks for 10 µs then make new routes. Wait 1 ms, emit FIX for 2 ms only for a confirmed landing on entry.",
            ),
            (
                "Plug change",
                "Mask disputed input, use WAVE while uncertain. Never infer a landing from signal amplitude. A mid-step patch has no timing pulse.",
            ),
        ]
        detail = "WAVE and LAND use separate followers. On an empty LAND its pilot is never selected. The weight drives 10 nF through 1 kΩ. Across a 10 µs break the 1 MΩ return costs about 0.1%. With 12 kΩ track and 210 Ω switch the new setting settles to 0.1% in about 0.31 ms. Verify actual leakage and charge injection."
        if a:
            states.append(
                (
                    "Return",
                    "Open SHARP just before switching from fixed to moving. Keep it open until the next step. Close only after the next source has made. Otherwise shunt GLIDE.",
                )
            )
            detail += " Use the route follower at 8/9/10 to isolate weighted from GLIDE. Keep local feedback before 1 kΩ in series with 0–100 kΩ and 100 nF. SHARP bypasses only the track. See the pulse and stability screen in the operating evidence. The 210 Ω shunt gives about 121 µs on fixed attacks. With ±20% track and ±10% C, full return τ is about 7.29–13.32 ms before bias loss. At 100 Hz the glide can be interrupted. Allow 70 ms per step for near-complete returns. Repatch outside a step transition uses sharp mode."
        if b:
            states.append(
                (
                    "Parallel voice",
                    "The second multiplier always sees WAVE. Changing USE signals cannot disconnect it.",
                )
            )
            detail += " A second product avoids the false economy of copying CV during fixed stages. The shared, filtered weight stays driven by its follower through the selector break. Check feedthrough into FREE with a fast landing."
    elif n == 104:
        gesture = "Make permissions live until the beat and freeze the winning voltage."
        topology = "Snapshot of four gate levels plus four sampled faders and a dual DAC"
        route = "Store the winner and its voltage together. An empty scan rewrites neither."
        outputs = "CV, HIT, SKIP" + (", WHO" if a else "")
        timing = "Snapshot CLK and all ASK together from the low GPIO bank. Use the frame immediately preceding the first high sample."
        states = [
            ("Ready", "Cursor before 1. No previous winner. CV zero until success."),
            (
                "Clock",
                "Examine the next four lanes cyclically, including the previous winner last. Stop on the first high. Use the most recent complete fader frame.",
            ),
            (
                "Accept",
                "Latch cursor and requested DAC data. After verified update change lamp. Issue HIT at 1.5 ms after clock for 2 ms.",
            ),
            (
                "Refuse",
                "Keep cursor, last lamp and DAC voltages unchanged even if V moves. Issue SKIP at 1.5 ms for 2 ms. No HIT.",
            ),
            (
                "YES",
                "Up ties its empty ASK to 5 V through 1 kΩ, down to ground. With a plug the switch is disconnected.",
            ),
        ]
        detail = "A live analog selector would let the old pitch drift during refusal. Sample all four 3V2 faders at 4 kframes/s, calibrate each endpoint and store code 0–65535 on a win. Require setup of 1 ms for gate levels and 8 ms for contact throws. A transition inside setup may choose either sampled level. Never rescan during selection."
        if a:
            states.append(
                (
                    "WHO",
                    "Load code round(65536 × lane / 5) on B in the same commit. Before any win hold zero.",
                )
            )
            detail += " WHO uses physical numbers 1 through 4. Its 51 kΩ pair adds up to about 0.1% gain error and its 100 kΩ bleed about 0.21% loss at 210 Ω. At 4 V allow 12.4 mV for these terms alone."
        if b:
            states.append(
                (
                    "ALL",
                    "High on the accepted snapshot forces the next lane. Low resumes after the actual last winner, even when all ASK are now low.",
                )
            )
            detail += " ALL shares the same sample word as CLK. No secondary cursor runs behind the override. A first forced edge after reset always takes 1."
    else:
        gesture = "Set each duck depth independently of the shared input level."
        topology = "Two selected controls, clipped numerical coefficient, monitored DAC and one analog product"
        route = "d = clamp(DEP,0,1) × clamp(KEY/5,0,1). Gain g = 1−d."
        outputs = "OUT, OPEN" + (", TAKE" if b else "")
        timing = "First edge takes 1, advance to 6 then wrap. Refresh gain every 250 µs. Slow envelopes up to 50 Hz proposed."
        states = [
            (
                "Step",
                "Break SEL for 10 µs. One new SEL feeds the matching key and depth. Keep old coefficient until both samples are settled.",
            ),
            (
                "Empty",
                "The +REF normal supplies a full-step envelope. Normalize its small series loss in the endpoint calibration.",
            ),
            (
                "Track",
                "Sample after ≥75 µs. Clamp before multiplying. Limit gain changes to 0.25 per frame and convert g to round(65535 g).",
            ),
            (
                "Output",
                "OPEN follows smoothed five times g. OUT uses that same node with the signed IN path. A static key holds continuously.",
            ),
        ]
        detail = "A raw transconductance command can cross zero. Here a bounded coefficient precedes the analog multiplier. The divider maps 6 V to at most 3.03 V before leakage. Calibrate zero and five, flatten below 1% and above 99%, interpolate the rest. The 10 kΩ divider sees the buffered key. With 1 kΩ series and 1 nF the nominal ADC time constant is 6 µs. The gain filter adds about 102 µs. Allow four frames plus input, scheduling and settling, 3 ms total. A stuck analog path still needs external muting."
        if a:
            states.append(
                (
                    "LIFT",
                    "Up grounds the contact and uses g = d. Down leaves the pull high and uses 1−d. Retain the old mode for 8 ms of stable sampling.",
                )
            )
            detail += " Slew from the actual previous coefficient, even during a second reversal. At DEP zero the upper mode stays silent regardless of the key."
        if b:
            states.append(
                (
                    "Removed voice",
                    "Subtract internal audible from IN continuously. Only the two separate driver resistors see cable loads.",
                )
            )
            detail += " Equal 51 kΩ arms give plus = IN/2, TAKE = 2 × plus − audible. Worst ratio 1.0021 gives subtraction error below 0.02 V at 4 V before offsets. A gain error redistributes the two voices, leaving their internal sum close to IN."
    return dict(
        patch=patch,
        experiment=dict(risk=risk, procedure=procedure, criterion=criterion),
        calc=calc,
        gesture=gesture,
        topology=topology,
        route=route,
        outputs=outputs,
        timing=timing,
        states=states,
        detail=detail,
    )


def counts(r):
    pop = r["population"]
    qty = Counter()
    for line in pop["lines"]:
        qty[line["mpn"]] += line["qty"]
    return qty


def channels(r):
    packages = r["population"]["channels"]
    return (
        len(packages),
        sum(len(c["used"]) for c in packages),
        sum(len(c["unused"]) for c in packages),
        sum(len(c["bypass"]) for c in packages),
    )


def table(headers, rows):
    def line(fields):
        return "| " + " | ".join(str(x).replace("|", "&#124;") for x in fields) + " |"

    return "\n".join([line(headers), line(["---"] * len(headers)), *(line(r) for r in rows)])


NAMES = ["Relay", "Splice", "Anchor", "Guest List", "Keyholes"]


def report(row, b):
    n = b.num
    d = b.details
    pop = row["population"]
    qty = counts(row)
    p = qty["OPA4197IPWR"]
    sw = qty["TMUX6112PWR"]
    mul = qty["AD633JRZ-RL"]
    cmp = qty["LM393BIPWR"]
    logic = {101: 19.6, 102: 13, 103: 13, 104: 19.6, 105: 13}[n]
    converter = 30 if n >= 104 else 23
    ref = 6 if n < 104 else 2
    load = 10.5 if n == 103 and b.a else 5 if n == 102 else 4 if mul else 2
    minus = p * 6 + sw * 0.05 + mul * 6 + load
    plus = minus + logic + converter + cmp + ref
    formula = f"{p} × 6 + {sw} × 0.05 + {mul} × 6 + {load}"
    calcs = [
        d["calc"],
        (
            "Positive rail",
            formula + f" + {logic} + {converter} + {cmp} + {ref}",
            round(plus, 3),
            "mA",
            "allocation, no faults",
        ),
        ("Negative magnitude", formula, round(minus, 3), "mA", "allocation, no faults"),
        (
            "Hot single short margin",
            f"96 − {plus:.3f} − 12/1.485",
            round(96 - plus - 12 / 1.485, 3),
            "mA",
            "positive rail, 80% of provisional 50 °C hold",
        ),
        (
            "Output fault",
            "24² / 1485",
            round(576 / 1485, 5),
            "W",
            "opposed ±12 V, minimum resistance",
        ),
    ]
    for call in b.plan["calls"]:
        if call["recipe"] not in ("cv", "audio"):
            continue
        label = call["control"][1:]
        if call["recipe"] == "cv":
            target = 4 if label == "WHO" else 5
            calcs.append(
                (
                    label + " split driver",
                    f"{target} × (1 + 1.5/100)",
                    target * 1.015,
                    "V",
                    "driver for nominal tip at 100 kΩ, compare 11.3 V rails",
                )
            )
        elif label in ("OUT", "REST", "TAKE"):
            calcs.append(
                (
                    label + " loaded tip",
                    "4 × 100/101.5",
                    400 / 101.5,
                    "V peak",
                    "local unity before 1.5 kΩ, 100 kΩ load",
                )
            )
        else:
            calcs.append(
                (
                    label + " loaded tip",
                    "5 × 100000/100210 × 100/101.5",
                    5 * 100000 / 100210 * 100 / 101.5,
                    "V",
                    "210 Ω selector, 100 kΩ discharge, local unity before 1.5 kΩ into 100 kΩ",
                )
            )
    if n == 101:
        calcs.append(
            (
                "Distinct HIT spacing",
                "2 + 1 + 0.2",
                3.2,
                "ms",
                "playback interval includes pulse, receiver low and guard",
            )
        )
        calcs.extend(
            [
                (
                    "Maximum playback delay",
                    "3 × 3.2",
                    9.6,
                    "ms",
                    "three pending starts after servicing any due arrival",
                ),
                (
                    "Sustained playback",
                    "1000 / 3.2",
                    312.5,
                    "Hz",
                    "upper service rate, burst envelope also applies",
                ),
                (
                    "Guaranteed four-request span",
                    "4 × 3.2",
                    12.8,
                    "ms",
                    "at most four winning words per rolling half-open interval",
                ),
            ]
        )
    if n == 103 and b.a:
        calcs.extend(
            [
                (
                    "Glide follower peak",
                    "5.25 / 0.990",
                    5.25 / 0.99,
                    "mA",
                    "full differential stress step, SHARP and track at zero resistance",
                ),
                (
                    "Weighted feedback peak",
                    "5.25 / (6.02 × 0.999)",
                    5.25 / (6.02 * 0.999),
                    "mA",
                    "multiplier drives divider and high impedance follower",
                ),
                (
                    "Signal allowance remaining",
                    "10.5 − 5.25/0.990 − 5.25/(6.02 × 0.999) − 5.25/1.485",
                    load - 5.25 / 0.99 - 5.25 / (6.02 * 0.999) - 5.25 / 1.485,
                    "mA",
                    "after simultaneous FIX cable charging, either rail",
                ),
                (
                    "Sharp time constant",
                    "(1010 + 210) × 0.110",
                    (1010 + 210) * 0.110,
                    "µs",
                    "upper RC scenario, shunt closed, verify Ron on applied rails",
                ),
            ]
        )
    if n in (101, 103):
        calcs.append(
            (
                "Occupied pilot leakage limit",
                "(4.75−1.8)/1.01",
                2.921,
                "µA",
                "1 MΩ pull, worst high threshold allowance",
            )
        )
    if mul:
        calcs.append(
            (
                "Product error example",
                "2 × 10 × 0.02",
                0.4,
                "V",
                "rated full-scale error with doubled output at ±15 V only",
            )
        )
    if n >= 104:
        calcs.append(
            (
                "Converter frame slack",
                "250−3 × 36−45−15−10−28",
                44,
                "µs",
                "1 MHz, two words, latch, status, guards, settling and seven ADC pairs",
            )
        )
    row["calculations"] = [
        dict(zip(("subject", "formula", "result", "units", "assumptions"), z)) for z in calcs
    ]
    pinmap = ", ".join(f"GP{k} {v}" for k, v in sorted(b.pins.items()))
    process = (
        "RP2354B at 48 MHz from 12 MHz crystal. Reserve 16 KiB SRAM and 256 KiB flash. Use 20 µs gate samples, no audio processing. "
        + pinmap
        + ". "
    )
    if n >= 104:
        process += "GP26 SDA, GP27 SCL, GP28 ARM, GP30 VALID. GP41–43 monitor reference, DA and DB at 4 kframes/s. ADC 12 nominal bits, 0 to filtered 3V2. DAC A/B 16 bits, 0–2.5 V. "
    elif n == 101 and b.b:
        process += "LIMIT ADC 12 bits, 0–3V2, 250 samples/s. No DAC. "
    else:
        process += "ADC and DAC unused. "
    process += "Use regulated 3V2, internal core converter, SWD service and RUN reset. See the linked operating limits."
    if n == 101:
        process += " Reserve three 16-byte lane and timestamp entries (48 bytes within the existing 64-event pool). Use bounded comparison and one insertion per word. Cancel all queued starts and pulse timers on reset."
    row["behavior"] = dict(
        timing=d["timing"]
        + (
            " CLK 0–100 Hz. CLK, NEXT and WAIT need ≥1 ms high and ≥1 ms low. Guarantee up to four winning words in any rolling 12.8 ms interval [t, t+12.8 ms). Accept closer bursts while a pending slot is free."
            if n == 101
            else " Accept 0–100 Hz with high and low each ≥1 ms."
        ),
        startup="Blank commands and lamps for ≥500 ms and until rails and inputs settle. Arm only after low CLK and released RST. No startup pulse.",
        reset="RST high cancels timers and pulses, clears ownership and selectors, lamps dark. Rearm after 1 ms stable low on RST and CLK. First action follows the table.",
        simultaneous="Reset wins, then "
        + (
            "service any due playback before arbitration. Priority is NEXT, fresh WAIT, "
            + ("deadline, " if b.b else "")
            + "clock. Collapse same-sample events."
            if n == 101
            else "use one input snapshot per clock. Apply previously stable modes before the step."
        ),
        clipping="Constrain sources to the front table. Excess can saturate the buffers. Ignore out-of-range results and remove overload before reset.",
        inactive={
            101: "Ignore WAIT on any lane except a playing wait with no departure reserved. CV returns toward ground with no selector.",
            102: "Idle routes disconnected. Armed dry state follows BED. Allow 50 ms on reset for the 1 MΩ bleeds to park the slew nodes.",
            103: "Other landings cannot fire FIX. CV decays to zero without selection.",
            104: "Unselected faders cannot change outputs. DAC isolated on reset.",
            105: "Only the selected envelope controls gain. Reset isolates gain, OPEN and OUT decay toward zero.",
        }[n],
        failure="Overload, bad clock, queue overflow or supply loss invalidates outputs. On detected fault inhibit events and release all enables. External mute required during faults or power changes.",
        recovery="Remove fault. Check rails and outputs, restart with RUN and repeat cold qualification. "
        + (
            "Without CLK, NEXT and fresh active cues still work."
            if n == 101
            else "Missing musical clock alone freezes progression."
        ),
        impedance="Keep analog selectors, contact pilots and feedback on Front. Only conditioned logic, filtered ADC signals and supplies cross with returns.",
        depth_with_cable="Two boards with 12 mm posts. Allow 43.3 mm to mated plug and about 53 mm with ribbon bend, pending cable and header checks.",
        processing=process,
    )
    if n == 101:
        row["behavior"].update(
            reset="RST high overrides even a due start. Cancel pending starts, truncate HIT and clear all selectors, lamps, counters, arm flags and overload. Rearm after RST and CLK both stay low for 1 ms. Start again at 1.",
            failure="A full musical queue latches overload on the first rejected winner. Finish accepted notes and blink the final lamp. On a timing, internal storage or power fault invalidate outputs immediately, cancel commands and mute externally.",
            recovery="For musical overload reduce the request rate and reset with RST. No automatic replay. For a hardware or timing fault remove the cause, check rails and restart with RUN. Without CLK, NEXT and fresh active cues still work.",
        )
    diag = row["diagram"]
    pins = table(
        ["From", "To", "Signal", "Domain", "Mate"],
        [
            (e["source"], e["destination"], e["signal"], e["kind"], e["link"] or "local")
            for e in diag["edges"]
        ],
    )
    blocktable = table(
        ["Block", "Board", "Purpose", "Operation", "Topology"],
        [[e[k] for k in ("id", "board", "purpose", "behavior", "topology")] for e in diag["blocks"]],
    )
    front = table(
        [
            "Stable ID",
            "Legend",
            "Gesture or signal",
            "Range",
            "Default or inactive",
            "Interface",
            "Lamp or up / down",
        ],
        [
            [
                c["id"],
                c["label"],
                c["function"],
                c["range"],
                c["normal"],
                c["load"],
                c["lamp"] or " / ".join(c["states"]) or "—",
            ]
            for c in row["controls"]
        ],
    )
    operating = table(
        ["Event or condition", "Response"],
        [
            [k.replace("_", " ").capitalize(), v]
            for k, v in row["behavior"].items()
            if k != "processing"
        ],
    )
    calc = table(
        ["Calculated quantity", "Expression", "Result", "Assumptions"],
        [[c[0], c[1], str(round(c[2], 5)) + " " + c[3], c[4]] for c in calcs],
    )

    def channels_text(chs):
        return " · ".join(c["slot"] + " " + c["function"] for c in chs) or "—"

    allocation = table(
        ["Package", "Used", "Parked", "Bypass IDs"],
        [
            [
                a["instance"],
                channels_text(a["used"]),
                channels_text(a["unused"]),
                ", ".join(a["bypass"]),
            ]
            for a in pop["channels"]
        ],
    )
    chart = ["flowchart LR"]
    for block in diag["blocks"]:
        chart.append(f'  {block["id"]}["{block["board"]} · {block["purpose"]}"]')
    paths = {}
    for e in diag["edges"]:
        paths.setdefault((e["source"], e["destination"]), set()).add(e["signal"])
    for (src, dst), items in paths.items():
        chart.append(f'  {src} -->|"{", ".join(sorted(items))}"| {dst}')
    experiment = d["experiment"]
    change = ", ".join(row["delta"]["add"]) or "Core"
    return f"""# {row['key']} · {NAMES[n-101]}

{d["patch"]}

**Proposal for one instrument · physical hold · hardware tests NOT RUN.** [Expanded CSV]({row["key"]}.csv) · [Shared electrical limits and evidence](evidence.md)

## What the player controls

{d["gesture"]} Change from the base instrument — {change}. Each stable ID retains the printed text after its role prefix. Switch states run up then down. The same components serve both face arrangements.

{front}

## Routing

```mermaid
{chr(10).join(chart)}
```

{blocktable}

{d["route"]} {d["detail"]}

{table(["State or action","Consequence"],d["states"])}

{operating}

## Timing and electrical budget

{process}

{calc}

Allocated per rail in mA — 6 per quad, 0.05 per switch package, 6 per product, {load} for cable, ladder and signal drive. On positive only add {logic} for the 5 V path including regulator, {converter} for the converter input, one per comparator package and {ref} for the reference including tracks. Include parked channels. Maximum estimated 5 V regulator heating below {12*logic} mW at 12 V input under this allocation. Check hot PTC margin and rail heating against [common assumptions](evidence.md) before accepting any option. The remaining negative margin after one saturated short is {96-minus-12/1.485:.2f} mA.

## Try to disprove it

**Risk** — {experiment["risk"]}

{experiment["procedure"]}

**Proposed acceptance** — {experiment["criterion"]} These are rejection targets, with no measured performance implied.

## Interfaces and allocation

{pins}

{allocation}

Channel rows use physical pins where multiple sections share a package. Each fixed device has one service slot. Read the instance terminals, manufacturer and supplier evidence in the expanded CSV. Keep unresolved fields on hold.
"""


def summary(rows):
    lines = []
    for row in rows:
        p = row["population"]
        q = counts(row)
        k = row["key"]
        gaps = sorted(
            {
                l["order_code"]
                for l in p["lines"]
                if any(g["field"] not in ("assembly", "application") for g in l["gaps"])
            }
        )
        lines.append(
            [
                f"[{k}]({k}.md)",
                len(row["controls"]),
                p["fitted"],
                len(p["lines"]),
                len(p["links"]),
                "/".join(map(str, channels(row))),
                "/".join(
                    str(q[x]) for x in ("OPA4197IPWR", "TMUX6112PWR", "AD633JRZ-RL", "DAC80502DRXR")
                ),
                "/".join(str(c["result"]) for c in row["calculations"][1:3]),
                ", ".join(gaps) or "See role holds",
            ]
        )
    return (
        """# Five ways to interrupt a clock

Relay waits for a musician. Splice trades one waveform for another. Anchor interrupts motion with a fixed point. Guest List asks who can play. Keyholes uses a different envelope on each beat.

**Physical hold. Hardware tests NOT RUN.** Each line represents one independent proposal with either front. All grouped lines retain assembly review. No hand operations, sockets, DNP populations or alternates assumed. Hardware and leads stay separate. The CSV repeats each group quantity for traceability. Count unique instances only.

"""
        + table(
            [
                "Instrument",
                "Controls",
                "Fitted",
                "Open lines",
                "Pairs",
                "ICs / used / parked / bypass",
                "Quads / switches / products / DAC",
                "Positive / negative mA",
                "Evidence gaps beyond application and assembly",
            ],
            lines,
        )
        + f"""

[Evidence and decisions](evidence.md) · [Control handoff](interfaces.csv) · [Circuits and instances](records.json) · [Recipe inputs](recipes.json)

Across the alternatives, {sum(r['population']['fitted'] for r in rows):,} instance records map to {sum(len(r['population']['lines']) for r in rows):,} proposed groups. These totals describe comparisons only. The {sum(len(r["controls"]) for r in rows)} control rows preserve source keys independently for each option. Edit legends through the control definitions with an alias reason. Keep terminal 3 high on upright tracks and swap ends when rotating. Protect fader travel with both neighbour cables fitted. Lamp ownership indicates the active lane, independent of slider height.

Reproduce from repository root with Python 3.10 or later. With the panel workflow dependencies add --panel to test.py for direct profile and directed-path checks. Omit --check to regenerate the proposed evidence here.

```sh
python3 prototype/C21/build.py --check
python3 prototype/C21/test.py
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C21
```
"""
    )
