"""Musical commitments, engineering assumptions and rejection tests."""

import math
from collections import Counter

# Patch, greatest risk, test procedure, rejection threshold and calculated witness.
CASES = {
    106: [
        (
            "Cross R6 below R1 while six different rhythmic CVs are running. Listen for G6 to lead only after LAP.",
            "Chatter near equal heights reorders the drums.",
            "Set six codes to 3000,3000,300,700,900,1300. Move R2 to 100 after slot two.",
            "Observe G3,4,5,6,1,2 then G2,3,4,5,6,1. No BUS difference over 20 mV after 2 ms for a 4 V source.",
            "BUS on source 3",
            "4 × 1M/(1M+1210)",
            4e6 / 1001210,
            "V",
            "1 kΩ isolation plus 210 Ω switch scenario, low impedance drive, settled remote sense",
        ),
        (
            "Hold FREEZ during a fill, park R4 at the bottom, then release it on the penultimate beat.",
            "A release near the downbeat could expose a partially updated order.",
            "Begin with ascending codes 600 through 3600. Freeze two laps, lower R4 to 100, release one slot before LAP.",
            "Two identical frozen laps followed by exactly 4,1,2,3,5,6. Repeat with release inside setup and require a full deferred lap.",
            "Unchanged frozen events",
            "2 × 6",
            12,
            "edges",
            "FREEZ asserted before both boundaries",
        ),
        (
            "Set a quiet 1 V source next to a loud drum. Patch RANK to velocity and leave BUS at unity.",
            "The live wiper could leak into the accent or change source gain.",
            "Capture R2 at half scale, raise it immediately and present 1 V to IN2.",
            "During that lap G2 must coincide with RANK 2.50 ±0.05 V and BUS 1.00 ±0.02 V after 2 ms. Expect the new accent only next lap.",
            "Midscale accent",
            "2 × 2.5 × 32768 / 65536",
            2.5,
            "V",
            "DAC A half scale and equal feedback resistors",
        ),
    ],
    107: [
        (
            "Turn only LV5 halfway up. Patch the fifth slice to a delay and leave DRY on a clean channel.",
            "A high impedance idle tap can prolong the previous send.",
            "Inject 4 V, step past five with all other tracks down and monitor every OUT and DRY into 1 MΩ. Repeat into 100 kΩ against the loaded targets.",
            "After 1 ms on five require OUT5 and DRY each within 60 mV of 2 V. On six require DRY within 60 mV of 4 V and OUT5 below 20 mV. For 100 kΩ use 1.970 and 3.941 V targets with the same tolerance.",
            "Half send at loaded jack",
            "2 × 1M/(1M+2500+210) × 100/101.5",
            2e6 / 1002710 * 100 / 101.5,
            "V",
            "10 kΩ track at half, 100 kΩ destination",
        ),
        (
            "Set LV1 and LV5 to different levels, turn TAIL up and patch the outputs as slowly refreshed modulation.",
            "Held values can be accidentally subtracted from later dry steps.",
            "Track 4 V at half on five for 100 ms. Advance to silent six and check the next seven steps. Switch TAIL down.",
            "At 10 Hz require OUT5 change below 20 mV before refresh and DRY within 80 mV of 4 V on six. Clear idle sends below 20 mV within 30 ms of stable down.",
            "Seven intervals of drift",
            "0.25 nA × 0.7 / 19 nF",
            0.25 * 0.7 / 19 * 1000,
            "mV",
            "illustrative total leakage, two 10 nF −5% capacitors",
        ),
        (
            "Send every other slice to one effect through WET, leaving the individual jacks free for monitoring.",
            "A short on an individual output could mute the shared effect feed.",
            "Apply 4 V with LV5 at half and all other tracks down. Compare WET before and during a short on OUT5.",
            "Require WET within 60 mV of 2 V on five and below 20 mV on six after 1 ms. Change from short below 10 mV after settling.",
            "Opposing independent sum ratio error",
            "100 × ((1.001/0.999)² − 1)",
            100 * ((1.001 / 0.999) ** 2 - 1),
            "%",
            "two inverting stages, resistor error alone",
        ),
    ],
    108: [
        (
            "Feed A and B from different oscillators. Keep PAN3 low and flip SWP3 to reverse that beat only.",
            "Gain tracking could pull an identical pair off center.",
            "Drive both inputs at 2 V, sweep every fader through low, middle and high with each lever both ways. Then reverse only the third beat with B grounded.",
            "After 2 ms require each identical channel within 0.2 V of 2 V. For A only, the larger signal must trade sides only on three.",
            "Mirrored left at quarter travel",
            "(1 − 0.75) × 2 + 0.75 × (−2)",
            -1,
            "V",
            "A +2 V, B −2 V, SWP up, ideal before cable",
        ),
        (
            "Run two opposite polarities and monitor DIFF as a mono accent. Move PAN2 to center until the accent disappears.",
            "Residual cell mismatch defeats center cancellation or clips a hard difference.",
            "Use +4 and −4 V for the extremes. Then drive A and B together with a 4 V peak 20 Hz–20 kHz sweep. Measure nonzero equal L and R and their DIFF at center in both switch states.",
            "At center require |DIFF| below 0.20 V peak with each equal-input speaker above 3.5 V peak. Also repeat center with opposite inputs. At extremes require opposite signs and magnitudes between 7.2 and 8.8 V with no flat top.",
            "Difference headroom",
            "11.3 − 2 × 4",
            3.3,
            "V",
            "one rail to nominal peak, before swing and gain error",
        ),
        (
            "Alternate hard-left and hard-right beats. Raise SLEW until the image travels through center while the lamps stay sharp.",
            "Control lag may postpone the lamp change or miss a short step entirely.",
            "At 1 Hz step from direct low to direct high with A at 2 V and B grounded. Measure right gain and lamp edges with SLEW clockwise.",
            "Lamp changes within 0.2 ms. With measured 1 µF and 100 kΩ, right reaches 63% in 80–125 ms and 95% within 350 ms.",
            "Full glide 10–90%",
            "ln(9) × 101 kΩ × 1 µF",
            math.log(9) * 101,
            "ms",
            "nominal components, no servo lag",
        ),
    ],
    109: [
        (
            "Loop each send into its return. Set the third mix halfway and unplug only R3 during playback.",
            "Return insertion can create a missing transient or disturb its send.",
            "Apply 4 V and alternate dry and full wet across four direct loops. Remove R3 at half mix and record HIT and the send bank.",
            "Require settled OUT within 0.12 V of 4 V with or without R3. After 0.2 ms all idle sends below 20 mV and exactly one HIT per accepted advance.",
            "Empty loop at half wet",
            "4 × (1 + 100000/(100000+210) × 1M/1001500)/2 × 100/101.5",
            2 * (1 + 100000 / 100210 * 1e6 / 1001500) * 100 / 101.5,
            "V",
            "tip isolated, before small wiper bleed",
        ),
        (
            "Leave a delay returning on R1 after its beat ends. Monitor TAIL separately from the selected loop.",
            "Inactive dry normals can be mistaken for effect tails.",
            "At beat two present 4 V to R1 and R3, leave R4 empty, vary R2 ±5 V, then remove both inactive inputs.",
            "Settled TAIL 1.96 ±0.08 V, change below 30 mV when varying R2, then below 20 mV with all idle returns empty.",
            "Three equal tail peaks",
            "3 × 5 × 25/100",
            3.75,
            "V",
            "three independent inactive returns before jack loss",
        ),
        (
            "Hold BYP high through beat three and release it into a running effect. Monitor S3 alongside OUT.",
            "Bypass switching may interrupt the source bank.",
            "Use 4 V dry, −2 V at R3 and SEND3 at half. Assert BYP across the clock into three, then release mid-step.",
            "S3 remains within 0.12 V of 4 V throughout stable beat three. OUT moves from 4 ±0.12 V to 1 ±0.08 V within 0.5 ms. HIT count unchanged.",
            "Revealed mix",
            "(4 − 2) / 2",
            1,
            "V",
            "ideal halfway travel, opposite polarities",
        ),
    ],
    110: [
        (
            "Alternate bright and dark sources. Raise FADE6 alone to smooth the lap boundary.",
            "An early clock can double-trigger NEXT or skip a source.",
            "After the first two clocks alternate 500 and 250 ms intervals with every track at half, then repeat with only FADE6 high.",
            "Require ten visits per source and 60 on-time logical requests. At half travel expect 60 distinct rises. For only FADE6 full, flag the ten unrepresentable coincident pairs and leave the physical output unqualified. Also flag FADE2 at 0.999 after 500 ms with two requests only 0.5 ms apart. Never count a delayed rise as on time.",
            "Half overlap on a long prediction",
            "500 × 0.5",
            250,
            "ms",
            "last completed interval 500 ms, new edge at the deadline",
        ),
        (
            "Raise LOCK halfway through the sixth fade, keep playing clocks, then release for a fresh sixth beat.",
            "A cancelled crossing could leave the next source selected after release.",
            "Apply 3 V to IN6 and ground the others. Assert LOCK after NEXT, hold for three edges, release between clocks. Repeat with RST during LOCK and with simultaneous RST, LOCK and CLK. Maintain high LOCK across two more clocks. Release on a clock, then supply a fresh rising edge.",
            "Within 0.5 ms recover 3 ±0.3 V. No new pulses while locked. Without reset the first fresh edge restarts six and the next reaches one exactly once. With reset require silence until the fresh edge after release, which starts source one without NEXT.",
            "Held duration across three ticks",
            "3 × 250",
            750,
            "ms",
            "uniform 250 ms period during lock",
        ),
        (
            "Patch PAIR through a bright filter. Set FADE6 to full so that only the incoming first sound reaches the filter.",
            "Side parity may be reversed or PAIR may remain open after handoff.",
            "Use 2 V at IN6 and 4 V at IN1. Check midpoint of 6→1 and 1→2, then turn all times to zero.",
            "At 6→1 midpoint require PAIR 2 ±0.20 V and OUT 3 ±0.30 V. Confirm opposite bank on the next step and below 20 mV on PAIR during hard cuts.",
            "Incoming only",
            "4 × 0.5",
            2,
            "V",
            "equal gains, distinct 2 V outgoing source",
        ),
    ],
}


def study(n, v):
    patch, risk, test, criterion, *calc = CASES[n][["Core", "A", "B"].index(v)]
    gesture, inputs, route, topology, outputs = {
        106: (
            "Rank only at a lap boundary",
            "IN1…6",
            "Index selects a single follower",
            "Six SPST paths to a pulled-down bus",
            "BUS" + (" and RANK" if v == "B" else ""),
        ),
        107: (
            "Divide each slice by its own track",
            "IN",
            "Keep dry arithmetic upstream of the jacks",
            "Eight live followers feeding a balanced difference",
            "OUT1…8, DRY, POS" + (", WET" if v == "B" else ""),
        ),
        108: (
            "Invert any pan locally",
            "A and B",
            "Cross-route complementary gains",
            "Two current servos, four audio cells and two sums",
            "L and R" + (", DIFF" if v == "A" else ""),
        ),
        109: (
            "Mix each dry and returned pair at the track",
            "IN and R1…4",
            "Switch the active send and pre-blended wiper together",
            "Independent send and wet selection with switched normals",
            "S1…4 and OUT" + (", TAIL" if v == "A" else ""),
        ),
        110: (
            "Capture outgoing time on entry",
            "IN1…6",
            "Alternate owners at edges, fade ahead of them",
            "Two six-way banks and two voltage-controlled current paths",
            "OUT" + (" and PAIR" if v == "B" else ""),
        ),
    }[n]
    timing = (
        "10–1000 ms between accepted rises, high and low ≥1 ms"
        if n != 110
        else "20–2000 ms between rises, high and low ≥1 ms, 250 µs gain frames, 50 µs event service"
    )
    if n == 107 and v == "A":
        timing = "10–100 ms between rises for specified retention, high and low ≥1 ms"
    return dict(
        patch=patch,
        experiment=dict(risk=risk, procedure=test, criterion=criterion),
        calc=calc,
        gesture=gesture,
        inputs=inputs,
        route=route,
        topology=topology,
        outputs=outputs,
        timing=timing,
    )


ANALOG = """A CD4017BM96 runs on the local 5 V rail. Clock inhibit stays low. Reset is NAND(RUN, /WRAP), with RUN true only after READY rises and RST falls. READY uses 100 kΩ × 1 µF and a discharge diode. Hold an external reset for a slow or interrupted ramp. The first playable position is **already one** during reset. Count Q0 through Q(n−1). Qn charges the 10 kΩ / 1 nF wrap detector, which resets the counter to zero and stretches reset while the capacitor discharges. During wrap Q0 may turn on before reset finishes. The counter remains on one.

Clock qualification and each lane use 10 kΩ × 1 nF. A raw Q must agree with its delayed copy before L rises. Q falling immediately disables L. At the HC132 4.5 V test thresholds 1.55–3.15 V, ideal rise delay is −10 µs ln(1−VT/4.5) = 4.22–12.04 µs. Allow 3–15 µs per stage as a test target. Check CD4017 drive, actual 5 V thresholds, propagation and the **minimum** wrap pulse against 260 ns reset and 400 ns recovery at 5 V. A short wrap can leave the instrument in an unused state. Require a complete wrap within 100 µs, no overlapping enables and a low clock before the next accepted rise. A reset edge within the comparator uncertainty window can truncate an event. Reject false triggers.

One high L drives a lamp through 2.2 kΩ. At 5.25 V and assumed 1.6 V red drop this draws ≤1.68 mA with −1% resistance. Confirm logic high ≥2 V at the TMUX and low ≤0.8 V with switch loading. Test actual brightness, sweep and the physical orientation of both switch throws where fitted."""

PROCESS = """Use the rack-only processor recipe. TPS562208 with 48.7/10 kΩ gives 0.765 × 5.87 = 4.49 V. Isolate by Schottky and regulate to 0.8 × (1 + 3.01/1) = 3.208 V. Keep the ADC supply filter and internal 1.1 V converter. A 12 MHz crystal with two 15 pF legs needs about 2.5 pF additional loading to reach 10 pF. Confirm drive, startup and dropout. RUN pulls high through 10 kΩ, service reset and BOOT use 1 kΩ to ground on press. Hold BOOT through reset for ROM recovery. Use SWCLK/GND/SWDIO at target voltage and require a verified readback before play. Leave unused GPIO with defined internal pulls, USB disconnected. Reserve 256 KiB of 2 MB stacked flash and 16 KiB of 520 kB SRAM including 64 timestamped 16-byte events. No firmware supplied.

Use GPIO0/1 for CLK/RST and 2 for the extra gate when present, 3–5 for address, 6–11 for lamps. ADC0 is GPIO40. The 3V2 track bank draws at most 6 × 3.4/8k = 2.55 mA. A single active lamp draws ≤1.82 mA through 1 kΩ at 3.4 V with Vf ≥1.6 V. Test 4 mA pad drive. The scanner and tracks share 3V2. A full clockwise code may clip against the filtered ADC rail. Check that the mux never overdrives the ADC, including power cycling. Calibrate end stops and clamp normalized travel to [0,1]. Keep the mux and tracks together, cross at SCAN via 1 kΩ with the 10 nF reservoir on the ADC side. With a 3 kΩ maximum track Thevenin resistance and a provisional 500 Ω switch allowance, τ ≤47.4 µs including +5% C and +1% series R. Wait 500 µs per address, discard the first conversion then average four. At 48 MHz / 96 cycles, five conversions take 10 µs. A 520 µs slot gives 3.12 ms per frame, 9.62 ksample/s aggregate. Use only complete frames. Nominal 3.2/4096 = 0.781 mV per code. Nine effective bits would mean about eight raw codes per effective step.

Reserve 2400 cycles per 50 µs tick at 48 MHz. Budget 480 for edge capture and queue handling, 720 for control calculations, 600 for serial service and 600 for background and margin. Hardware-timestamp both edges. Require two stable logic observations 20 µs apart, <100 µs logic event latency and ≤50 µs scheduling jitter. Disarm on queue overflow, missing scan frames for 10 ms or failed converter initialization. Reset the watchdog on a verified frame only. A stopped clock or dead processor cannot ensure mute with latched outputs. Verify independent watchdog and brownout behavior before relying on this proposal."""

DAC = """The 3.2 V DAC uses I²C with SDA GPIO26 and SCL GPIO27. Strap SPI2C high, RSTSEL and A0 low, giving address 0x48. Each 1.5 kΩ pull-up draws at most 2.29 mA at 3.4 V, under the 3 mA bus sink assumption. At 80 pF including the stack, 30–70% rise ≈0.8473 × 1515 × 80 pF = 103 ns against the 120 ns Fast-mode Plus limit. Reject greater than 120 ns or VOL above 0.45 V. Verify the bus loading and controller timing at 1 MHz.

Keep GPIO28 ARM low through initialization. Its 1 kΩ feed and 10 kΩ pull-down drive VALID, observed by GPIO30. A dual open-collector comparator vetoes permission outside a VREFIO window. Nominal thresholds are 3.2 × 22/32 = 2.20 V and 3.2 × 100/120 = 2.67 V. Across 3.14–3.28 V and opposing 1% parts the tight limits are 2.27 and 2.61 V approximately. Require the reference in 2.48–2.52 V after settling, verify offset and sink margin at 3.44 mA, and verify VALID low ≤0.8 V and high ≥2 V. A window alone cannot detect a headroom alarm. GPIO41/42/43 observe VREFIO, DA and DB through independent 1 kΩ / 1 nF networks. Each allows 7 µs settling. Qualify the ADC scale against an independent service meter and reject >20 mV code-to-voltage disagreement. Reserve three discard/read pairs = 12 µs per 250 µs frame and keep the last 10 µs of each 520 µs scan slot clear for the fader. No readback of a buffer substitutes for a voltage check.

| Phase | Required observation before proceeding | On interruption |
| --- | --- | --- |
| Cold or warm restart | ARM low, VALID low, selectors and event outputs low. Disable internal pulls on sense pins. Wait for stable rails and ≥250 µs POR. For guaranteed POR require VDD below 0.7 V for ≥1 ms beforehand. Always assume retained data. | Stay isolated. Do not assume a brownout cleared registers. |
| Program while isolated | Explicitly set CONFIG 03h to 0, GAIN 04h to 0103h (divide reference, gain two), SYNC 02h to 0003h. Load both zeros, then TRIGGER 05h bit 4. | A bad divider can assert REF-ALARM and drive both outputs to zero. Clear the entire sequence, including shadow data, on retry. |
| Check | Read back writable settings and both buffers. Read STATUS 07h bit 0 clear twice, separated by 1 ms. Require valid reference and both analog outputs zero within 20 mV. Exercise half-scale then zero on each channel while isolated. | Mismatch, absent ACK, incomplete byte or stuck bus inhibits ARM. Do not trigger a partly written pair. |
| Run | Assert permission only with the intended first pair loaded and checked. Require VALID high. Read status every 250 µs even when idle and compare both outputs to the staged pair after LDAC. | Drop ARM and all selects, blank lamps and pulses, discard pending commands. Latch a service diagnostic with the last phase, ACK result, status, VALID and ADC readings for SWD inspection. Require explicit reset and full reinitialization. |

A register read uses address/write, index, repeated start, address/read, MSB with ACK and LSB with NACK. Three 36-clock writes for two data words and LDAC plus one 45-clock status read take 153 µs. Allow 15 µs bus guards, 10 µs analog settling and 22 µs monitor service, leaving 50 µs per 250 µs update. At 48 MHz this is 12,000 cycles with a hardware bus peripheral. A frame cannot be preempted by writing half a new pair. If a transaction fails mid-pair, drop ARM immediately even if the last landed gains sound correct. Treat a lost acknowledgment at LDAC as an unknown output state. An edge or LOCK cancels any uncommitted trigger, then rewrites both shadows. Allow one in-flight frame plus a replacement, 500 µs maximum from a qualified edge. Rank then has at least 500 µs before G. At a 100 µs first-order settling constant, residual after a 5 V change is 5 exp(−5) ≈34 mV. Check the additional offset budget and require the stated accuracy by 2 ms. Check real converter settling under load. Half an LSB is 19.1 µV before gain and offset.

A status alarm can disappear and restore retained data before software polls. The analog window only catches actual reference excursions. At 3.14 V with REF-DIV set, 2.48–2.52 V sits within the 2.4 to 3.14−0.2 = 2.94 V reference input limits of §7.3. The default undivided ceiling is only (3.14−0.2)/2 = 1.47 V. Test injected faults at each phase, detection within one frame for persistent faults, stale data on fast return, and watchdog isolation on a stalled processor within 10 ms. A sub-frame transient can still pass. Hold if a transient, rail loss or ADC common-scale error defeats the interlock. Keep the 1 µF reference filter above 150 nF effective."""


CELL = """Use SSI2164S-TU in AB mode. Each used current input has a 51 kΩ feed and series 499 Ω / 560 pF shunt to ground. At 5 V, 98.1 µA peak is below the 1 mA input rating. Each transimpedance stage holds the output near virtual ground with 51 kΩ and 22 pF in parallel, nominal pole 142 kHz. Check compliance within ±100 mV through reversals. Follow with inversion for positive polarity. The 150 nA illustrative offset gives 7.65 mV per cell, before cancellation. Check gain, bleed, feedthrough and recovery at both temperature extremes. The ±8 mA per package allowance gives ≤192 mW from 24 V before signal load. Verify temperature in the actual stack. A family listing cannot establish tube packaging."""

NOTES = {
    106: """At slot one sort the last complete six-way frame. Walk the ascending list in groups anchored to each smallest remaining code. Treat offsets through 32 codes as tied, then order that group numerically by column. This avoids a non-transitive pairwise comparator. Quantize each wiper by retaining the last accepted reading until movement exceeds 12 codes. At the tie boundary, exact ties are deterministic but noise can still shift group membership. Compare fresh startup against prior near-ties. Store the permutation and heights together. The snapshot is immutable until the next lap.

GPIO12–17 enable the six isolated inputs and 18–23 drive G1–6. GPIO24 drives LAP. Disable the old bank for 10 µs, select the new column, light it and schedule its 2 ms G pulse 1 ms later for BUS settling. LAP coincides with the first G. A same-column repeat still retriggers. Suppress a manual reset transition until all accepted input levels are stable. BUS uses a 1 MΩ bleed and split feedback driver. With 100 pF stray the driven node settles in roughly 7 × 1.21 kΩ × 100 pF = 0.85 µs. The split feedback dominates. With 210 Ω switching and 1 kΩ isolation the 5 V DC loading error is 6.04 mV before the input load and offset. The 20 mV test target includes both. Reject mapping the sorted index directly to G instead of the original column.""",
    107: """Drive all eight tracks from the buffered input. At 5 V and 8 kΩ minimum per track the follower supplies 5 mA. Each selected wiper feeds a 1 MΩ discharge and unity tap. At center and +20% track the loading loss is at most 3210/1003210 = 0.32% in the switch scenario. Calculate the remainder directly from the eight live taps before any storage. With R = 51 kΩ and C = 22 pF, H = 1/(1+sRC). The minus node receives eight R feeds with R parallel C feedback. The plus node receives IN through R, eight shunts R to ground and C to ground. Thus V+ = IN/(9+sRC), and DRY = (1+8H)V+ − HΣtap = H(IN − Σtap). The previous two-pole WET cascade is absent from the subtraction. At full send the two paths cancel at any frequency for ideal matching. The loaded corner sweep in [the calculations](analysis_checks.py) gives less than 36 mV peak residue for 4 V peak at the screened frequencies. Test every lane over 20 Hz–20 kHz. Require <80 mV peak residue after settling and no clipping at ±5 V. Check end resistance, op-amp phase, cable and track tolerance separately.

A 1 MΩ bleed alone would leave 97% of a 100 pF raw value after a 3 µs break. Qualify each /L through a separate 1 kΩ / 1 nF delay and two NANDs. After L falls, disconnect the live source and open any hold sampler first. Then DUMP grounds raw through 1 kΩ and a switch. The target delay is 0.35–1.4 µs plus at most 0.2 µs switch latency. At the shortest 3 µs break, 1.4 µs remains for at least 11 time constants at 1220 Ω and 100 pF. Check that hold opens within 0.2 µs and DUMP never starts before 0.35 µs. DUMP drops on reselection. The resistor limits any switching overlap to about 5 mA at 5 V. No live source shares its raw node with another. Verify raw decay below 1 mV before the next lane, peak glitches during discharge and aperture disturbance below 1 mV on the held node. Check decoder wrap as well as adjacent steps.

Eight equal 10 kΩ sections span +REF. Select taps 0–7, so position = 5(i−1)/8 V. At midscale the 20 kΩ Thevenin resistance into 1 MΩ costs 49.5 mV including 210 Ω. With opposing 1% halves add 25 mV. Require an external decoder with thresholds halfway between nominal addresses and delay reading for 1 ms after CLK. No position sample during a break. A shared attenuator after the selection would lose the independent levels.""",
    108: """Generate HALF with equal 51 kΩ legs and a buffer. Each buffered wiper X also drives a unity inverter referred to HALF, hence M = 2 HALF − X. The lever chooses X or M. After selection W is the chosen voltage and D = 2 HALF − W. For the unfiltered path the selected target is W. The open lever and selector break discharge toward direct low. Check contact bounce under audio and reject a reversed throw.

Give each polarity its own reference cell with −5 V through 51 kΩ. The companion demand W or D enters the servo minus node through another 51 kΩ. When reference current exceeds demand the amplifier drives the shared VC upward through a positive diode and 4.7 kΩ. The cell currents fall until gain ≈ demand/5. Clamp the summing node with back-to-back paths through BAV99 and integrate with 100 pF. Three VC inputs at 9 kΩ minimum appear as 3 kΩ. To reach 3.3 V control requires about 3.3 × (1+4.7/3) + 0.8 = 9.27 V. Check output swing, loop stability and recovery from exact zero. Resistor ratios alone contribute up to 0.20% per pair. A simple linear voltage into the exponential gain pins would give a deep hole at center.

With w = W/5, L = (1−w)A + wB and R = wA + (1−w)B. Sum like-side currents from the two packages. Four active audio cells need two extra reference cells. Park the fourth cell of each package. Check mono tracking over temperature and gain error at unity.""",
    109: """One bank connects IN to one 100 kΩ loaded send. Use the driver before its tip resistor as the local return normal through a separate 1.5 kΩ limit. It follows dry only while selected and tends to zero when idle. A patched zero still counts as a return. Hot insertion can bridge contacts. Confirm that the normal disconnects without dragging the send.

Drive each track between the buffered input and its own buffered return. A second bank selects one isolated wiper. Its fraction f gives BLEND = (1−f)IN + fR. Even at opposite ±5 V ends, 10 V / 8 kΩ = 1.25 mA per track, ≤5 mA common drive and 12.5 mW per track. Check actual track derating. At mid travel the 1 MΩ load with 3 kΩ source, 1 kΩ isolation and 210 Ω switch loses 0.42%. This passive interpolation replaces a switched control and OTA pair to avoid transconductance scale and bias matching errors. It trades those errors for wiper noise. Compare this candidate during electrical review.

Reset clears a cross-coupled NAND latch through RUN. Its active-low set is NAND(RUN, LOW). LOW requires both the conditioned direct clock and its delayed copy low. TICK = ARMED AND RAWTICK feeds both counter and timer. While CLK stays high through reset release, the latch remains clear, so neither TICK rises nor does the CD74HC221 leave clear. On a low, qualify LOW only after the delayed clock falls, set ARMED and release clear while B is low. Only the subsequent rising TICK can advance the counter and fire true Q pin 13. Require ≥1 ms low for qualification and verify propagation races including reset during the RC delay. Duration estimate 0.7 × 37.4 kΩ × 10 nF = 262 µs. Check actual width, since the retained guaranteed timing example uses different components. HIT leads the settled send by the decoder delay. Reject an edge during reset, including clear release into a high clock.""",
    110: """Start on source one at unity without NEXT. No prediction exists until the second accepted edge, which cuts to two and pulses NEXT. Thereafter use the preceding complete interval T. Snapshot outgoing f and arm onset T(1−f). Within the fade u = elapsed since onset / (Tf), clipped to [0,1]. For f = 0 cut only on the edge. For nonzero f, schedule the requested onset independently of the 250 µs gain frames. An early edge cuts immediately if onset is pending, or completes an existing fade without another NEXT. If prediction ends early, hold the incoming signal until the real edge. At exact deadline equality process the clock first and retire the old timer. RST outranks LOCK, LOCK outranks clock, clock outranks timer. Reset clears both pulse and PAIR state. A locked pulse already issued may finish. At f = 0 never arm a timer, even if the next interval grows. Check 0, 250 and 750 ms with all cuts. Expected rises are 250 and 750 ms only.

**Conditional concept acceptance for Core, A and B.** The owner accepted the Hem concept and deferred the final physical NEXT timing specification. Unrestricted single-wire NEXT remains unresolved. The target remains one distinct rising edge at every handoff onset, with no loss or time shift. The single jack cannot deliver two rises at one instant. A 2 ms high followed by 1 ms low also excludes all separations below 3 ms from the proposed output's representable cases. This limit describes a failure of the candidate. The unrestricted gesture remains in scope. Even with shorter pulses, simultaneous rises would remain impossible.

The 500/250 ms alternating test has 60 logical requests at 60 distinct times for half travel. With only FADE6 full, a cut from five and the immediate start of the six-to-one fade give ten coincident pairs, so 60 requests occupy 50 times. With clocks at 0, 500 and 750 ms and FADE2 at 0.999, the first cut requests 500 ms and the next onset requests 500.5 ms, during the first high. Preserve both timestamps in each case. No coalescing, queuing, travel restriction or extra output is proposed. Only separated requests at least 3 ms apart clear the ideal spacing check. Actual edges, jitter and recovery remain untested. The 3 ms spacing is a limitation of this candidate. It sets no minimum interval for the player. Physical qualification remains on hold.

GPIO12–17 and 18–23 select X and Y. GPIO24 drives NEXT. Keep the incoming bank through the swap. On these versions apply LOCK rules only where fitted and PAIR rules only with that jack. At an edge or LOCK use paired updates to land on the requested owner before opening the muted bank for 10 µs and preloading its successor. A full-span fade begins logically at the edge, with the first voltage increment after preloading. Test the edge landing within 500 µs from accepted command and allow 10 µs bank break plus one further 250 µs frame for the first new fade increment and explicitly measure the NEXT-to-audio discrepancy. Short fades below one update remain a resolution risk. The twelve selectors span four TMUX6112 packages. Package 1 selects X1–4, package 2 selects X5–6 and Y1 alongside the X interlock, package 3 selects Y2–5 and package 4 selects Y6 alongside the Y interlock. The last two sections of package 4 are parked on Core and A and select the incoming PAIR contribution on B. The two VALID switches disconnect the buffered audio from the 51 kΩ cell feeds, with 100 kΩ shunts. On-state loss ≈210/(210+33775) = 0.62%.

Invert the DAC law in hardware. Each control amplifier sees two fifths of 3V2 on plus (three 51 kΩ above and two below), two series 51 kΩ input and three series 51 kΩ feedback. VC = 3V2 − 1.5 × DAC. Both DAC outputs forced to zero now give VC above 3.1 V with the specified supply range and 0.1% resistors. At the nominal slope the residual gain is below 0.000021. This passive bias does not rely on DAC reference survival. For g > 0 request VC = min(3V2, −0.660 log10(g)) V, then DAC = (3V2−VC)/1.5. At zero use code zero. Half gain requires VC ≈0.199 V, or 2.001 V DAC at 3.2 V. Calibrate the intercept and slopes per channel using a meter and retain the coefficients. Reject gain error or any simultaneous loud paths during fault injection. Verify the amplifier remains stable at noise gain 2.5 and 9 kΩ minimum VC load. Gain law and temperature errors can spoil the sum. For a 25 °C change a 3300 ppm/°C slope variation implies about 8.25% change in dB scaling. Check equal signals for a midpoint dip and calibrate both cells before considering use. A switch-only handoff cannot create the requested overlap.""",
}

CHANGE = {
    106: [
        "Re-sort at every boundary, including the first clock.",
        "FREEZ high preserves the last committed frame. The first valid frame initializes even if already high. At the first accepted CLK of a lap, freeze one complete frame and its order atomically before any bank switching. FREEZ must already be qualified low for ≥100 µs at that commit. Otherwise retain the entire previous snapshot. A later assertion or release, including one between commit and LAP about 1 ms later, affects only the following boundary. Test releases at −101, −100, −99 and +500 µs relative to commit.",
        "Write the captured column height as round(65535 × normalized height) on DAC A and multiply by two. Update on selection ahead of G, keep DAC B quiet. VALID gates the amplified accent into the RANK driver with a 1 MΩ discharge. An alarm gives zero accent, independent of BUS. At 100 pF the open input needs 0.69 ms to decay to 0.1% before split feedback settling. Verify a 2 ms mute target.",
    ],
    107: [
        "Raw followers feed all eight OUT drivers directly. Inactive jacks tend to zero.",
        "With TAIL down or INIT active, all eight sampling switches track raw followers, clearing idle memories. Up admits only the selected track. HOLD and /L feed a NAND per memory. Hold through the break. Keep two 10 nF C0G capacitors at each local driver input. With a 1.5 kΩ limiter and 210 Ω switch, 0.1% settling takes 6.91 × 1725 Ω × 21 nF ≈ 250 µs including resistor tolerance. Charge injection of 4.4 pC would step 19 nF by 0.23 mV. Total leakage above 0.54 nA fails 20 mV over 700 ms. Measure contamination, switch and buffer contribution. The active hold path has a nominal 4.65 kHz corner at 20 nF and 1.71 kΩ, even with TAIL down. Use this option for CV and check high-frequency loss before sending audio. Live subtraction excludes all held outputs. At rest a held value drifts. Require reset or TAIL down to clear it.",
        "A separate eight-input 51 kΩ summer followed by a unity inverter, each with 22 pF feedback, gives WET = H² Σtap before individual drivers. Account for this phase lag when externally recombining it with DRY. WET remains independent of patch jack loads.",
    ],
    108: [
        "Take target directly as W. Level changes track the selected control during the beat.",
        "Use the spare fourth section in the third control quad on Front. The L divider lower arm now has 22 pF in parallel with 51 kΩ, matching feedback on R. For H = 1/(1+sRC), plus sees LH/(1+H), giving DIFF = H(L−R) from the internal pre-driver voltages. At 4 V common peak the loaded sweep gives <55 mV residue in the difference stage alone. Require internal L versus R mismatch below 0.12 V peak including cell tracking and offsets. With maximum differential gain 1.003 and 10 mV remaining offset allowance the estimate is 0.055 + 1.003 × 0.12 + 0.010 = 0.1854 V, below 0.20 V. Verify over temperature. Opposite-input center alone cannot expose a common-mode fault.",
        "Filter only the selected target with 1 kΩ plus the 100 kΩ rheostat into 1 µF, followed by a follower. Nominal τ spans 1–101 ms. At the 20% high track case and a 1.1 µF capacitor, τ rises to 133.1 ms. A 10 ms step at maximum reaches only 9.43% of the change. Reset changes the target immediately and leaves the capacitor to follow it. Verify bias loss and end contact continuity.",
    ],
    109: [
        "BLEND feeds OUT directly. Empty active R uses the local dry normal.",
        "The four inverted L enables connect only inactive returns into 100 kΩ feeds. Four parallel 100 kΩ feedback parts give 25 kΩ. Invert once more for positive tails. During a decoder blank all four can briefly contribute, bounded at 5 V for ±5 V inputs. Check this transient separately.",
        "BYP and its inverse each require raw and delayed agreement before the final switch closes. A 1 MΩ bleed handles the gap. Rotation and HIT run uninterrupted. A coincident clock changes the loop even if dry wins at the output.",
    ],
    110: [
        "Both sides remain internal. Request NEXT at onset, including forced cuts. See the conditional decision and output limitation below.",
        "LOCK is a gate level. Reset clears the transport and owner, leaving the physical gate unchanged. Requalify it even when no new gate edge arrives. LOCK wins over clock after reset. A release coincident with a clock waits for a later edge. Cancel the pending fade, restore the current owner to unity and suppress new NEXT events. Finish an already high pulse. Ignore locked edges for timing. On release the next clock restarts the held owner with a hard step. Discard the stale interval. Before first play LOCK simply waits. A lock arriving late in a fade may force a discontinuity back to the owner.",
        "GPIO25 and 29 select negX or negY only while that bank is incoming, never both. Invert again to present the isolated positive contribution. At an early edge disconnect PAIR before changing owners. After a predicted fade ends hold PAIR until the physical edge. The selected negative TIA feeds the 51 kΩ polarity inverter directly. Its 1.5 kΩ output resistor isolates the jack without an additional follower. Allow another 0.41% loss from 210 Ω switch resistance. Cuts have no sustained incoming interval.",
    ],
}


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


def report(row, b):
    n = b.num
    d = b.details
    pop = row["population"]
    qty = counts(row)
    cpu = b.cpu
    v = int(b.a) + 2 * int(b.b)
    name = ["Rank", "Tollgate", "Two Rooms", "Return Trip", "Hem"][n - 106]
    inactive = {
        106: "All gates low after 2 ms, BUS follows the last selection.",
        107: "Unselected live taps discharge to zero. "
        + ("TAIL up stores their previous values." if b.a else "Only the active jack passes signal."),
        108: "Ignore the other four pan pairs. The selected stereo image continues between clocks.",
        109: "Idle S jacks discharge to zero. "
        + ("Their returns feed TAIL." if b.a else "Idle returns stay out of the mix."),
        110: "Park unused banks at minimum gain and hold the completed fade until a new edge.",
    }[n]
    init = (
        "On RUN reset keep switches disabled, events low and lamps dark. Require stable rails, a complete frame and CLK low before arming."
        if cpu
        else "READY starts low. Allow 500 ms for startup, present CLK low and reset to one. Step one is active even without a clock."
    )
    reset = (
        "Cancel queued events and pulses, clear snapshots and wait for a fresh first clock."
        if cpu
        else "Hold RST high ≥1 ms to force Q0. Allow ≥1 ms low to arm. First subsequent rise advances to two."
    )
    simultaneous = "RST dominates. " + (
        "Take a stable gate before CLK and apply CLK before a timer deadline."
        if cpu
        else "A reset holds the first lane. Manual track changes are continuous, with no clock setup guarantee."
    )
    dac = n == 110 or n == 106 and b.b
    if dac:
        init += " Hold ARM low until register and voltage checks pass."
        reset += " Drop ARM, discard both shadows and repeat initialization."
    if n == 110 and b.a:
        init += " Sample LOCK again after initialization. Wait for two consistent readings 20 µs apart. Inhibit play on high or uncertain level."
        reset += " Preserve external LOCK through reset and requalify it before listening for clocks. Held high leaves no owner, no fade and no NEXT. After a qualified release and CLK low, the next fresh rise starts one without NEXT."
        simultaneous = "RST clears transport even with simultaneous LOCK and CLK. Observe the gate level independently. A high LOCK still blocks subsequent clocks. A coincident release consumes the clock without starting play. Only a later rise counts."
    if n == 109:
        reset += " No count or HIT if released into high CLK. Rearm with both CLK and delayed CLK low."
    row["behavior"] = dict(
        timing=d["timing"]
        + (
            ". The owner conditionally accepted the Hem concept and deferred the final physical NEXT timing "
            "specification. Require one rise at each handoff onset. Unrestricted single-wire NEXT remains "
            "unresolved. No coalescing, lost counts, restricted travel or timing shift is approved."
            if n == 110
            else ""
        ),
        startup=init,
        reset=reset,
        simultaneous=simultaneous,
        clipping="No limiter in the musical path. Overrange may saturate stages or violate switch and clamp limits. Remove the source.",
        inactive=inactive,
        failure="Ignore outputs on one-rail loss, incomplete start, overload or stuck address. Disconnect power before cable repair.",
        recovery="Remove faults, restore both rails, wait 500 ms and assert reset with clock low. Check the first complete lap before use.",
        impedance="Keep high impedance wipers, storage, feedback and sense nodes on Front. Cross only supplies, conditioned logic"
        + (
            ", SCAN and three resistor-isolated converter observations."
            if dac
            else " and the bounded scanner path."
            if cpu
            else "."
        ),
        depth_with_cable="Two boards. Allow about 43.3 mm through the rear plug and 53 mm including bend by 3U precedent. Cable and mating tolerances unverified.",
        processing=(PROCESS + ("\n\n" + DAC if dac else "")) if cpu else None,
    )
    p = qty["OPA4197IPWR"]
    vc = qty["SSI2164S-TU"]
    cmp = qty["LM393BIPWR"]
    sw = qty["TMUX6112PWR"]
    logic = 14 if cpu else 16
    converter = 30 if cpu else 0
    ref = {107: 2, 108: 5}.get(n, 0)
    load = {106: 3, 107: 8, 108: 5, 109: 8, 110: 4}[n]
    common = p * 6 + 8 * vc + load + sw * 0.025
    plus = common + logic + converter + ref + cmp
    minus = common
    calcs = [
        d["calc"],
        [
            "Positive rail screen",
            f"{p} × 6 + {vc} × 8 + {sw} × 0.025 + {load} + {logic} + {converter} + {ref} + {cmp}",
            round(plus, 3),
            "mA",
            "Design allocations, one loaded cable per output, no faults",
        ],
        [
            "Negative rail magnitude",
            f"{p} × 6 + {vc} × 8 + {sw} × 0.025 + {load}",
            round(minus, 3),
            "mA",
            "Same loads, negative swing",
        ],
        [
            "Grounded output current",
            "12 / 1.485",
            round(12 / 1.485, 3),
            "mA",
            "rail saturation and minimum output resistor",
        ],
        [
            "Hot positive margin",
            "96 − positive allocation",
            round(96 - plus, 3),
            "mA",
            "80% of provisional 50 °C PTC hold, steady state only",
        ],
    ]
    for rail, draw in [("positive", plus), ("negative", minus)]:
        calcs.append(
            [
                "Hot " + rail + " margin with one short",
                f"96 − {draw:.3f} − 12/1.485",
                round(96 - draw - 12 / 1.485, 3),
                "mA",
                "50 °C provisional PTC limit, one saturated output",
            ]
        )
    row["calculations"] = [
        dict(zip(("subject", "formula", "result", "units", "assumptions"), z)) for z in calcs
    ]
    if max(plus, minus) + 12 / 1.485 >= 96:
        raise ValueError("single-short hot rail screen failed")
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
        [[k.replace("_", " ").capitalize(), v] for k, v in row["behavior"].items() if k != "processing"],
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
            [a["instance"], channels_text(a["used"]), channels_text(a["unused"]), ", ".join(a["bypass"])]
            for a in pop["channels"]
        ],
    )
    extra = CHANGE[n][v]
    experiment = d["experiment"]
    touched = ", ".join(row["delta"]["add"]) or "Core population"
    chart = [
        "flowchart LR",
        '  rack["Rear · keyed ±12 V and local rails"]',
        '  time["Rear · ' + ("scan and clock engine" if cpu else "decoded clock") + '"]',
        '  sense["Front · protected inputs"]',
        '  hand["Front · ' + d["gesture"] + '"]',
        '  route["Front · ' + d["route"] + '"]',
        '  out["Front · isolated drivers"]',
    ]
    grouped = {}
    for e in diag["edges"]:
        if e["signal"] != "GND":
            grouped.setdefault((e["source"], e["destination"]), []).append(e["signal"])
    for (src, dst), ss in grouped.items():
        label = (
            ", ".join(ss) if len(ss) <= 4 else ss[0] + " … " + ss[-1] + " (" + str(len(ss)) + " lines)"
        )
        chart.append(f'  {src} -->|"{label}"| {dst}')
    graph = "\n".join(chart)
    system = PROCESS if cpu else ANALOG
    if qty["DAC80502DRXR"]:
        system += "\n\n" + DAC
    if vc:
        system += "\n\n" + CELL
    rails = (
        "Allocate 50 mA downstream including 29 mA controller, 11 mA for bus pulls, DAC and permission circuitry, 5 mA for tracks and lamp and 5 mA overhead. At 80% efficiency, 4.5 × 50/(11.3 × 0.8) = 24.9 mA plus 5.1 mA allowance. LDO dissipation at 4.2 V input ≈50 mW. Verify actual active and startup currents. The 0.39 A RMS recipe screen for the buck includes ripple at a higher 100 mA DC load."
        if cpu
        else "The 16 mA logic envelope includes 6 mA regulator overhead, 2 mA lamp, 4 mA comparator pulls, 1 mA divider and 3 mA CMOS margin. Check the dynamic fanout on every edge."
    )
    if ref:
        rails += (
            " REF5050 input, noise and ESR networks follow the reference recipe. Require 1–50 µF effective output C and ≤1.5 Ω total ESR. "
            + (
                "Allow 1.2 mA quiescent, 0.098 mA inverter and 0.064 mA ladder."
                if n == 107
                else "Allow 1.2 mA quiescent, 0.098 mA inverter, 0.05 mA divider and 3.125 mA for five 8 kΩ tracks. The −5 V inverter adds its ratio error of up to 0.20%."
            )
        )
    return f"""# {row["key"]} · {name}

**Proposed, physical hold. Hardware tests NOT RUN.** One instrument for either panel. [Expanded ledger and evidence]({pop["csv"]}) · [Shared conditions and candidate decisions](evidence.md)

{row["patch"]}

**{touched}** · {extra}

## Signal path

```mermaid
{graph}
```

{blocktable}

## Playing states

{operating}

{NOTES[n]}

## Controls and ports

Stable IDs keep the original legends. All faders move upward for more. Lamp drive follows the logical address. Switch legends are shown up then down. Verify the throw mapping by continuity.

{front}

## Timing and conversion

{system}

## Worked path and limits

{calc}

The allocations use 6 mA per quad including parked channels, 8 mA per VCA package, 25 µA per switch package per rail, {load} mA for signal, ladder and cable drive, {logic} mA through the +5 V regulator and 1 mA per comparator package. These are design ceilings to test. {rails}

At 12 V input the regulator power bound is {12 * logic} mW, about {12 * logic * 0.115:.1f} °C rise at 115 °C/W. One saturated short adds up to 12/1.485 mA to either rail, bringing positive demand to {plus + 12 / 1.485:.3f} mA. A hot fuse with little margin may trip. Reject sustained heating, folded rails or failure to recover after removal. Multiple shorts and power sequencing remain open.

## Falsifying experiment

**Risk** · {experiment["risk"]}

{experiment["procedure"]}

**Proposed pass condition** · {experiment["criterion"]}

## Board interfaces

Each mate includes a return. Unlisted third contacts are isolated. The rail bus distributes power inside each board. Shared amplifiers belong to their first requesting block, with all channel users named below.

{pins}

## Package allocation

{allocation}
"""


def summary(rows):
    body = []
    for r in rows:
        p = r["population"]
        key = r["key"]
        count = counts(r)
        terms = ", ".join(
            k + " ×" + str(count[k])
            for k in ["OPA4197IPWR", "TMUX6112PWR", "SSI2164S-TU", "SN74HC132PWR"]
            if count[k]
        )
        gaps = sorted(
            set(
                l["order_code"]
                for l in p["lines"]
                if any(
                    g["field"] in ["manufacturer evidence", "suffix", "order_code", "model", "pinout"]
                    for g in l["gaps"]
                )
            )
        )
        body.append(
            [
                f"[{key}]({key}.md)",
                len(r["controls"]),
                p["fitted"],
                len(p["lines"]),
                len(p["links"]),
                "/".join(map(str, channels(r))),
                terms,
                ", ".join(gaps),
                "/".join(str(c["result"]) for c in r["calculations"][1:3]),
            ]
        )
    return (
        """# Five clocked instruments

**Physical hold · all hardware experiments NOT RUN.** The owner [conditionally accepted Hem Core, A and B](P110-Core.md#playing-states) and deferred the final physical NEXT timing specification. Unrestricted single-wire NEXT remains unresolved. Logical timing tests preserve all requests, including those a single output cannot deliver. Open a version for its playing event, state transitions, calculated witness, limiting assumption, experiment, connector schedule and visible population. Every line has an unresolved assembly route. Order identifiers are research leads. No alternates, sockets, DNP devices or separate lamp rods are proposed. The light is integral to the slider.

"""
        + table(
            [
                "Version",
                "Front",
                "Fitted",
                "Open lines",
                "Mate pairs",
                "ICs/used/parked/bypass",
                "Key packages",
                "Identity or pin evidence to revisit",
                "+ / − mA magnitude",
            ],
            body,
        )
        + """

[Electrical review and sourcing](evidence.md) · [15 circuit and control manifests](records.json) · [Recipe inputs](recipes.json) · [Independent topology checks](obligations.py) · [Timing and transfer calculations](analysis_checks.py)

[Panel interface manifest](interfaces.csv) · 286 rows with source keys, editable legends, priorities, normals, switch captions, lamp behavior and part identity. Regenerate after any change to the authoring data. Switch captions are in up then down order. For a fader at 0° use 3 high and 1 low, reversing the terminals for 180° to keep the gesture upward.

For panel comparison take each record’s controls, including priority, role, label, states, normal and instance. Join instance to population.lines for the proposed part. The two arrangements share that complete set. Preserve the stable ID if shortening a legend. Never combine A and B. Only the panel varies between Compact and Play.

Run from the repository root with Python 3.10 or newer.

```sh
python3 -B prototype/C22/build.py --check
python3 -B prototype/C22/analysis_checks.py
python3 -B prototype/C22/test.py
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C22
```

With the [panel dependencies](../panel-tools/README.md) installed, add `--panel` to the local test for direct adapter profile and signal direction checks.

Omit --check to regenerate only this directory from the candidate register, version specifications and shared recipes. The CSV has one row per physical obligation. Group quantities repeat and must never be summed. IC capacity includes fixed devices as one service slot. Connector pairs are separate from bypass and IC counts. Evidence dates belong to their own sources. Table calculations and structural tests do not simulate or measure a circuit.
"""
    )
