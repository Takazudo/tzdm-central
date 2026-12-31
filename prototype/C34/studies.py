"""What each study does, how each version is played, and the test that can sink it. Nothing here was measured."""

# purpose, behaviour, topology of the analog path. Then the processor block, or None.
PATH = {
    166: (
        "Turn a level command into stairs at the tip",
        "OUT = 4 DA − 5 V. A switch holds OUT at 0 V until the converters have been read back.",
        "DA → 10 µs filter → four equal 51 kΩ arms → LEVEL → switch → OUTB → driver that senses the tip",
        (
            "Choose the stair and bend its corners",
            "Every 1 ms: average 64 readings of IN, add OFFSET, find the stair, start a new S curve if the stair changed. "
            "Every 100 µs: write the sum of all running curves.",
            "GP40…45 read STEPS, ROUND, OFFSET, IN, S-CV and the reference. SPI1 writes the DAC. GP12 is EDGE.",
        ),
    ),
    167: (
        "Read IN finely and turn a note number into volts",
        "IN reaches a 16 bit converter through eight equal arms, so no level between ±12 V overloads it. "
        "OUT can only be one of 61 calibrated notes.",
        "IN → eight-arm average → SAR. DA → gain 2.086 with a 135 mV pedestal → PITCHLEVEL → driver that senses the tip",
        (
            "Weigh the two neighbours and draw",
            "Find the notes below and above IN. Give the upper one a chance that grows from 0 to 1 across the FUZZ zone. "
            "Draw, write the note, wait 1 ms, then raise UPPER or LOWER.",
            "SPI0 reads the SAR, SPI1 writes the DAC. GP40… read the dials. GP14 drives the plug test, GP8 reads TRIG. "
            "GP12 is UPPER, GP13 is LOWER.",
        ),
    ),
    168: (
        "Compare one voltage with six evenly spaced lines",
        "Each lane has two comparators. The first adds hysteresis, the second turns the result into 5 V logic.",
        "BOTTOM and TOP → equal loads → followers → five 1 kΩ rungs → six lines. IN → follower → six 51 kΩ lane inputs. "
        "HYST → collector supply of the first comparators",
        None,
    ),
    169: (
        "Set the level of IN with one exponential gain cell",
        "The control voltage is 0 V for full level and 33 mV more for each decibel less. Code zero is silence.",
        "DA → inverting stage with an upward bias → VC. IN → 51 kΩ → gain cell → two inverting stages → OUTB → driver",
        (
            "Walk the ladder of decibels",
            "Every 21 µs: move the level along the running fade. Every 1 ms: find the wanted rung. "
            "If it is another one, take one step towards it.",
            "GP40…44 read GAIN, STEP, FADE, G-CV and the reference. SPI1 writes the DAC. GP12 is MOVE.",
        ),
    ),
    170: (
        "Ring at the frequency of the note",
        "Two integrators and one summing stage form a band-pass. RING sets the loss of the loop and the feed of IN together, "
        "so the peak stays as loud as IN.",
        "IN − BP → loss cell and 3 MΩ floor → HP. HP → cell → BP → cell → LP → HP. OUT takes BP. "
        "DB → stage with a temperature resistor → VCF of both cells. DA → PITCH",
        (
            "Snap the sweep to the scale and steer the filter",
            "Every 1 ms: add SWEEP and F-CV, take the nearest note of the scale, write PITCH, "
            "look up the filter code for that note in a table of 61 points.",
            "GP40… read SWEEP, ROOT, F-CV, the reference and GLIDE. SPI1 writes both DAC channels in one frame.",
        ),
    ),
}

STATES = {
    166: dict(
        timing="IN is read every 1 ms. A stair starts within 2 ms, EDGE follows 1 ms later and lasts 2 ms. "
               "OUT is written every 100 µs while a corner is being bent.",
        startup="OUT rests at 0 V for about 60 ms. Then it jumps to the stair under IN without an EDGE.",
        reset="Power off or the service button. All running corners are forgotten and the start-up order runs again.",
        simultaneous="STEPS, OFFSET and IN are read in one frame and decide together. If the voltage crosses several stairs in "
                     "one frame OUT makes one move and EDGE one pulse.",
        clipping="IN + OFFSET beyond ±5 V stays on the outermost stair. IN itself may reach ±12 V.",
        inactive="Nothing in IN: OFFSET alone climbs the stairs. ROUND at 0: hard steps.",
    ),
    167: dict(
        timing="With a cable in TRIG one choice per rising edge, OUT within 0.1 ms, UPPER or LOWER 1.1 ms after the edge. "
               "Without a cable the pitch is read every 1 ms and redrawn every 125 ms inside the random zone.",
        startup="OUT rests 0.14 V below C until the first choice, about 60 ms after power. "
                "With a cable in TRIG it goes to the nearest note and waits for the first edge.",
        reset="Power off or the service button. The random generator takes a new seed from the ring oscillator.",
        simultaneous="ROOT and MINOR are read before IN in the same frame, so a trigger always meets the new scale. "
                     "A second edge within 3 ms is dropped, because its pulse could not be told from the first.",
        clipping="IN below 0 V gives the lowest note of the scale, above 5 V the highest. Exactly on a note counts as LOWER.",
        inactive="TRIG with a cable but no edges: OUT holds the last note for as long as power is on, without droop. "
                 "A new ROOT or MINOR waits for the next edge. Without a cable it acts at once if the note is no longer in the scale.",
    ),
    168: dict(
        timing="No clock. A gate follows IN within about 5 µs plus the 100 kΩ and cable load.",
        startup="All six lanes settle within 1 ms after the reference. Inside a hysteresis band a lane may start lit or dark.",
        reset="None needed. The state depends only on IN, the levers and HYST.",
        simultaneous="A jump of IN over several lines changes all of them within 1 µs of each other. The order is not defined.",
        clipping="IN below 0 V is held near 0 V, so G1 may stay lit if BOTTOM is at 0. IN above TOP keeps all six lit.",
        inactive="Nothing in IN: 0 V. Raise BOTTOM a little above 0 and all gates are dark.",
    ),
    169: dict(
        timing="The level is written 48000 times per second while it moves. MOVE lasts 2 ms. "
               "Two rungs are at least 3 ms apart, even with FADE at 0.",
        startup="Silence. After about 60 ms the level climbs from the lowest rung to GAIN with the present FADE.",
        reset="Power off or the service button. The level falls to silence at once and climbs again.",
        simultaneous="A new STEP is taken first: the level goes to the nearest rung of the new ladder. Then it walks on. "
                     "GAIN and G-CV are added before the rung is chosen.",
        clipping="GAIN + G-CV above 0 dB stays at 0 dB. IN clips softly in the output amplifiers near ±10.5 V.",
        inactive="Fader at the bottom: silence, limited by the cell to about −100 dB. A DC voltage at IN is stepped like audio.",
    ),
    170: dict(
        timing="SWEEP and F-CV are read every 1 ms. PITCH and the filter change in the same DAC frame and settle within 1 ms.",
        startup="PITCH rests 0.14 V below C2 and the filter at its highest frequency for about 60 ms. Then both go to the note.",
        reset="Power off or the service button. The analog loop keeps ringing by itself and dies away.",
        simultaneous="ROOT and MINOR are read before SWEEP. If the present note is not in the new scale the filter moves at once.",
        clipping="SWEEP + F-CV outside 0…5 V stays on the lowest or highest note of the scale. "
                 "Loud peaks clip in the loop amplifiers near ±10.5 V, which shortens the ring.",
        inactive="Nothing in IN: only hiss. RING at the top does not start by itself.",
    ),
}

# patch, what is new in this version, risk, procedure, criterion
CASES = {
    "P166-Core": (
        "Slow LFO into IN, OUT to pitch or cutoff, EDGE to an envelope. Few STEPS give big jumps, ROUND turns them into waves.",
        "Counts from 2 to 16, a signed OFFSET and one EDGE per stair.",
        "A corner that is still bending when the next stair begins would never reach the flat part.",
        "Ramp IN from −5 to +5 V in 4, 3 and 2 s with STEPS 16 and ROUND at 250 ms. Log OUT at 10 kHz.",
        "At 4 s each of the 16 treads is flat within 5 mV for at least 10 ms. At 2 s it must not be. "
        "OUT never leaves the span between the stairs in play.",
    ),
    "P166-A": (
        "Same LFO, a sequencer clock in CLK. The LFO may do what it likes, OUT only steps on the beat.",
        "CLK decides when, IN decides where to. ROUND starts at the clock. Without a cable it plays like Core.",
        "A cable that rests at 0 V must stop the stairs, and an empty jack must not.",
        "Ramp IN. Leave CLK empty, plug a cable at 0 V, then at 5 V, then clock at 2 Hz. Repeat 100 times.",
        "Empty: steps as in Core within 35 ms. Cable without edges: no step at all. 2 Hz: every change of OUT within 3 ms of an edge.",
    ),
    "P166-B": (
        "LFO in IN, OUT to one oscillator, REST to the cutoff. What the stairs skip appears as a sawtooth between them.",
        "REST is an analog difference, so it also shows ROUND at work.",
        "Four arms of 0.1% can leave more error than the smallest stair allows.",
        "Set IN to −5, 0 and +5 V at STEPS 2 and 16. Add OUT and REST outside and compare with IN.",
        "The sum equals IN within 15 mV. With ROUND at 0 and 16 stairs REST stays within ±0.36 V while IN is inside ±5 V.",
    ),
    "P167-Core": (
        "Slow random voltage into IN, clock into TRIG, OUT to an oscillator, UPPER to its accent. "
        "Open FUZZ until the tune starts to wander.",
        "Independent draws weighted by the distance to both neighbours.",
        "Noise at IN or a biased generator could pull the halfway point to one side.",
        "Hold IN halfway between C and D in C major. Send 1000 triggers at 50 Hz with FUZZ fully open. Count both pulses. "
        "Repeat with FUZZ at 0 and IN 20 cents above and below halfway.",
        "UPPER 45…55% and exactly one pulse per trigger. With FUZZ at 0 the higher setting gives 1000 UPPER, the lower one none. "
        "OUT is within 3 cents of the note 0.5 ms before each pulse.",
    ),
    "P167-A": (
        "Envelope into F-CV. Each phrase begins on the right notes and falls apart towards its end.",
        "F-CV is added to FUZZ. −5 V closes the zone, +5 V opens it fully.",
        "The zone must close completely, otherwise the plain quantizer never comes back.",
        "FUZZ in the middle, IN at a quarter of the gap. Step F-CV through −5, 0 and +5 V, 1000 triggers each.",
        "UPPER 0 times at −5 V, 0 times at 0 V with the zone from 25% to 75%, 250 ± 50 times at +5 V.",
    ),
    "P167-B": (
        "A fixed voltage between two notes and a steady clock. FAIR turns chance into a repeating figure, RANDOM shakes it up.",
        "FAIR adds the chance of UPPER to a debt and plays UPPER when the debt reaches one.",
        "If the debt were cleared at every new pair of notes a moving melody would always get the nearest note.",
        "Hold IN at 30% of a gap, 100 triggers in FAIR. Then sweep IN over an octave and count again.",
        "30 ± 1 UPPER at rest. On the sweep the count of UPPER stays within 1 of the sum of all chances. RANDOM fails this test.",
    ),
    "P168-Core": (
        "Envelope into IN, six gates to six voices. TOP and BOTTOM frame the part of the envelope that counts.",
        "A bar: every rung below the voltage is lit. With BOTTOM above TOP it fills from G6 down.",
        "Two neighbouring lines could swap if comparator offsets exceed the distance between them.",
        "Set BOTTOM 2.0 V and TOP 2.1 V, ramp IN from 1.9 to 2.2 V and back at 0.1 V/s with HYST at minimum. "
        "Then cross the levers slowly until BOTTOM is above TOP.",
        "At 0.5 V of span or more G1…G6 light strictly in order and each gate changes once per direction. "
        "Report the smallest span that still keeps the order. After crossing the order is G6…G1 and no gate is stuck.",
    ),
    "P168-A": (
        "Slow LFO into IN and the switch at DOT: one gate walks over the six outputs, a sequencer drawn by a voltage.",
        "DOT hides every lit rung whose two neighbours are lit too. Three small logic chips.",
        "During a change two outputs or none could be lit long enough to fire an envelope.",
        "Ramp IN through all lines in DOT, both ways, with TOP above and below BOTTOM. Catch the sum of all gates with a scope.",
        "Exactly one gate is lit between the first and the last line. Overlap or gap stays under 1 µs. BAR gives the pattern of Core.",
    ),
    "P168-B": (
        "Audio-rate or random voltage into IN, a slow gate into LATCH. The chord of gates freezes and thaws.",
        "LATCH is digital. Levers and IN may move while it is high and nothing happens until it falls.",
        "A lane that changes just as LATCH rises could be caught halfway.",
        "Send 10000 LATCH edges while IN is a 1 kHz triangle over the full span. Log all six outputs for 50 ms after each edge.",
        "No output moves while LATCH is high. All outputs are 0 or 5 V, never between. Holding 10 minutes changes nothing.",
    ),
    "P169-Core": (
        "Drone into IN, slow LFO into G-CV, MOVE to a percussion voice. Loudness comes down like steps on a staircase.",
        "A new target is reached rung by rung. Each rung has its own FADE and its own MOVE.",
        "Each step is a jump in level. Without a fade it clicks.",
        "100 Hz sine of ±5 V, STEP at 12 dB, one step from 0 to −12 dB. Record OUT with FADE at 0, 2, 5, 20 and 200 ms. "
        "Measure the peak above 2 kHz. Repeat with 1 V DC and with the fader at the bottom.",
        "Compared with FADE at 0 the click is at least 20 dB lower from 5 ms on. DC steps to the same decibels within 0.5 dB. "
        "The bottom is at least 90 dB below 0 dB.",
    ),
    "P169-A": (
        "Bass note into IN, FADE at 0 and the switch at ZERO. The level still jumps, but the jump lands where the wave crosses 0 V.",
        "A comparator watches IN. Each step waits for the next crossing, 25 ms at most.",
        "The step comes about 22 µs after the crossing. High notes have moved on by then.",
        "Steps of 12 dB on sines of 50 Hz, 1 kHz and 5 kHz, ZERO against NOW, 100 random moments each. Then 1 V DC.",
        "Step height at the jump under 2% of the peak at 50 Hz and under 20% at 1 kHz. At 5 kHz report it, no gain is promised. "
        "DC steps after 25 ± 2 ms.",
    ),
    "P169-B": (
        "Chord into IN, clock into CLK, GAIN thrown from top to bottom. The chord counts itself down on the beat.",
        "One rung per clock. Without a cable the rungs follow each other as in Core.",
        "A clock faster than FADE must not leave the level between two rungs forever.",
        "GAIN from top to −24 dB with STEP at 3 dB. Clock at 4 Hz, then at 20 Hz with FADE at 200 ms, then stop the clock.",
        "Eight clocks, eight MOVE pulses, −24 dB. At 20 Hz the level lags but ends within 0.5 dB of a rung 200 ms after the last clock.",
    ),
    "P170-Core": (
        "Noise or a chord into IN, LFO into F-CV, PITCH to an oscillator. The sweep plays a tune and the oscillator plays along.",
        "PITCH is an exact voltage. The filter follows it as well as a heated analog loop can.",
        "The filter may drift away from PITCH, or the loop may start to howl with RING at the top.",
        "Strike the filter with a short pulse at IN at all 61 notes and measure the ring. Repeat 10 K warmer and at ±0.5 and ±5 V. "
        "Then leave IN open for 10 minutes at RING maximum on C2, C5 and C7.",
        "PITCH within 3 cents. Filter within 10 cents at the calibration temperature and 40 cents after 10 K. "
        "OUT stays below 20 mV with nothing in IN.",
    ),
    "P170-A": (
        "Clock into HIT, sequence into F-CV. No oscillator needed: the filter is a marimba in the chosen key.",
        "A strike lasts half a period of the note, so low and high notes ring equally loud.",
        "The strike comes while F-CV is still settling, and the first wave has the old pitch.",
        "Step F-CV and HIT together over two octaves, RING at the top. Record level and pitch of each ring. "
        "Compare strikes that wait 0, 1 and 2 ms after the edge.",
        "With the 2 ms wait the first full wave is within 15 cents of the rest. Peak level over 61 notes within 3 dB. "
        "An empty HIT never strikes.",
    ),
    "P170-B": (
        "LFO into F-CV, GLIDE in the middle, MOVE to an envelope on PITCH's oscillator. It speaks only when the slide has landed.",
        "Filter and PITCH slide on one line. MOVE waits for the end of the slide and 1 ms more.",
        "A new note during a slide could fire MOVE for a note that was never reached.",
        "Jump F-CV by an octave with GLIDE at 0, 250 and 500 ms. Jump again halfway through a slide.",
        "One MOVE per landing and none for the note that was passed over. PITCH within 3 cents when MOVE rises. "
        "Filter and PITCH agree within 40 cents during the slide.",
    ),
}

PROCESS = {
    166: "RP2354B, internal flash. 1 ms decision frame needs 64 readings of IN and 5 other inputs, about 0.2 ms. "
         "Up to 256 running corners at 100 µs per write: 30 µs. 4 KB for the corners. No firmware exists.",
    167: "RP2354B, internal flash. 1 ms frame: 8 SAR readings of 12 µs, 5 dial readings, two table lookups. "
         "Tables of 24 scales need 1.5 KB, the state 32 bytes. No firmware exists.",
    168: None,
    169: "RP2354B, internal flash. 48 kHz: one interpolation and one 24 bit DAC word at 4.5 MHz take 7 of 21 µs. "
         "Decisions run in the 1 ms frame. State under 64 bytes. No firmware exists.",
    170: "RP2354B, internal flash. 1 ms frame: 5 inputs, one search in 24 scales, two DAC words. "
         "The tuning table has 61 entries of 2 bytes, interpolated during a glide. No firmware exists.",
}
