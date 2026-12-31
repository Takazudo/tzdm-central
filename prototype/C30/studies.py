"""What each study does, one patch and one test per version. Proposals, nothing was built or measured."""

STUDIES = {
    146: dict(
        idea="Two scales are one fader apart. The way from one to the other goes note by note, so a change of mood can take eight bars.",
        flow="IN → processor converter → nearest note of the mixed scale → DAC A → OUT\n"
             "SCALE A, SCALE B, BLEND + B-CV → mixed scale (one note changes per step)\n"
             "new note → 2 ms wait → MOVE",
        decide="List the notes that differ between A and B in the fixed order ♯4, ♭2, ♭6, ♭7, ♭3, 7, 6, 2, 4, 3, 5 above ROOT. BLEND sets how many of them already follow B.",
        path=("Blend two scales and play the result", "Seven processor converter channels, one 16-bit DAC channel, switched 5 V pulses"),
        timing="A step at IN reaches OUT in 1.1…3.1 ms and MOVE follows 2 ms later. BLEND and the scale dials are read every 10 ms.",
        startup="OUT rests at −0.29 V until the converters answer, about 150 ms. The first note is set without a MOVE.",
        reset="Nothing is stored. After a restart the dials and the fader give the same scale again.",
        simultaneous="Scale, root and IN changes inside one millisecond make one decision, so at most one MOVE.",
        clipping="IN below 0 V plays the lowest note and above 5 V the highest. BLEND plus B-CV stops at the ends.",
        inactive="With equal scales BLEND does nothing. With IN open the module holds the lowest note of the scale.",
        failure="A stopped processor leaves OUT on the last note and MOVE low.",
        recovery="The watchdog restarts the program after 20 ms. OUT keeps its DAC code meanwhile.",
        impedance="Source for IN below 1 kΩ costs under 1.2 cents of border, nothing at OUT.",
    ),
    147: dict(
        idea="No scale dial at all. The scale is whatever has just been played into it, and it forgets.",
        flow="HEAR (or IN) → at MARK: nearest semitone → memory, newest first\n"
             "memory → the KEEP newest notes → nearest note for IN → DAC A → OUT\n"
             "memory empty → IN goes straight to OUT through the analog switch",
        decide="MARK moves its note to the front of the list. The first KEEP entries, in every octave, are the scale. COUNT shows how many there are.",
        path=("Remember marked notes and play IN on them", "Processor converter for both lines, two DAC channels, one switch pair between note and direct path"),
        timing="MARK waits 2 ms for HEAR to settle, stores, and the new scale plays from the next millisecond. IN to OUT takes 1.1…3.1 ms.",
        startup="The memory starts empty, so OUT follows IN unquantized from about 150 ms on. COUNT is 0 V.",
        reset="A restart loses the learned notes. They are never written to flash.",
        simultaneous="MARK and CLEAR within 2 ms: the memory is emptied first, then the marked note is stored. The result is a scale of one note.",
        clipping="HEAR and IN are read from 0 to 5 V. In the direct path OUT follows IN from −10 to +10 V.",
        inactive="While the memory is empty there is no quantizing and no MOVE. This is a direct wire, not a chromatic scale.",
        failure="A stopped processor holds the last note. If only the 3.2 V supply fails, both switches open and OUT drifts.",
        recovery="The switches go to the note path at reset, then to the direct path when the empty memory is confirmed.",
        impedance="Unpatched HEAR takes IN behind its follower, so a source at IN always sees 1 MΩ.",
    ),
    148: dict(
        idea="Five clicks are a normal pentatonic scale. Turn one knob and only that note of the melody goes sour or sweet, in every octave.",
        flow="IN → processor converter → nearest equal-tempered note → + bend of that note × AMOUNT → DAC A → OUT\n"
             "bend dials → switch bank → one shared converter pin → ±50 cents",
        decide="The note is chosen on the equal-tempered scale. The bend is added afterwards, so a bend never moves a border and never makes a MOVE.",
        path=("Choose on straight notes, play bent ones", "Bend dials share converter pins through TMUX6112 switches, one 16-bit DAC channel"),
        timing="A step at IN reaches OUT in 1.1…3.1 ms. A turned bend dial arrives within 5 ms and moves at most 1 cent per ms.",
        startup="All bend dials are read twice before the first note. The first note is set without a MOVE.",
        reset="The dials are the memory. After a restart the tuning is the same.",
        simultaneous="A new note and a new bend in the same millisecond are written as one DAC code.",
        clipping="The lowest note can go 50 cents under 0 V because OUT reaches −0.29 V. AMOUNT plus A-CV stops at 0 and 100 %.",
        inactive="With AMOUNT in its lowest 3 % the scale is exact equal temperament wherever the bend dials stand.",
        failure="A bank switch that sticks closed mixes two dials. The scan notices this because an idle pin must hold its last value.",
        recovery="A failed scan keeps the last good bends. A restart reads all dials again.",
        impedance="Up to 2.5 kΩ from a bend dial plus 0.4 kΩ in the switch feed a follower, so the click stays in the middle.",
    ),
    149: dict(
        idea="Five faders say how greedy each note is. The melody at IN stays the same, and the mix of notes changes like a balance of voices.",
        flow="IN → 16-bit converter → octave position → catch zone → DAC A → OUT\n"
             "ONE TWO THREE FIVE SEVEN → borders: each gap is divided in the ratio of its two faders\n"
             "new note → 2 ms wait → MOVE",
        decide="Between two neighbouring notes the border divides the gap in the ratio of their two faders. The gaps make up the octave, so the zones always add up to 12 semitones.",
        path=("Divide the octave by five weights", "ADS8866 for IN, processor converter for the faders, one or two DAC channels"),
        timing="A step at IN reaches OUT in 1.1…3.1 ms. A moved fader shifts the borders within 5 ms and can itself cause a new note.",
        startup="With all faders down OUT starts on ROOT in the lowest octave. MOVE stays low for the first note.",
        reset="Zones come from the faders, so a restart changes nothing.",
        simultaneous="All fader values of one 1 ms scan are used together. A note is never judged with half-old borders.",
        clipping="IN is read from 0 to 5 V. Above the last note and below the first one the end notes own the rest.",
        inactive="All five faders at 0 keep the last note, and IN has no effect. One raised fader plays octaves only.",
        failure="A fader wiper that opens reads near 0 and takes its note away. The neighbours close the gap.",
        recovery="A converter that does not answer three times in a row freezes the note until it answers again.",
        impedance="The faders are read at the lamp foot, which the lamp amplifier drives, so the converter pin does not load the track.",
    ),
    150: dict(
        idea="A quantizer that does not iron the player flat. The hand's vibrato rides on top of the corrected note.",
        flow="IN → 16-bit converter at 10 kHz → low-pass at SPLIT → slow part → nearest note\n"
             "IN − slow part = fast part → × KEEP → + note → DAC A → OUT\n"
             "fast part × 12 → DAC B → WARP",
        decide="Notes are chosen from the slow part only. A jump of more than 75 cents makes the slow part follow IN at once for 3 ms, so melody steps are not smeared.",
        path=("Separate slow melody from fast movement", "ADS8866 at 10 kHz, digital two-pole filter, two DAC channels written 10 000 times per second"),
        timing="A melody step above 75 cents sounds within 2.1 ms, MOVE comes 2 ms later. The fast part passes in 0.2 ms.",
        startup="The slow part starts at the first reading of IN, not at 0 V. So there is no sweep at power-up.",
        reset="Filter and note memory start again from the present voltage at IN.",
        simultaneous="A jump at IN always wins over the filter. A new ROOT is taken at the next decision, up to 1 ms later.",
        clipping="Vibrato over ±70 cents counts as melody. OUT ends at −0.29 V and +6.1 V, WARP at ±5 V.",
        inactive="With IN at rest WARP is 0 V and OUT is the plain note, whatever KEEP says.",
        failure="A stopped loop freezes OUT in the middle of a vibrato, up to 70 cents beside the note.",
        recovery="The watchdog restarts the loop after 20 ms and the note is right again 2 ms later.",
        impedance="100 kΩ after the input follower, so the ±12 V limit holds without a clamp at the converter.",
    ),
}

VERSIONS = {
    "P146-Core": dict(
        patch="Random voltage → IN, OUT → oscillator, MOVE → envelope. SCALE A on MINOR, SCALE B on MAJOR. Push BLEND up over a minute: ♭6, ♭7 and ♭3 leave one after the other, then 7, 6 and 3 come in.",
        delta="BLEND over all 56 ordered pairs of different scales needs two to ten steps. Every step takes out one note or puts in one note.",
        risk="Close scales make a dull fader: MINOR and DORIAN differ in two notes, so the whole travel holds two changes.",
        procedure="Set MINOR and MAJOR. Move BLEND up and down in 1 % steps with IN stepping through 0…5 V. Record OUT.",
        criterion="Bottom equals MINOR and top equals MAJOR at all 61 semitones. Between them each step changes one of the twelve notes. No chatter at rest."),
    "P146-A": dict(
        patch="Bar clock divided by two → SWAP. Bars change between A and B, and BLEND still sets how far apart they are.",
        delta="SWAP exchanges the two ends of BLEND. With BLEND in the middle the exchange still changes notes, because the order starts from the other side.",
        risk="A SWAP edge just before a melody step could make two triggers for one musical event.",
        procedure="Send the same clock to SWAP and to the sequencer behind IN. Shift one against the other from −5 to +5 ms.",
        criterion="Never more than two MOVE pulses, at least 5 ms apart. Exactly one when both edges fall within 1 ms."),
    "P146-B": dict(
        patch="DIFFER → a second envelope or an accent. It marks exactly the notes that give the mood away.",
        delta="DIFFER compares the two pure scales, not the mixture. It does not depend on BLEND.",
        risk="Two shadow decisions near a border can flicker although OUT stands still.",
        procedure="A MINOR, B MAJOR, IN rising by 1 mV per ms from 0 to 5 V and back. Compare DIFFER with the table of both scales.",
        criterion="High only where the two tables differ, at most one change per border and direction, never shorter than 2 ms."),
    "P147-Core": dict(
        patch="Keyboard pitch → HEAR, keyboard gate → MARK, slow LFO → IN. Play three keys: the LFO now walks on these three notes in all octaves.",
        delta="KEEP only hides older notes. Pull it back up and they sound again, up to twelve.",
        risk="A keyboard that raises its gate before its pitch would teach the previous key.",
        procedure="Delay the pitch against the gate from 0 to 3 ms with steps of one octave. Read COUNT and OUT after each key.",
        criterion="Right note for delays up to 1.5 ms. COUNT rises by 0.4 V ±20 mV per different note and stays for a repeated note."),
    "P147-A": dict(
        patch="FREEZE from a bar pulse: the scale is learned in bar one and stays for bars two to four while the same keyboard plays on.",
        delta="FREEZE blocks MARK only. CLEAR still works, so a frozen scale can be thrown away.",
        risk="FREEZE and MARK from the same clock decide by a race whether the note counts.",
        procedure="Raise FREEZE from 3 ms before to 3 ms after MARK in steps of 0.1 ms, 100 times each.",
        criterion="FREEZE high at the end of the 2 ms MARK window always blocks, low always stores. Uncertain zone under 0.3 ms."),
    "P147-B": dict(
        patch="FADE at noon, about 8 s. The melody keeps only what the hand has played lately, and thins out during a rest.",
        delta="Each note has its own age. The newest note never fades, so the module does not fall back to the direct path during a rest.",
        risk="A note that fades while it is sounding makes a step nobody played.",
        procedure="Mark C, E, G at one-second distance with 4 s life, hold IN on E, wait. Record OUT, MOVE and COUNT.",
        criterion="E leaves 4 s ±20 ms after its own MARK with one MOVE to the nearest remaining note. COUNT ends at 0.4 V."),
    "P148-Core": dict(
        patch="Sequence → IN, drone on the root beside it. Bend 3RD down by hand until the beats stop, about 14 cents. Fade the whole tuning in with AMOUNT.",
        delta="Five bends on 1, 2, 3, 5 and 6 of a major pentatonic scale. The smallest gap is 200 cents, so bent neighbours stay 100 cents apart or more.",
        risk="The click may not be the electrical middle of the track, which would detune a note that looks straight.",
        procedure="Put all five knobs in the click, AMOUNT at the top. Measure every note in five octaves against the same note with AMOUNT at 0.",
        criterion="Less than 0.2 cents difference in the click. Full turns give −50 and +50 cents ±2 cents."),
    "P148-A": dict(
        patch="Envelope → A-CV with AMOUNT at zero. Each note starts straight and leans into its bend.",
        delta="A-CV is added to the fader before the zero range. 5 V at A-CV with the fader down is the full bend.",
        risk="Noise at A-CV becomes pitch noise in proportion to the bends.",
        procedure="All bends fully up, AMOUNT half, 10 mV RMS noise on A-CV. Measure pitch noise at OUT.",
        criterion="Under 0.3 cents RMS after the 5 ms averaging. An open A-CV jack changes nothing."),
    "P148-B": dict(
        patch="SEVEN, 7TH down 30 cents, 4TH up 40 cents. The two extra notes lean towards their neighbours like in a sung scale.",
        delta="3RD and 4TH, and 7TH and 1ST, are only 100 cents apart. If two bends would bring them closer than 30 cents, both give way by the same amount.",
        risk="The give-way rule makes one dial move another note, which a player may not expect.",
        procedure="SEVEN, 3RD fully up, turn 4TH slowly from the click to fully down. Record both notes.",
        criterion="The gap falls to 30 cents and stops there. Order never changes and no note jumps by more than 1 cent per ms."),
    "P149-Core": dict(
        patch="Triangle LFO → IN, all faders at half: an even arpeggio. Raise FIVE and ONE: the figure rests on the open fifth and the rest become passing notes.",
        delta="Only the ratios count. All faders at 10 % divide the octave like all faders at 100 %, and fine balance is easier near the top.",
        risk="A very narrow zone could be too thin to hit or could chatter at both of its borders.",
        procedure="ONE at the top, TWO at 3 %, others down. Sweep IN by 0.1 mV steps through one octave in both directions.",
        criterion="TWO sounds in a zone of 35 cents ±3 cents and leaves once per direction. Zones add up to 1200 cents ±1 cent."),
    "P149-A": dict(
        patch="Slow envelope → PULL. The phrase breathes: at rest all notes speak, at the peak nearly everything falls home to the root.",
        delta="PULL adds to the weight of ONE. With ONE at zero PULL alone brings the root back.",
        risk="At full PULL the share of a neighbour at ONE shrinks from one half to one sixth and may be lost by accident.",
        procedure="All faders at the top, PULL 0, 1, 2.5 and 5 V. Count the notes of a slow ramp through five octaves.",
        criterion="Zone of ONE is 150, 193, 225 and 250 cents wide within 3 cents. All five notes still sound at 5 V."),
    "P149-B": dict(
        patch="NEAR → filter cutoff. The sound opens when the melody sits safely in a zone and closes when it is about to change.",
        delta="HYST moves only the way out of a zone. It never takes more than a quarter of the narrower share at that border.",
        risk="NEAR jumps when a border is crossed with HYST, because the distance is measured to the plain border.",
        procedure="HYST at 0, 20 and 40 cents. Sweep IN up and down through a border at 1 cent per ms. Record OUT and NEAR.",
        criterion="Up and down changes lie twice HYST apart within 2 cents. NEAR touches 0 V ±20 mV once per pass."),
    "P150-Core": dict(
        patch="Theremin, ribbon or voice pitch → IN, OUT → oscillator, WARP → filter. SPLIT at 2 Hz, KEEP at the top: in tune and still alive.",
        delta="WARP is taken before KEEP. With KEEP down the pitch is straight while the vibrato still moves the filter.",
        risk="A wide vibrato around a bad centre could reach the next note.",
        procedure="6 Hz sine of ±30 cents around centres from −40 to +40 cents beside a note, SPLIT at 0.5, 2 and 8 Hz, 60 s each.",
        criterion="No MOVE. At KEEP 0 OUT stays within ±0.5 cents, at KEEP 100 % it moves ±29…±36 cents."),
    "P150-A": dict(
        patch="Envelope → K-CV, KEEP at zero. Attacks are straight, held notes begin to sing.",
        delta="K-CV scales the fast part and never the note. Crossing zero cannot turn the vibrato upside down because KEEP stops at 0.",
        risk="A fast signal at K-CV multiplies the vibrato and makes new frequencies.",
        procedure="6 Hz vibrato of ±30 cents, 200 Hz sine of 5 V peak at K-CV. Look for side tones at OUT.",
        criterion="K-CV is smoothed with 20 ms, so side tones at 194 and 206 Hz stay below 1 cent."),
    "P150-B": dict(
        patch="Ribbon → IN with SLIDE: short steps snap to notes, a long glissando passes unbroken and lands on a note.",
        delta="A glide counts from 250 cents per second for 160 ms. It ends when the slope falls under 125 cents per second. Then one MOVE marks the landing.",
        risk="The first quarter second of every glide is still in steps, because nobody can know earlier that it will be long.",
        procedure="One octave in 1 s, in 6 s and as a jump, each up and down, in both switch positions, with and without 6 Hz vibrato.",
        criterion="SLIDE: the 1 s glide gives two MOVE pulses, the 6 s glide is stepped, vibrato alone never opens the glide."),
}
