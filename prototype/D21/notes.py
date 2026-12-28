"""Playing notes for the individual options. Each variant starts from Core."""

# Title, original widths (Core, A, B), lamp and response, challenge for both fronts.
BANK = {
    "P101": ("Relay", (12, 12, 12),
             "The lit V fader owns the live CV. A new CLK after an empty lane or NEXT anywhere can reserve another note. HIT follows playback by 1 ms and lasts 2 ms. With a WAIT cable, let that lane hear low after it starts, then a new rise. On overload the queue drains and the last lamp blinks at 4 Hz until reset.",
             "Fill WAIT2 and WAIT4, add WAIT3 between them. Sweep V3 and pulse NEXT with the other hand. Reject if a cue masks V2 or V4, or a finger catches WAIT3."),
    "P102": ("Splice", (14, 14, 14),
             "Start at BED with all MIX faders down. The lamp follows the selected insert after a brief return to dry. Raise its fader for more insert. LAP gives a 2 ms pulse only across 6 → 1.",
             "Fill all six inserts and BED. Hold MIX5 at the dry stop while pulling IN5. Reject a blocked last millimetre or any motion on MIX4 or MIX6."),
    "P103": ("Anchor", (12, 12, 12),
             "Read the active AMT by its lamp. Each weight applies after selecting WAVE or the plugged LAND. A confirmed plug at entry gives a 2 ms FIX pulse even at zero volts. Mid-step changes can reroute CV without a new pulse.",
             "Leave WAVE and FIX connected. Put AMT1 down and AMT2 halfway. Steady AMT2 while changing LAND1 twice. Reject a cord brushing the second cap or obscuring its setting."),
    "P104": ("Guest List", (12, 14, 14),
             "A high ASK admits a lane. Empty sockets follow YES up or NO down. Each CLK scans cyclically from the next lane, up to four tests. The winner lights and its V is captured. HIT marks a win, SKIP an empty scan. On SKIP the last lamp, cursor and CV stay put even if that fader moves.",
             "Cable ASK1 and ASK3. Keep one finger on V2, throw YES2 in rhythm with the other and check both leads. Repeat with the lever down. Reject hidden states or an accidental pitch change. Finish throws at least 8 ms before the deciding edge."),
    "P105": ("Keyholes", (14, 14, 14),
             "The DEP lamp identifies the active envelope. A full step replaces an empty KEY. Depth times the bounded key gives the removed fraction in duck mode. OPEN follows smoothed gain at 5 V for unity. Its readout needs an external meter.",
             "Patch IN and all six keys. Sweep DEP3 end to end, steady its cap and remove KEY3 alone while watching OPEN. Reject a mistaken audio pull, a neighbour nudge or a lost view of the meter."),
}

# Patch, comparison and curation, extra test, Compact route, Play route.
NOTES = {
    "P101-Core": (
        "Send CV to filter cutoff and HIT to the filter envelope. Leave NEXT empty and patch only WAIT3 in the cue bank. Hold the drummer’s gate high before stage 3. Count four more clocks with V3 lit. Let the gate fall and strike again. Listen for one new attack as V4 lights.",
        "Lead with this one for a duet. Unlike Guest List it can prolong the current sound indefinitely. A high level mistaken for a fresh edge would erase the pause.",
        "Override run. Patch a trigger to NEXT. Fill WAIT2 and WAIT4, then patch WAIT3 between them. Keep WAIT3 low. Clock to 2 and pulse WAIT2 to reach 3. "
        "Sweep V3 and pulse NEXT with the other hand. V4 should light with one new HIT. Reject a masked V2 or V4 mark or a snag on WAIT3.\n\n"
        "Separate hold run. Reset, unplug NEXT and leave only WAIT3 patched in the bank. Hold WAIT3 high before entering 3. "
        "V3 must stay lit through four more clocks. Drop WAIT3 low, then raise it again. Only then should V4 light with one new HIT.",
        "Find NEXT between RST and HIT below the centre cue. Bring the override in from below to keep the five voltage marks visible.",
        "Run NEXT down the left between reset and HIT. The centre strip has a straight drop to WAIT3 for a late cue."),
    "P101-A": (
        "Drive a second voice’s gate from PARK. Plug WAIT3 and WAIT4, clock into three and raise V3 slowly. Cue four, then five. Listen for one continuous second voice through both waits, ending on five.",
        "Keep A for sustained harmony. Core’s short HIT cannot hold that voice. Watch for a false release when two occupied lanes touch.",
        "Leave PARK patched at the far end and check for a gate gap on 3 → 4.",
        "PARK finishes the lower row after CV. Feed the adjacent waits down through the stagger and take the long gate out to the right.",
        "Take PARK from the foot of the left stack. Keep the two gate cords left of the waiting pitches."),
    "P101-B": (
        "Clock a bass line and plug a silent lead into WAIT3. Set LIMIT near the centre of sector three before arrival. Turn it up to eight while V3 sounds. Count three further clock rises this time and eight on the next visit.",
        "Keep B for a drummer who sometimes leaves space. Core would wait forever. A stopped CLK also stops the deadline, so keep NEXT within reach. Standard drawings omit the eight sector numbers. Set by counting clocks pending scale review.",
        "Repeat with a cue on the last count. Demand one HIT, then test the setting by counting clocks with no cue.",
        "Set LIMIT above V3 and approach it over the top. Route the clock below the waits and leave the centre free for NEXT.",
        "Move the deadline hand to the high right corner across from the clock. Keep NEXT on the left for an independent escape."),
    "P102-Core": (
        "Hold a chord at BED, put a brushed noise at IN5 and listen to OUT. Raise MIX5 only as the fifth lamp appears. Return it to dry before pulling the lead. Raise it on the next lap and hear the chord remain.",
        "Start here for an occasional accent. Keyholes can attenuate a chord but cannot trade it for a new sound. Check for a bump at half travel with identical signals on BED and IN5.",
        "Sweep with equal feeds and compare the middle to both ends.",
        "Trace IN5 down to the socket just above the output pair. Drop the chord cord from the central BED gap away from the insert pulls.",
        "Approach the lower fifth socket from below. Its fader also steps down. Keep BED on the left under reset."),
    "P102-A": (
        "Send BED a held vowel and IN5 a click. Pan OUT left and REST right through a mixer. Raise MIX5 while five repeats. The click should move left as the vowel moves right.",
        "Choose A for two destinations. A split copy of Core would fade the same way on both. Listen for a stray click in REST as both paths approach BED at the changeover.",
        "Swap OUT and REST with IN5 still full. Repeat the ride and confirm the image reverses.",
        "Take OUT and REST as the final pair at bottom right. Fold the two cords together below the sixth strip.",
        "Listen down the left column from OUT to REST. Route the pair left, well away from the low fifth insert."),
    "P102-B": (
        "Leave IN5 empty and play a pad through BED. Start DARK down at BED. Raise MIX5, then flip to CUT before beat five. Fill IN5 with a short clap and hear it replace the gap.",
        "Feature B for deliberate rests. Unlike Core a missing cable can mute a slice. A mode change also touches every other empty lane, with possible bleed or switching clicks.",
        "Throw DARK both ways with MIX5 up and IN4 sounding. Only an empty source should change its normal.",
        "Reach above the middle strips for DARK. Feed BED from below and keep the dry end of MIX5 clear for a last-minute recovery.",
        "Move the mode lever above the high-numbered lanes. Bring BED from the left and pull the dropped fifth lead straight down."),
    "P103-Core": (
        "Feed a slow 0–5 V triangle to WAVE and a grounded source to LAND1. Send CV to a filter and FIX to a kick. Raise all five amounts. Listen for a closed filter and kick together once per lap, then unplug LAND1.",
        "Lead with Core for a repeatable downbeat inside a drift. Relay waits for an event here, while Anchor changes the value and keeps time. A grounded plug must still register.",
        "Repeat with WAVE at 2 V. Expect 0, 2, 2, 2, 2 V and one FIX per lap at full amounts.",
        "Drop LAND1 below the leftmost amount. Bring WAVE through the wide central gap and FIX out beside CV.",
        "The first landing hangs lower than its neighbours. Pull from below with WAVE and FIX routed down the left column."),
    "P103-A": (
        "Alternate a steady 2 V WAVE with grounded LAND1 and LAND3. Open all amounts. Turn GLIDE clockwise and scope CV. The rises into two and four round off while the fall onto three stays sharp.",
        "Keep A for a soft rebound with a hard accent. A slew after Core would round every edge. Check that slow release never follows the next fixed note.",
        "Pin AMT1, turn GLIDE to its longest setting and compare the 1 → 2 and 2 → 3 edges at 10 ms.",
        "Set GLIDE above the middle weight before reaching for LAND1. Route FIX down from the lower right.",
        "Separate the top-right release hand from the low first patch. Take the moving feed and trigger away to the left."),
    "P103-B": (
        "Put 4 V into WAVE and 1 V into LAND1. Start AMT1 and AMT2 halfway. Send CV and FREE to two meters. On one compare about 0.5 V against 2 V, then raise AMT1 and watch both move.",
        "Choose B for two related filter lines. Splitting Core would copy the landing into both. Listen for a notch on FREE when CV lands.",
        "Leave FREE connected beside CV while exchanging LAND1. Check that only CV takes the new source.",
        "FREE sits just past CV. Fan the three red returns down and right to leave the first two landings accessible.",
        "Take FREE from below CV on the left. Let its cord drop outside the long reach to LAND1."),
    "P104-Core": (
        "Set only YES1 and YES3 up. Patch an irregular gate to ASK2 and send CV to a voice with HIT as its attack. Listen for two between one and three only when permission is high. Disable all four and route SKIP to a rim sound.",
        "Use Core for omissions that keep the beat. Unlike Relay it can jump past a silent lane. A switch thrown too late may miss the snapshot.",
        "After eight refusals expect eight SKIPs and steady CV. Admit only four and listen for one HIT.",
        "Follow V2 down through YES2 to ASK2. The switch row sits above the plug field. Exit SKIP and HIT separately below it.",
        "Approach the permission row from the top over the pitches. Feed the four requests down and clocks out to the left."),
    "P104-A": (
        "Set every V halfway. Patch WHO to a stepped timbre selector. Admit only four, refuse twice, then admit only two. Check for 4, 4, 4, 2 V on WHO against a steady pitch.",
        "Keep A when equal pitches need distinct colours. Core’s pitch cannot identify their source. A return to zero on SKIP would select the wrong timbre.",
        "Watch WHO through both refusals while changing the held winner’s fader.",
        "WHO is the rightmost red socket beside CV below the vote row. Drop the two voltage cords together.",
        "Pull WHO from the base of the clock column. Pair it with CV on the left while voting above the tracks."),
    "P104-B": (
        "Admit only one. Take ALL high for two edges. Enable four as well as one and release ALL before the next edge. Follow the lamps through one, two, three, four and listen for uninterrupted attacks.",
        "Choose B for short straight fills. Core would require four live permission changes. Resuming from a hidden cursor would repeat one early.",
        "Hold ALL through the YES2 change, then release it with all ASK low. Check for SKIP on the first free scan.",
        "Patch ALL beside reset before touching the middle levers. Let that lead hang between request strips and keep SKIP to its right.",
        "Give ALL the third socket on the left. The free hand can flip YES from above without crossing the override."),
    "P105-Core": (
        "Play a drone through IN. Send a pluck envelope to KEY3 and monitor OUT. Raise DEP3 until the pluck carves out a dip. Remove KEY3 at full depth and listen for a whole missing step.",
        "Start with Core for sidechain rhythm. Unlike Splice it follows an envelope during the slice. An overdriven key must never reopen the gain beyond silence.",
        "At full depth sweep KEY3 from 0 to 6 V. Expect OPEN to hit its floor by 5 V and stay down.",
        "IN sits in the lower row on its own between reset and the red pair. Drop the drone lead below the keys and meter OPEN beside OUT.",
        "Give the drone the third left socket. Split the keys into two trios, leaving DEP3 at the inside edge of the first."),
    "P105-A": (
        "Route a pad through IN with all depths down. Flip LIFT up. Bring DEP3 halfway and send 2 V to KEY3. Look for about 1 V at OPEN. Return to DUCK and expect about 4 V on the same beat.",
        "Keep A for revealing a single slice from silence. Core would require ducking the other five. An empty key still supplies a full step and can unexpectedly open one.",
        "Return to LIFT and unplug KEY3 at half depth. Look for about 2.5 V after settling and check both lever legends.",
        "Flip LIFT from above the third and fourth depths. Keep the meter and drone cords low and separate.",
        "The high right lever faces the left audio feed across the two trios. Bring the envelope down from the inner third socket."),
    "P105-B": (
        "Patch IN with a sustained tone, KEY3 with a short envelope and TAKE to a delay. Monitor OUT directly. Push DEP3 up, then listen for the removed fragment returning after the dip.",
        "Keep B for echoes that answer the dry line. OPEN on Core carries only a control voltage. Check the sum before the delay because unequal loading can spoil cancellation.",
        "Monitor TAKE and OUT dry, then pull KEY3. At full depth the entire third slice should move to TAKE.",
        "Walk right from OPEN to OUT to TAKE on the low row. Route the delay send right and the incoming tone down.",
        "Group the return cords below IN at left. The break after depth three separates the key pull from the delayed audio send."),
}
