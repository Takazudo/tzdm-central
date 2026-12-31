"""What each instrument does, version by version, with the test that could reject it."""

# patch, what the processor does in this version, risk, procedure, criterion
CASES = {
"P156-Core": (
    "Patch a slow triangle LFO to IN and HIT to an envelope. Raise SPAN until one swing covers two octaves, then lower SPEED until the runs start to lag behind the LFO.",
    "Track the note under IN, keep every turning point, visit all scale notes between them at SPEED.",
    "Catching up note by note may sound late instead of melodic when IN is faster than SPEED.",
    "Send 0→3 V in 1 ms at SPEED 5 notes/s, go back to 0 V after 0.5 s, count notes and turns. Repeat with 5 V. Then play a 0.3 Hz triangle by ear.",
    "3 V: 21 notes up and 21 down in C major, none left out, one TURN. 5 V overfills the queue, so OUT turns round where it is. Reject the idea if players cannot tell which LFO slope they hear at 10 notes/s."),
"P156-A": (
    "Feed the drum machine's sixteenth clock to CLK and an envelope to IN. The attack becomes a climb that is locked to the beat.",
    "As Core, but one waiting note leaves per CLK rise while CLK has a cable. SPEED is ignored then.",
    "A clock slower than the melody fills the queue and detours disappear.",
    "Clock at 4 Hz, IN a 2 Hz triangle over three octaves for 20 s. Log the notes and the length of the queue.",
    "Never more than 64 waiting notes. After an overfill one straight run of at most 49 notes leads to IN. No note without a clock."),
"P156-B": (
    "Patch HIT to a gate-sensitive envelope and IDLE to a second voice. GAP turns the run from legato into separate drops, IDLE lets the other voice answer when the run has landed.",
    "HIT becomes a gate for the whole slot. GAP appends silence to every note, IDLE rises after the last one.",
    "GAP slows the run, so the ear may read it as a second SPEED control.",
    "At SPEED 8 notes/s compare GAP 0, 125 and 500 ms for the same IN jump of one octave.",
    "Slots of 125, 250 and 625 ms, gate high 123 ms, 125 ms and 125 ms ±1 ms. IDLE is low from the first note to the end of the last gap."),
"P157-Core": (
    "Clock it with eighths and patch OUT to a voice. LEAP low and HOME high gives a tune around the root, LEAP high and HOME low roams four octaves. Pulse RESET once per bar.",
    "Draw a step of 1…LEAP degrees, prefer the side of the root by HOME, mirror at two octaves.",
    "HOME may only slow the walk without an audible centre.",
    "Record 8000 clocks at LEAP 3 with HOME at 0, half and full. Count the roots.",
    "Root share 3.6%, 16% and 42% within ±2 points, no note beyond ±14 degrees, no scale-foreign voltage."),
"P157-A": (
    "Patch a stepped or drawn voltage to SOURCE. 0 V jumps down by LEAP, 5 V jumps up by LEAP, 2.5 V is the border between one down and one up.",
    "SOURCE divided by 5 V takes the place of the random number, one reading per clock.",
    "A repeating SOURCE pattern whose steps do not sum to zero drifts to one end.",
    "Loop 0, 5, 1, 4 V for 200 clocks at HOME 0 and full. Pull the cable while the clock runs.",
    "Same start, same SOURCE, same tune twice. Mirroring keeps the walk in ±14 degrees. Random steps return at the next clock after the plug leaves."),
"P157-B": (
    "Set REPEAT near one third and patch SAME to an accent or a hi-hat. The walk now hesitates, and every hesitation is marked.",
    "Before the step, stay with the chance of REPEAT. SAME marks every clock that kept the note.",
    "Repeats could sound like a stuck module instead of phrasing.",
    "8000 clocks at REPEAT 0, half and full, LEAP 4, HOME half. Count SAME and HIT.",
    "HIT on every clock. SAME share 0, 50 ±2% and 100%. At REPEAT full a RESET still moves to the root."),
"P158-Core": (
    "Hold WRITE high for one bar while a keyboard feeds IN, let go, and the bar loops. Then play MOVE like a chord lever over a bass line.",
    "Store the scale degree under IN per clocked slot, read slots back with MOVE added, look the note up in the key of the moment.",
    "Stored degrees sound right only if the player set the key before stamping.",
    "Stamp C D E G in C major, then select A minor with MOVE 0, then MOVE 2 in C major.",
    "A B C E after the key change, E F G B with MOVE 2. No slot is rewritten by a key change."),
"P158-A": (
    "Flip REV in the middle of a stamped bar. The phrase turns round on the next clock and walks back through the notes just heard.",
    "As Core with a reading direction. The first slot of a backward loop is slot LENGTH.",
    "Reversal may lose the bar line if RESET lands on the wrong end.",
    "LENGTH 5, stamp five different notes, reverse after slot 3, then RESET in both directions.",
    "Slots 1 2 3 2 1 5 4 3. RESET plays slot 1 forward and slot 5 backward."),
"P158-B": (
    "Patch a slow sequencer to M-CV so the same phrase walks through the chords. WRAP clocks that sequencer once per loop.",
    "M-CV moves MOVE by up to seven degrees each way. WRAP marks the first slot.",
    "WRAP into the sequencer and back into M-CV arrives after the first note is chosen.",
    "Connect WRAP to the clock of a source that changes M-CV by 1 V. Compare the first and second slot after the wrap.",
    "The new MOVE is heard from the second slot on, never as a pitch jump during HIT. −5, 0 and +5 V give −7, 0 and +7 degrees."),
"P159-Core": (
    "Feed a slow melody to IN and its gate to TRIG. TURNS 1 is a mordent, TURNS 6 with high RATE a trill, TURNS 0 leaves the melody plain.",
    "On a trigger play the main note, then TURNS pairs of neighbour and main note at RATE.",
    "The neighbour can mask which note is the melody.",
    "TURNS 0, 1, 3 and 8 on a four-note tune at RATE 12. Trigger again in the middle of an eight-turn ornament.",
    "1, 3, 7 and 17 HITs, the last note is always the main note. A new trigger cuts the old ornament and starts with its own main note."),
"P159-A": (
    "Patch an envelope to R-CV that starts with the note. The trill rushes in and relaxes while the envelope falls.",
    "R-CV bends the time to the next note, so an ornament changes speed while it runs.",
    "Reading the speed only at the start of a note makes a slow trill late to react.",
    "RATE 3 notes/s, step R-CV from −5 to +5 V in the middle of a long note.",
    "The waiting time shrinks at once to the new value. Never more than 95 notes/s, HIT low for at least 1 ms between notes."),
"P159-B": (
    "Raise SWELL and patch END to a drum. The trill gathers speed and the drum falls exactly on the resolution.",
    "Shorten each gap evenly in ratio towards a quarter, mark the last note.",
    "Acceleration also shortens the whole ornament, so END may come before the next beat.",
    "TURNS 4, RATE 8, SWELL 0, half and full. Compare END with the computed total.",
    "1000, 725 and 553 ms from first HIT to END, ±1 ms. END falls together with the first HIT at TURNS 0."),
"P160-Core": (
    "Play single notes into IN and TRIG with STEP at +2. Each note climbs away in thirds. Back at the middle click it is a plain echo of the same pitch.",
    "Play the note, then REPEAT copies, each STEP degrees further, DELAY apart, folded back at both ends.",
    "One voice means that a new note silences the old tail, which may feel like a fault.",
    "REPEAT 8, STEP +4, DELAY 250 ms, IN 4 V. Trigger a second note after the third repeat.",
    "Repeats rise by fifths and turn back before 7 V. The new note plays at once and no repeat of the old one follows."),
"P160-A": (
    "Patch the sequencer clock to CLK. DELAY now clicks through dotted and triplet times, and the tail stays on the grid when the tempo moves.",
    "Measure the time between CLK rises, multiply by the ratio that DELAY points at.",
    "A swung clock has two different periods and pulls the repeats about.",
    "120 BPM quarters, all eight ratios. Then a clock with 60/40 swing. Then stop the clock.",
    "Repeats at 125…1000 ms ±1 ms on the straight clock. With swing each repeat is as uneven as the clock. The last period stays after a stop."),
"P160-B": (
    "Patch KILL to a break button and LAST to a crash. The tail stops on demand, or ends in the crash by itself.",
    "KILL cancels waiting repeats and suppresses new ones while high. LAST marks the final repeat.",
    "KILL and a due repeat in the same millisecond could leave a cut-off HIT.",
    "Sweep the KILL rise across the moment of a repeat in 0.25 ms steps. Hold KILL while playing notes.",
    "Either a full repeat or none, HIT never shorter than 1 ms. Dry notes still play while KILL is high. No LAST after a kill."),
}

CLOCKED = ("CLK rise, 1 ms to collect other events, OUT, 1.5 ms to settle, HIT. 2.5…3 ms in total, equal for every clock. "
           "Pulses ≥0.5 ms, up to 100 clocks/s. ")
ASKED = ("TRIG rise, 1 ms wait, 0.4 ms average of IN, OUT, 1.5 ms to settle, HIT. 3…3.5 ms in total. "
         "Without a cable a new note must hold for 1 ms. ")

STATES = {
"P156": dict(
    timing="OUT moves 1.5 ms before each HIT. HIT lasts 5 ms, cut so that 1 ms of silence precedes the next. SPEED and SPAN are read on every note.",
    startup="OUT rests near −2.5 V during reset, then goes to the note under IN without a HIT. The first HIT is the first note after that.",
    reset="Loss of power forgets the queue. There is nothing to store.",
    simultaneous="A move of IN and a due note in the same 250 µs: IN is read first, then the note leaves.",
    clipping="IN is clamped at the rails and read within ±5 V. After SPAN the range is −2…+5 V, beyond that the end note holds.",
    inactive="Steady IN gives a steady OUT and no HIT. Noise below 10 mV past a border changes nothing.",
    recovery="After an overfill the detours are gone and one straight run follows."),
"P157": dict(
    timing=CLOCKED+"OUT holds between clocks.",
    startup="OUT rests near −2.5 V during reset, then at the root without a HIT. RESET counts as armed, so clock 1 plays the root.",
    reset="RESET alone is silent. It arms the root for the next clock, or for a clock up to 1 ms earlier.",
    simultaneous="RESET with CLK plays the root on that clock. RESET twice is the same as once.",
    clipping="Steps past ±14 degrees are mirrored, so the walk turns instead of sticking to the end.",
    inactive="No clock, no change. LEAP at 0 repeats the present note on every clock.",
    recovery="RESET always leads back to the root in one clock."),
"P158": dict(
    timing=CLOCKED+"IN is averaged for 0.4 ms at the end of the collecting time.",
    startup="OUT rests near −2.5 V during reset, then at the root without a HIT. All slots are empty. The phrase is lost at power-off.",
    reset="RESET alone is silent. It arms the first slot for the next clock, or for a clock up to 1 ms earlier. Stored notes stay.",
    simultaneous="RESET with CLK plays the first slot. WRITE is read after the collecting time, so a WRITE that rises with CLK counts.",
    clipping="IN is read within 0…5 V. MOVE and M-CV are summed before the lookup.",
    inactive="An empty slot is a rest: OUT holds and HIT stays low. No clock, no change.",
    recovery="LENGTH shortened below the present slot: the next clock starts the loop again. Slots beyond LENGTH keep their notes."),
"P159": dict(
    timing=ASKED+"HIT lasts 5 ms, cut so that 1 ms of silence precedes the next.",
    startup="OUT rests near −2.5 V during reset, then at the note under IN without a HIT.",
    reset="Loss of power ends the ornament. Nothing is stored.",
    simultaneous="A trigger beats a due ornament note. Triggers within 1 ms of each other count once.",
    clipping="IN is read within 0…5 V. The neighbour may lie one step outside that range.",
    inactive="After the last note OUT stays on the main note. No trigger, no change.",
    recovery="A new trigger always restarts cleanly, there is no queue of ornaments."),
"P160": dict(
    timing=ASKED+"DELAY and REPEAT are read again before every repeat.",
    startup="OUT rests near −2.5 V during reset, then at the note under IN without a HIT.",
    reset="Loss of power ends the tail. Nothing is stored.",
    simultaneous="TRIG beats a repeat that is due in the same millisecond. The repeat is dropped, not delayed.",
    clipping="The tail folds at −2 and +7 V: it turns back by the steps that would pass the end.",
    inactive="After the tail OUT stays on the last repeat. No trigger, no change.",
    recovery="A new note always replaces the tail. DELAY turned shorter than the time already passed plays the next repeat at once."),
}

EXTRA = {
"P156-A": dict(simultaneous=" CLK with an empty queue does nothing.", timing=" CLK rise to OUT ≤0.5 ms. Rises less than 5 ms after the last are ignored.",
               inactive=" A cable at 0 V keeps the notes waiting, an empty jack returns to SPEED."),
"P156-B": dict(timing=" HIT is a gate for the slot of SPEED. GAP follows, at least 2 ms low.", inactive=" IDLE is high."),
"P157-A": dict(inactive=" A SOURCE cable at 0 V walks down, an empty jack is random.", clipping=" SOURCE beyond 0…5 V counts as its end."),
"P157-B": dict(simultaneous=" RESET beats REPEAT.", inactive=" SAME also marks LEAP 0."),
"P158-A": dict(simultaneous=" REV is read with CLK.", reset=" Backward the first slot is LENGTH."),
"P158-B": dict(clipping=" M-CV beyond ±5 V counts as its end.", inactive=" WRAP still marks an empty first slot."),
"P159-A": dict(clipping=" Speed stays within 1…95 notes/s."),
"P159-B": dict(inactive=" With TURNS 0 END comes with HIT."),
"P160-A": dict(timing=" Repeats are 10 ms…8 s apart with a clock.", inactive=" Before two CLK rises DELAY runs free. A stopped clock keeps its last period."),
"P160-B": dict(simultaneous=" KILL with TRIG plays the dry note only.", inactive=" With REPEAT 0 there is no LAST."),
}

TIME = {
"P156": ("one path rebuild over ≤64 + 49 notes", 4500, 420), "P157": ("one step and one true random word", 900, 120),
"P158": ("one lookup and one slot", 700, 140), "P159": ("one lookup and one interval", 900, 130),
"P160": ("one fold and one lookup", 900, 140),
}

FAILURE = ("Without 3V2 the reference and DACA fall to 0 V, so OUT goes to about 0 V and the triggers stay low. "
           "Without the negative rail OUT cannot reach low notes, so the rail needs its own check.")


def flow(key):
    s, v = key.split("-")
    path = {
        "P156": "IN ±5 V → SPAN fader → buffer → converter → note under IN → turning points → next scale note\n"
                + ("CLK rise, or SPEED without a cable" if v == "A" else "SPEED") + " → take one waiting note",
        "P157": "CLK → 1 ms window ← RESET\n" + ("SOURCE ÷ 5 V, or random without a cable" if v == "A" else "random")
                + " → side by HOME → length by LEAP → mirror at ±14 → degree",
        "P158": "CLK → 1 ms window ← RESET, WRITE → slot 1…LENGTH" + (" ← REV" if v == "A" else "")
                + "\nIN → nearest degree → slot → + MOVE" + (" + M-CV" if v == "B" else ""),
        "P159": "TRIG, or a new note without a cable → IN → main degree\nmain → (neighbour by ABOVE → main) × TURNS, spaced by RATE"
                + (" × 2^(R-CV / 3 V)" if v == "A" else ", closing up with SWELL" if v == "B" else ""),
        "P160": "TRIG, or a new note without a cable → IN → degree d\nd → d + STEP → d + 2 STEP … × REPEAT → fold at −2 and +7 V\nspaced by DELAY"
                + (", or CLK period × ratio by DELAY" if v == "A" else "")+(" ← KILL" if v == "B" else ""),
    }[s]
    marks = {"P156-Core": "HIT, TURN", "P156-A": "HIT, TURN", "P156-B": "HIT gate, TURN, IDLE", "P157-B": "HIT, SAME",
             "P158-B": "HIT, WRAP", "P159-B": "HIT, END", "P160-B": "HIT, LAST"}.get(key, "HIT")
    return path+"\ndegree → ROOT, MINOR → note → 16 bit DAC → × 4 − 2.5 V → OUT\nOUT + 1.5 ms → "+marks
