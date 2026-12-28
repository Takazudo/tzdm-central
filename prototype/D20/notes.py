"""Listening tasks and panel decisions. A and B each start at Core."""
from typing import NamedTuple


class Lesson(NamedTuple):
    play: str
    compare: str
    risk: str
    reject: str
    advice: str
    compact: str
    wide: str


# Name, earlier widths, lamp interpretation and the common patch boundary.
GUIDES = {
    "P096": ("Contact Split", (12, 14, 14),
             "Watch GAIN for pickup activity, then compare KNOCK and SCRAPE. The red lamps follow positive wiper peaks. Darkness during a negative swing cannot rule out sound. GUARD sets a threshold on the high band before KNOCK.",
             "Bring PIEZO in with slack below the panel. Start at low GAIN. A harder strike may overload the pickup follower even with PAD engaged."),
    "P097": ("Pedal Compass", (12, 12, 14),
             "SEND and BACK light on positive signal peaks. THROW shows the local setting even if another source controls the exchange. An empty MOVE follows THROW. A plugged 0–5 V source averages with it, so unplug MOVE to check both endpoints.",
             "Mark the two pedal levels after matching. Keep the pedal pair together and the two buses separately identifiable. Start BACK low, especially on a hot return. Set HPF before the sweep. PHASE up (NOR) keeps the return polarity. Down (INV) reverses it."),
    "P098": ("Leak Finder", (10, 10, 10),
             "RESID and REF show positive wiper peaks only. Use a recorder or your ears for small errors. The FINE click means zero correction, with about 2% adjustment either way. REF changes MATCH alone.",
             "Keep the reference in A and the test leg in B. Run MATCH and NULL to separate monitor channels. Pull RESID down before changing polarity or plugs. FLIP up (NOR) keeps the adjusted B signal. Down (INV) reverses it before subtraction."),
    "P099": ("Patch Beacon", (10, 10, 14),
             "Read the period from the SPACE lamp during clock high. LEVEL and LISTEN respond to positive wiper peaks, even if a later stage closes the sound. SEEN is a separate gate for sustained energy near 796 Hz.",
             "Leave slack for moving PROBE. Send MON to a rack mixer. Preserve headroom for THRU plus injection. BURST up gives continuous sound and down gives gaps. SPACE lengthens the cycle and GATE increases the on fraction."),
    "P100": ("Latency Window", (12, 14, 14),
             "Read OPEN and CLOSE together, then glance across the gap at WAIT. Red brightness tracks the three raw settings. CLOSE cannot fall below OPEN and WAIT stays at least 1 ms above CLOSE. The lamps do not show those clamps.",
             "Split an external launch to START and the device, then return its pulse to BACK. Set THR while quiet. Let the window settle before launch. For a fresh trial allow at least 100 ms from launch and 2 ms low on the inputs. A busy START is ignored."),
}

NOTES = {
    "P096-Core": Lesson(
        "Put a contact pickup on a desk. Route HIT through a short delay, RUB through a low filter and GATE to an envelope. Alternate a tap with a dragged coin. Hold GAIN low while trying PAD, set SPLIT for a woody scrape, then trade KNOCK against SCRAPE.",
        "Pull KNOCK down on the next tap. The envelope should still fire. This gives a percussion cue independent of the audible impact without A’s recording path.",
        "A small pickup and long cable can thin the scrape before the split.",
        "Fit PIEZO and all three outputs. Hold GAIN near its foot and change PAD, then ride SCRAPE alone. Reject if the lead blocks PAD, KNOCK moves or a single knock produces two gates.",
        "Start here for a tabletop duet. Check low-frequency loss on two pickup capacitances before choosing a cable.",
        "PAD sits under GAIN. The two lower sockets read HIT then RUB, following the order of the playing pair.",
        "GAIN starts lower than the adjoining pair. Follow it down to PAD while the pickup cable falls outside the hand."),
    "P096-A": Lesson(
        "Record BODY on a third track beside HIT and RUB. Strike a pattern, pull GAIN down, switch PAD and bring the band faders up together. The raw track should carry the whole phrase through the dropout.",
        "BODY taps the buffer before PAD, GAIN and SPLIT. Unlike a sum of Core’s outputs, it preserves the take when both bands are down.",
        "A recorder lead can load the tap. A clipped input follower will spoil all three tracks.",
        "Patch every socket. Hold GAIN low while switching PAD, then solo SCRAPE and pull BODY straight down. Reject if the lead snags, the raw level tracks PAD or KNOCK shifts.",
        "Choose this for sessions that need a second chance at the crossover. Check the raw take against a fixed source.",
        "BODY starts the bottom row under pickup setup. Keep the two band plugs together to its right.",
        "BODY immediately follows PIEZO in the left column. Move both recording leads left before touching the lower GAIN stop."),
    "P096-B": Lesson(
        "Key MUTE high from a loudspeaker cue. Patch GATE to a struck voice and blend HIT and RUB into a separate return. Tap during the cue, release the key, then tap again. Only the fresh tap should start the voice.",
        "Blanking acts on the trigger alone. Lowering Core’s GAIN would also erase the friction sound.",
        "A key arriving mid-pulse can shorten the pulse. Releasing it must never restore an old tail.",
        "Fit MUTE with PIEZO and all outputs. Hold GAIN down to change PAD and ride SCRAPE during the key. Reject accidental lever contact, interrupted RUB or a gate on release.",
        "Use for a keyed stage monitor after checking the coincidence interval. Control acoustic feedback separately.",
        "MUTE leads the lower row to the left of HIT and RUB, away from the SCRAPE hand.",
        "PIEZO and its key form the upper black pair. Trace GATE at the foot without crossing the band faders."),
    "P097-Core": Lesson(
        "Loop PED to RET with IN playing a short phrase. Match SEND and BACK at low HPF, then insert a mono effect. Monitor MAIN and CUE together. Throw up to bring the return to MAIN and dry to CUE, then pull down to exchange them.",
        "Two complementary buses let a second listener hear the other end of the throw. A’s forced return would interrupt this continuous trade.",
        "Reversed polarity can hollow the centre. A modest dip is also possible with matched polarity because of the gain law.",
        "Patch both pedal leads and both buses. Mark SEND and BACK, sweep THROW quickly three times and check both marks. Reject drift or a trapped little finger. Repeat with MOVE at zero and expect reduced travel.",
        "Choose for live bus swaps with a known mono pedal. Verify loopback gain first.",
        "SEND and BACK form the calibration pair. A wider step right finds THROW above MOVE and the bus side.",
        "Drop the playing hand to the lower right for THROW. PED and RET are neighbours on the left, above the two buses."),
    "P097-A": Lesson(
        "Feed a delay pedal, park THROW at dry, then flick TAIL to CUT just after a chord. Keep playing. The old repeats should reach MAIN with no new notes sent. Return to RUN and sweep back.",
        "CUT both closes PED and forces the wet return to MAIN. A dry throw on Core alone would hide the repeats.",
        "Contact bounce can inject a new click or briefly feed the delay again.",
        "With both leads and buses patched, sweep THROW three times in RUN. Keep a finger at the bottom stop and engage CUT. Reject moved level marks, fresh repeats or a return that follows MOVE in CUT.",
        "Pick for delay endings. Listen specifically for a switch transient at the tail boundary.",
        "TAIL lives just below THROW, with PHASE across the panel under SEND.",
        "The lower right corner holds TAIL after the long sweep. The level pair stays up by itself."),
    "P097-B": Lesson(
        "Play a bass line at IN and a counterline at CLEAN. Raise THROW until MAIN carries the pedal and CUE carries the counterline. Unplug CLEAN to compare against the original bass without changing MAIN.",
        "CLEAN replaces just the comparison branch. Changing Core’s input would also change the pedal drive.",
        "A partially seated plug can break the dry normal and silence the comparison.",
        "Fit the pedal and bus plugs and insert CLEAN between passes. Sweep THROW quickly three times. Reject any change to SEND or BACK marks or a counterline heard on MAIN or PED.",
        "Keep for alternate takes or a cue mix. Check the normal with a silent plug as well as an open jack.",
        "The black CLEAN nut separates PED from MAIN and CUE below the levels. Route that lead first.",
        "CLEAN sits directly above MAIN and CUE. PHASE sits under HPF, clear of MAIN. Reach from the left to replace it while the right hand rides THROW."),
    "P098-Core": Lesson(
        "Split a buffered 1 kHz sine into A and B. Centre FINE. Find the quiet polarity with FLIP, bring LEVEL near the null and nudge FINE while raising RESID slowly. Compare NULL with MATCH before inserting a processor in B.",
        "Listen for a new overtone against the unchanged reference. Core makes a quick listening comparison without A’s additional time trim.",
        "A small path delay can leave a tone even at matched gain. The limiter makes large errors sound deceptively similar.",
        "Patch both paths and monitors. Centre FINE, steady LEVEL and toggle FLIP. Reject any bump to either setting or loss of the centre tick. Verify the best null again at a second frequency.",
        "Start here for audible bleed. Record the split-source floor before blaming a processor.",
        "The two dials share a row below the monitor pair. FLIP stays high beyond the right fader.",
        "FLIP moves to the left of the monitor pair. Lower the hand to adjust gain away from both lever stops."),
    "P098-A": Lesson(
        "Put the slower reference on A and faster copy on B. At 1 kHz trim LEVEL, then work PHASE against FINE while listening on NULL. Test the same settings an octave up.",
        "PHASE adds a small lag on B before both gain terms. It can remove a residue Core cannot trim by gain alone. It cannot advance an already late B.",
        "Stray capacitance can use up much of the few microseconds available.",
        "Centre FINE with both cables fitted. Toggle FLIP while holding LEVEL fixed. Sweep PHASE below the pair. Reject if either dial shifts or the improvement vanishes when the leads are dressed.",
        "Reserve for small, repeatable skew. Swap the two paths to challenge the assumed delay direction.",
        "PHASE forms a third point under LEVEL and FINE. Approach from below after setting polarity.",
        "PHASE drops under LEVEL with its own entry from the bottom. FINE stays to the right for the second hand."),
    "P098-B": Lesson(
        "Compare a 1 V sine at A with 0.9 V at B. Record PEAK, trim the remaining tone by ear, then lower RESID. The recorded difference should survive the monitor fade and decay after the source stops.",
        "PEAK reads rectified error ahead of the limiter. Recording Core’s NULL instead would include every change in monitor gain.",
        "The nominal 100 ms decay smears quick changes. A small peak can disappear into the charger floor.",
        "With both paths and PEAK connected, centre FINE and change FLIP without disturbing LEVEL. Reject any loss of plug access or a PEAK trace that follows RESID or REF.",
        "Pick for logging slow null drift after checking small-signal acquisition against a known error.",
        "PEAK lies between NULL and MATCH. Leave the recorder in the middle while swapping the outside monitors.",
        "The three red sockets end the column. Read down from NULL through PEAK to MATCH while keeping both hands on the trim pair."),
    "P099-Core": Lesson(
        "Pass a quiet phrase through THRU. Add a low triangle at LEVEL, choose gaps and stretch SPACE. Take SEND through a filter, move PROBE from its input to its output and raise LISTEN. Compare the returning bursts on MON.",
        "The return can be auditioned while the source stays fixed. Core leaves the whole attack available for tracing a missing stage.",
        "Local bleed can raise SEEN with PROBE open. An off-band tone can also pass unheard by the detector.",
        "Fit THRU and SEND. Mark LEVEL and reconnect PROBE twice while working LISTEN. Reject a moved mark or blocked grip. With THRU quiet, check for low SEEN at open PROBE, then loop back near 796 Hz.",
        "Start here for tracing. Check the open-probe baseline at maximum injection before trusting an activity indication.",
        "PROBE enters above the gap between SEEN and MON. Reach down from LISTEN to its right-hand monitor.",
        "PROBE starts the return section below SEND. The lowered LISTEN stroke is separated from the upper source pair."),
    "P099-A": Lesson(
        "Insert a quiet noise source into EXT, send short bursts through a resonant patch and follow the return with PROBE. Lengthen SPACE until each tail clears. Unplug EXT to hear the local triangle again.",
        "Swapping in noise excites several resonances at once while retaining Core’s timing. FREQ still sets the internal oscillator.",
        "A leaky normal can leave a pitched whistle under the noise. SEEN still responds to a narrow band.",
        "Keep THRU and SEND fitted. Reseat PROBE twice while adjusting LISTEN, then plug a silent source into EXT. Reject a bumped LEVEL, a caught probe or remaining local tone.",
        "Choose for comparing filter tails. Confirm substitution with silence before interpreting a noise response.",
        "EXT fits between THRU and PROBE in the upper row. Feed it down between SEND and SEEN.",
        "Place the substitute at the very top, so replacing the source need not disturb the lower probe and monitor pair."),
    "P099-B": Lesson(
        "Send bursts through a reverb. Return to PROBE, set SILENT to ALL and find a useful LISTEN level. Move to GAP and stretch SPACE. Hear the decay between injections while watching SEEN on a gate monitor.",
        "SILENT closes MON during injection without closing the detector. In continuous mode GAP keeps MON shut even at zero LEVEL.",
        "A switching spike can sound like the start of a tail. Compare against a quiet probe.",
        "Fit THRU and SEND. Reconnect PROBE twice while riding LISTEN. Reject a changed LEVEL or confusion between the two GAP positions. Try BURST up with SILENT down and verify the closed monitor.",
        "Keep for isolating decay. Check switching noise and detector independence before judging a quiet room.",
        "Find BURST above SILENT at the right edge. The upper lever changes excitation, the lower changes listening.",
        "SILENT sits below LISTEN. BURST stays left beside the clock control, separating the two GAP choices."),
    "P100-Core": Lesson(
        "Feed a variable delay. Set OPEN, CLOSE and WAIT to 10, 20 and 40 ms. Listen for GOOD with a 15 ms return. Lower CLOSE to 14 ms and launch again to hear LATE. Disconnect BACK and launch once more for MISS.",
        "One report per accepted launch distinguishes an early return from an absent one. The endpoints belong to GOOD and a return exactly on the later deadline still counts as LATE.",
        "A stale edge can pose as the next reply. Real threshold skew makes near-boundary classifications uncertain.",
        "Fit all four event leads in order. Move CLOSE toward OPEN while watching the WAIT mark. Reject any movement of WAIT. Restore CLOSE to 20 ms and reconnect BACK. Check OPEN at 10 ms and WAIT at 40 ms. On separate launches, try returns of 9, 15, 25 and 41 ms. Expect EARLY, GOOD, LATE and MISS respectively. Reject crossed outputs or a second report after MISS.",
        "Choose for sorting responses directly into trigger lanes. Check the returned edges with a common clock.",
        "Read four events from left to right under START and BACK. WAIT starts lower across a conspicuous gap.",
        "The deadline sits down and right of the paired edges. Read the four reports down the column after BACK."),
    "P100-A": Lesson(
        "Use a 10–30 ms window and 40 ms deadline. Patch CV to a recorder. Capture a 25 ms reply in RUN, then set HOLD to FIX. Try a late reply and an empty trial. Expect about 1.2 V after settling while event reports continue.",
        "A smoothed voltage remembers the last valid delay through MISS. Unlike the four event pulses it can hold a pitch or cutoff between trials.",
        "Filter settling and supply drift can resemble a changing delay. Freeze affects CV only.",
        "Fit the four events and CV. Move CLOSE toward OPEN with WAIT marked, then reach HOLD without nudging CLOSE. Reject a shifted deadline, changed frozen voltage or lost event. Release and test a new valid return.",
        "Pick for sustained modulation. Check the 12 ms settling target on a recorder first.",
        "HOLD sits below the window near the CV end of the upper sockets. Separate that cable from the event fan.",
        "CV follows the four pulses at the foot of the stack. The opposite lower corner contains HOLD, well below CLOSE."),
    "P100-B": Lesson(
        "Set 10, 20 and 40 ms. Launch an empty trial and raise CLEAR just before timeout. Hold it through another START. Release to quiet and try a fresh 15 ms return after 110 ms. Only the final GOOD should sound.",
        "CLEAR cancels a trial without a false MISS and inhibits launches while high. An unpatched BACK on Core would still produce a timeout.",
        "An abort arriving after the deadline cannot retract an event. On the same captured tick CLEAR wins over launch, return and timeout.",
        "Fit CLEAR and all four event leads. Bring CLOSE near OPEN without moving WAIT. Reconnect CLEAR while watching the marks. Reject a snag or any MISS on a timely abort.",
        "Choose when a transport can stop mid-test. Check the abort boundary on both sides of the deadline.",
        "CLEAR ends the upper input row. Pull it straight down between LATE and MISS, away from WAIT.",
        "CLEAR is the last black socket before EARLY. Keep its loop on the left while pinching the two window edges."),
}
