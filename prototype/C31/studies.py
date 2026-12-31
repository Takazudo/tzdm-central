"""What each instrument does and how to prove it wrong. Proposals, never observations."""

NAMES = {"P151": "Open Triad", "P152": "Chord Magnet", "P153": "Short Steps",
         "P154": "Parallel Degrees", "P155": "Sweet Second"}

# purpose, behaviour, topology of the engine path, then the behaviour table of the study
PATH = {
    "P151": dict(
        purpose="Stack a chord on one note and open it voice by voice",
        behavior="Round IN to the scale. Take the second and fourth scale note above it. Each border of SPREAD then lifts "
                 "exactly one voice by one octave and leaves the others where they are.",
        topology="IN and +REF → matched dividers → ADC → chord root → thirds of the key → octave lifts from SPREAD → "
                 "converter → gain of four → {voices}",
        timing="With a cable in TRIG a rising edge starts a 1 ms wait, a 0.4 ms reading and one common update. "
               "Tips are within 0.2 mV after 4 ms. Without a cable the chord follows IN in about 3 ms.",
        startup="All tips rest at 0 V until the reference and the converter pass their checks. The first chord is built from IN at once, without a trigger.",
        reset="No reset input. Power-up starts with no held note.",
        simultaneous="A pitch step up to 1 ms after its trigger still belongs to that trigger. SPREAD, ROOT and MINOR changes wait for the next trigger while TRIG is patched.",
        clipping="IN below 0 V plays the lowest scale note, above 5 V the highest. The widest chord ends at 7.67 V, far from the 11 V limit of the driver.",
        inactive="Without triggers the last chord stays in the converter without droop. With nothing patched ONE sits on the lowest scale note.",
        recovery="After an overload at IN the next reading is right again, since nothing integrates.",
        processing="One root search over 37 scale notes and four table reads. Estimate 6,000 cycles, 0.13 ms at 48 MHz, and under 200 bytes of state."),
    "P152": dict(
        purpose="Pull a melody towards the present chord",
        behavior="Every scale note has a price in semitones that is added to its distance. Chord notes are free. STRICT raises the price "
                 "of the other notes, then of the ninth. The cheapest note wins, and a note that sounds keeps 0.1 semitone of credit on each side.",
        topology="NOTE, CHORD and +REF → matched dividers → ADC → chord root → price list → cheapest note → converter → "
                 "gain of four → {voices}. A changed OUT note fires MOVE",
        timing="No clock. A new choice must be the same in two frames of 1 ms, or it is taken after 5 ms while the input keeps moving. "
               "MOVE rises 2 ms after the new voltage and stays high for 5 ms.",
        startup="Tips rest at 0 V until the reference check passes. The first choice is taken without a MOVE pulse.",
        reset="No reset input. Power-up forgets the held note.",
        simultaneous="NOTE and CHORD steps within 1 ms of each other give one new note and one MOVE pulse. If the chord changes under a held melody note, "
                     "OUT moves only when another note has become cheaper by more than the credit.",
        clipping="NOTE and CHORD are limited to 0…5 V. Chord notes above 5 V remain available, so OUT can reach 5.25 V.",
        inactive="Constant inputs give constant outputs and no MOVE. An empty CHORD jack means the chord on the lowest scale note.",
        recovery="Prices are computed fresh in each frame. A disturbed reading can cost one wrong note, not a wrong state.",
        processing="Prices for 38 scale notes in each 1 ms frame. Estimate 9,000 cycles, 0.19 ms at 48 MHz, and under 300 bytes of state."),
    "P153": dict(
        purpose="Reach the next chord with small steps in every voice",
        behavior="List every three-note voicing of the chord between 0 and 7 V that spans a tenth or less. Keep the ones whose mean lies within six semitones of the centre. "
                 "Among them avoid jumps longer than REACH, then prefer the root in V1, then take the least total movement.",
        topology="CHORD and +REF → matched dividers → ADC → chord notes → voicing search with the sounding chord as start → "
                 "converter → gain of four → {voices}. Any changed voice fires MOVED",
        timing="A rising TRIG edge starts a 1 ms wait, a reading, the search and one common update. MOVED rises 2 ms after the update. "
               "Without a TRIG cable a chord change that lasts two frames starts the move.",
        startup="The first chord is the close root position nearest to the centre, without a MOVED pulse. A gate that is already high does not count as an edge.",
        reset="No reset input. Power-up returns to the close root position.",
        simultaneous="CHORD may arrive up to 1 ms after TRIG. Edges closer than 1 ms count as one. MOVED falls at each update, so two fast moves still give two edges.",
        clipping="CHORD is limited to 0…5 V and only its note name matters. The register rule keeps every voice between 0 and 7 V.",
        inactive="The same chord again gives no movement and no pulse, even after REACH was moved. Voices hold without droop.",
        recovery="The start of each search is the chord in the converter. After a brown-out the power-up chord replaces it.",
        processing="At most 32 voicings with seven price numbers each. Estimate 16,000 cycles, 0.33 ms at 48 MHz, and under 400 bytes of state."),
    "P154": dict(
        purpose="Follow one melody with three voices at fixed scale distances",
        behavior="Round IN to the scale and count scale steps from there. A third is therefore major on some degrees and minor on others. "
                 "Three equal faders give a unison, three rising ones a chord that never leaves the key.",
        topology="IN and +REF → matched dividers → ADC → root degree → plus ADD1, ADD2 and ADD3 → scale table → converter → "
                 "gain of four → {voices}",
        timing="No clock. A new note is on all tips within 4 ms, at the same moment. Faders are read every frame and switch at ten zones with a small overlap.",
        startup="Tips rest at 0 V until the reference check passes, then all voices appear together.",
        reset="No reset input. Power-up starts with no held note.",
        simultaneous="A note and a fader that change within 1 ms give one update. All converter channels change on one edge, so no wrong chord sounds in between.",
        clipping="IN is limited to 0…5 V. A voice that would pass 8 V drops by octaves, so it keeps its note name.",
        inactive="Constant inputs give constant outputs. With IN empty the chord stands on the lowest scale note.",
        recovery="Each frame is computed from the inputs alone, except for the overlaps. A disturbance is gone after the next frame.",
        processing="One root search, then three additions and table reads. Estimate 7,000 cycles, 0.15 ms at 48 MHz, and under 200 bytes of state."),
    "P155": dict(
        purpose="Let two melodies meet only at intervals that suit SWEET",
        behavior="LEAD is rounded to the scale and goes first. TWO is the scale note nearest to MATE whose distance from ONE is on the list of the present zone. "
                 "The list gets shorter from the bottom to the top of the fader. Unison and octave are on every list.",
        topology="LEAD, MATE and +REF → matched dividers → ADC → first note → interval list from SWEET → nearest allowed second note → "
                 "converter → gain of four → {voices}. A large correction raises CLASH",
        timing="No clock. A choice that is equal in two frames goes to both voices on one edge. CLASH changes 2 ms later, when TWO has settled.",
        startup="Tips and CLASH stay at 0 V until the reference check passes. Then both voices appear together.",
        reset="No reset input. Power-up starts with no held interval.",
        simultaneous="If LEAD and MATE step within 1 ms of each other, only the final pair is judged. If LEAD alone moves, TWO may have to move although MATE is still.",
        clipping="LEAD and MATE are limited to 0…5 V. TWO can reach 6 V to find an allowed note above the last LEAD note.",
        inactive="Still inputs give still outputs, and CLASH keeps its level. An empty MATE asks for the lowest allowed note.",
        recovery="Lists are fixed tables. The next frame after a disturbance gives the right pair.",
        processing="Two searches, 37 and up to 43 scale notes. Estimate 12,000 cycles, 0.25 ms at 48 MHz, and under 300 bytes of state."),
}

RESET_A = dict(
    reset="A rising edge at RESET jumps to the close chord nearest to the centre with the root in V1. It reads CHORD 1 ms after the edge.",
    simultaneous="RESET wins over a TRIG edge in the same 1 ms window, and only one move follows. CHORD may arrive up to 1 ms after either edge.")

# patch, what differs, risk, procedure, criterion, changed behaviour rows
CASES = {
    "P151-Core": (
        "Patch a slow bass line to IN and the same clock to TRIG. Send ONE, THREE and FIVE to three oscillators. Raise SPREAD during a long note to open the chord without changing its name.",
        "Three voices and five zones: close, third up, fifth up, third up again, fifth up again.",
        "A fader at a zone border could make one voice flip by an octave.",
        "Play C at 2 V with an empty TRIG jack. Move SPREAD up and down in 0.5 mm steps over each border and log the three tips.",
        "Exactly four jumps upward and four downward, each 1 V ±3 mV on one voice. Each border must return at least 1 mm lower than it left.",
        {}),
    "P151-A": (
        "Patch SEVEN to a quiet fourth oscillator and play a II V I bass into IN. With SPREAD low the seventh rubs against the root, at the fourth zone it floats above the chord.",
        "A fourth voice on the sixth scale step. Seven zones, since the seventh takes part in the climb: third, fifth, seventh, then the same three again.",
        "The highest seventh, 7.92 V, shows the largest pitch error of the study.",
        "Set the B major scale, IN at 5 V and SPREAD to full. Compare SEVEN with a 6½ digit meter at 20, 30 and 40 °C after a calibration at 30 °C.",
        "SEVEN within ±4 mV of the calculated note at all three temperatures, and no voice more than 3 cents away from the others after removing the common part.",
        dict(clipping="IN below 0 V plays the lowest scale note, above 5 V the highest. The widest chord ends at 7.92 V, far from the 11 V limit of the driver.")),
    "P151-B": (
        "Patch a slow triangle to S-CV and hold one chord at IN. The chord opens and closes while its notes keep their names. Set the middle of the movement with SPREAD.",
        "S-CV is added to the fader before the zones are chosen. One volt moves one zone.",
        "Noise on S-CV could shake a voice between two octaves.",
        "Leave TRIG empty and SPREAD at half. Apply −5…+5 V at 0.1 Hz, then 20 mV peak noise around each of the four borders.",
        "Four jumps per direction, no jump from the noise after the first crossing, and close or fully open chords beyond the ends.",
        dict(clipping="The sum of SPREAD and S-CV stops at the first and last zone. IN is limited to 0…5 V. The widest chord ends at 7.67 V.")),
    "P152-Core": (
        "Patch a random voltage to NOTE and a four-chord bass to CHORD. Send OUT to a lead voice, BASS to a bass and MOVE to the lead envelope. Raise STRICT towards the end of each phrase.",
        "At the bottom OUT is a plain scale quantizer. At half it plays chord notes and the ninth, at the top chord notes only.",
        "Two notes can cost nearly the same, and noise could make MOVE chatter.",
        "Set C major and CHORD 0 V. Sweep NOTE from 1 to 2 V and back in 100 s at STRICT 0, 50 and 100%. Log every MOVE pulse with OUT.",
        "7, 4 and 3 new notes per direction at the three positions, one pulse per new note, and 16.7 mV ±4 mV between the two directions of each border.",
        {}),
    "P152-A": (
        "Leave STRICT low for a free melody. Patch an accent gate to LAND: the accented notes fall on the chord, and the melody walks on from there.",
        "High LAND applies the full price at once. When it falls, the landed note stays until NOTE has moved by half a semitone or the chord changes.",
        "The melody could jump back to its free note at the end of the accent.",
        "Hold CHORD at 0 V and NOTE at 1.4167 V, an F, with STRICT 0. Raise LAND for 50 ms. Then move NOTE slowly upward.",
        "OUT goes from F to E or G within 4 ms, stays there after LAND falls and leaves it 42 mV ±5 mV later.",
        dict(simultaneous="A LAND edge within 1 ms of a new NOTE lands the new note. The end of LAND moves nothing by itself.")),
    "P152-B": (
        "Patch BASS and THIRD to two pad oscillators and OUT to the lead. Now the chord is audible as major or minor, and the lead can be heard bending towards it.",
        "THIRD is two scale steps above BASS, so it is a minor third on four degrees of the scale and a major third on three.",
        "THIRD and OUT can meet on the same note and beat slowly.",
        "Step CHORD through the seven degrees of C major from 0 V. Then set OUT to the note of THIRD and compare both tips.",
        "Thirds of 4, 3, 3, 4, 4, 3 and 3 semitones within ±3 mV. Equal notes differ by less than 2.2 mV after calibration.",
        {}),
    "P153-Core": (
        "Patch chord roots to CHORD and their clock to TRIG. Send V1, V2 and V3 to one timbre and MOVED to its envelope. Keep REACH low for a gliding choir, raise it when the lowest voice should play the bass.",
        "At 2 semitones voices creep. From about 5 semitones the root is in V1 for most chords, at 10 for nearly all.",
        "A minimum-movement rule alone drifts upward when a progression repeats.",
        "Loop C, F, G, C for 32 rounds at REACH 2, 5 and 10 and log all tips. Repeat with 1000 random roots.",
        "The chord after each round is the same from the second round on, the mean of the voices stays within 3 V ±0.5 V, and three different chord notes always sound.",
        {}),
    "P153-A": (
        "Patch the first beat of every fourth bar to RESET. The voices wander for four bars and then stand up straight again.",
        "RESET ignores the sounding chord and REACH. It chooses the close root position whose mean is nearest to 3 V.",
        "RESET and TRIG from one clock could give two moves.",
        "Send one pulse to RESET and TRIG together, then with 0.5 ms offset in both orders. Read V1, V2 and V3 and count MOVED.",
        "Always the close root position, one MOVED pulse, and never an intermediate chord longer than 0.1 ms.",
        RESET_A),
    "P153-B": (
        "Turn CENTER slowly while a progression runs. The chords climb through the register one move at a time. Turn it back for the second part.",
        "The working centre follows CENTER by at most three semitones per chord, so a quick turn gives a staircase of inversions and no leap.",
        "A register that moves faster than the voices could force large jumps.",
        "Hold one chord, turn CENTER from 1 to 5 V and send 20 triggers. Log the largest jump of each move at REACH 2.",
        "The new register is reached after 16 triggers, no voice jumps more than 5 semitones, and holding still gives no MOVED pulse.",
        dict(inactive="With CENTER at rest the same chord gives no movement. While the register still walks, each trigger may choose the next inversion.")),
    "P154-Core": (
        "Patch a simple melody to IN and four oscillators to the outputs. Set ADD1 to 2, ADD2 to 4 and ADD3 to 7 for triads with an octave. Then lift one fader while the melody runs to change one voice only.",
        "Each fader has ten zones from unison to a tenth. Every voice counts from the same root.",
        "Different output errors could turn a unison into a slow beat.",
        "Set all faders to zero and play the scale of C over five octaves. Compare the four tips with each other.",
        "All four within 2.2 mV of each other on each note. With ADD1 at 2 the thirds read 4, 3, 3, 4, 4, 3, 3 semitones.",
        {}),
    "P154-A": (
        "Hold LATCH high and set up the next chord with the faders and a new melody note in silence. Let it fall on the beat, and the whole chord changes at once.",
        "LATCH acts on the result, so pitch, faders, ROOT and MINOR can all be prepared.",
        "A melody step near the edge of LATCH could still slip through.",
        "Raise LATCH from 2 ms before to 2 ms after a step at IN, in 0.1 ms steps. Then change every control and release.",
        "The old chord or the complete new one, never a mixture. After the release all tips change within 4 ms and within 20 µs of each other.",
        dict(simultaneous="LATCH wins over a note that arrives in the same frame, and the old chord stays. All converter channels change on one edge.",
             inactive="High LATCH holds the chord without droop for any time. At power-up a high LATCH still lets the first chord through.")),
    "P154-B": (
        "Patch a second sequence to SHIFT and slide the whole chord along the scale. Send TOP to the lead oscillator: it always takes the highest voice, even when the faders cross.",
        "SHIFT adds scale steps to the root before the voices are counted, 1 V for one octave of seven steps. ROOTV moves too.",
        "One scale step is 143 mV at SHIFT but 83 or 167 mV at the outputs, so a user may expect semitones.",
        "Hold IN at 2 V in C major and move SHIFT from −1 to +1 V in 1/7 V steps. Cross ADD1 and ADD3 and compare TOP with the highest tip.",
        "Fifteen different notes, all in the scale and in order. TOP equals the highest voice within 2.2 mV on each step.",
        dict(clipping="IN is limited to 0…5 V and SHIFT to −5…+5 V. A voice outside 0…8 V moves by octaves, so it keeps its note name.")),
    "P155-Core": (
        "Patch two unrelated sequences to LEAD and MATE. Raise SWEET from the bottom: first the semitone rubs vanish, then the seconds and sevenths, until only fifths and octaves are left. Patch CLASH to an accent.",
        "Five lists of intervals. CLASH tells when the second melody had to give way by more than a semitone.",
        "The same two note names can be a fourth or a fifth, depending on which voice is lower.",
        "Set C major and LEAD at 2 V. Sweep MATE over 1…3 V at each of the five zones and list the notes of TWO.",
        "7, 6, 5, 4 and 2 note names above LEAD in the five zones. In the fourth zone F above C is gone, while F below C stays, since that pair is a fifth.",
        {}),
    "P155-A": (
        "Send ONE to a lead and TWO to a warm bass. Throw BELOW and the second melody jumps under the first one. Back at ABOVE it is a descant again.",
        "MATE is first moved by whole octaves to the chosen side, then matched. Its note name survives the move.",
        "Near the bottom of the range there may be no note below LEAD.",
        "Hold LEAD at 1 V and sweep MATE from 0 to 5 V with both switch positions at SWEET 60%. Then lower LEAD to 0 V.",
        "TWO is never below ONE in ABOVE and never above it in BELOW. At LEAD 0 V in BELOW both tips read 0 V and CLASH is high for a MATE far from C.",
        dict(clipping="LEAD and MATE are limited to 0…5 V. In BELOW a LEAD under 1 V leaves few notes, and at the bottom only the unison.")),
    "P155-B": (
        "Patch a slow envelope to S-CV with SWEET low. Each phrase begins with free intervals and ends in fifths. A negative voltage makes the tension return.",
        "S-CV is added to the fader. One volt moves one zone.",
        "A moving S-CV can change TWO while both melodies rest, which may sound like a mistake.",
        "Hold LEAD at 2 V and MATE at 2.0833 V in the scale of C sharp major. Ramp S-CV from 0 to 5 V in 10 s and back.",
        "TWO moves only at zone borders, upward and downward borders differ by 0.2…0.3 V, and TWO returns to its first note.",
        dict(simultaneous="A zone change and a new note within 1 ms give one update. A zone change alone may move TWO while both inputs rest.")),
}
