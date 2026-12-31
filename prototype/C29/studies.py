"""What each version does, how it is played, and which test would reject it."""

NAMES = ["C", "CS", "D", "DS", "E", "F", "FS", "G", "GS", "A", "AS", "B"]
LABEL = {"CS": "C#", "DS": "D#", "FS": "F#", "GS": "G#", "AS": "A#"}
DOOR = ["ON", "OFF"]
STATES = {"MINOR": ["MINOR", "MAJOR"], "SKIP": ["ALL", "ODD"]}
ROOT = "12 zones, C to B clockwise"

ROLE = {
    "all": {
        "IN": ("Voltage that chooses the note", "−2…+6 V in use, reads −10…+10 V"),
        "OUT": ("The chosen note", "−2…+6 V, 1 V/oct, 0 V is C"),
        "MOVE": ("One pulse when OUT has reached another note", "0/5 V, 2 ms"),
        "ROOT": ("Name of the first note of the scale", ROOT),
        "MINOR": ("Natural minor or major", "Two scales"),
        "FINE": ("Shift OUT after the choice", "±50 cents"),
    },
    141: {
        **{n: (f"Door for {LABEL.get(n, n)} in every octave", "ON or OFF") for n in NAMES},
        "HOLD": ("Freeze the note while high", "0…5 V, on above about 1.8 V, off below about 1.5 V"),
        "ROOT": ("Transpose after the choice, in whole semitones", "±5 V, 1 V/oct"),
        "SHIFT": ("Transpose after the choice, in whole semitones", "−12…+12 semitones"),
    },
    142: {
        "SPARSE": ("Take notes away in a fixed order", "6 zones: 12, 7, 5, 3, 2 or 1 notes per octave, fewer upwards"),
        "S-CV": ("Added to SPARSE", "±5 V, 5 V is the whole fader"),
        "MINOR": ("Lower the third, sixth and seventh of the order", "Minor or major order"),
        "ERROR": ("OUT minus IN, FINE included", "±8 V, near ±0.5 V at most with one note per octave"),
    },
    143: {
        "LEAN": ("Move the decision line between two neighbours", "22…78 % of the way up, 50 % in the middle"),
        "L-CV": ("Added to LEAN", "±5 V, 5 V is the whole fader"),
        "HYST": ("Widen the band around the line", "8 cents to 16 % of the gap, each way"),
        "UP": ("One pulse for a step to a higher note", "0/5 V, 2 ms"),
        "DOWN": ("One pulse for a step to a lower note", "0/5 V, 2 ms"),
        "GLIDE": ("Time of every move, the same for all sizes", "0…800 ms"),
    },
    144: {
        "DWELL": ("Time that IN must stay near a new note", "0…500 ms, finer at the bottom"),
        "D-CV": ("Added to DWELL", "±5 V, 100 ms per volt"),
        "WIDTH": ("Size of the catch zone around a note", "15…100 % of the way to the next line"),
        "NEW": ("One pulse when a new note is accepted", "0/5 V, 2 ms"),
        "NOW": ("Accept the waiting note at once", "Rising edge, 0…5 V, on above about 1.8 V"),
        "WAIT": ("High while a note is waiting", "0/5 V level"),
    },
    145: {
        "DIV": ("Number of equal steps in the interval", "20 zones, 5…24 steps, more clockwise"),
        "D-CV": ("Added to DIV", "±5 V, one step per 0.25 V"),
        "STRETCH": ("Widen the repeating interval", "1.00…1.10 V, exactly 1.00 V in the lowest 3 %"),
        "SKIP": ("Use every step or only the odd ones", "All, or 1st, 3rd, 5th … from the start of each interval"),
        "INDEX": ("Step number inside the interval", "0.2 V per step, 0…4.6 V"),
    },
}

TIMING = ("IN is read every 125 µs and four readings are averaged. OUT moves within 0.7 ms. The trigger rises 1.5 ms "
          "later, stays high for 2 ms and low for at least 1 ms. Faster changes share the next pulse. "
          "Levers are read every 1 ms and count after two equal readings, faders and dials every 1 ms.")
START = ("The DAC starts at zero, so OUT rests near −2.5 V for up to 60 ms. Then OUT takes the nearest note. "
         "The first note gives no pulse.")
ON_TIE = " On an exact tie the held note stays. With nothing held the upper note wins."

# Per study: purpose of the decision block, what it does, start, simultaneous events, silence.
DECIDE = {
    141: ("Choose the nearest open door",
          "Twelve levers set a twelve bit mask in one register read. The nearest allowed note wins and leaves only "
          "8 cents past the middle.",
          "If all doors are closed at the start, OUT stays at −2.5 V until the first door opens.",
          "Doors that change in one reading act together and give at most one move. HOLD wins over every door.",
          "With all doors closed OUT keeps the last note and MOVE stays low."),
    142: ("Choose from a scale that gets thinner",
          "SPARSE picks one of six nested note sets. ROOT turns the set. The nearest note of the set wins and leaves "
          "8 cents past the middle.",
          "The first set is the one that the fader shows.",
          "SPARSE, ROOT and MINOR of one reading are combined first, then one decision follows.",
          "At the top only the root is left, so OUT moves in octaves."),
    143: ("Decide early or late between two neighbours",
          "The line between two notes sits where LEAN puts it. The note goes up above line plus band and down below "
          "line minus band, so each place has one or two valid notes and never none.",
          "The first note is chosen at the bare line, without the band.",
          "LEAN, HYST, ROOT and the scale of one reading are combined first. A step up and a step down can never "
          "come in one reading.",
          "A resting IN gives no pulses, also at both ends of LEAN."),
    144: ("Wait until the input means it",
          "The nearest other note becomes a candidate. A clock runs while IN stays in the catch zone around it and "
          "starts again when IN leaves. At DWELL the candidate becomes the note.",
          "The first note is taken without waiting.",
          "A new candidate restarts the clock. A scale change that removes the held note wins over waiting.",
          "An input that rests between two catch zones keeps the old note for ever."),
    145: ("Choose the nearest tile",
          "The interval of 1.00 to 1.10 V is cut into DIV equal tiles from 0 V in both directions. The nearest tile "
          "wins and leaves 8 cents past the middle.",
          "The first tile is the nearest one in the grid that the front shows.",
          "DIV, D-CV, STRETCH and FINE of one reading are combined first, then one decision follows.",
          "A resting IN keeps its tile. FINE and STRETCH retune it without a pulse."),
}

# key: patch, what this version adds, risk, procedure, criterion
CASES = {
    "P141-Core": (
        "Slow triangle LFO, 0…4 V, to IN. OUT to an oscillator, MOVE to an envelope. Start with C, G and A open. Open "
        "D# on a downbeat and hear the line change colour while the LFO keeps its path.",
        "One lever per note is the whole instrument.",
        "A lever that bounces for longer than two readings makes a wrong note.",
        "Rest IN at 0.50 V with F and G open. Close the sounding door 200 times. Then close all doors and sweep IN.",
        "One move for every closing, no other note between, and no pulse with all doors closed."),
    "P141-A": (
        "As Core, with a clocked gate to HOLD. The LFO runs on under a held note, and the doors for the next bar can be "
        "set in silence before the gate falls.",
        "HOLD keeps the note while the hands prepare the next chord.",
        "A door that changes at the same moment as HOLD could slip through.",
        "Close the sounding door 0 to 500 µs before and after the rise of HOLD, in 25 µs steps. Release HOLD.",
        "The note stays for the whole high time. The release gives one pulse if the note changes and none if not."),
    "P141-B": (
        "As Core, with a bass sequence of whole semitones to ROOT. The door pattern moves with the bass. Turn SHIFT "
        "past the click for a higher answer.",
        "ROOT and SHIFT move the chosen note, so the doors name the notes before transposing.",
        "ROOT comes through the slow converter. An error above 35 cents would pick the wrong semitone.",
        "Step ROOT through −5…+5 V in semitones, 20 and 45 °C, all other inputs still. Compare OUT with the table.",
        "Every step moves OUT by exactly one semitone. The reading stays within 25 cents of the true value."),

    "P142-Core": (
        "Random voltage, 0…3 V, to IN, clocked by the song. Play the drop with SPARSE at the top, so only roots are "
        "left. Pull it down over eight bars and let fifth, triad, pentatonic, scale and semitones come back.",
        "One fader goes from all twelve notes to one.",
        "A noisy fader on a zone border could add and remove notes again and again.",
        "Rest SPARSE on each of the five borders and record 60 s. Then move it through all zones both ways.",
        "No step without a movement of 15 % of a zone. Each upward step only removes notes."),
    "P142-A": (
        "As Core with a slow envelope to S-CV, so the scale thins out with each phrase. MINOR in the breakdown, MAJOR "
        "in the last chorus.",
        "MINOR lowers the third, sixth and seventh inside the same order of six sets.",
        "The five note minor set must stay inside the seven note minor set, or thinning would add a note.",
        "List all twelve sets for all roots with the offline test, then play each set with a slow ramp.",
        "Every set is inside the set before it, for both states and all twelve roots."),
    "P142-B": (
        "As Core with ERROR into the pitch of a second, slightly lower oscillator or into a filter. The thinner the "
        "scale, the larger ERROR gets. FINE tunes OUT to a sample or an old synth.",
        "ERROR gives what the quantizer took away, FINE moves OUT by cents.",
        "ERROR is a difference of two large voltages. Unequal resistors would add part of the pitch itself.",
        "Put the same voltage on IN and OUT, 0…6 V, by calibration mode. Read ERROR at 20 and 45 °C.",
        "ERROR stays within ±15 mV of zero over the whole range. It is a control voltage, not a second tuned pitch."),

    "P143-Core": (
        "Triangle LFO to IN, UP to a bright voice, DOWN to a dark one. LEAN at the bottom makes rising notes come early "
        "and falling notes late. At the top it is the other way round. The rhythm swings and the notes stay the same.",
        "LEAN moves the line, HYST widens the band around it.",
        "At one end of LEAN with full HYST the band could reach the note itself, and the note would never come back.",
        "LEAN at both ends, HYST at maximum. Rest IN exactly on every note, coming from above and from below.",
        "The resting note always sounds. The smallest distance from band to note is 6 cents, the input error 4."),
    "P143-A": (
        "As Core with a second, slower LFO to L-CV. The swing of the line now breathes over eight bars.",
        "L-CV adds to LEAN and stops at both ends.",
        "A fast L-CV moves the line through a resting input and could make a trill.",
        "Rest IN between two notes. Send a 5 Hz triangle of 10 V to L-CV.",
        "At most one step up and one step down per cycle, and none when IN lies outside 22…78 % plus band."),
    "P143-B": (
        "As Core with GLIDE near 60 ms on a bass line. Each step slides and lands on the beat. UP and DOWN still mark "
        "the moment of the decision.",
        "GLIDE moves OUT in a straight line. Small and large steps take the same time.",
        "A new step inside a glide could leave a wrong end voltage.",
        "Send a new note every 40 ms with GLIDE at 100 ms, then rest. Read the end voltage.",
        "OUT ends on the exact code of the note. UP and DOWN come before the end of the glide by design."),

    "P144-Core": (
        "Joystick, touch strip or slow random to IN, OUT to a lead voice, NEW to its envelope. Glide freely over the "
        "strip. Only the place where the hand rests becomes a note.",
        "DWELL sets the patience, WIDTH the aim that is needed.",
        "A small WIDTH and a long DWELL can refuse every note of a nervous source.",
        "Glide through five notes in 400 ms with DWELL at 150 ms and rest on the fifth. Then set DWELL to 0.",
        "Only the fifth note sounds. With DWELL at 0 the note list equals that of a plain quantizer."),
    "P144-A": (
        "As Core with the downbeat of the clock to NOW and WAIT to a lamp or a noise burst. The note waits for the hand "
        "or for the bar, whichever comes first.",
        "NOW ends the waiting, WAIT shows it.",
        "NOW in the same reading as the end of DWELL could give two pulses.",
        "Sweep NOW from 1 ms before to 1 ms after the end of DWELL in 25 µs steps.",
        "Exactly one pulse on NEW and one fall of WAIT for every note."),
    "P144-B": (
        "As Core with an envelope follower or a pedal to D-CV. Loud playing makes the module patient, soft playing lets "
        "every note through.",
        "D-CV adds up to 500 ms and can also shorten DWELL to zero.",
        "A DWELL that shrinks below the time already waited must accept at once and only once.",
        "Hold a candidate for 200 ms with DWELL at 400 ms, then drop D-CV by 3 V.",
        "The note is accepted in the next reading, with one pulse."),

    "P145-Core": (
        "Slow ramp or arpeggio to IN, OUT to a pure waveform. Start with DIV at 12, turn to 7 or 19, then lift STRETCH "
        "until the octaves beat.",
        "DIV cuts the interval, STRETCH pulls it wider, FINE tunes the result.",
        "Moving DIV gives every step a new meaning. Remembering the old step number would jump by octaves.",
        "Rest IN at 4.00 V and turn DIV through all twenty zones both ways. Then lift STRETCH slowly.",
        "Each zone gives the tile nearest to 4.00 V. STRETCH slides the tile without a pulse until another is nearer."),
    "P145-A": (
        "As Core with DIV at 24 and SKIP at ODD, then DIV at 14. ODD drops every other tile, so two moods sit on one "
        "lever.",
        "SKIP keeps steps 1, 3, 5 … of each interval.",
        "With an odd DIV the last and the first step of an interval are both odd, so two neighbours stay.",
        "Sweep IN over two octaves with DIV at 7 and SKIP at ODD, and list the notes.",
        "Steps 1, 3, 5 and 7, then step 1 of the next interval. The missing gap is documented, not hidden."),
    "P145-B": (
        "As Core with INDEX to a wavetable position or to a second voice. The same colour returns with the same step in "
        "every octave, also when DIV is 5 or 19.",
        "INDEX gives the step number at 0.2 V per step.",
        "INDEX hangs on the 3.2 V supply. An error of half a step would name the wrong tile.",
        "Play all 24 steps at 20 and 45 °C and read INDEX when MOVE rises.",
        "Within ±60 mV of 0.2 V × step at every step. Half a step is 100 mV."),
}

FAILURE = {
    141: "A lever with bad contact counts as ON, so its note joins the scale until the lever is cleaned or replaced.",
    142: "A broken fader track reads as the bottom and gives all twelve notes.",
    143: "A broken LEAN track reads as the bottom, so notes come early.",
    144: "A broken DWELL track reads as zero, and the module works as a plain quantizer.",
    145: "A broken STRETCH track reads as zero and gives pure octaves.",
}
