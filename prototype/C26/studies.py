"""Travel studies and populated, stand-alone engineering reports."""

from collections import Counter

# Each witness belongs only to its own option. V refers to the measured wiper
# voltage here, not an inferred knob angle.
CASES = {
    126: [
        (
            "Catch the phrase between 2 and 6. Feed LEFT to a drum, then lower TURN6 to let the row escape.",
            "One stop toggles direction twice while the clock is paused.",
            "Start on 3 heading right. Keep TURN2 and TURN6 raised for all eight visits, pausing CLK low for 30 s after landing on 6. Resume with both still raised. Separately reset with no turns and clock seven times. Then reset with only TURN2 raised, clock to 2, lower TURN2 after the landing and clock twice more.",
            "Visit 4,5,6,5,4,3,2,3 with RIGHT,RIGHT,RIGHT,LEFT,LEFT,LEFT,LEFT,RIGHT and no extra event during the pause. The separate forward run visits 2,3,4,5,6,7,1 on RIGHT. The reverse run visits 2,1,7 on RIGHT,LEFT,LEFT. Neither free wrap reverses travel.",
            "Shortest landing delay scenario",
            "220 × 0.94 × 0.40",
            82.72,
            "µs",
            "−6% RC, Schmitt fraction estimate",
        ),
        (
            "Kick against a turnaround to punch through the upper stop.",
            "A coincident KICK changes the move already in progress.",
            "At 5 heading right raise TURN6. Apply equal fast edges at CLK and KICK, then one separate KICK between later beats.",
            "Visit 6 then 7 with RIGHT both times. An isolated kick before the next clock returns to 6 on LEFT.",
            "KICK exclusion margin",
            "10 × 0.94 × 0.40 − 2",
            1.76,
            "µs",
            "2 µs maximum relative collector skew to verify",
        ),
        (
            "Strike a rim only when the note hits a stop. Leave the high end free for a wrap.",
            "BOUNCE fires from the endpoint reload instead of the landed lever.",
            "Clock 5→6 with TURN6 up, pause, lower it and continue left through 1→7. Then raise TURN6 again.",
            "One BOUNCE at each caught 6. None on departure, pause or free wrap. Verify captured bit before output strobe.",
            "Catch setup before send",
            "2000 × 0.94 × 0.40 − 0.5",
            751.5,
            "µs",
            "allow 0.5 µs catch propagation",
        ),
    ],
    127: [
        (
            "Send CALL from 2 to HOME5. Accent both cuts with JUMP and come back after 6.",
            "A nested request overwrites the saved third note.",
            "Call on 2, call again at 5, return from 6 then send BACK again. Repeat with HOME2 and HOME5 both up.",
            "5,6,3,4. JUMP only on 5 and 3. With two homes the first call lands on 2.",
            "Pending note after 2",
            "1 + 2 mod 6",
            3,
            "stage",
            "one-deep register",
        ),
        (
            "Hold AUTO and call into the last two notes for a short fill over the main line.",
            "Testing wrap before the jump shortens the fill.",
            "From 2 call HOME5 with AUTO high, assert BACK and CALL together at 6. Repeat without either command at 6.",
            "5,6,3 both times, one JUMP at entry and one at return. Next visit 4.",
            "Borrowed tail",
            "6 − 5 + 1",
            2,
            "beats",
            "AUTO held through exit",
        ),
        (
            "Tune a second voice from MAIN. During the solo bend the parked note before returning to it.",
            "A shared switch bus shorts two notes or tracks the wrong fader.",
            "Call from 2 into 5 with V5 at 1 V. Move V3 to 4 V during the solo. BACK after 6.",
            "MAIN reaches 4 V within 25 mV while CV stays at 1 V within 25 mV. Both read 4 V on return after 2 ms.",
            "Parked branch",
            "4 × 1e6 / 1001210",
            4e6 / 1001210,
            "V",
            "one dedicated channel, second bank electrically independent",
        ),
    ],
    128: [
        (
            "Run FOOT forward at half travel, pause in the deadband, then reverse into a pluck. TURN accents the reversal.",
            "Small offsets create motion while the pedal rests.",
            "Apply calibrated +2.55 V for four clocks, 0 V for eight and −5 V for two. Use distinct voltages.",
            "Starting at 1, move to 2 and 3, hold for eight clocks, then 2 and 1. One TURN at the first reverse move.",
            "Signed residual after four half pulses",
            "4 × 0.5 − 2",
            0,
            "step",
            "calibrated half-speed code",
        ),
        (
            "Stop midway through a step. Lift BRAKE on the upbeat so the next clock finishes it.",
            "Stopping clears the fractional part or lets an old gate leak.",
            "Use 100 ms external periods, WIDTH 20 ms and calibrated +2.55 V. For the residual trial, start from reset and clock three times, assert BRAKE 5 ms after the third rise with GATE already low, hold across eight clocks, release 10 ms before the next rise and clock once. For the cancellation trial, reset again and clock twice. Verify GATE rises after the second clock, assert BRAKE 5 ms after that clock while GATE is high and hold for two clocks.",
            "Residual trial holds at 2 with +0.5 saved and no events for eight clocks. The first released edge reaches 3 with GATE and no TURN. Cancellation trial must first show a high gate at 2 with zero residual, then low within 150 µs of qualified BRAKE. No pulse or move while held. A missing initial gate fails.",
            "Retained motion",
            "3 × 0.5 − 1",
            0.5,
            "step",
            "braked clocks add zero",
        ),
        (
            "Use DRIVE to open a filter in either direction. Pass through zero without triggering the drum.",
            "The monitor follows direction or the last note event instead of current speed.",
            "Apply +2.55, 0, −2.55 and −5 V with CLK held low for 20 ms per level.",
            "Read 2.5,0,2.5,5 V within 60 mV after 5 ms each. No move or TURN until clocked.",
            "Half-speed monitor",
            "2 × 3.2 × 400 / 1024",
            2.5,
            "V",
            "nominal GPIO rail, calibrated 10-bit PWM",
        ),
    ],
    129: [
        (
            "Play a single bass note on lap one. Route CLASH to a cymbal for the first complete chord cycle.",
            "An empty lap disappears and loses the alignment.",
            "Set every divisor to 3 and clock seven times. Reset with divisors 1–5 and count natural laps.",
            "Two LAP-only beats then notes 1–5, one HIT each. First mixed CLASH at lap 60.",
            "Natural supercycle",
            "lcm(1,2,3,4,5)",
            60,
            "laps",
            "frozen divisors",
        ),
        (
            "Force a five-note roll through a normally sparse lap, then let the divisions resume.",
            "The override resets the underlying lap counter.",
            "Use 1–5. FILL at lap 2 only, release after its first note. Change STEP5 mid-roll then restore before lap 3.",
            "Lap 2 plays all five without natural CLASH. Lap 3 plays 1 and 3. A high level mid-lap alone changes nothing.",
            "Additional notes in lap two",
            "5 − 2",
            3,
            "notes",
            "1 and 2 naturally divide two",
        ),
        (
            "Let the number of voices on a lap open a filter. Leave one full beat for a rest.",
            "The step counter runs down with the cursor or retains a stale count.",
            "With 1–5 reach lap 4. During it set all to 3. Observe laps 5 and 6.",
            "3 V throughout lap 4, 0 V for one silent beat then 5 V throughout lap 6. Within 50 mV by 3 ms.",
            "Lap four monitor",
            "2 × 3.2 × 480 / 1024",
            3,
            "V",
            "eligible 1,2,4",
        ),
    ],
    130: [
        (
            "Trade the fourth note between fragments. Use LAST as a bass trigger while changing the break.",
            "A cut changes the active span before its last note.",
            "Raise CUT3 and CUT5, SEL 2 V. During 4 add CUT4 and hold SEL.",
            "Hear 4,5 first. New second fragment repeats 4 with HIT and LAST on every clock.",
            "New second fragment length",
            "4 − 3",
            1,
            "step",
            "boundary snapshot 3,4,5,8",
        ),
        (
            "Borrow the next slice once, then let a moving SEL choose the return.",
            "A queued excursion repeats indefinitely or restores a stale selection.",
            "Use ends 3,5,8. During 4 of the middle span pulse ONCE. Move SEL to 0 V during the loan.",
            "4,5,6,7,8,1. LAST on 5 and 8. Holding ONCE after its edge adds no pass.",
            "Loan length",
            "8 − 5",
            3,
            "steps",
            "single queued request",
        ),
        (
            "Flip REV while the current pair is still playing. Keep the same cuts and accent the left edge.",
            "Reversal reflects the cut positions or duplicates the last note inside a pass.",
            "Choose the middle of ends 3,5,8. Raise REV during 4 and leave it up. Reset in reverse.",
            "4,5 then 5,4 repeatedly. LAST on 5 then on each 4. Reset previews 5 and first clock sounds 5.",
            "Reverse terminal",
            "3 + 1",
            4,
            "stage",
            "previous right boundary plus one",
        ),
    ],
}

BASE = {
    126: (
        "Pendulum",
        "Pair each TURN with its note",
        "Tune landing",
        "At 1 facing right, no event",
        "Park at 1, preset travel right, parity clear. Hold RST at least 10 ms, release with CLK low for 10 ms.",
        "The rising edge captures direction, the delayed edge counts and a later strobe samples only the arrived contact. Wrap is modular, without implicit reversal. Keep contacts stable for 5 ms each side of CLK.",
        "Only a landing changes turnaround parity.",
    ),
    127: (
        "Bookmark",
        "Read HOME from the lowest number",
        "Tune live address",
        "V1 on reset",
        "Preview 1, next plain edge goes to 2. Discard solo, saved address and commands.",
        "Capture rising requests even between beats, one pending bit each. Consume both on the next CLK. Outside solo, CALL saves (current mod 6)+1 and selects the lowest HOME or 1. BACK alone advances. Inside solo ignore nested CALL and advance normally unless BACK restores the saved index. A jump emits JUMP even at the same address.",
        "With a valid return BACK wins. Without one CALL wins. Consume simultaneous commands at this edge.",
    ),
    128: (
        "Treadle",
        "Ride the row with RATE and WIDTH",
        "Tune visited stage",
        "V1 at rest after reset",
        "Clear oscillator phase, residual and last direction. Park at 1. Restart the local period from zero.",
        "For normalized clockwise u, RATE = 0.5 × 40^u Hz and WIDTH = 1 + 39u ms. External CLK opens TN even when stopped. A plug transition can count, so patch under reset. For calibrated FOOT x in volts use sign(x) × clamp((|x|−0.10)/4.90,0,1). Snap within 15 mV of the half landmarks and 60 mV of the ends to exact half or full. Add to signed residual. At absolute value ≥1 move one modulo five, subtract that signed unit and trigger GATE. TURN compares completed moves only, never the first move. Cut a long gate at the next pulse and allow 250 µs low before retrigger.",
        "Latch latest complete controls on each clock. Retrigger takes precedence over an expiring width timer.",
    ),
    129: (
        "Remainder",
        "Pair each five-sector STEP with its voltage",
        "Tune participating stage",
        "V1 initially, hold last address through rest",
        "Reset lap to 1 with no active mask. First edge starts the lap and may play its first qualifier.",
        "Map calibrated clockwise travel to 1…5 in equal fifths. Hold a sector until 1% full travel beyond its edge. On first clock of each lap snapshot all five divisors. Set bit j if lap mod divisor[j] = 0. Pulse LAP and, on natural mask 31, CLASH. Visit eligible addresses ascending with one HIT per clock including that first beat. An empty lap costs exactly one clock without HIT. Advance 60 to 1 after the final visit or rest.",
        "A simultaneous divider edit waits if its complete frame was not already committed. Never rebuild a partial lap.",
    ),
    130: (
        "Cut Map",
        "Read each CUT in the gap after its note",
        "Tune fragment note",
        "Preview selected first address",
        "Clear cursor and pending commands. Preview start of selected span, resample on first edge and sound that start once.",
        "Take ascending raised ends plus 8. Bounds are previous end + 1 through chosen end inclusive. Sample cuts and selection only on entry after LAST or reset. Index from zero by floor(N × clamp(SEL/5,0,1)), capped at N−1. Retain current index until 40 mV beyond a boundary. Recompute directly on a mask change. HIT on every clock, LAST at terminal including length one.",
        "Apply committed edits before choosing the next span. During a pass retain old bounds, direction and selection.",
    ),
}

CHANGE = {
    126: [
        "No kick input. Both lamps remember the last direction.",
        "A KICK toggles a separate parity bit. The next direction combines both parities after the landing. A simultaneous kick cancels a raised turn for the next move. Multiple edges count modulo two.",
        "Capture the landed contact separately and gate BOUNCE by the same window as LEFT and RIGHT. No pulse just for wrapping.",
    ],
    127: [
        "Keep the return through any number of wraps.",
        "At a solo transition from 6 with AUTO high, treat wrap as BACK. Explicit BACK and automatic return share one transaction. Entry from ordinary 6 still calls.",
        "The second selector follows the saved address throughout a solo. Save an index, never a sampled voltage. Otherwise select the live address on both banks.",
    ],
    128: [
        "Keep width fixed at the value sampled when a move starts.",
        "BRAKE high wins over a pulse, cuts both event outputs and freezes residual and direction. Keep oscillator running. Release waits for the next rise.",
        "Update DRIVE on each control frame even with a stopped clock. It represents magnitude of signed travel per pulse, independent of clock frequency. Reset forces zero.",
    ],
    129: [
        "On a silent lap leave the previous live fader connected.",
        "FILL sampled high on first beat replaces the playing mask with all five. Keep CLASH tied to natural coincidence so a fill cannot forge the long accent. Natural lap count still increments once.",
        "Latch popcount at lap start, before consuming any bit. COUNT holds the full number through the final visit.",
    ],
    130: [
        "Read low to high and pulse LAST on the right edge.",
        "One pending rising ONCE coalesces repeats until used. On the boundary choose the next cyclic index after the previous playing index modulo the new count. From reset use the selected index as origin. Ignore new requests during that loan and force a fresh live selection on return, including after a one-note pass.",
        "Latch REV only at entry. High begins at the right end, descends and asserts LAST on the left. Low reads forward. One-note spans have the same terminal either way.",
    ],
}


def study(n, v):
    idx = ["Core", "A", "B"].index(v)
    patch, risk, procedure, criterion, *calc = CASES[n][idx]
    name, gesture, note, idle, reset, rules, order = BASE[n]
    outputs = [
        "CV, LEFT, RIGHT",
        "CV and JUMP",
        "CV, GATE and TURN",
        "CV, HIT, LAP and CLASH",
        "CV, HIT and LAST",
    ][n - 126]
    if idx == 2:
        outputs += [" and BOUNCE", ", plus MAIN", ", plus DRIVE", ", plus COUNT", " in either direction"][
            n - 126
        ]
    timing = (
        "Minimum 20 ms period with both levels ≥8 ms"
        if n == 126
        else "Minimum 10 ms period, high and low ≥1 ms. Stopping is allowed. Qualify levels before arming."
    )
    return dict(
        name=name,
        gesture=gesture,
        note=note,
        idle=idle,
        reset=reset,
        rules=rules,
        order=order,
        patch=patch,
        experiment=dict(risk=risk, procedure=procedure, criterion=criterion),
        calc=calc,
        outputs=outputs,
        timing=timing,
        route="Live and parked wiper banks" if n == 127 and idx == 2 else "One live wiper bank",
        topology=(
            "Two independent six-way buses with per-source isolation"
            if n == 127 and idx == 2
            else "One-hot SPST selection after individual followers"
            + (" and two-pole pulse averaging" if n in (128, 129) and idx == 2 else "")
        ),
    )


LOGIC = """Use active-high 5 V logic. The travel register samples wantR on the squared rising edge and holds wentR throughout the move. Entering reset presets that register and clears parity. A 100 kΩ × 1 µF ready filter inhibits operation during a clean ramp. The Schottky discharges toward the falling rail. Hold external RST during a slow or interrupted rise. With CLK low no movement is possible.

1. Immediately blank the display decoder with rise AND NOT land. The 10 kΩ × 1 nF step delay gives direction setup before the CD4029B rises. Its 5 V U/D setup requirement is 340 ns. Binary positions are 1–7. The separate always-on decoder sees low bits zero after either 7→8 or 1→0. A 4.7 kΩ × 1 nF Schmitt delay filters address skew, then PE loads 1 when going right and 7 when going left. The opposite transition back through that filter stretches preset. Reset forces 1 regardless of the clock.
2. A 22 kΩ × 10 nF delay from rise strobes land once. The 4051 reads one maintained TURN at the new low bits. Its 22 kΩ discharge and 1 kΩ return give <12 µs to settle to 1% for a provisional 500 Ω switch and 100 pF. Only land clocks the parity update. The display decoder now enables one fader and light. The bus can droop during blanking. No sample-and-hold is claimed.
3. Delay land by (100 + 100) kΩ × 10 nF before send. The earliest screened pulse is 752 µs after reopening. Verify the CV is within 25 mV of target before it rises. Qualify the selected direction with run AND send AND NOT end. End follows send through 100 kΩ × 10 nF. Require 0.35–1.4 ms high at the jack and one clean edge. Both lamps show held travel regardless of pulse width. Verify the cable response against the receiving gate.

Using the 4.5 V Schmitt threshold examples 1.55–3.15 V, −ln(1−VT/VCC) spans 0.422–1.204. Screen 0.40–1.25 times RC with factors 0.94–1.07 for component spread. Count starts 3.76–13.38 µs after capture. Require blank by 2 µs, skew below 0.5 µs, PE width ≥1 µs versus 130 ns at 5 V, and jam settled by 40 µs including the round trip. Earliest land is 82.72 µs. The two cascaded discharge delays can total about 5.4 ms. Verify 8 ms low is enough to rearm. Check actual thresholds at 4.75–5.25 V, slow crossings, feedback hold times, start races and every wrap. These are design screens."""

CPU = """The RP2354B uses internal 2 MB flash and a proposed 16 KiB of 520 kB SRAM including 64 × 16 bytes for timestamps. The 12 MHz crystal sees two 15 pF legs plus about 2.5 pF stray for a 10 pF target. Verify drive and startup. Use a 48 MHz system and ADC clock. Preserve all 18 processor bypass obligations, the 1.1 V core supply, filtered analog supply and internal flash connections. Pin 75 QSPI_SS serves BOOT. Hold BOOT through RUN reset for service, debug and load over target-referenced SWCLK/GND/SWDIO only. Unassigned GPIO high impedance with input buffers disabled. No USB supply or code here.

Budget 2400 cycles per 50 µs service tick, 500 capture, 800 decisions, 500 output scheduling and 600 margin. Hardware timestamps require two agreeing levels 20 µs apart. Treat events within 20 µs as simultaneous. Allow 100 µs to commit, open the old switch for 10 µs before enabling the new one, then delay event outputs 1 ms for CV settling unless otherwise specified. Keep the connection on repeated notes. Trigger width 2 ms, timing tolerance ±50 µs. Sample levers at 1 kHz and require five equal observations. Level gates need 100 µs setup to guarantee inclusion. Never replay a clock held high through startup.

A brownout, queue overflow or stale control frame over 10 ms requests all selectors and pulses low and a watchdog restart. Require fresh inputs and reset before rearming. A hung core can retain outputs until hardware reset. Check POR pad pulls, 4 mA lamp drive, input leakage, watchdog independence and unpowered clamps."""

ADC = """A buffered 0–5 V control through 10 kΩ above 12.1 kΩ gives 0–2.738 V. Use BAT54S at each tap and 1 kΩ into 1 nF at each ADC. At 3.2 V and 12 bits one count is 0.781 mV, or 1.43 mV referred to the control. Calibrate endpoints and clamp to range. Allow 7.5 kΩ source including switch and isolation, 1.05 nF effective maximum. At 80 µs acquisition the single-pole residue is below 0.004%. Discard the first conversion, average four in the next 10 µs at 96 cycles each. Use a 100 µs slot. Test effective bits, backfeed, offset, clamp leakage and reference drift. An unpowered ADC cannot be assumed safe under patch."""

PWM = """Use a separate 10-bit timer at 48 MHz / 1024 = 46.875 kHz. Set count = round(1024 × target / (2 × measured high)), trim zero and gain, clamp to 0–1023. Two buffered 10 kΩ × 10 nF poles feed a noninverter with two 51 kΩ 0.1% arms. DC gain 2 ±0.002. Ideal output quantum 6.25 mV at 3.2 V. At half duty the first harmonic peak after filtering is 4 × 3.2 / π / (1 + (2π × 46875 × 0.0001)²) ≈4.7 mV. Two poles reach 0.1% in about 0.93 ms before tip compensation. Verify ripple below 15 mV peak to peak, loaded settling and GPIO high drift. Disable PWM on reset."""


def system_text(b):
    if not b.cpu:
        return LOGIC + (
            "\n\nKICK uses its own delayed rising toggle with inverted Q feeding D. Equality of turn and kick parity requests right. A 10 kΩ × 1 nF delay after the collector puts coincident kicks after direction capture. XOR commutes, so this has the same next direction as applying KICK last. Require ≤2 µs collector skew for coincidence, or separation ≥100 µs otherwise. Edges in the gray region can move a reversal by one clock. Require KICK high and low ≥1 ms. The 4.7 kΩ pull-up lengthens this rising delay to roughly 14.7 µs nominal. Verify at the loaded collector."
            if b.a
            else ""
        )
    txt = CPU + "\n\n" + table(["GPIO", "Service"], sorted(b.gpio.items()))
    if b.num != 127:
        txt += "\n\n" + ADC
        txt += (
            "\n\n"
            + {
                128: "FOOT uses a separate 20 kΩ input, 10 kΩ to 3V2 and 20 kΩ to ground. Nominal 1.60 + 0.25x spans 0.35–2.85 V. Calibrate −5, zero and +5 V, reject zero error above 30 mV. Scan FOOT, RATE, WIDTH in 300 µs (50 k conversions/s). The clock normal is a 2 ms 3.2 V pulse through 1 kΩ. An empty FOOT gives 5 × 1M/1.0047M ≈ 4.977 V. Require a complete frame before acting. Use signed Q16 steps, bounded accumulator below two in magnitude. Gate opens 1 ms after motion. Clip high duration at the next edge if required. Brake when fitted acts immediately, including cancellation of delayed events.",
                129: "Five slots use addresses 0…4 LSB first, replacing the entire divisor frame every 0.5 ms (50 k conversions/s). Ground the three unused throws. Require less than 0.5% full-scale calibrated error against the 1% guard. Encode 60 lap states and one five-bit mask.",
                130: "Scan SEL each 100 µs (50 k conversions/s), reject calibrated input error above 20 mV. The narrowest ideal selection interval is 5/8 = 625 mV. Two 40 mV margins leave 545 mV. Save seven cut bits and inclusive bounds independently of the live mask.",
            }[b.num]
        )
    else:
        txt += "\n\nDigital commands and levers only. No ADC conversions or DAC needed. The single return register needs three bits plus valid, with separate one-bit requests."
    if b.b and b.num in (128, 129):
        txt += "\n\n" + PWM
    return txt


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


def transitions(n, version):
    """Describe actual boundary transactions separately from the electrical limits."""
    states = {
        126: [
            (
                "Position p, direction d",
                "CLK rises",
                "Capture d, blank switches, count p+d",
                "Hold d on direction lamp",
            ),
            ("Count 0 or 8", "Low bits 000", "Reload 7 or 1, no extra clock", "No event on reload"),
            (
                "Valid new note",
                "Land once",
                "XOR turn parity with new lever",
                "Select note, pulse travelled side after settling",
            ),
            ("Between beats", "Edit lever", "Retain both stored bits", "No new pulse"),
        ],
        127: [
            ("Ordinary", "No CALL", "Next cyclic address", "CV, no JUMP"),
            ("Ordinary", "CALL", "Save cyclic successor, enter first HOME or 1", "JUMP"),
            (
                "Solo",
                "Nested CALL only",
                "Ignore request, take ordinary solo step subject to return policy",
                "No entry accent",
            ),
            ("Solo", "BACK", "Consume saved address, exit solo", "JUMP once"),
        ],
        128: [
            ("Running", "Clock, absolute sum <1", "Retain sum and address", "No new pulse"),
            (
                "Running",
                "Clock, absolute sum ≥1",
                "Move by sign, keep signed remainder",
                "GATE and any TURN",
            ),
            ("Moved", "First move of opposite sign", "Replace previous direction", "One TURN"),
            ("Stopped clock", "Edit WIDTH", "Keep current pulse deadline", "Change next gate only"),
        ],
        129: [
            (
                "New lap",
                "First CLK",
                "Latch divisors, evaluate natural set",
                "LAP and natural CLASH if full",
            ),
            ("Effective mask empty", "Same CLK", "Keep address, increment lap", "No HIT"),
            (
                "One or more bits",
                "First or subsequent CLK",
                "Play lowest remaining bit and clear it",
                "CV and HIT",
            ),
            (
                "Final bit consumed",
                "End of same transaction",
                "Increment lap, wrap after 60",
                "Wait for next CLK",
            ),
        ],
        130: [
            (
                "Entry",
                "First CLK or previous LAST",
                "Latch endpoints, selection and direction",
                "HIT at leading note",
            ),
            ("Inside", "Edit CUT or SEL", "Keep previous snapshot", "Current phrase finishes"),
            ("Terminal", "Visit final address", "Request boundary on next clock", "HIT plus LAST"),
            (
                "Single note",
                "Entry and terminal coincide",
                "Finish pass within one beat",
                "Both outputs every visit",
            ),
        ],
    }[n]
    if version:
        change = {
            126: [
                (
                    "Any non-reset state",
                    "KICK",
                    "Toggle independent kick parity after the current direction capture",
                    "No pulse without a move",
                ),
                ("Landed", "Raised TURN", "Latch caught until next land", "BOUNCE with direction pulse"),
            ],
            127: [
                (
                    "Solo at 6",
                    "AUTO high at CLK",
                    "Return once even with CALL or BACK",
                    "JUMP, no visit to 1 unless saved",
                ),
                (
                    "Solo",
                    "Edit saved fader",
                    "Keep address, pass voltage continuously",
                    "MAIN follows parked note",
                ),
            ],
            128: [
                (
                    "Any phase",
                    "BRAKE high",
                    "Retain phase, suppress step",
                    "Cancel open and delayed pulses",
                ),
                (
                    "Any running phase",
                    "Fresh frame",
                    "Convert magnitude to voltage",
                    "DRIVE follows even at rest between clocks",
                ),
            ],
            129: [
                (
                    "New lap",
                    "FILL high",
                    "Use mask 31 after natural test",
                    "All five HITs, CLASH remains natural",
                ),
                (
                    "New lap",
                    "Snapshot",
                    "Retain original population count through lap",
                    "COUNT = count × 1 V",
                ),
            ],
            130: [
                (
                    "Boundary",
                    "Pending ONCE",
                    "Borrow one adjacent span then force live selection",
                    "LAST still marks borrowed end",
                ),
                ("Boundary", "REV high", "Start at right and stop at left", "LAST moves to left"),
            ],
        }[n][version - 1]
        states.append(change)
    return table(["State", "Condition", "Transaction", "Result"], states)


def report(row, b):
    d = b.details
    n = b.num
    name = d["name"]
    pop = row["population"]
    qty = counts(row)
    cpu = b.cpu
    v = int(b.a) + 2 * int(b.b)
    system = system_text(b)
    row["behavior"] = dict(
        timing=d["timing"],
        startup=(
            "Wait 500 ms with both rails stable and CLK low. Require reset and a complete control snapshot before play."
            if cpu
            else "Wait 500 ms for rails with CLK low, assert reset through slow ramps."
        ),
        reset=d["reset"],
        simultaneous="Reset wins, discards events and drives pulses low. " + d["order"],
        clipping="Limit performance inputs to listed ranges. Remove overdrive, which may saturate amplifiers or inject clamp current.",
        inactive=d["idle"]
        + ". Event outputs return low. Unselected wipers stay buffered and disconnected.",
        failure="Ignore output on interrupted rails, stuck selector, unstable reference or overload.",
        recovery="Remove the fault, restart both rails and repeat reset with CLK low. Verify the first visit before patching.",
        impedance="Keep wipers and feedback on Front. Cross logic, return and power, plus the conditioned paths listed below. Check coupling and skew before adoption.",
        depth_with_cable="Provisional two-board depth 1.5 + 10 + 2 × 1.6 + 12 + 16.6 = 43.3 mm including rear plug, about 53 mm allowing bend. Verify engagement, connector count, stack and cable.",
        processing=system if cpu else None,
    )
    p = qty["OPA4197IPWR"]
    cmp = qty["LM393BIPWR"]
    sw = qty["TMUX6112PWR"]
    gates = sum(call["recipe"] == "gate" for call in b.plan["calls"])
    # Each grounded collector and the dedicated preload can draw 1.14 mA.
    # 0.18 mA divider, 9 mA bias screen, 1.5 mA reserve. Keep the logic-only
    # instrument on its separate envelope, including the two lit lamps.
    logic = (1068 + 114 * (gates + 1)) / 100 if cpu else 18
    converter = 30 if cpu else 0
    ref = round(1.4 + 0.64 * b.n + 0.065 * sum(c.startswith("k") for c in b.controls), 3)
    load = 4
    common = p * 6 + load + sw * 0.025
    plus = common + logic + converter + ref + cmp
    minus = common
    calcs = [
        d["calc"],
        [
            "Positive rail screen",
            f"{p} × 6 + {sw} × 0.025 + {load} + {logic} + {converter} + {ref} + {cmp}",
            round(plus, 3),
            "mA",
            "Design allocations, one loaded cable per output, no faults",
        ],
        [
            "Negative rail magnitude",
            f"{p} × 6 + {sw} × 0.025 + {load}",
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
    if cpu:
        calcs.extend(
            [
                [
                    "Regulator minimum output load",
                    "4.75 / (4.7 × 1.02) + 4.75 / (30 × 1.02)",
                    round(4.75 / (4.7 * 1.02) + 4.75 / (30 * 1.02), 5),
                    "mA",
                    "Ignore collector loads, allow ±2% resistance including drift. Check against 1 mA.",
                ],
                [
                    "Regulator maximum output load",
                    f"({gates} + 1) × 1.14 + 0.18",
                    round((gates + 1) * 1.14 + 0.18, 3),
                    "mA",
                    "All collectors low, divider and preload. Compare to 40 mA.",
                ],
                [
                    "Regulator input budget",
                    f"({gates} + 1) × 1.14 + 0.18 + 9 + 1.5",
                    logic,
                    "mA",
                    "Output loads plus bias and reserve, all from positive rail",
                ],
                [
                    "Minimum pin 8 voltage",
                    f"11.3 − 0.102 × {logic}",
                    round(11.3 - 0.102 * logic, 4),
                    "V",
                    "Assumed protected rail and 102 Ω hot filter. Check at least 7 V.",
                ],
                [
                    "Logic filter dissipation",
                    f"0.102 × {logic}²",
                    round(0.102 * logic**2, 3),
                    "mW",
                    "80 mW design ceiling",
                ],
                [
                    "Preload dissipation",
                    "5.25² / (4.7 × 0.98)",
                    round(5.25**2 / (4.7 * 0.98), 4),
                    "mW",
                    "80 mW design ceiling",
                ],
                [
                    "Regulator junction screen",
                    f"50 + 12 × {logic} × 0.115",
                    round(50 + 12 * logic * 0.115, 3),
                    "°C",
                    "12 V upper input, all input power as heat, 115 °C/W. Compare to 125 °C.",
                ],
            ]
        )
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
            for c in row["controls"] + row["supplemental"]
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
    rails = (
        f"The logic supply has {gates} comparator pull-ups and its own permanent 4.7 kΩ load at pin 1. Count the threshold divider once. The processor, toggles and step lamps draw from 3V2. Check the [regulator limits and bias assumptions](evidence.md#processor-regulator-load) for both gate extremes. The 30 mA buck input allocation includes 50 mA downstream at 4.5 V, 80% efficiency and 11.3 V input (24.9 mA plus 5.1 mA reserve). Allow 30 mA core and I/O, 2 mA lamp, 5 mA pulls, 3 mA control switching and 10 mA reserve. Check 4.49 V from 0.765 × (1 + 48.7/10), Schottky isolation and LDO 3.208 V from 0.8 × (1 + 3.01/1). At 4.2 V LDO input allow 50 mW heat."
        if cpu
        else "Within the logic budget allow 6 mA regulator overhead, 4 mA lamps, 4 mA comparator pulls, 1.7 mA for seven raised TURN inputs (7 × 5.25 / 21.78 kΩ), 0.2 mA divider and 2.1 mA CMOS margin. Verify transient RC charging and fanout."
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

{d["rules"]}

{transitions(n,v)}

## Controls and ports

Stable IDs keep the original legends. All faders move upward for more. Lamp drive follows the logical address. Switch legends are shown up then down. Verify the throw mapping by continuity.

{front}

## Timing and conversion

{system}

## Worked path and limits

{calc}

At V{b.n} set to 4 V, the active follower drives {("S"+str(b.n))} through 1 kΩ. With a provisional 210 Ω switch and 1 MΩ return, 4 × 10⁶ / 1001210 = 3.9952 V at the CV driver. Tip feedback corrects the 1.5 kΩ cable drop. Require ±25 mV from the measured wiper after 2 ms at 100 kΩ and 500 pF. See [error and fault budgets](evidence.md) for the temperature and switch assumptions.

The allocations use 6 mA per quad including parked channels, 25 µA per switch package per rail, {load} mA for signal, ladder and cable drive, {logic} mA through the +5 V regulator and 1 mA per comparator package. These are design ceilings to test. The reference allocation is {ref} mA including 1.4 mA overhead, 0.64 mA per worst-case track and 0.065 mA per knob. {rails}

At 12 V input the regulator power bound is {12 * logic:g} mW, about {12 * logic * 0.115:.1f} °C rise at 115 °C/W. One saturated short adds up to 12/1.485 mA to either rail, bringing positive demand to {plus + 12 / 1.485:.3f} mA. A hot fuse with little margin may trip. Reject sustained heating, folded rails or failure to recover after removal. Multiple shorts and power sequencing remain open.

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
    total = sum(len(r["controls"]) + len(r["supplemental"]) for r in rows)
    for r in rows:
        p = r["population"]
        key = r["key"]
        count = counts(r)
        terms = ", ".join(
            k + " ×" + str(count[k])
            for k in [
                "OPA4197IPWR",
                "TMUX6112PWR",
                "RP2354B",
                "SN74HC132PWR",
                "CD4029BM96",
                "SN74HC74PWR",
                "SN74HC138PWR",
                "74HC4051PW,118",
            ]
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
                len(r["controls"]) + len(r["supplemental"]),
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
        """# Travel · Five ways to move through a row

**Physical hold · all hardware experiments NOT RUN.** Front includes two supplemental lamps on each Pendulum. Open a version for its playing event, state transitions, calculated witness, limiting assumption, experiment, connector schedule and visible population. Every line has an unresolved assembly route. Each CSV links a distinct logical obligation to its group, sources and open questions. Order identifiers are research leads. No alternates, sockets or DNP devices are proposed. Each fader has an integral light. Pendulum also needs two distinct light guides.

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
        + f"""

[Electrical review and sourcing](evidence.md) · [15 circuit and control manifests](records.json) · [Recipe inputs](recipes.json) · [Independent topology checks](obligations.py) · [Timing and transfer calculations](analysis_checks.py)

[Panel interface manifest](interfaces.csv) · {total} rows with source keys, editable legends, priorities, normals, switch captions, lamp behavior and part identity. Regenerate after any change to the authoring data. Switch captions are in up then down order. For a fader at 0° use 3 high and 1 low, reversing the terminals for 180° to keep the gesture upward.

For panel comparison take each record’s controls, including priority, role, label, states, normal and instance. Join instance to population.lines for the proposed part. The two arrangements share that complete set. Preserve the stable ID if shortening a legend. Never combine A and B. Only the panel varies between Compact and Play.

Run from the repository root with Python 3.10 or newer.

```sh
python3 -B prototype/C26/build.py --check
python3 -B prototype/C26/analysis_checks.py
python3 -B prototype/C26/test.py
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C26
```



With the pinned panel dependencies, add `--panel` to test.py to check part profiles. Omit --check to regenerate only this directory from the candidate register, version specifications and shared recipes. The CSV has one row per physical obligation. Group quantities repeat and must never be summed. IC capacity includes fixed devices as one service slot. Connector pairs are separate from bypass and IC counts. Evidence dates belong to their own sources. Table calculations and structural tests do not simulate or measure a circuit.
"""
    )
