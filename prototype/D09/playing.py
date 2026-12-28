"""Each entry describes a specific patch, failure test and reason to keep it."""
from typing import NamedTuple


class Take(NamedTuple):
    title: str
    action: str
    listen: str
    reject: str
    choice: str


TAKES = {
    "P041-Core": Take(
        "Put a short flat spot in a sine",
        "Feed A a 100 Hz sine. Put a quiet positive DC level on B and watch JOIN against EDGE. "
        "Set LEVEL halfway and click SHIFT to centre. Pull SOFT down, open WIDTH to a quarter, then raise SOFT.",
        "Look for a short shelf at each rising crossing. Its nominal length is 2.5 ms, falling to 1.25 ms at 200 Hz after settling. "
        "SOFT should round both corners. EDGE marks the arrival even at zero WIDTH.",
        "Fit A, B and a stationary zero on W-CV. Hold SOFT at halfway and drive WIDTH between stops. "
        "Reject a snag on the left lead or a displaced SOFT. Repeat after a pitch jump and check the next several periods for double cuts.",
        "Start here for pitch-following edits. A supplies its own clock, saving a timing patch over the independent trigger version. "
        "Keep the quarter mark approximate until ramp residue and multiplier offset are measured."),
    "P041-A": Take(
        "Cut two waves on a third rhythm",
        "Keep a 200 Hz triangle on A and a quiet drone on B. Centre SHIFT, set LEVEL once and bring WIDTH to half. "
        "Insert a clean 100 Hz sine at TRIG. Raise SOFT with the other finger still on WIDTH.",
        "Expect two A cycles per EDGE. Pull TRIG and the switched tip should restore one arrival per A cycle. "
        "A stopped plugged source should time out to dry A, even with W-CV high. Check the first three returning arrivals.",
        "Patch A, B, W-CV and TRIG. Pin SOFT halfway and sweep WIDTH rapidly both ways. "
        "Trace the timing lead by name without disturbing W-CV. Reject a lost label or an edit still audible after the 19 ms timeout ceiling.",
        "Choose A over Core when accents must stay put through a pitch bend. Avoid noisy timing sources until extra crossings and recovery have been checked."),
    "P041-B": Take(
        "Hear what the other ear loses",
        "Pan JOIN and SWAP apart downstream. Put a 120 Hz sine on A and a contrasting reed tone on B. "
        "Set SHIFT to centre, match the insert with LEVEL, then open WIDTH while easing up SOFT.",
        "A should recede from JOIN and emerge on SWAP. Sum the two at matched gain and compare with A plus the level-scaled B, "
        "including the soft seam. Listen for a moving hole in that sum.",
        "Fit A, B, W-CV and both audio returns. Hold SOFT at mid travel, flick WIDTH to each end and identify SWAP without grabbing EDGE. "
        "Reject if the extra cord catches either finger or swapping the monitored output loses the complementary slice.",
        "Keep B for parallel processing of the discarded fragment. Core offers only the edit and its timing pulse. Gain and phase errors can defeat recovery."),
    "P042-Core": Take(
        "Pull one pitch into two",
        "Allow a second for startup. Feed IN a 1 kHz sine. Set RANGE near its upper end with DEPTH down. "
        "Listen to UP and DOWN separately while sweeping RATE. Bring BLEND from the bottom through centre and monitor BOTH.",
        "At a measured 100 Hz shift, seek 1100 and 900 Hz. BLEND should take BOTH from DOWN through the shared product to UP, leaving the separate outputs steady.",
        "With both outputs patched, turn RATE through its full arc while the other hand centres BLEND. Reject contact with RANGE. "
        "Then sweep IN from 350 to 2500 Hz and record the unwanted image at each output.",
        "Use Core for two independent destinations without an external carrier pair. Defer precise interval work if the oscillator falls short of 100 Hz or the opposite image leaks."),
    "P042-A": Take(
        "Turn a rise into a fall without retuning",
        "Begin with the internal carrier and a 1 kHz sine at IN. Park RANGE high, lower DEPTH and find the two shifts with RATE. "
        "At reduced level replace I with a 100 Hz cosine and Q with its lagging sine partner at equal amplitude. Reverse Q externally.",
        "The stronger peaks should exchange outputs on polarity reversal. Each socket breaks one normal. With both patched the internal controls still tune the disconnected oscillator.",
        "Keep UP and DOWN full. Turn RATE end to end against a stationary RANGE, centre BLEND and trace I and Q independently. "
        "Reject accidental coarse tuning, obscured phase labels or a pitch change from RATE with both external phases fitted.",
        "Choose A when another instrument owns the shift. Core cannot reverse handedness this way. A single replaced phase or a drifting pair may destroy rejection."),
    "P042-B": Take(
        "Grow one more rung above the note",
        "Start with LOOP down. Use a steady 1 kHz input, DEPTH low and a high RANGE. Tune RATE for about 100 Hz of shift. "
        "Raise LOOP slowly while bringing BLEND toward UP. Leave DOWN patched for comparison.",
        "Look beyond the first 1100 Hz peak for a weaker 1200 Hz return. Pull LOOP to remove the repeat. "
        "The return comes from UP before its output resistor, so turning BLEND alone should leave the ladder intact.",
        "Monitor UP and DOWN. Sweep RATE with RANGE untouched, then hold BLEND halfway and pull LOOP to zero without nudging DEPTH. "
        "Reject a missed stop, a self-sustaining tone after input removal or a repeat indistinguishable from carrier leakage.",
        "Keep B for a faint climbing echo in frequency. Prefer Core for clean separation. The bounded return still needs a transient stability check."),
    "P043-Core": Take(
        "Sweep a notch through a chord",
        "Leave SPREAD down. Raise TAP4 alone into WET and compare a slow sine sweep with IN. Lower it, sustain a chord, "
        "match TAP2 to DRY on MIX and move SWEEP. Add TAP4 and TAP6 one by one.",
        "TAP4 by itself should stay roughly level. Equal DRY and TAP2 should lose a moving band around the first pair’s corner. WET excludes DRY.",
        "Fit F-CV and MIX. Watch TAP4, raise TAP6 and move SWEEP in the opposite direction. Reject a changed TAP4 or mistaking SWEEP for a return. "
        "Pause 50 ms after a step before comparing notch depths.",
        "Choose Core for a single continuous source through six stages. SPLIT adds no new gesture here. Check offsets and cumulative gain error before trusting a deep cancellation."),
    "P043-A": Take(
        "Exchange a hollow for an accent",
        "Feed a sustained narrow chord into IN. Leave SPREAD low and match DRY and TAP2. Find a dip on MIX with SWEEP. "
        "Reduce monitoring level, move FLIP from NORM to FLIP and allow 50 ms.",
        "The former dip should fill. Test each wet tap against DRY. Only the second and sixth returns invert. TAP4 should keep its sign.",
        "With F-CV and MIX connected, hold the switch in each settled state in turn. Move TAP6 and SWEEP together while watching TAP4. "
        "Reject a hidden state caption, a moved neighbour or a polarity change at TAP4.",
        "Keep A for changing emphasis at a fixed corner, which Core cannot do in one throw. Check clicks before treating FLIP as a rhythmic switch."),
    "P043-B": Take(
        "Pass the back half to another player",
        "Set SPREAD halfway. Hold 600 Hz at IN, bring up TAP2 and TAP6, then feed SPLIT a 1.5 kHz note. "
        "Sweep both while alternating the two returns on WET. Remove the second lead.",
        "TAP2 keeps the first player. TAP4 and TAP6 now hear one and three sections of the newcomer. Unplugging restores the stage-three feed. DRY remains tied to IN.",
        "Populate SPLIT, F-CV and MIX. Raise TAP6 against a descending SWEEP without touching TAP4. "
        "Reject any lead in the stroke. Try a plugged silent SPLIT and check that only the later returns disappear.",
        "Choose B for independent material under a shared sweep. Core keeps the longer phase history. Check for a transient when the switched normal opens."),
    "P044-Core": Take(
        "Move a consonant across the middle",
        "Patch spoken syllables to VOICE and steady noise to CARR. Start with a quick ATTACK, short DECAY and SHIFT at its click. "
        "Listen to OUT as LOWMID falls and HIMID rises. Then step SHIFT upward.",
        "The noise should follow the brighter consonants. Compare ENV decay against four isolated bursts at VOICE. "
        "With only AIR open, shifting above the bank should silence that destination while ENV can still move.",
        "Fill both source sockets. Read the two middle names aloud, pull LOWMID fully down and push HIMID fully up. "
        "Reject merged names, moved BASS or AIR, or an apparent change in ENV caused solely by SHIFT.",
        "Use Core for a live articulation transfer. Unlike HOLD it always follows the speaker. Broad overlap and the attack threshold can bury quiet consonants."),
    "P044-A": Take(
        "Open high noise with a low drum",
        "Play low bursts at VOICE against broadband CARR. Set ATTACK short and DECAY long enough to hear the tail. "
        "Centre SHIFT and raise BASS alone. At low monitoring level compare NORM with FLIP, then raise SHIFT.",
        "Expect a high hiss in FLIP. The two middle destinations exchange too. Reversal precedes SHIFT, so the remapped top can fall out of range. "
        "ENV should report the same source gesture.",
        "Connect both sources and ENV. In each lever state, lower LOWMID and raise HIMID together while holding the outer settings by eye. "
        "Reject ambiguous state text, a bumped outer control or a reversal that moves the fader identities.",
        "Keep A for contrary motion across the whole spectrum. Core’s adjacent shift cannot send the first band to the fourth. Check switching clicks and destination bleed."),
    "P044-B": Take(
        "Keep a vowel after the breath stops",
        "Start HOLD low. Feed VOICE a sustained vowel and CARR a saw chord. Set response by ear, centre SHIFT and lift HOLD to 5 V. "
        "Stop speaking, trade LOWMID for HIMID, then release the gate.",
        "The captured shape should remain editable. Its lamps and ENV still follow the four fader weights. Release should reveal the live followers, "
        "which continued running behind the hold. Starting high should capture silence until release.",
        "Fit VOICE, CARR and HOLD. While high, take LOWMID to minimum and HIMID to maximum. Reject movement at either outer band or a gate mistaken for ENV. "
        "Watch for a drooping held shape during one warm second.",
        "Choose B for carving a still frame. Core loses the sound as the voice decays. Hold duration remains conditional on leakage and acquisition."),
    "P045-Core": Take(
        "Trade a soft attack for a soft release",
        "Bring GAIN up from zero on a ±2 V square at IN. Leave RASP just open. Start UP low and DOWN high, then exchange their positions "
        "in one gesture. Monitor ROUND and EDGES before listening to MIX.",
        "The long ramp should change sides. Compare 25 and 50 Hz at equal height. Look for the same volts per millisecond, then a fading EDGES trace on each long plateau.",
        "Fit U-CV and D-CV with two stationary zero sources. Reverse the steep side with two fingers while watching RASP. "
        "Reject a moved return or crossed leads that make the direction uncertain. Add positive CV to one side at a time.",
        "Start with Core for independent slopes and a continuous residual. Unlike LOCK it never windows the rasp. Check centring and ringing near the target."),
    "P045-A": Take(
        "Cut the tail without changing the ramp",
        "Use a slow square, bring GAIN up gently and leave RASP halfway. Exchange the two slopes in FREE. "
        "Reduce level and switch to LOCK. Hold UP fixed and advance DOWN while comparing MIX and EDGES.",
        "UP now sets both limits. DOWN and D-CV raise the release threshold, cutting the rasp earlier. "
        "EDGES itself should keep the entire residual and ROUND should retain both rates.",
        "Fill both CV jacks. Reverse the steep side in FREE with RASP still. In LOCK repeat the reach and trace D-CV to the threshold. "
        "Reject a touched lever, unreadable state or alteration of the raw EDGES tail.",
        "Choose A over Core for a gated texture on a symmetric ramp. Avoid slow threshold rides until chatter and release clicks are checked."),
    "P045-B": Take(
        "Mark only the rising limit",
        "Bring GAIN up on a 40 Hz square, set UP slow and DOWN fast, and keep RASP low. Send SIGN to a gate monitor alongside ROUND. "
        "Exchange the slopes, then substitute a gentle triangle.",
        "Look for high only near positive current limiting. A falling limit, a gentle in-range climb and idle should all read low. "
        "Compare gate width with the steepest part of the rise, excluding the settling tail.",
        "Fit U-CV, D-CV and SIGN. Exchange UP and DOWN with two fingers, hold RASP by eye and follow SIGN back from the monitor. "
        "Reject a lead that masks either CV or a gate stuck high after muting IN.",
        "Keep B when the attack should cue another voice. Core offers no event. The threshold senses steering voltage and may miss real limiting or fire on idle offset."),
}
