"""Listening instructions and layout differences. Each option starts from Core."""
from typing import NamedTuple


class Study(NamedTuple):
    listen: str
    gesture: str
    reject: str
    choice: str
    compact: str
    play: str


NOTES = {
"P081-Core": Study(
    "Mult a synchronous 2 V peak bass note to IN1–3. Open A, B, C and TRIM. Fade REJECT up while listening to DIF1 and then DIF2. Both should nearly disappear while AVG keeps playing. Add a pick attack to IN1 and listen for its quieter inverted image in DIF2 and DIF3.",
    "Watch the three red caps line up. Pin C with one finger and push REJECT with another. Release C and back TRIM off against the top of the REJECT stroke.",
    "Wire all three pairs and AVG. Fail if the hand drags C or if the three residuals fail to cancel when summed at full rejection. A delayed copy can spoil the null.",
    "Start with Core for a group that shares a backing voice. Unlike the external reference version it needs no fourth feed, and unlike AB mode its fully subtracted outputs should add to silence.",
    "Three equal lanes sit above their inputs. Follow each one half a pitch right to its difference. AVG sits apart under the wider gap to REJECT.",
    "Read each incoming voice and its residual across one row. The dropped right stroke and high TRIM form a separate subtraction strip."),
"P081-A": Study(
    "Send the same 2 V peak tone down all three lanes at full gain. Set both subtraction controls full. Insert an in-phase 1 V copy at REF. Each difference should return at about half amplitude. A silent plug should bring back all three voices while AVG stays local.",
    "Set TRIM once. Keep a fingertip on C, push REJECT to the stop and glance at the REF cord before repatching. Hold REJECT while trimming a mismatched reference.",
    "Patch all eight sockets. Reach REF with the C and REJECT caps level. Reject if either cap moves, AVG follows the insert or a silent cord behaves like an empty jack.",
    "Choose A to subtract a dedicated backing stem without altering the local monitor. Reject a delayed or unrelated stem if it adds an echo instead of removing the bed.",
    "The fourth column is a reference pair. Find black REF above red AVG, beyond the three source lanes.",
    "The bottom patch row puts the override beside the still-local monitor. The hand can change the stem from the left while riding the low right stroke."),
"P081-B": Study(
    "Send matching 3 V peak pulses into IN1 and IN2. Start C down, A and B up, TRIM and REJECT full. Move OMIT from ALL to AB. AVG should climb from two to three volts. DIF3 should carry the negative mean even before you raise C.",
    "Glance at AB, brace C and move REJECT alone. Raise C against the rejection, then hold REJECT and fine-tune TRIM for the quietest DIF1.",
    "Cable all pairs and AVG. Throw OMIT under the level bank. Reject a brushed cap or any change in AVG from moving C in AB. Keep opposite peaks below the ±9 V difference budget.",
    "Keep B for a featured third singer against two backing voices. Core lets that singer move the reference. AB keeps it independent while still subtracting from the solo.",
    "OMIT is below the source trio. C remains in the same row as A and B so it still reads as a playable lane.",
    "The lever sits under C instead of between the other gains. Follow row three to DIF3 before trying AB."),
"P082-Core": Study(
    "Use a sustained stereo chord. Set LEAN at its click, leave WIDTH open and oppose BASS low and AIR high. Move SPLIT upward to pull more of the chord into the centre. Check a second time with a 1 V peak opposed sweep and equal widths. Listen for a notch on SIDE.",
    "Hold AIR while turning SPLIT, then move both caps apart. Rest a finger on LEAN and throw MONO to MONO and back to ST. Watch the centre tick on release.",
    "Cable L, R, LEFT, RIGHT and SIDE. Fail on a disturbed click, an interrupted SIDE or a hollow spot at equal widths. Give the crossover 100 ms to settle.",
    "Start with Core to test complementary width. It keeps the original high difference with no replacement or reversal and makes a unity sweep easy to judge.",
    "Adjacent strokes invite a two-finger fan. SPLIT and MONO share the right column, with LEAN below the switch.",
    "SPLIT lies between the opposed strokes. The monitor switch moves below the right hand, away from the frequency sweep."),
"P082-A": Study(
    "Feed an opposed 100 Hz drone at 1 V peak, SPLIT high, BASS up and AIR down. Insert a bright short note at SIDEIN and lift AIR. Hear the note widen over the retained low drone. The insert passes its entire spectrum, so filter that note upstream for a treble-only effect.",
    "Set TRIM first. Open AIR against BASS, then hold AIR as you lower SPLIT. Glance at the inserted lead and check MONO twice with LEAN parked at the click.",
    "With both stereo pairs patched, pull SIDEIN and restore it while watching AIR. Fail if the cap moves, LEAN slips or the low drone disappears with the plug.",
    "Use A when the upper image needs its own rhythm. A silent insert removes the native upper residual, unlike closing the entire spread with MONO.",
    "SIDEIN extends the input row past WIDTH. The extra jack stays below the monitor hand.",
    "The insert terminates the left rail, below the width CV. SPLIT separates the original low band from the replacement level."),
"P082-B": Study(
    "Use a slow opposed sweep at 1 V peak with the crossover near 1 kHz. Open both bands, switch CROSS from NORM to REV and compare SIDE below 100 Hz and above 10 kHz. Expect little low change and nearly reversed treble phase. MONO leaves only mid at LEFT and RIGHT, so this opposed sweep should cancel there. SIDE stays live through the audition and still carries the CROSS change.",
    "Set LEAN at zero. Move AIR against BASS and set SPLIT under the held upper stroke. Leave CROSS in REV and toggle MONO twice with a finger guarding LEAN.",
    "Wire both stereo pairs. Check both state names after each throw. Fail if the wrong switch moves, the lower band reverses too or MONO changes SIDE.",
    "Keep B for swapping upper placement without an external source. Equal widths in REV change phase through the crossover, so use Core for an unchanged stereo reference.",
    "CROSS sits to the right of MONO. Read the two upper states before the A/B listen.",
    "CROSS belongs under the band hand on the left. MONO is across the panel beside LEAN, isolating the listening check."),
"P083-Core": Study(
    "Patch SEND1 to RETA and SEND2 to RETB. Feed IN a 100 Hz tone at 2 V peak. Start both switches at NOR with DRY down, SEND and both trims open and FXA and FXB matched. Flip INVA to INV, wait 80 ms and trim ALEV for a quiet SUM. Bring DRY up to hear the original again.",
    "Read the red return levels, then reach INVA with a finger still on ALEV. Repeat INVB with BLEV and bring the two wet caps back together.",
    "With both loops filled, reject a bumped FXB or DRY, a cord across either lever or a persistent direct-loop residual. Processor latency can defeat a null even at equal levels.",
    "Start with Core for subtracting one processor from another. Both sends follow the same source even when a return changes sign.",
    "The two send trims sit beneath their wet faders. Their levers form the last row before the cables. DRY and common SEND have a separate right column.",
    "Move the polarity levers up against the two wet strips and put trims underneath. Each send faces its return across the left rail."),
"P083-A": Study(
    "Patch each loop through a different effect. Select SER and listen to B carry A’s texture. Lower FXA and move INVA from NOR to INV. The texture should survive on B because ORDER takes RETA before polarity and return level. PAR should restore the original drive.",
    "Set SEND low enough for two passes. Compare the wet caps, then hold ALEV while switching INVA. Keep BLEV stable under INVB. Read PAR or SER before restoring DRY.",
    "Fill both loops. Throw ORDER, wait 80 ms and reach INVA from ALEV without moving ORDER, FXB or DRY. Fail if closing FXA starves SEND2. Cascaded SEND gain can surprise.",
    "Pick A for a chain that can return to parallel during a phrase. Unlike a patch from SUM it can feed A onward without recirculating B.",
    "ORDER sits under SEND beside the two sign switches. Read the three-letter route before touching the right lever.",
    "ORDER moves above SEND. The larger gap between the B strip and this drive column separates routing from sign changes."),
"P083-B": Study(
    "Give both returns sustained tails and leave a dry attack audible. Key DUCK with alternating +5 V and −5 V peaks, 30 ms each and a second apart. Both tails should fall together while the attack stays put. Remove the key and listen for full recovery.",
    "Set SEND and DRY once. Pair FXA with FXB to match the tails. Check INVA against ALEV and INVB against BLEV between key hits, watching the caps stay still.",
    "Patch both loops and DUCK. Set INVB to NOR, INVA to INV and trim ALEV without moving FXB or DRY. Fail if a key lead blocks the throw or dry falls with wet. Fast repeated peaks may keep the tails down.",
    "Choose B when clear attacks matter more than changing route. The key acts after the wet sum, leaving both send settings intact.",
    "DUCK extends the return row past IN on the dry side. Trace the key separately so it is never mistaken for a third return.",
    "A fourth left row isolates DUCK below the source. Keep its lead there while reaching the upper polarity switches."),
"P084-Core": Study(
    "Send a steady note to IN. With SPILL and ANGLE down, DEPTH fully positive and CURVE short, feed ORBIT a slow 0–5 V ramp. Listen for NW, NE, SE, SW and NW again. Stop the ramp and raise SPILL as you repeat the path by hand.",
    "Watch ANGLE, add SPILL with a second finger and try reversing DEPTH against a held position. Park between corners and keep a finger on ANGLE while repatching SW.",
    "Connect all four corners. Reject reversed rear order, a displaced cap during the SW change or a jump between settled endpoint levels. Overdrive parks at an end instead of wrapping.",
    "Start with Core for one moving source and its own quieter opposite. It tests the travel law without a second sound masking a bad handover.",
    "Read the rear row half a pitch right of the front. Keep SW left of SE and ORBIT over IN beside the square.",
    "The true rectangle sits below the source rail. DEPTH moves beside the map and both strokes clear the SW hand."),
"P084-A": Study(
    "Put a low note at IN and a bell at REAR. Park the main image at NE with ORBIT idle. Raise SPILL and listen for the bell at SW at roughly half its input peak at full travel. Insert silence there and hear the bell disappear while NE persists.",
    "Set CURVE for a short glide. Balance ANGLE and SPILL together, then vary DEPTH under a held angle. Trace the corners clockwise and change SW without losing that angle.",
    "Cable the map, ORBIT and REAR. Check SW against the REAR lead and watch the cap. Fail if the opposite voice crosses into the main bank or opening the normal silences NE.",
    "Keep A for two identifiable sounds travelling opposite each other. Core can only spread a copy. Check peaks when the two overlap.",
    "REAR is the far black input next to ORBIT, clear of both red rear destinations. The second output row steps right.",
    "REAR ends the source stack above the square. Follow the vertical west side to SW before unplugging the bell."),
"P084-B": Study(
    "Run the four corner feeds and monitor L and R separately. Park at SW with SPILL low and turn FOLD on. L should favour the west side. Sweep to SE and listen for R to take over. Turn FOLD off while the four corners continue.",
    "Set CURVE once. Hold ANGLE while adjusting DEPTH and then SPILL. Check the FOLD position, trace clockwise and unplug SW with the sweep hand still in place.",
    "Cable all six outputs. Fail if a stereo lead obscures SW, FOLD mutes a corner or either mean swaps front and rear sides. A stereo check loses front-to-back information.",
    "Use B for rehearsing four feeds on a stereo desk. Verify the west and east means separately before trusting the audition.",
    "The folded pair runs down the far right below FOLD. The four red corner jacks stay to the left of the two black inputs.",
    "Put L and R under the two dials, outside the rectangular map. The lever is above the map, away from the SW reach."),
"P085-Core": Study(
    "Feed three different pulses to INA–C. Bring A, B and C up, BED down, HOLD short and FADE fast. Hold all three keys in ABC. Release A then B half a second apart. Listen for B then C without fresh edges. Repeat with a slow fade and reverse ORDER mid-claim.",
    "Match B and C by their caps. Keep a finger on BED as you change ORDER, then guard FADE during a second throw. Glance at BUSY on an external gate monitor.",
    "Fill all six inputs and both outputs. Reject a hidden priority marking, any shift in HOLD or FADE or a missing successor. A long release tail can imitate a stuck key.",
    "Start with Core to hear each policy change immediately. Unlike LOCK it always follows current extended requests, even during a fade.",
    "Read each key half a pitch right of its track. BED and ORDER share the right edge beyond the three competing voices.",
    "Read each track beside its key. ORDER sits below BED, beyond the two time controls and well away from all six leads."),
"P085-A": Study(
    "Let B claim the mix, assert LOCK and wait 50 ms. Release B, request A and C, then change ORDER to CBA. B should remain forward. Drop LOCK after a second. C should take over without another edge. Locking an empty bank should leave all faders audible.",
    "Set short HOLD and fast FADE. Match B and C, brace BED and flip ORDER during LOCK. Watch BUSY and check FADE by touch during a second reversal.",
    "Plug every key plus LOCK. Reject loss of the state labels, a disturbed timing setting or an early handover. Repeat after a cold start with LOCK high to expose a stale winner.",
    "Keep A to freeze a verse while cueing the next one. It holds the requests and order together. BUSY alone cannot identify the frozen winner.",
    "LOCK extends past BUSY on the upper row. Enter the key bank from below to avoid grabbing the status lead.",
    "LOCK lies under BUSY at the foot of the key rail. Read across to ORDER before releasing the snapshot."),
"P085-B": Study(
    "Feed three distinct 1 V peak tones. Open all three levels, lower BED and choose slow FADE. Hold the three keys and reverse ORDER. Listen to REST for the suppressed voices. Recombine equally loaded SUM and REST and compare with the idle mix.",
    "Set HOLD short. Balance B and C, turn ORDER under a steady BED finger and guard FADE on the return throw. Watch BUSY while listening for the complementary fade.",
    "Populate all three pairs and all outputs. Reject a bumped time dial, a concealed ORDER or a dip in the reconstructed mix. Check matching before blaming the fade.",
    "Pick B to send the background to its own effect. Core would discard that portion. Raising BED reduces what REST can deliver.",
    "REST extends beyond BUSY. SUM sits one row lower between those red sockets so the two audio cables can leave separately.",
    "REST follows SUM down the programme column. The status gate remains on the key side of the fourth row.")
}
