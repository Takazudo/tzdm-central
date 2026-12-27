"""Playing guides. Each change is an independent alternative to Core."""

# Instrument, earlier widths, bank size, Compact, Play, cable route, underlying behavior.
BANKS = {
    "P106": ("Rank", (14, 14, 14), 6,
        "Read each source down from R through IN to G. A gap between voices three and four marks the middle. Clock and reset are below the left pair, LAP and BUS below the right.",
        "Follow the clock stack down the left edge. G sits above IN so the trigger row can be repatched first, with wider space between voices.",
        "Take each upper lead straight down beside the lower name. Fan lower leads away from the shared sockets. Follow the cap straight down to find a trigger even when its drum plays first.",
        "Connect CLK and RST with clock low. Reset clears the list and the first fresh rise takes the first sorted voice. At each new lap the last complete scan supplies a low-to-high order. Group readings within 32 codes of the lowest remaining value and break ties by column number. LAP marks the first slot and each G marks its own source for 2 ms. BUS follows the selected CV at nominal unity."),
    "P107": ("Tollgate", (18, 18, 18), 8,
        "Eight uninterrupted strips let both hands fall straight from LV1 and LV8 to their own sockets. The lower row puts timing on the left and separates IN from DRY.",
        "A wider break divides the destinations into two groups of four. The left stack collects IN and DRY with the clock and position connections.",
        "Route OUT1–8 down below their strips. Keep the outside cords inside the seams and dress DRY away from the OUT row. In Play take the shared bundle left before reaching across.",
        "Reset with CLK low. One is already live and the first rise advances to two. IN splits at the selected level. DRY subtracts only the live sends from the filtered input. Read POS after 1 ms, from 0 V through 4.375 V in nominal 0.625 V steps. Ignore the brief changeover gap."),
    "P108": ("Two Rooms", (12, 12, 14), 5,
        "Reach down from each PAN to its SWP. The timing pair is at lower left. The A and B inputs and L and R outputs occupy a separate staggered bay.",
        "Set the five levers above the tracks. The left stack separates timing from the two stereo pairs. Approach SWP from above to avoid crossing the fader.",
        "Take A and B down past the space between output names. Run L and R below them. In Play run the bundle down the left seam and approach the five pairs from the right.",
        "Reset with CLK low to listen to position one. The first rise plays two. With DIRECT down and PAN low, A goes left and B right. Raising PAN exchanges them. MIRROR up reverses that one weight. The middle mixes equal amounts on both sides. Verify switch sense and let the contacts settle."),
    "P109": ("Return Trip", (12, 14, 14), 4,
        "Put the shared patch down the left side. Read SEND, S and R in one strip. Return plugs are below the sends, where a hand can pull one down and out.",
        "Put the returns first under the tracks. Space the four loops at 18 mm. Separate the clock pair at bottom left from the input and mix below the middle loops.",
        "Tag the two ends of each loop. Drape the upper lead vertically and grip the lower plug by its shell. In Play part the upper return lead from the send below before unplugging.",
        "Hold RST with CLK low for loop one. The next rise selects two. HIT marks each qualified advance. Only the active S receives IN. Raising SEND adds more return at OUT while reducing dry. An empty R takes its own send before the output limiter. A patched zero breaks that normal. Listen for a short gap on a change of address."),
    "P110": ("Hem", (14, 14, 14), 6,
        "The six FADE controls sit above the inputs they leave. Find the lap seam at the right end, with OUT below and timing at the opposite end.",
        "A 15 mm drop marks the final source and its outgoing transition. NEXT and OUT move to the left stack. The end of the row is free for the heel of the hand.",
        "Drop all six source leads vertically under their faders. Keep the final lead inside the rack edge. In Play take NEXT down the left with the clock, away from the lowered sixth source.",
        "Reset with CLK low. The first edge starts one hard without NEXT. The second cuts to two and requests NEXT. A step uses the last full interval to predict its end. Raise its outgoing fader for an earlier start, from a cut at zero to a whole predicted beat at full. An early edge cuts if still waiting or completes a fade once. If late, keep the incoming sound until the edge."),
}

HEM = ("The owner accepted the concept conditionally. The physical NEXT specification remains open. "
       "Keep one rise at every handoff onset. A cut into six followed by a full fade out of six requests two rises at one instant. "
       "The candidate single output cannot deliver that pair or guarantee separations below 3 ms. "
       "Keep both timestamps and the complete travel. No combining, dropping or shifting events. Do not depend on this jack for a count.")

# Patch and gesture, distinguishing feature, proposed rejection, curation.
NOTES = {
    "P106-Core": (
        "Send six distinct CVs to IN1–6 and BUS to a filter. Trigger a kick from G1 and a rim from G6. Set R1 lowest and R6 highest. Lift R1 as you pull R6 below it. Watch the rim cap lead at the next LAP.",
        "The six voices keep their cables while the phrase changes. Use Core over A when every downbeat should take edits automatically.",
        "Cable all twelve lane sockets. Cross R6 and R1 and point straight to G6. Tie R1 and R2 above the others and check they finish in numeric order. Reject a mid-lap change or a missed G6.",
        "Keep as the direct drum editor. Try near-ties with noisy tracks before relying on repeatability."),
    "P106-A": (
        "Patch G4 to a clap and FREEZ to a long gate. Start with R4 more than 32 codes above every other fader so the clap plays last. Hold FREEZ high for two laps. Swap R1 and R6, then lower R4 more than 32 codes below every other fader to clear the tie band. Release FREEZ a beat before the next lap and listen for the clap to play first at LAP.",
        "FREEZ retains an entire order across multiple laps. Core would expose the unfinished fill on the very next pass.",
        "With every lane patched find G6 after crossing the outside caps, then find FREEZ without pulling LAP. Keep the gate high through a boundary. Reject a changed order before a release qualified low at least 100 µs before commit.",
        "Keep for rehearsed fills. A release too close to the boundary can cost another lap."),
    "P106-B": (
        "Use equal input voltages, patch BUS to a meter and RANK to the depth input of a voice. Put R1 low and R6 high. Cross them and compare the new first and last accents at the next LAP.",
        "The second CV reports the captured height on a nominal 0–5 V scale. Core only passes the original source voltage.",
        "Fit IN1–6 and G1–6. Find G6 below the moved cap, then trace RANK separately from BUS. Reject a live accent change between selections or any scaling of BUS by height.",
        "Keep for velocity phrases if the accent settles ahead of G. Check the first hit after reset for a stale value."),
    "P107-Core": (
        "Put 4 V into IN and monitor OUT5 and DRY. Set only LV5 halfway. Look for roughly 2 V on each during five and 4 V dry on six. Now sweep LV1 and LV8 down together and watch POS wrap.",
        "Unlike Return Trip, this leaves each destination free to feed another instrument. There is no return to mix.",
        "Populate both neighbouring slots and all eight outputs plus DRY. Pull both outside caps to zero together five times. Reject a caught finger, an adjacent move or a fifth send that persists on six.",
        "Keep as the baseline splitter. Check idle discharge and load error before judging the balance."),
    "P107-A": (
        "Use a slow CV at IN with 80 ms clocks. Feed OUT1 and OUT5 to two modulation inputs. Set unequal levels. Flip TAIL up to HOLD and lower LV1 and LV8 together after eight. Listen for the first value to refresh only when its address returns.",
        "Held lanes keep their own values between visits. DRY still subtracts only the live taps. The other versions clear idle sends.",
        "With neighbours, OUT1–8 and DRY fitted, try both outside stops together. Switch TAIL down to CLEAR and back up without brushing a middle cap. Reject a retained idle value in CLEAR or a held value leaking into the dry sum.",
        "Keep for CV. Test drift over seven idle steps at 100 ms each. Above that interval retention is unspecified. Check high-frequency loss even in CLEAR."),
    "P107-B": (
        "Route WET through one delay and DRY straight to a mixer. Raise LV5 for a single echo. Bring both outer levels up, then cut them together. Leave OUT5 patched to a meter and compare the fifth slice.",
        "WET adds the sends before the individual drivers. A shared effect needs one cable and the eight local feeds still work.",
        "Patch the full lower bay and all eight sends between neighbours. Pull LV1 and LV8 down together. Remove only OUT5. Reject a change at WET from removing the meter or confusion between WET and DRY.",
        "Keep for a single effects bus. Check phase when recombining both paths."),
    "P108-Core": (
        "Use a low tone at A and a bright one at B. Listen in stereo to L and R. Leave PAN3 low. Flip SWP3 up as the third lamp approaches and hear only that beat trade sides.",
        "One lever reverses a stored balance without losing the fader setting. Choose Core for sharp reversals against B’s softened moves.",
        "Cable both pairs. Hold PAN3 at each stop in turn and flip SWP3 both ways. Reject any brush of PAN3 or change to SWP2 or SWP4. Repeat with identical inputs and listen for a level step.",
        "Keep for stereo percussion. Check centre balance and switch clicks."),
    "P108-A": (
        "Patch two different sounds into A and B and take DIFF to a separate mono channel with headroom for ±8 V. Monitor L and R. Sweep PAN3 through centre. Listen for DIFF to dip while both speakers keep playing.",
        "The difference output isolates the changing stereo image. Core needs a separate subtractor for this patch.",
        "Leave all five audio jacks fitted. At each end of PAN3 flip SWP3 while keeping the adjacent levers still. Reject a disturbed neighbour or a difference signal that fails to reverse polarity. Measure the residual at centre.",
        "Keep for side processing. A small mismatch can spoil the null."),
    "P108-B": (
        "Send contrasting pulses to A and B. Alternate the outer positions. Turn SLEW clockwise while holding PAN3 low. Listen to L and R move after the third lamp switches.",
        "One continuous glide acts on the selected target. The lamps keep marking hard addresses even when a fast phrase never reaches its extremes.",
        "Cable A, B, L and R. Flip SWP3 at both PAN3 limits without moving SWP2 or SWP4. Hold PAN3 and rotate SLEW through its range. Reject a caught knuckle or a lamp that follows glide.",
        "Keep for slower washes. Compare the nominal 1–101 ms time constants with a 10 ms beat before choosing a setting."),
    "P109-Core": (
        "Loop S1–4 back to their own returns. Put a filter in loop three. Monitor OUT and use HIT as the timing reference. Hold SEND3 halfway and pull R3. Listen for dry signal to replace the filtered share.",
        "An empty return preserves that beat through a local normal. Tollgate sends the slice away without receiving it back.",
        "With every loop cabled, remove only R3 while holding the third cap halfway. Reject movement at S3 or loss of the dry beat. Repeat with direct loops and alternate wet and dry to expose attack gaps.",
        "Keep for swapping pedals or processors between phrases. Check insertion transients at the return."),
    "P109-A": (
        "Patch a delay around loop one. Monitor OUT and TAIL separately. Raise SEND1. On beat three listen for the delayed first beat on TAIL while adjusting SEND3 at half travel.",
        "The three inactive returns each contribute a quarter to TAIL. The active return stays on its chosen mix at OUT.",
        "With four loops fitted hold SEND3 halfway and remove R3 without loosening S3 or TAIL. Check the first echo moves out of TAIL when one returns. Reject a wrong plug or a persistent active copy.",
        "Keep for long decays. Check the brief four-return sum during blanking."),
    "P109-B": (
        "Feed a moving filter from S3 and return it at R3. Set SEND3 halfway and patch a gate to BYP. Reset with CLK low to select loop one. Hold BYP high through the first HIT (loop two) and the second HIT (loop three). Listen for dry at OUT. Release BYP while lamp 3 is lit, before the third HIT advances to loop four, to hear the running filter at half mix.",
        "BYP changes the monitor while the sends keep rotating. Turning down four mixes on Core would erase their settings.",
        "Patch all loops. Hold SEND3 halfway and pull just R3 with BYP high. Trace S3 and HIT through another cycle, then release. Reject a stopped send, loose S3 or missing dry normal.",
        "Keep for dropouts and reveals. Listen for a gap when the bypass changes state."),
    "P110-Core": (
        "Alternate bright and dark sources at IN1–6. Monitor OUT. Start with cuts, touch the IN6 shell and raise only FADE6 halfway before the next six. Listen for a soft return to one.",
        "Hem predicts the end of a beat. Two Rooms B smooths a new target after selection instead.",
        "Fit all six sources. Identify FADE6 from IN6 without touching FADE1. Alternate 500 and 250 ms clocks and log every ownership change and NEXT request. Reject an extra advance, lost onset or softened one-to-two join.",
        "Retain conditionally for phrasing. A tempo jump may shorten the handoff."),
    "P110-A": (
        "Start with LOCK low and FADE6 halfway. Hold the sixth input shell while setting the cap. Raise LOCK during the sixth fade. Listen for six alone. Keep clocking, then release ahead of an edge to restart six hard.",
        "LOCK cancels the outgoing move and retains the current owner. Core would finish the handoff on the next edge.",
        "With six sources connected trace IN6 to FADE6 and point to LOCK. Reject an advance while held, a new onset during lock or a restart on one. Repeat from reset with LOCK high and expect silence until release and a fresh clock.",
        "Retain conditionally for a held texture. A late lock may jump back to the previous sound. An issued pulse may finish."),
    "P110-B": (
        "Send PAIR through a bright filter and keep OUT dry at the mixer. Follow IN6 to FADE6 and raise only that cap to full before six. Listen for the incoming first sound alone through the filter.",
        "PAIR exposes only the incoming contribution while OUT keeps the complete crossfade. Core needs a second routing path to colour that edge.",
        "Fit all six leads and both audio outputs. Touch IN6 and sweep FADE6 without moving FADE1. Try an early edge and a late edge. Reject the outgoing sixth sound at PAIR or a dropped incoming signal while waiting after a completed fade.",
        "Retain conditionally for parallel colour. Check for a click as PAIR disconnects on takeover."),
}
