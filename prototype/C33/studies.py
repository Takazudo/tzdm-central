"""What each version does, how it is patched, how it can fail and which numbers decide it."""

# Upper position first. It opens the contact and is the one that the name of the switch says.
CONTACTS = {"DROP": ["DROP", "KEEP"], "LATE": ["LATE", "DROP"], "OVER": ["ADD", "PLAY"],
            "TRIP": ["TRIPLE", "EVEN"], "TIE": ["TIE", "CUT"]}

TITLE = {
    161: ("Grid Pull", "Hold a gate until the chosen share of its way to the next line has passed, then play it at full length."),
    162: ("Swung Catch", "Collect hits between two lines of a swung grid and fire one trigger on the later line."),
    163: ("Tight Loop", "Record hits at their true position, then replay each one moved toward its nearest line."),
    164: ("Ratio Lock", "Run a free beat, and hold it at a simple ratio of the clock while its speed is close enough."),
    165: ("Length Ruler", "Pass the start of a gate untouched and move only its end to a whole number of clocks."),
}

RISE = "0…5 V, high for ≥1 ms"
GATE = "0/5 V"
CONTROLS = {
    161: {
        "iGATE": ("Start and length of a note", RISE, "patch"),
        "iCLK": ("Set the tempo with one rise per beat", RISE + ", every 20 ms…4 s", "patch"),
        "iRESET": ("Forget what waits and call the next clock line 0", RISE, "patch"),
        "sPULL": ("Apply this share of the wait to the next line", "0…100 %", "live"),
        "kDIV": ("Choose how many lines fall in one clock", "6 zones: 1/4, 1/2, 1, 2, 3, 4", "secondary"),
        "oOUT": ("Play the moved gate at its original length", GATE, "patch"),
        "oWAIT": ("Show that a gate is waiting", GATE, "patch"),
        "tDROP": ("Ignore a second gate, or queue it for the following line", "DROP or KEEP", "setup"),
        "iPITCH": ("Pitch of the note, read 1 ms after its gate rises", "−2…+7 V, 1 V per octave", "patch"),
        "oHELD": ("Pitch of the note now on OUT", "−2…+7 V, 1 V per octave", "patch"),
    },
    162: {
        "iHIT": ("Ask for a trigger on the next line", RISE, "patch"),
        "iCLK": ("Set the tempo with one rise per beat", RISE + ", every 20 ms…4 s", "patch"),
        "iRESET": ("Drop a waiting hit and call the next clock line 0", RISE, "patch"),
        "sSWING": ("Move every second line later", "50…75 % of a pair", "live"),
        "kDIV": ("Choose how many lines fall in one clock", "4 zones: 1, 2, 4, 8", "secondary"),
        "kWIDTH": ("Set how long OUT stays high", "1…250 ms, ends 2 ms before the next line", "secondary"),
        "oOUT": ("Fire once for all hits that waited for this line", GATE, "patch"),
        "oGRID": ("Tick on every swung line", GATE + ", 5 ms or half a gap", "patch"),
        "iS-CV": ("Add to SWING", "−5…+5 V moves it by −25…+25 points", "patch"),
        "tLATE": ("Send a late hit to the next line, or drop it", "LATE or DROP", "setup"),
        "oMISS": ("Fire when a late hit is dropped", GATE + ", 5 ms", "patch"),
    },
    163: {
        "iHIT": ("Play and record until the loop has its length", RISE, "patch"),
        "iCLK": ("Count sixteenths, 16 to a bar", RISE + ", every 20 ms…4 s", "patch"),
        "iRESET": ("Restart the loop at its first line, keep the hits", RISE, "patch"),
        "iCLEAR": ("Empty the loop. The next hit opens a new recording", RISE, "patch"),
        "sTIGHT": ("Move playback from the recorded place to the nearest line", "0…100 %", "live"),
        "kBARS": ("Choose the loop length for the next pass", "4 zones: 1, 2, 3, 4 bars", "secondary"),
        "oPLAY": ("Fire for live hits and for recorded hits", GATE + ", 10 ms", "patch"),
        "oDOWN": ("Fire on the first line of the loop", GATE + ", 10 ms", "patch"),
        "tOVER": ("Add hits after recording, or ignore them", "ADD or PLAY", "setup"),
        "sTHIN": ("Silence hits, the weakest places first", "0…100 %, one hit always stays", "live"),
        "oLOST": ("Fire where a silenced hit would have played", GATE + ", 5 ms", "patch"),
    },
    164: {
        "iCLK": ("Give the tempo that the beat may lock to", RISE + ", every 20 ms…4 s", "patch"),
        "iRESET": ("Stop at phase 0 and start with the next clock", RISE, "patch"),
        "sRATE": ("Set the free speed of the beat", "0.2…12.8 Hz, 6 octaves", "live"),
        "kCATCH": ("Set how far from a ratio the beat still locks", "0…0.19 octave to either side", "live"),
        "oBEAT": ("Fire once per turn of the phase", GATE + ", 5 ms", "patch"),
        "oRAMP": ("Give the phase as a rising voltage", "0…5 V", "patch"),
        "oTRUE": ("Stay high while locked and in phase", GATE, "patch"),
        "iR-CV": ("Add to RATE before the catch zones", "−5…+5 V, 1 octave per volt", "patch"),
        "tTRIP": ("Offer triplet ratios or even ratios", "TRIPLE or EVEN", "live"),
        "oRATIO": ("Give the running ratio as a pitch", "0…4 V, 2 V at 1/1, 1 V per octave", "patch"),
    },
    165: {
        "iGATE": ("Start and length of a note", RISE, "patch"),
        "iCLK": ("Give the length unit", RISE + ", every 20 ms…4 s", "patch"),
        "sROUND": ("Move the end from the played length to the next whole clock", "0…100 %", "live"),
        "kMIN": ("Hold every note at least this long", "6 zones: 0, 1, 2, 3, 4, 8 clocks", "secondary"),
        "kMAX": ("End every note at this length", "6 zones: 1, 2, 3, 4, 8 clocks, OFF", "secondary"),
        "oOUT": ("Play the note with its new length", GATE, "patch"),
        "oEXTRA": ("Show the time that was added after the key", GATE, "patch"),
        "tTIE": ("Join or break when a new gate meets added time", "TIE or CUT", "live"),
        "iR-CV": ("Add to ROUND", "−5…+5 V moves it by −100…+100 points", "patch"),
        "oSHORT": ("Fire when MAX ends a note that is still held", GATE + ", 5 ms", "patch"),
    },
}

# patch, what this version adds to the rule, risk, procedure, criterion, rejected alternative
CASES = {
"P161-Core": (
    "Play a finger drum into GATE and take CLK from the sequencer that drives the bass. Send OUT to the snare. "
    "Start with PULL at the top so every hit waits for the grid, then lower it until the player is back but the mistakes are not.",
    "One queue of four gates serves OUT. PULL is read all the time, so pulling the fader down releases a waiting gate at once.",
    "Between two clocks the lines are predicted from the last period. When the tempo falls, lines inside the clock come too early and PULL 100 % is audibly off the beat.",
    "Clock 500 ms, then one step to 550 ms. DIV 4, PULL 100 %. Send a gate 10 ms after each clock and one 10 ms before each quarter line, 200 times, and log OUT against the true quarter lines.",
    "Lines on a clock edge within 0.4 ms. Lines between edges off by no more than 37.6 ms in the one clock after the step and 0.4 ms from the next clock on. Gate length unchanged within 0.2 ms.",
    "Restarting a one-shot for the time to the next line cannot keep the length of a gate that ends while it waits, and it loses the first of two gates."),
"P161-A": (
    "Send a busy random gate source to GATE and a slow clock to CLK, DIV at 1/2. In DROP the snare gets one hit per line. "
    "Flip to KEEP before a fill: up to four gates are saved and come out one line after another.",
    "DROP makes WAIT a door: while one gate waits, every other gate is refused.",
    "In KEEP the queue can hold notes from long ago. At DIV 1/4 a stored gate can sound sixteen clocks after it was played and the player hears a mistake, not an echo.",
    "Send eight gates 50 ms apart inside one line at DIV 1/4 and 1, in both positions, and flip the switch while three gates wait.",
    "KEEP gives four gates on four lines with their own lengths, DROP gives one. Flipping to DROP keeps the three that already wait. No gate shorter than it was played.",
    "Clearing the queue when the switch goes to DROP would take away a promised note while WAIT is still lit. The switch only refuses new gates."),
"P161-B": (
    "Take GATE and PITCH from a sequencer that changes its notes off the beat. HELD goes to the oscillator, OUT to the envelope. "
    "The melody keeps its notes although each one now starts on the line.",
    "PITCH is read once per note, kept as a number and written to HELD 1 ms before OUT rises.",
    "The copy must be as good as the cable. If the shared measuring path does not settle before each reading, HELD is wrong by more than 3 cents and every note sounds detuned.",
    "Step PITCH −2, 0, +3, +7 V from a 100 Ω source, one gate per step, and hold the last note for 60 s. Read HELD with a 6½-digit meter at the jack, with 100 kΩ load, cold and after 30 minutes.",
    "HELD within 2.5 mV of PITCH at every step and after 60 s, settled within 0.5 mV before OUT reaches 2 V. No reading depends on the step before it.",
    "An analog sample and hold with 95 nF and 1 nA of leakage sags 10.5 mV per second, 12.6 cents, and a waiting gate can hold for 16 clocks."),
"P162-Core": (
    "Send a random trigger to HIT and the drum clock to CLK. OUT plays the hat and GRID the ride. "
    "Raise SWING slowly: both move together from straight to a hard shuffle and the random hits stay in the pocket.",
    "The same swung lines feed GRID and release HIT, so the two outputs share every edge.",
    "The late line of the last pair may still be ahead when an early clock arrives. A catch-up burst or a missing downbeat would break the groove at every tempo change.",
    "SWING 75 %, DIV 2, clock 500 ms then 350 ms. Send a hit 100 ms after each clock for 100 clocks across the step.",
    "One GRID pulse and one OUT per line, never two within 2 ms. The waiting hit leaves on the early clock. No line is replayed.",
    "Delaying a finished even grid with an analog one-shot changes the swing with tempo and cannot know that a clock will come early."),
"P162-A": (
    "Patch a slow triangle or a bar-long sequence to S-CV, SWING in the middle. The hats lean back in the second half of each bar and return for the downbeat.",
    "S-CV adds to the fader. The sum is limited to 50…75 % and is applied to the line that comes next.",
    "The late line moves while it is still ahead. A falling voltage can put it into the past, and a rising one can push it away again just before it fires.",
    "Send ±5 V at 7 Hz to S-CV with SWING at 62.5 %, DIV 8, clock 250 ms. Count lines for 60 s.",
    "Exactly eight GRID pulses per clock, never two within 10 ms. At a steady −5 or +5 V the late line sits at 50 or 75 % within 0.3 ms.",
    "Sampling S-CV once per clock would avoid the moving line but holds one swing for eight lines at DIV 8."),
"P162-B": (
    "Play HIT by hand. In LATE every hit counts. In DROP a hit that comes just after a line is thrown away and MISS clicks, so the player learns to come early. Send MISS to a rim shot for a call and answer.",
    "The first quarter of each gap is the late window. DROP removes hits there, except the first 5 ms, which still belong to the line.",
    "With swing the gaps differ. A quarter of the short gap at 75 % is a third of the quarter of the long gap, so the same finger is dropped on one line and accepted on the next.",
    "SWING 75 %, DIV 2, clock 500 ms, DROP. Sweep a hit in 1 ms steps through both gaps and log OUT and MISS.",
    "Long gap 375 ms: play to 5 ms, drop to 93.7 ms, then wait. Short gap 125 ms: play to 5 ms, drop to 31.2 ms. Every hit gives OUT or MISS, never both, and hits that share a line give one OUT.",
    "A fixed window of 40 ms would be equal for both gaps, but at DIV 8 and 120 BPM the short gap is only 31 ms long."),
"P163-Core": (
    "Send sixteenths to CLK, CLEAR once and tap a beat into HIT for one bar. Your own playing loops. "
    "Raise TIGHT until it sits, stop before it sounds like a machine.",
    "A recorded hit can play earlier than it was played, because the loop already knows it. That is the one thing a live quantizer cannot do.",
    "A hit played just before the end of the loop belongs to the first line of the next pass. Moved there, it can be skipped or played twice.",
    "Clock 125 ms, one bar. Record hits at 0.99, 4.5, 8.0, 8.3 and 15.8 clocks. Loop 100 times while TIGHT runs from 0 to 100 % and back at 1 Hz.",
    "Five hits in memory for all 100 passes. Every hit plays once per pass, the hits at 8.0 and 8.3 join to one pulse only when they are closer than 11 ms, and 15.8 plays on the first line at 100 %.",
    "A shift register clocked in sixteenths is smaller but stores only the quantized place, so TIGHT would have nothing to return to."),
"P163-A": (
    "Record the kick, flip to ADD and tap the ghost notes in the next pass. Flip back to PLAY and jam over the loop without changing it.",
    "ADD writes hits into the running loop. A hit less than an eighth of a clock from a stored one is not stored again.",
    "An added hit is already heard live. If the loop then plays it in the same pass, it sounds twice, and on tight settings it can be early enough to come right after the finger.",
    "TIGHT 100 %, ADD. When the recording is closed, tap at 3.1, 3.4 and 3.6 clocks in one pass and at 3.41 in the next.",
    "Each tap is heard once in the pass where it is played. Later passes give one PLAY on line 3 for 3.1 and 3.4 and one on line 4 for 3.6. The tap at 3.41 changes nothing in memory. In PLAY the taps are neither heard nor stored.",
    "Replacing the memory in each pass (as a tape echo does) was rejected because one silent bar would erase the loop."),
"P163-B": (
    "Loop a dense sixteenth hat line and pull THIN up in the breakdown: first the sixteenths go, then the eighths, last the beats. "
    "Send LOST to a quiet noise tick and the removed hits stay as a shadow.",
    "THIN ranks the stored hits by the weight of their line and moves the weakest from PLAY to LOST.",
    "The ranking changes when TIGHT or an old hit order changes. A hit near the border can flicker between PLAY and LOST from one pass to the next.",
    "Fourteen hits on successive sixteenths from the third one. Hold THIN at 25, 50, 75 and 100 % for 50 passes each, then rest it on a border.",
    "3, 7, 10 and 13 hits go to LOST and the same ones in every pass. PLAY and LOST together always give 14. The strongest hit always plays. On a border at most one hit changes.",
    "Random removal is easier but takes away the first beat as often as a ghost note, and it never repeats."),
"P164-Core": (
    "Send the master clock to CLK and turn RATE by ear. The second beat drifts freely, then falls into 2/3 or 3/2 and TRUE lights. "
    "Turn CATCH to zero and the same fader is a free clock again.",
    "All nine ratios are offered. Inside a zone the beat bends its speed by at most a quarter until its phase agrees with the clock.",
    "The step into the lock can add a beat or leave a hole. The ear hears a flam long before TRUE reports anything.",
    "Clock 500 ms. Jump RATE from 1.63 Hz into the 1, 3/2 and 2 zones at 200 random moments, and leave them again. Then send RESET between two clocks.",
    "No two BEATs closer than 0.74 of a beat at RATE. TRUE within three beats. After RESET the ramp rests at 0 V and BEAT fires with the next clock.",
    "A hard sync on every clock locks at once but cuts the last beat short, a double trigger at every ratio above 1/1."),
"P164-A": (
    "Send a four-step sequence at 1 V per octave to R-CV. RATE at the clock speed gives 1/2, 1, 2 and 4 in turn, and a fifth above gives 3/2. A slow voltage walks through the ratios like a gear box.",
    "R-CV adds octaves to RATE before the zones are searched, so a rough voltage still lands on an exact ratio.",
    "A voltage with noise near the edge of a zone can lock and unlock many times per second, and each change bends the beat.",
    "Hold R-CV so that RATE sits 0.1 octave above 2/1, CATCH at 0.1. Add 10 mV of noise for 60 s. Then sweep −5…+5 V in 10 s.",
    "At most one change of TRUE per crossing of the edge. The sweep visits 1/4 to 4 in order. The rate stops at 0.2 and 12.8 Hz.",
    "Quantizing R-CV to nine steps first would remove the drift between ratios, and the drift is the instrument."),
"P164-B": (
    "Send RATIO to an oscillator tuned to the key and BEAT to its envelope. EVEN gives octaves, TRIPLE gives fifths and twelfths: the rhythm chooses its own harmony.",
    "TRIP splits the nine ratios into 1/4, 1/2, 1, 2, 4 and 1/3, 2/3, 3/2, 3. RATIO takes the ratio that really runs once per turn, 1 ms before BEAT.",
    "RATIO is a pitch. The converter may be off by 0.1 % of its range, 6 cents, before two stored numbers correct it, and a wrong correction would be heard on every fifth.",
    "Store the readings at 0.4 and 4 V. Lock to all nine ratios at 25 °C and after 30 minutes with the fader lamp at full light. Read RATIO at the jack into 100 kΩ.",
    "Within 2.0 mV of 2 V + log2(ratio) at all nine places. BEAT rises at least 0.4 ms after RATIO has settled, and RATIO rests until the next turn. TRIP never offers a ratio of the other set.",
    "The filtered pulses that make RAMP step by 9.7 mV, 11.6 cents, and follow the 3.2 V supply. Good for a ramp, not for a pitch."),
"P165-Core": (
    "Play a bass line by hand. CLK is the eighth note. OUT goes to the envelope and every release now falls on the beat although the attacks stay human. Raise MIN for held notes, lower MAX for staccato.",
    "The played length is known when the key is released. From that moment the end can only move later, up to the next whole clock from the start.",
    "The end is counted from the start of the note, not from the clock. A player who starts 40 ms late also ends 40 ms late and may expect the grid.",
    "Clock 500 ms. Play 200, 700, 1000, 1030 and 1800 ms with ROUND 0, 50 and 100 %. Then MIN 4 and MAX 1 together.",
    "At 100 %: 500, 1000, 1000, 1030 and 2000 ms. OUT rises with the key within 0.3 ms every time. With MIN 4 and MAX 1 every note is 500 ms, MAX decides.",
    "Rounding to the nearest clock would ask a note of 1.4 clocks to end 0.4 clocks before the key is released, in the past."),
"P165-A": (
    "Play short notes with ROUND at the top. In CUT each new key restarts the envelope. In TIE overlapping notes join to one long phrase, and the player bows instead of plucks.",
    "TIE keeps OUT high when a new gate falls into added time. The length goes on counting from the first start.",
    "A gate that arrives on the same tick as the end of the added time must be either a new note or a tie. Both at once gives a 0.1 ms gap that no envelope sees.",
    "Clock 500 ms, ROUND 100 %. First key 0…200 ms, second key at 300, 499.8, 500, 500.2 and 520 ms. Both positions.",
    "CUT gives a gap of 2.0 ms or more before every second note. TIE joins the keys at 300, 499.8 and 500 ms and starts a new note at 502 and 520 ms for the other two.",
    "Tying by a longer release in the envelope hides the gap for a volume but not for a filter envelope or a sequencer that counts OUT."),
"P165-B": (
    "Send an envelope or a bar-long ramp to R-CV: the verse is loose and the chorus ends exactly. SHORT fires a closed hat whenever a held key is stopped by MAX.",
    "R-CV moves ROUND while a note is sounding. SHORT marks only notes that MAX ended against the finger.",
    "If ROUND falls while a note is in its added time, its end may already be in the past.",
    "Clock 500 ms, note 200 ms, ROUND 100 %. Drop R-CV by 5 V at 250 ms and at 450 ms. Then hold a key for 1800 ms with MAX 2.",
    "The first note ends within 0.4 ms of the voltage step, never before the key was released. SHORT fires once at 1000 ms and stays silent when the key is released at 999 ms.",
    "Reading R-CV only at the start of the note is steadier but gives an envelope on R-CV nothing to do."),
}


def states(b):
    """Study-specific answers to the eight situations of the contract."""
    i, v = b.idx, b.v
    timing = {
        161: "A gate leaves 0.2…0.3 ms after its rise, plus PULL × the way to the next line. A gate within 5 ms after a line still counts as on it.",
        162: "A hit leaves on the next swung line. It is never early. A hit within 5 ms after a free line leaves at once.",
        163: "Live hits pass in 0.2…0.3 ms. Replay may be up to half a sixteenth earlier or later than recorded.",
        164: "BEAT follows its own phase. In a lock it sits within 0.04 turn of the ratio while TRUE is high.",
        165: "The start leaves after 0.2…0.3 ms. Only a new note that breaks added time starts 2 ms later, to leave a gap. The end is delayed by up to one clock of rounding, or by MIN.",
    }[i]
    timing += {"P161-B": " HELD changes on the line and OUT rises 1 ms later. A gate that is on the line already leaves after 2.3 ms, because its pitch is read first.",
               "P162-B": " MISS comes at the moment of the hit.", "P163-A": " An added hit gets its place at the next clock.",
               "P164-B": " RATIO is written 1 ms before each BEAT, settles in 0.55 ms and rests for the whole turn.",
               "P165-B": " SHORT comes with the end that MAX forces."}.get(b.ident["key"], "")
    startup = {
        161: "All sends low for 100 ms. Gates pass without delay until two clocks have given a period.",
        162: "All sends low for 100 ms. Hits pass at once and GRID rests until two clocks have given a period.",
        163: "Empty loop. Hits are heard but not stored until two clocks have given a period.",
        164: "The beat runs free from phase 0 and TRUE is low.",
        165: "OUT copies GATE until two clocks have given a period.",
    }[i] + " An input that is high at power-up counts only after it has been low."
    if v == "B" and i == 161:
        startup += " HELD rests at −2.5 V for about 100 ms, then goes to 0 V."
    reset = {
        161: "RESET drops everything that waits or sounds. The next clock is line 0, or the clock of the last 5 ms.",
        162: "RESET drops a waiting hit and starts the pair again with the next clock.",
        163: "RESET goes to the first line and closes a running recording. The hits stay. CLEAR empties the memory.",
        164: "RESET stops the phase at 0. RAMP rests at 0 V and BEAT fires with the next clock, or at once without a clock.",
        165: "There is no RESET. Every note starts its own count. A new period is learned from two clocks.",
    }[i]
    together = {
        161: "RESET first, then the clock, then the gate: a gate on the same tick as RESET is kept and waits for its line." +
             (" In DROP a gate on the very tick of the release is still refused." if v == "A" else ""),
        162: "RESET, clock, line, hit. A hit on the tick of a line plays on that line. Hits that wait for one line give one OUT.",
        163: "CLEAR, RESET, clock, replay, hit. CLEAR with a hit starts the new loop with that hit. Replayed and live hits closer than 11 ms give one PLAY.",
        164: "RESET with a clock starts the turn on that clock." + (" A change of TRIP keeps the phase and searches the other set." if v == "B" else ""),
        165: "MAX wins over MIN, ROUND and a held key. " + {"A": "A gate on the tick where added time ends still meets it: CUT breaks for 2 ms, TIE joins.",
             "B": "A key released on the tick of MAX gives no SHORT."}.get(v, "A start on the tick of a clock sits exactly on it."),
    }[i]
    clipping = {
        161: "Four gates at most wait. More are lost and WAIT stays high." +
             (" PITCH outside −2…+7 V stops at the edge of the converter near −2.4 and +7.4 V." if v == "B" else ""),
        162: "WIDTH ends 2 ms before the next line. DIV 8 needs clocks of 32 ms or more." +
             (" SWING plus S-CV stops at 50 and 75 %." if v == "A" else ""),
        163: "128 hits. Later ones are heard but not stored.",
        164: "RATE" + (" plus R-CV" if v == "A" else "") + " stops at 0.2 and 12.8 Hz." +
             (" RATIO stops at 0 and 4.6 V." if v == "B" else ""),
        165: "MIN above MAX gives MAX for every note." + (" ROUND plus R-CV stops at 0 and 100 %." if v == "B" else ""),
    }[i]
    inactive = {
        161: "No gate: OUT and WAIT stay low." + (" HELD keeps the last note." if v == "B" else ""),
        162: "No hit: GRID still ticks. No clock: hits pass at once.",
        163: "No hit: DOWN still marks the loop. No clock: the loop rests and keeps its hits.",
        164: "No clock: a free clock at RATE. " + ("RATIO keeps its last value." if v == "B" else "TRUE stays low."),
        165: "No gate: all sends low. No clock: OUT copies GATE and MIN, MAX and ROUND do nothing.",
    }[i]
    failure = "Processor stopped: a 100 ms watchdog restarts it and the 4.7 kΩ resistors hold the sends low. " + {
        161: "Clock lost: after 2.5 periods the waiting gates leave with their own spacing.",
        162: "Clock lost: after 2.5 periods a waiting hit leaves and GRID stops.",
        163: "Clock lost: after 2.5 periods the loop stops. Power lost: the loop is gone.",
        164: "Clock lost: after 2.5 periods TRUE falls and the beat runs on at RATE.",
        165: "Clock lost: after 2.5 periods added time ends at once, so no note hangs.",
    }[i]
    recovery = {
        161: "Two clocks bring the grid back. The first gate after them waits again.",
        162: "Two clocks bring the grid back, first line on the second clock.",
        163: "Two clocks bring the count back at the place where it stopped. RESET puts it on the bar.",
        164: "Two clocks allow a new lock. The phase closes within about two beats.",
        165: "The first note after two clocks is measured again.",
    }[i]
    processing = {
        161: "Queue of four and one comparison per tick, estimated 700 of 4800 cycles.",
        162: "One line and one waiting flag, estimated 500 of 4800 cycles.",
        163: "128 comparisons per tick, estimated 2600 of 4800 cycles." + (" Ranking runs in the 1 ms scan." if v == "B" else ""),
        164: "One phase, one division table and a search over the ratios each 1 ms, estimated 600 of 4800 cycles.",
        165: "One state and two comparisons, estimated 400 of 4800 cycles.",
    }[i] + " RP2354B at 48 MHz, 10 kHz tick, 1 kHz scan of dials and switches with eight equal readings. State below 4 KiB of 520 KiB. No firmware exists."
    return dict(timing=timing, startup=startup, reset=reset, simultaneous=together, clipping=clipping, inactive=inactive,
                failure=failure, recovery=recovery, processing=processing,
                impedance="Events 50 kΩ or more, voltages 1 MΩ. Sends 1.5 kΩ, meant for 100 kΩ or more. Survives ±12 V on any jack by calculation.",
                depth_with_cable="10 mm in front of the panel for plugs plus cable bend, about 35 mm behind it for two boards. Not measured.")


def numbers(b):
    """The figures that decide each study, all for a 500 ms clock unless they say otherwise."""
    n, i, v = b.number, b.idx, b.v
    if i == 161:
        n("Longest added wait", "500 / 0.25", 2000, "ms", "DIV 1/4 and PULL 100 %. At DIV 4 it is 125 ms.")
        n("Slack after a line", "min(5 ms, 125 ms / 8)", 5, "ms", "DIV 4. From lines closer than 40 ms on it is an eighth of their distance.")
        n("Line error after a tempo step", "0.75 × (550 − 500)", 37.5, "ms", "Last line at DIV 4 in the first clock after a step from 500 to 550 ms. Gone at the next edge.")
        n("PULL step", "500 / 512", 500 / 512, "ms", "Nine effective converter bits over one line at DIV 1.")
        if v == "A":
            n("Oldest gate in KEEP", "4 lines × 2000", 8000, "ms", "DIV 1/4 with a full queue. In DROP the oldest gate is one line old, 2000 ms.")
        if v == "B":
            pitch_hold(b)
    elif i == 162:
        n("Late line at 75 %", "0.75 × 2 × 500 / 2", 375, "ms", "DIV 2. The even line is at 0, the next pair at 500 ms.")
        n("Shortest gap at 75 %", "0.25 × 2 × 32 / 8", 2, "ms", "DIV 8 with a 32 ms clock. Below this OUT and GRID would run together.")
        n("SWING step", "25 / 512 × 500 / 100", 25 / 512 * 5, "ms", "Nine effective bits over 25 points of a 500 ms pair.")
        if v == "A":
            n("S-CV zero error", "11 / 5000 × 25 / 100 × 500", 11 / 5 * 25 / 1000 * 5, "ms",
              "11 mV of offset after both ends of the voltage range are stored. Shift of the late line at DIV 2.")
        if v == "B":
            n("Late window, long gap", "375 / 4", 93.75, "ms", "SWING 75 %, DIV 2. The short gap gives 31.25 ms.")
    elif i == 163:
        n("Loop length", "4 × 16 × 125", 8000, "ms", "Four bars at a 125 ms sixteenth, 120 BPM.")
        n("Largest move", "125 / 2", 62.5, "ms", "Hit halfway between two sixteenths at TIGHT 100 %. It goes to the later one.")
        n("Closest stored hits", "125 / 8", 15.625, "ms", "A closer hit counts as the same hit and is not stored.")
        n("Hit memory", "128 × 8", 1024, "bytes", "Position as 32 bits, flags and order as 32 bits.")
        if v == "A":
            n("Room for added hits", "128 / 4", 32, "hits per bar", "Four bars. Two hits on every sixteenth.")
        if v == "B":
            n("Hits silenced at 50 %", "round(0.5 × (14 − 1))", 7, "hits", "Fourteen stored hits. 6.5 rounds up.")
    elif i == 164:
        n("Closest ratios", "log2(2/3 ÷ 1/2)", .41504, "octave", "The same between 1/4 and 1/3, 3/2 and 2, 3 and 4. Two half zones of 0.20 fit.")
        n("Zones at full CATCH", "2 × (0.19 + 0.01)", .4, "octave", "0.01 octave is the extra way out of a lock. Always one candidate only.")
        n("Longest time to close", "(0.5 − 0.0625) / 0.25 + ln(0.0625 / 0.02) / 4", (.5 - .0625) / .25 + 1.1394 / 4, "beats",
          "Half a turn of phase error, speed change at most a quarter.")
        n("RAMP ripple", "3.2 × 2/π ÷ (27.7 × 58.9) × 1.55 × 1000", 3.2 * 2 / 3.14159 / (27.7 * 58.9) * 1.55 * 1000, "mV peak",
          "First harmonic of 93.75 kHz after 3.39 and 1.59 kHz, half duty.")
        n("RAMP fall", "5 × (47 + 100) / 1000", .735, "ms", "Both poles to 1 % after the turn. At 12.8 Hz this is 1 % of the ramp.")
        if v == "A":
            n("R-CV error in cents of rate", "11 mV × 1.2", 13.2, "cents", "11 mV after both ends are stored. 7 % of a zone at CATCH 0.16 octave.")
        if v == "B":
            ratio_pitch(b)
    else:
        n("Longest rounding", "500 − 200", 300, "ms", "A 200 ms note at ROUND 100 %. The most is one clock.")
        n("Slack above a whole clock", "500 / 16", 31.25, "ms", "A note this little over a whole length keeps its length.")
        n("Longest note after a lost clock", "2.5 × 500", 1250, "ms", "Counted from the last clock. Then OUT copies GATE.")
        n("ROUND step", "500 / 512", 500 / 512, "ms", "Nine effective converter bits over one clock.")
        if v == "A":
            n("Gap in CUT", "20 ticks × 0.1", 2, "ms", "Seen by gate inputs that need 1 ms low.")
        if v == "B":
            n("R-CV depth", "100 / 5", 20, "points per volt", "5 V moves ROUND from one end to the other.")


CENT = 1000 / 1200


def add_up(b, name, terms, limit, note):
    total = sum(x for _, x in terms)
    b.number(name, " + ".join(f"{x:g}" for _, x in terms), total, "mV",
             "Added without any averaging: " + ", ".join(f"{t} {x:g}" for t, x in terms) + ". " + note)
    b.number(name + " in cents", f"{total:.3f} / 0.8333", total / CENT, "cents", f"Limit ±{limit} cents. Calculated, not measured.")


def pitch_hold(b):
    b.number("Comparison step", "4000 / 65536 × 4", .24414, "mV", "One ADS8866 step at the PITCH jack after the four-to-one network.")
    b.number("HELD step", "2500 / 65536 × 4", .15259, "mV", "DAC80502 with REF-DIV 1 and BUFF-GAIN 1, so 0…2.5 V. Amplifier gain 4.")
    b.number("Lowest converter supply", "3.1 − 33 × 1.01 × 0.0026", 3.01334, "V", "3V2 at 3.1 V, 33 Ω and the largest current of the DAC80502.")
    b.number("Reference limit undivided", "(3.01334 − 0.2) / 2", 1.40667, "V", "With REF-DIV 0. The internal reference has 2.4975…2.5025 V, so the alarm would hold the output at 0 V.")
    b.number("Reference margin", "3.01334 − 0.2 − 2.5025", .31084, "V", "With REF-DIV 1 the reference may reach the supply minus 0.2 V.")
    b.number("Conversion range", "4 × 4 − 5", 11, "V", "Upper end. The lower end is −5 V. HELD itself reaches −2.5…+7.5 V.")
    b.number("Time to copy", "2 × (120 + 50 + 16 × 11.5)", 708, "µs",
             "Two rounds of DAC filter to 6 ppm, switch and network, 16 conversions with their 6 MHz read-out. A PITCH reading that comes in between adds 234 µs. OUT waits 1000 µs.")
    b.number("Source loss", "7 V × 100 / 1004800 × 1000", .69666, "mV", "100 Ω source into 1 MΩ. A 1 kΩ source costs 7 mV, 8.4 cents at 7 V.")
    add_up(b, "HELD error", [("one comparison step", .244), ("noise after 16 readings", .1), ("half a HELD step", .076),
           ("front amplifiers", .1), ("their drift over 30 °C", .048), ("input leakage", .024), ("switch mismatch", .055),
           ("source loss at 7 V", .697), ("one degree of drift until the next check", .25)], 3,
           "The offset and scale of the converters and the resistor ratios cancel, because PITCH and HELD use the same path.")


def ratio_pitch(b):
    b.number("RATIO at 3/2", "2 + log2(1.5)", 2.58496, "V", "2/3 gives 1.41504 V, 1/4 gives 0 V, 4 gives 4 V.")
    b.number("Uncorrected error", "0.1 % × 5000", 5, "mV", "DAC80502 total unadjusted error, 6 cents. The two 0.1 % resistors can add 5 mV more. Too much, so two readings per unit are stored.")
    b.number("Lowest converter supply", "5 × 0.999 − 33 × 1.01 × 0.0026", 4.90834, "V", "REF5050 at its lower limit, 33 Ω and the largest current of the DAC80502.")
    b.number("Reference limit undivided", "4.90834 / 2", 2.45417, "V", "With REF-DIV 0. The internal reference has 2.4975…2.5025 V, so this setting is refused.")
    b.number("Reference margin", "4.90834 − 2.5025", 2.40584, "V", "With REF-DIV 1 the whole supply is allowed. BUFF-GAIN 1 gives 0…2.5 V and the send doubles it.")
    b.number("RATIO step", "2500 / 65536 × 2", .07629, "mV", "0.09 cent at the jack.")
    b.number("Headroom", "4.90834 − 0.3 − 4.6 / 2", 2.30834, "V", "Below the supply of the converter at the 10 mA headroom limit. The real load is below 0.1 mA.")
    b.number("RATIO settles", "0.051 × 1.05 × ln(2000 / 0.1 × 51 / 41)", .5421, "ms",
             "51 kΩ and 1 nF of the send after the 10 µs filter, to 0.1 mV after a step from 0 to 4 V. It is written 1 ms before BEAT.")
    add_up(b, "RATIO error", [("one step of nonlinearity", .076), ("half a step", .038), ("meter used for the two readings", .3),
           ("reference drift over 10 °C at 4 V", .2), ("scale and zero drift", .07), ("front amplifier × 2", .1),
           ("its drift × 2", .016), ("two 51 kΩ, 25 ppm per °C against each other, 10 °C at 4 V", 1)], 3, "With the two stored readings.")
