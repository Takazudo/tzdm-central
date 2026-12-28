"""Listening instructions and rejection trials, indexed by independent configuration."""
from typing import NamedTuple


class Trial(NamedTuple):
    patch: str
    gesture: str
    reject: str
    recommendation: str
    compact: str
    play: str


TRIALS = {
    "P076-Core": Trial(
        "Send alternating 100 and 500 ms gates to GATE. Monitor DRUM and count UP pulses. With LIFT down at ON, expect a softer answer on release and a wider pitch step on the longer gate.",
        "Set BASE once and bring THUMP above CLICK. Hold the next gate, throw LIFT up to OFF and read both pitch pointers. The current note keeps its answer. Re-arm before a fresh rise and open SPAN.",
        "Fill GATE, ACC, DRUM and UP. Mark both dials. Reject a lever throw that moves either mark, a second UP on one fall or a short gate that inherits the preceding long pitch.",
        "Keep Core for accenting finger lifts with one gate. A needs a separate edge for the answer. Compare durations below the pitch stop before judging the interval.",
        "A small triangle puts LIFT below the diagonal BASE and SPAN pair. Touch the lever from below between strikes.",
        "LIFT sits above FALL, away from both low tuning dials. Shape the heel with two fingers on the higher left pair."),
    "P076-A": Trial(
        "Set LIFT to ON, send a 100 ms GATE and delay TOE by 800 ms from the rise. Listen to DRUM and watch UP. Expect silence at release and one higher answer at TOE. Send another TOE before rearming.",
        "Balance THUMP against CLICK, mark BASE and SPAN, then throw LIFT during a held note. On fresh enabled notes shorten the wait to TOE while opening SPAN. Compare the two influences on reply pitch.",
        "With TOE beside GATE and both outputs occupied, reach LIFT without nudging the tuning. Fail if a second TOE answers before a new rise or if the gate fall alone fires UP.",
        "Choose A when a second rhythm should answer a short heel. Core binds that rhythm to the gate fall. Separate TOE by at least 20 ms from either rise to avoid the reset interval.",
        "The two high jacks put GATE and TOE side by side. Read them before reaching up the central lane to arm.",
        "Follow GATE down to TOE on the left. The other hand can rest at SPAN while the lever moves above the release lane."),
    "P076-B": Trial(
        "Run 350 ms gates with ACC fixed, LIFT on and FALL high. Monitor DRUM against UP. Push DAMP just after UP to shorten the ringing answer, then repeat the same heel with DAMP left high.",
        "Set the pitch interval, weigh THUMP and CLICK together, then straddle FALL and DAMP. Keep FALL high as the outside finger rides DAMP. Check the two pitch marks after a held-note LIFT change.",
        "Plug GATE and UP first, then ACC and DRUM. Fail if changing DAMP pulls FALL, if LIFT brushes SPAN or if damping changes the next heel peak or decay by more than 5%.",
        "Prefer B for choking a long answer by hand while keeping a resonant heel. Core has one shared decay. Check that late damping cannot leak into the following attack.",
        "Four level caps share a line. Cross from the two attack weights to the two losses without reaching around a jack.",
        "The lower FALL and DAMP pair makes a second landing for the hand. LIFT marks its entrance and the pitch pair sits below."),
    "P077-Core": Trial(
        "Loop HIT at fixed ACC. Take SHELL and SNARE to separate channels. Set a long RING and BEND up at FLAT. Raise WIRE from low until only the first strong crests admit short noise bursts.",
        "Choose TUNE and HIGH by ear. Hold SNAP steady beside WIRE and run the threshold end to end. Look at BEND before comparing the isolated shell length.",
        "Populate both inputs and outputs. Fail if a WIRE pass catches BEND, if a higher threshold adds more bursts at fixed pitch or if SHELL decay changes by over 5%.",
        "Start with Core to hear a shell gate its own wires. A can disconnect that detector feed. Check for chatter on the last crest before choosing the threshold.",
        "WIRE is the outside left stroke with SNAP adjacent. BEND sits above SNAP, offset from the WIRE stop.",
        "The two wire controls sit under HIGH. BEND moves to the foot of the separate TUNE and RING column."),
    "P077-A": Trial(
        "Feed an offbeat drum within ±3 V peak to SKIN. Loop HIT and compare SNARE against SHELL. With a silent plug the wires should settle quiet while the local shell keeps ringing.",
        "Set BEND to DROP and wait for it to settle. Raise WIRE until only the external accents pass. Support SNAP with the next finger. Mute before removing SKIN and compare the restored shell rhythm.",
        "With HIT, SKIN, ACC and both voices patched, trace the SKIN lead past the SHELL label. Reject a hidden output name, a BEND change or any new wire burst driven by the shell through grounded SKIN.",
        "Choose A for two independent rhythms in one snare. Core follows only the local shell. A poor normal contact could leave the detector silent after unplugging.",
        "HIT and SKIN sit high in the patch bay. The slightly left-set SHELL caption leaves a lane for the SKIN lead.",
        "Read SKIN between HIT and ACC in the input column. WIRE stays on the left edge of the playing bank with BEND across the shell."),
    "P077-B": Trial(
        "Set a slow HIT loop, steady ACC and short RING. Listen to SNARE separately from SHELL. With WIRE just admitting one crest, turn RASP up to mix a second slow return behind the snap.",
        "Fix TUNE and HIGH, then compare SNAP against RASP. Hold the RASP setting while sweeping WIRE through silence. Check BEND by eye and wait for the old wash to die before counting new bursts.",
        "Occupy both outputs and inputs. Reject a WIRE stroke that clips the RASP grip or moves BEND. At zero RASP check for a surviving long branch against the full setting.",
        "Keep B for a lingering wire sound without lengthening the shell. Core cannot mix that slow cell. RASP sets its return level, so a long wash can mask the threshold.",
        "RASP occupies a middle shelf between BEND and the low fader bank. Insert the four lower plugs before setting the slow level.",
        "RASP lands below the wire pair. The far-right BEND lever belongs to the shell and stays clear of the WIRE hand."),
    "P078-Core": Trial(
        "Monitor RAIN and TICK while pulsing HIT every three seconds. Start with one grain and raise LOAD for eight on the next hit. Raise EMPTY during that spill. A denser onset should give way to a shorter tail.",
        "Set TONE and WIDTH once. Pin GRAIN low with one finger while LOAD rises and EMPTY falls. Reverse EMPTY after the next HIT. LOAD is read at entry, EMPTY at subsequent bounces.",
        "Patch SHAKE and TICK as well as HIT and RAIN. Fail if the held GRAIN blocks either stroke, if SHAKE revives spent grains or if a new event occurs two seconds after entry.",
        "Keep Core for learning how population and loss differ before adding CUP. At high density a single TICK can cover coincident events. Listen for a buzz in RAIN instead of counting grains by pulses.",
        "The rightmost GRAIN shares the stops of the opposing LOAD and EMPTY pair. Hold its bottom while reading the adjacent lamps.",
        "GRAIN drops below the density pair and aligns with TONE. WIDTH moves underneath LOAD, keeping the other fingers away from the size stop."),
    "P078-A": Trial(
        "Clock equal handfuls into HIT three seconds apart. Compare RAIN and TICK at half EMPTY, first with CUP up at DRY and then down at CUP. Returning a quarter of each loss should sustain later bounces.",
        "Fix TONE and WIDTH, check the CUP legend and hold GRAIN low. Move LOAD and EMPTY in opposition, settle LOAD before the hit and add a brief SHAKE as the tail thins.",
        "With SHAKE and TICK occupied, reject a change of CUP during the two strokes or any collision after the two-second ceiling. Compare matched dry and returned tails for runaway energy.",
        "Use A for a fuller scatter at a fixed loss setting. Core dissipates the entire decrement. The hard time limit may cut off the contrast when loss is already low.",
        "CUP lies over the middle EMPTY stop. Set it first, then come to EMPTY from below with GRAIN held.",
        "The return switch occupies a low pocket between WIDTH and the click column. The upper pair can work without passing beneath the lever."),
    "P078-B": Trial(
        "Repeat a fixed HIT pattern into RAIN and record TICK. Leave SHAKE steady, GRAIN at a quarter and alternate zero and +2.5 V on SIZE. Expect longer clicks with the same event times.",
        "Set WIDTH and TONE, lower GRAIN and hold it down. Counter-move LOAD and EMPTY, then settle both and compare two SIZE values. Watch the GRAIN lamp stay at its manual setting.",
        "With all five leads hanging, reject contact between the SIZE lead and a held cap. Compare matched runs. Any shifted TICK or extra event when only SIZE changes defeats the patch.",
        "Choose B to animate the grain length over a steady pattern. A changes the energy history. Merged clicks could sound like an increased population even with identical timestamps.",
        "HIT and SIZE sit above SHAKE and the two monitors. Keep the active SIZE cable below the bank while testing the right-hand stop.",
        "Read SIZE beside the input loom. The lower GRAIN and its TONE dial isolate click colour from the opposing population strokes."),
    "P079-Core": Trial(
        "Send HIT every quarter second at constant VEL. Monitor PAIR and LATE separately. Set GAP nearly closed, then move PLACE inward in steps. Listen for the delayed wood attack to sink toward a low knock as the gap shrinks.",
        "Set TAIL once. Balance WOOD against TUNE, mark the pointer, then trim GAP and sweep PLACE. Stop moving before comparing each pair of onsets.",
        "With LATE and PAIR patched, fail if GAP drags TUNE or if the combined peak within 5 ms drops below half the isolated edge. The delay should remain positive.",
        "Choose Core for a fixed rim lead and continuous control of the follow-up. A adds order reversal. Close spacing risks partial cancellation.",
        "GAP starts the left diagonal above PLACE. The right dial belongs to WOOD, leaving TAIL in the middle.",
        "PLACE has a dedicated GAP dial below it. Diagonally opposite, TUNE sits over the lower body pair."),
    "P079-A": Trial(
        "Loop HIT into PAIR and listen to LATE alone on alternate bars. Start with PLACE inward and a clear GAP. Move SWAP from RIM to DEEP. Expect the low body to lead and the edge to become the monitored second voice.",
        "Mark TUNE and fix VEL. Throw SWAP during one pair, wait for the next HIT, then bring GAP close and sweep PLACE. Read the lever before attributing the second sound to WOOD.",
        "Fit all four plugs and work SWAP beside GAP. Fail if TUNE moves, if order changes halfway through a pair or if LATE follows a fixed timbre instead of the second excitation.",
        "Select A when the accent must change feet without repatching LATE. Core always leads with the rim. Check the order at wide spacing first because a tight pair can hide a missed change.",
        "SWAP marks the middle above TAIL. Approach GAP from the upper left and leave TUNE on its own diagonal.",
        "Order sits high next to the body dial. GAP is down by the PLACE hand, far from the SWAP throw."),
    "P079-B": Trial(
        "Start with empty RETURN, HIT at 4 Hz and VEL fixed. Compare LATE with PAIR. Mute while inserting a sustained tone within ±3 V peak. Expect a softened slice of roughly 7 ms where the full internal knock was.",
        "Mark TUNE and WOOD while the internal body is audible. Trim GAP and sweep PLACE with the tone inserted. Mute, unplug, then compare the restored body against the marks.",
        "Patch RETURN with both monitors occupied. Fail if the plug hides a timing mark, if GAP shifts TUNE, if a grounded plug leaves a knock or if the empty jack truncates the natural decay.",
        "Choose B to put an outside voice on the delayed stroke. Core retains its resonator. WOOD and TUNE lose influence while patched, so test contact switching and listen for a closing click.",
        "RETURN sits above the monitor pair. The left timing diagonal stays active while the right body settings wait for unplugging.",
        "Bring RETURN down the left loom. The low GAP control is separated from both the waiting TUNE dial and the insert point."),
    "P080-Core": Trial(
        "Send periodic HIT with CUT low. Monitor BURST against CLAP. Raise ONE and THREE, mute TWO and FOUR. Expect two early attacks, then room in CLAP one interval after the silent fourth slot.",
        "Set GAP wide, trim AIR and TAIL, then rake all four caps high. Drop only TWO. Watch the second lamp fall and compare the gap left by the missing attack. Retrigger during a burst.",
        "Fit HIT, CUT and both monitors. Fail on a snag, a displaced THREE, an old tap surviving restart or sound on releasing CUT with HIT low. Allow at least 10 ms between starts.",
        "Keep Core for carving holes in a mono clap. A also moves intervals under voltage. Silent taps still take time, so listen for the delayed room before blaming a missed trigger.",
        "The staggered room controls leave one clear run from ONE through FOUR. HIT enters below the first gap between caps.",
        "The room controls straighten above an evenly spaced rake. HIT and CUT leave the hand from the left side."),
    "P080-A": Trial(
        "At mid GAP patch a slow 0–5 V envelope to FLAM. Feed HIT, keep CUT low and monitor BURST against CLAP. Higher voltage should bunch all intervals, including the wait to the room.",
        "Keep AIR and TAIL fixed. Rake the four caps up, lower only TWO and compare two held FLAM levels. Mute FOUR as well and listen for two attacks on a mid-burst restart.",
        "Populate all five jacks. Reject a FLAM lead across the rake, a change in THREE while isolating TWO or overlapping strobes at full compression. Check that CUT still silences the tail.",
        "Choose A for a clap that closes under an envelope while the hand shapes accents. Core requires a GAP turn. Check recovery at the shortest spacing before trusting the last tap.",
        "HIT and FLAM enter in the upper patch row. CUT remains visible below, away from the four-cap stroke.",
        "HIT, FLAM and CUT stack down the left. GAP heads the tap bank, leaving the other hand free to ride the envelope source."),
    "P080-B": Trial(
        "Patch L and R to separate channels and BURST to a mono monitor. Drive HIT with CUT low. At equal tap heights increase PAN. Expect odd attacks on the left, even attacks on the right and the same room on both.",
        "Set GAP wide and AIR modest. Rake ONE through FOUR up, drop only TWO, then raise PAN. Watch the lamp at TWO and listen for a missing right attack. Mute FOUR as well and retrigger.",
        "Fit all five leads. Reject any brush with PAN during the rake, any change in THREE or a shift in the mono BURST level over 1 dB across PAN. Check CUT with both returns up.",
        "Choose B for alternating reflections around a shared centre tail. Core has a single CLAP output. Check that opposite-side bleed falls as PAN rises without pulling the room sideways.",
        "PAN finishes a staggered crown over FOUR. L, R and BURST form the bottom row. Approach the outer knobs from the front with neighbours fitted.",
        "PAN moves down under FOUR, clear of the three room and timing dials. Trace L and R on the side column before raking."),
}
