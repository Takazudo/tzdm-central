"""Listening instructions for independent versions. Each row starts from reset."""

# Name, previous HP, lamp and operating cues, Compact, Play, cable routing.
BANKS = {
    "P116": ("Afterglow", (14,14,14),
        "The red light reads the tail scaled by its DEC setting. A fully lowered fader can look dark on a hit. Watch HIT for the dry pattern and MIX for the mean of all six envelopes. Reset drains every tail.",
        "Follow each DEC straight down to ENV. CLK and RST sit below the first two gaps, MIX and HIT below the last two.",
        "Read ENV across a single low line. Timing and the two shared outputs move into the left column.",
        "On Compact, bring the six ENV leads forward before dropping them past the lower plugs. Check the bend and collar clearance with every lead fitted. On Play dress the shared leads down the left edge. Keep the lower stops free."),
    "P117": ("Needlework", (12,14,12),
        "The red lamp shows the REP setting, dark at the foot even for a single stroke. It cannot confirm ON or count events. Read the scale after lifting your finger. After reset allow a first beat of one strike if enabled. Each new clock cancels the old queue.",
        "Trace REP down to ON. CLK and RST enter below the first pair. HIT, ACC and END leave together on the right.",
        "Mute from above the REP bank. Read the five sockets in one column on the left, with timing above the three destinations.",
        "Run the clock pair down separately from the three voice leads. On Play pull the left bundle aside before flipping ON1. Leave all five sector scales clear."),
    "P118": ("Bowline", (12,14,12),
        "Red light shows each V setting, dark at zero. Follow RAW to see the selected target and BOW to hear the approach. Clockwise GL slows it. BOW keeps following RAW after the first NEAR pulse. Each visit allows one pulse, even between equal steps. Reset clears the glide and inhibits NEAR.",
        "GL1 and GL3 sit one level above GL2 and GL4. Look down the same axis from V before pinching the staggered dial.",
        "A straight upper row puts GL above V with 18.7 mm between shafts. Follow the left sockets down from CLK and RST to the three results.",
        "Dress inputs straight down and take RAW, BOW and NEAR away below the last grip on Compact. Keep the left bundle against the seam on Play."),
    "P119": ("Letterpress", (12,12,12),
        "W1 through W5 shorten WIDTH to keep each digit visible. Red light follows the setting, dark at the foot. GATE shows the actual predicted opening. Set widths before CLK. The first prediction is 500 ms, then each uses the last complete period. Reset clears the route and waits for TEXT low.",
        "Read W1 to W5 across the uninterrupted top bank. Set timing at lower left. TEXT feeds the staggered row of GATE, PASS and GAP.",
        "The gap before W4 separates the last two beats by touch. Read down the left side from timing through TEXT to GATE.",
        "Drop TEXT between the output labels on Compact. Take the timing leads down the outside of Play. Trace PASS and GAP as a pair before closing a beat."),
    "P120": ("Heelprint", (12,14,12),
        "Red light shows the V setting, dark at the foot. It does not follow the held A or B. Give CLK at least 6 ms high and low, keep REL steady through 2 ms after the fall and listen before storage drift matters. Reset clears both notes and the permission to answer.",
        "Read V down to the matching REL. The odd answers sit higher. The two output pairs read DOWN with A, then UP with B.",
        "Pinch REL above the matching V. The dials share one line at 18.7 mm pitch. Trace press and release separately from the left.",
        "Drop both pairs of voice leads below the tuning hand on Compact. Take the timing pair down the left of Play. Keep the V3 to REL3 axis clear.")
}

# Patch and gesture, musical distinction, proposed rejection, recommendation, Compact cue, Play cue.
NOTES = {
"P116-Core": (
    "Clock CLK at 100 ms intervals. Send ENV1 to a low drum VCA and ENV2 to noise. Hold DEC2 low, raise DEC1 and ride DEC3 with ENV3 opening a second noise band. Listen for the low drum under both.",
    "Choose this over CUT when every decay should survive the next attack. A second lap should renew the first crest without stacking charge.",
    "Fit all six ENV leads and monitor MIX. Hold DEC1 high and DEC2 low. Sweep DEC3 both ways. Reject if a cable moves or a neighbour shifts. Compare two slow tails over two laps for an excessive MIX peak.",
    "Start here for overlapping percussion. Check recharge consistency before trusting a dense roll.",
    "A long open gap below DEC keeps the lowest stop away from the six plugs.", "Use the free middle space to rest the hand between rides."),
"P116-A": (
    "Run ENV5 and ENV6 into two ringing voices and use HIT for a click. Raise DEC5 and DEC6. Lift CUT1 before the next lap. Listen for six to stop at one while five carries through.",
    "Core leaves both tails alive. Here the arriving column owns the cut, so six can ring until the seam without shortening five.",
    "Cable every ENV. Keep DEC1 high and DEC2 low while riding DEC3. Touch DEC1 and CUT1 together, then switch to RING. Reject a brushed fader, a hidden MIX legend or a cut of five instead of six.",
    "Keep for a closed and open drum pair. Prove the wrap direction with a slow clock first.",
    "CUT sits between DEC and ENV. Reach below DEC1 to silence six.", "Set CUT above the tracks before bringing the fingers down to DEC."),
"P116-B": (
    "Patch a stepped 1 V then 4 V accent into PEAK. Hold each value through the clock guard. Send odd ENV outputs to bright voices and even ones to dark voices. Raise DEC1 and listen for the quiet tail behind a loud two.",
    "Use this instead of CUT for changing attack weight while older tails keep decaying. An empty PEAK gives nearly full scale. A plugged zero asks for silence on the new visit.",
    "Run all six leads and PEAK. Keep DEC2 low and DEC1 high while sweeping DEC3. Reject a snag, a moved PEAK plug or a jump on an older tail when the accent changes.",
    "Keep as the dynamics option if a zero accent really clears a previously loud stage.",
    "PEAK fills the centre gap between RST and MIX.", "Patch PEAK third down, above the two shared outputs."),
"P117-Core": (
    "Drive a hat from HIT, its level from ACC and a rim from END. Set REP to one through five and turn ON2 and ON4 off. After a settling lap listen for nine hats and three rims. Restore four for thirteen hats.",
    "Unlike Letterpress this creates extra strokes from CLK alone. ACC falls across a burst. A singleton gets full accent and END together.",
    "Park REP4 just inside four and operate ON4 twice between visits. Reject a different restored count or an obscured number. Shorten a five-hit beat halfway and check that no old strike follows the new attack.",
    "Lead with the mute test. It exposes a count that shifts under a quick finger.",
    "The lower ON row faces the performer above the clock and voice row.", "The fingers can drop onto ON4 without passing the count."),
"P117-A": (
    "Set REP4 to five, patch HIT to a shaker and END to a rim. With a steady 100 ms beat, turn LEAN clockwise through even spacing. The middle deadline should move from 28 to 52 ms while the last stays at 80 ms, before common latency.",
    "Choose this over FLIP for a timing change. The continuous centre mark means even spacing. One or two strokes have no inner hit to move.",
    "Hold ON4 off while turning LEAN. Put REP4 near the four to five line, restore ON4 and check the count. Reject a brushed track, lost centre mark or last strike that moves with LEAN.",
    "Keep for dense rolls. Compare five strokes against two before attributing silence to a fault.",
    "Find the shared LEAN dial above REP3.", "Approach LEAN from below the final two tracks."),
"P117-B": (
    "Set four hits on three and four, patch ACC to a VCA over a HIT-driven hat and listen to END on a bell. Leave FLIP3 down and lift FLIP4. The fourth group should climb from soft to loud into the bell.",
    "The accents reverse without moving the strokes as LEAN would. One strike stays full strength in either position.",
    "Rest REP4 near a boundary. Toggle ON4 off and back while touching FLIP4. Reject a count change, a shifted END or a mistaken change to FLIP3. Compare RISE and FALL with one hit too.",
    "Keep if the opposing lever rows can be distinguished during a fast mute.",
    "FLIP above REP shapes the accent. ON below REP handles rests.", "Mute above the count and reach below for the less frequent accent reversal."),
"P118-Core": (
    "Send BOW to oscillator pitch, RAW to a scope and NEAR to a bell. Set an equal low pair at one and four and a high two. Turn GL2 up while speeding the clock until two bends past without a bell.",
    "Unlike SNAP this lets the distance and time decide every attack. Equal neighbours can still give two bells if the voltage is already close.",
    "With all outputs patched, maximise V2 and pinch GL2 across the missing-bell threshold. Reject any movement of V2 or GL1. Slow down and listen for exactly one bell on each equal visit.",
    "Keep as the reference glide. Check chatter at the edge of the arrival band.",
    "Reach the lower second dial between the first and third grips.", "Pinch above the high V2 stop from the top edge."),
"P118-A": (
    "Patch RAW and BOW to a two-channel scope and NEAR to a short pluck. Make a long glide into two. Pulse SNAP during the bend, with at least 4 ms high and low. Leave the clock clear of the 2.8 ms fast track. Expect a jump and a pluck.",
    "BAND can bring the pluck forward while leaving pitch alone. SNAP moves the pitch itself. A second forced arrival in this visit earns no second pluck.",
    "Maximise V2, turn GL2 and follow the SNAP lead with the other hand. Reject a snag or bumped V2. Pulse once before arrival and once after it and listen for a duplicate NEAR.",
    "Keep for synchronising a late slide to a drum. Check acquisition and the once-only flag together.",
    "Find SNAP at the right end of the input row.", "Find SNAP between reset and RAW on the left."),
"P118-B": (
    "Patch BOW to pitch and NEAR to a woodblock. Compare RAW and BOW on a scope. At a missed target hold GL2 and open BAND clockwise until the woodblock speaks. The pitch curve should stay the same.",
    "Unlike SNAP the wider test can count a near miss. Closing and reopening it during an already counted visit cannot add another attack.",
    "Cable all outputs. Raise V2 fully, trim GL2 through a miss and widen BAND with the other hand. Reject a shifted target or changed BOW trace for the same GL2 setting.",
    "Retain as a second attack pattern if the band can be ridden without steering pitch.",
    "The single dial at the top controls all four arrivals. All five leads leave at the bottom.", "Find BAND below the bank, away from the four glide dials."),
"P119-Core": (
    "Clock at 400 ms and feed busier pulses to TEXT. Trigger a bright hat from PASS and a dull one from GAP. Close W4 before the fourth clock and hear that whole beat go dull. Watch GATE as you reopen it.",
    "Needlework makes a roll. This keeps each incoming strike intact and changes its destination. A strike begun inside stays bright through window closure.",
    "Patch TEXT, PASS and GAP. Locate W4 on cue without reading the next label. Reject a moved W3. Hold TEXT across closure, then compare fully open and shut beats for a second onset.",
    "Start here for complementary rhythms. Check a sustained strike before trying short ticks.",
    "Read the 4 at the foot of the second track from the right.", "Follow GATE down to the two destinations on the left."),
"P119-A": (
    "Use a 400 ms beat. Set W4 near a quarter opening and raise BACK4 to END. Patch TEXT to a fast stream and listen to PASS against GAP. The bright group should move to roughly the last 100 ms.",
    "Core opens on the downbeat. END puts the pickup against the predicted end, so an early new clock can cut the window short while a held strike finishes.",
    "Cable both voices and TEXT. Touch W4 and BACK4 together, close W4 and reopen to a quarter. Reject a confused digit or reversed END and START. Hold TEXT from 360 to 440 ms and check for one uninterrupted PASS.",
    "Keep for pickups with steady time. Audition a tempo jump before using the end as a cue.",
    "BACK is the row between the widths and inputs.", "Set END above W4. PASS and GAP finish the left column."),
"P119-B": (
    "Open W4 fully. Feed a long strike to TEXT with SWAP low and raise SWAP while it sounds. Release TEXT and strike again inside the same window. Listen for PASS then GAP while GATE stays high.",
    "This changes the destination at the next leading edge. BACK would change the window itself. Keep each SWAP level stable for at least 200 µs.",
    "Patch all four inputs and both destinations. Close W4 without brushing W3, then raise SWAP and send a new hit. Reject a split held hit, a lifted GATE or a displaced SWAP cord.",
    "Use for call and response when one external gate should exchange voices mid-pattern.",
    "SWAP sits to the right of TEXT above the output pair.", "SWAP follows TEXT in the column. PASS and GAP sit together below W1 and W2."),
"P120-Core": (
    "Take A and DOWN to a bass voice and B and UP to a high ping. Play CLK by hand. Hold the third press, tune REL3, then let go. The bass should keep its original note as the answer changes.",
    "Unlike a second sequencer, both voices use the same address. Changing the hold length places the ping without advancing the row.",
    "With both pairs fitted, hold three and touch V3 while turning REL3. Reject any moved press setting. Repeat with RST during the hold. Expect no orphan UP and then a complete first pair.",
    "Keep first for a player controlling phrasing with gate length. Listen for drift on the slowest answer.",
    "Find REL3 above and left of REL4, on the V3 line.", "Trace DOWN, A, UP and B down the left edge."),
"P120-A": (
    "Sound an answer on two and lift MUTE3. Play the third press, retune REL3 and let go with the switch stable for at least 50 ms. Listen for the bass alone and check that B keeps the previous note.",
    "Unlike DEFER the missing answer is discarded. Set PLAY before the next third release to hear the new tuning.",
    "Patch both pairs, hold three and touch MUTE3 while turning REL3. Reject a moved V3 or a mistaken fourth lever. Check both an omitted UP and the normal fourth answer.",
    "Keep for deliberate rests only after testing the tight six-plug row and both lever positions.",
    "Mute above V and tune below. All six jacks share a single bottom line.", "Set MUTE below V. The upper dials let the other hand stay on REL3."),
"P120-B": (
    "Patch DEFER low before reset. Play two complete gates with answers near 2 and 3 V. Set the second on REL3 while holding three after a lead-in press. Pulse DEFER twice well after the last fall. Expect just the newer answer on the first pulse.",
    "MUTE forgets a release. DEFER keeps the newest completed one until delivery. Leave the cable fixed, allow at least 5 ms between pulses and stay clear of the storage changeover. Unpatched releases play directly.",
    "Monitor A and B with DOWN and UP. Touch V3 while retuning REL3. Reject a bumped press setting. With waits under half a second, check for premature UP, a stale 2 V answer or another UP on the empty pulse.",
    "Hold for the queue experiment. Check presence sensing with a real patched zero before relying on it.",
    "DEFER is third across above the voice pairs.", "DEFER follows reset. UP and B leave below the first two tracks, apart from DOWN and A.")
}
