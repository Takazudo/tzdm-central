"""The two arrangements of each instrument share these performance tests."""
from typing import NamedTuple


class Listening(NamedTuple):
    patch: str
    reject: str
    choice: str
    compact: str
    play: str


NOTES = {
    "P021-Core": Listening(
        "Play a low drum from SOLOA, a thin one from SOLOB and a rim from MATCH. "
        "Feed A and B a repeating 15 ms flam. Park WIDTH at 2 ms and ride WINDOW up through 15 ms. "
        "Listen for the two late drums to give way to a single rim on the second strike.",
        "Rest a finger on WIDTH while crossing the seam in timing. With WINDOW at 20 ms send A at 0 and 10 ms, B at 15 ms. "
        "Expect MATCH at 15 and SOLOA at 30. Exchange sources for SOLOB. Reject a second rim, an early solo or a wider pulse.",
        "Keep for rehearsing together. One motion changes both players’ tolerance equally, whereas B needs two matched settings.",
        "Read each drummer vertically, from SOLO through its input. Keep the result and clear pair low. The short sideways move from WINDOW to WIDTH saves space but can change pulse length by mistake.",
        "Reach up for WINDOW and down for WIDTH. The long diagonal separates two easily confused names. Trace MATCH at the head of the red column."),
    "P021-A": Listening(
        "Patch the two solos to dry hits and MATCH to a clap. Add a left bell on LEAD and a right bell on LAG. "
        "Keep WIDTH at 2 ms and widen WINDOW to 20 ms. Move A from 10 ms ahead of B to 10 ms behind. "
        "The clap should remain while the bell changes side.",
        "Keep the pulse fader still while moving the wait. With all eight leads in, trace both bells and feed one buffered pulse to both inputs. "
        "Expect only MATCH on a tie. A direction pulse there would turn timing uncertainty into a false accent.",
        "Choose for a dialogue where the leader matters. Core saves two cables when only the clap is wanted.",
        "Follow A down to LEAD, then move right to LAG under B. Both describe A relative to B. MATCH stays below the directional pair.",
        "Work WINDOW above WIDTH. Follow the left stack down past the players to MATCH, then compare LEAD and LAG at the foot of the right stack."),
    "P021-B": Listening(
        "Use a 12 ms offset and monitor both solos plus MATCH. Set WIDTH once at 2 ms. "
        "Park WINB at 25 ms and lower WINA to 5 ms. A first should leave two separate hits. "
        "B first should give one MATCH because B can wait for late A.",
        "Put one finger on each wait and reverse the allowances between phrases. Check the result reverses too. "
        "Keep WIDTH fixed. A shorter new allowance must neither retime a waiting strike nor hide an earlier deadline behind it.",
        "Prefer for uneven response times between players. A reveals direction but cannot forgive one side more than the other.",
        "WINA and WINB sit together to the left of WIDTH. Trace the A and B sockets in the same order before sweeping the middle track.",
        "Span the upper waiting pair with two fingers. Drop to the single lower fader only to edit the result. Compare the two solos in the right stack."),
    "P022-Core": Listening(
        "Put a fill on PLAY, watch PEND and send LATE to a pulse monitor. Patch ASK, BEAT and CANCEL. "
        "Set LENGTH to 50 ms and EXPIRE to 500 ms. Lift ARM from REST to ASK before a beat and leave it up. "
        "PEND should fall on the beat and only one fill should sound. Return to REST before asking again.",
        "Reach ARM with EXPIRE high and its cap guarded. Bend a lead toward the lever. Return EXPIRE to 500 ms. Try ASK at 0 and 100 ms with beats at 200 and 400. "
        "Expect one PLAY. Cancel a new request before the beat, then leave a fresh one for 600 ms with no beat. Expect LATE alone on expiry.",
        "Keep for single fills. It avoids the second-beat commitment and the chance of leaving TWICE in TWO.",
        "Find the lone lever by touch below the timing pair. The nearest plugs are CANCEL and PEND. Read the red column down to PLAY and LATE.",
        "Drop directly from EXPIRE to ARM. Keep LENGTH to its right. Follow the left column from ASK to CANCEL while cueing with the right hand."),
    "P022-A": Listening(
        "Set TWICE to TWO, EXPIRE to 500 ms and LENGTH to 50 ms. Use PLAY to strike a tom. "
        "Lift ARM once and watch PEND across beats 200 ms apart. The first hit should leave a second pending. "
        "Return TWICE to ONE after the first hit. The second accepted beat should still play and clear PEND.",
        "Protect TWICE with a fingertip while throwing ARM through a full stroke. Keep all inputs patched. "
        "Delay the second beat beyond EXPIRE and check it still plays. Repeat with CANCEL in the wait. Reject a surviving hit or a third strike.",
        "Keep for paired pickups. Core needs another request. Here a missing second beat can leave a cue waiting, so keep CANCEL accessible.",
        "The two switch tips sit over the first plug tier. Work ARM below EXPIRE and locate TWICE under LENGTH before committing the cue.",
        "Pull the switches away from the plugs into their own lower row. Follow PEND at the top right of the cable bank through both beats."),
    "P022-B": Listening(
        "Feed PASS a steady 2 V peak tone and monitor SEND beside PLAY. Set LENGTH to 50 ms, EXPIRE to 500 ms. "
        "Throw ARM once with ASK, BEAT and CANCEL connected. On the next eligible beat listen for a softened burst with positive polarity. "
        "Compare the sound at two lengths without changing the wait.",
        "Shield EXPIRE while lifting ARM. Leave PASS and SEND dressed together. Cancel during the burst. "
        "PLAY should fall and SEND should soften closed. Listen for clicks and measure residual bleed during silence. A second burst from held ARM fails.",
        "Choose for a prepared sound that needs its own entrance. Core leaves that gain change to a separate instrument.",
        "Grab the lever to the left of the two sliders. The lowest pair carries audio, one black and one red, away from the manual throw.",
        "Use the lower lever below EXPIRE. PASS and SEND terminate the two cable columns to its left. Bend the SEND lead toward REST to test that clearance."),
    "P023-Core": Listening(
        "Drive two sustained sounds from OPEN1 and OPEN2 and a click from CUT. Set both LIFE sliders to 500 ms, GAP to 20 ms. "
        "Play A at zero, B at 100 ms, then A at 110 ms. Expect a click at 100, both gates low through the break and only voice one back at 120 ms.",
        "Hold GAP at minimum and flip AWINS between fresh simultaneous strikes. Check the winner swaps without moving either life. "
        "Repeat the longer break with KILL during silence. Reject a delayed opening or an obsolete B.",
        "Keep for dry, mutually exclusive chops. A can leave audible tails across the same gate break.",
        "Follow the LIFE pair across to GAP and down to AWINS. OPEN1 and OPEN2 start the two jack lanes, directly above A and B.",
        "Spread the life limits across the top. Drop between them to GAP, beside the tie switch. The left and right stacks align strike and gate by row."),
    "P023-A": Listening(
        "Feed two gain controls from E1 and E2 and scope the corresponding OPEN gates. Set LIFE1 and LIFE2 to 500 ms and GAP to 20 ms. "
        "Turn FADE to 100 ms. Strike A at zero and B at 100 ms. B should open at 120 while the first tail is still audible, near half at 150 ms.",
        "Pinch FADE while guarding GAP. Change FADE during a release. The running tail should keep its captured duration. "
        "Reopen A while B decays and check only A restarts. Tie the strikes at minimum GAP and reverse AWINS without nudging either life.",
        "Choose for overlapping decay with exclusive gates. A long fade can mask a perfectly good break, so judge gate timing on OPEN as well as by ear.",
        "Find FADE under AWINS beside the slider bank. The E pair sits below the corresponding A and B inputs, with KILL and CUT last.",
        "Reach between the life limits for GAP and pinch FADE on its right. Read OPEN1 and OPEN2 above E1 and E2 in the red stack."),
    "P023-B": Listening(
        "Patch a muted knock to LOST and sustained tones to OPEN1 and OPEN2. Choose HOLD, both lives 500 ms and GAP 20 ms. "
        "Start A at zero. B at 100 and A at 110 ms should knock twice while A keeps playing. Wait past 520 ms and check neither strike reappears.",
        "Feed a common pulse to both inputs. Keep LOCK stable while flipping AWINS at minimum GAP in FREE. Then restore 20 ms and HOLD. "
        "Start A at zero and try a fresh B at 510 after A times out at 500. Expect B at 520. Reject a LOCK that blocks a gap request or stores a refused attack.",
        "Keep for a protected sustain with audible refusals. Core would cut the held sound, even on a repeat from the same player.",
        "Keep AWINS above LOCK on the right. Follow CUT across from KILL, then find LOST alone on the last tier.",
        "Use the two switches on opposite sides of GAP. LOST ends the right column so a refusal can be repatched without moving the strike leads."),
    "P024-Core": Listening(
        "Send PASS to a short fill, MISS to a click and BUSY to a monitor. Set LIMIT to 300 ms, OPEN to 50 ms and the keys to A–B–A. "
        "Play the word at 0, 100 and 250 ms. While BUSY, change KEY2 to A. The original word should still pass. Try A–A–A next.",
        "Restore A–B–A and keep the outside keys steady with both stroke inputs patched. Flip KEY2 twice quickly while guarding LIMIT. After settling, check the original password. "
        "A–A should miss on stroke two. Finish A–B–A at 400 ms and expect a timeout at 300. The late A can start a new word.",
        "Keep as the simplest three-hit lock. A adds an accent dependency that makes a wrong final hit harder to diagnose.",
        "Edit the middle lever in a short horizontal row under the two timers. RESET and BUSY separate the keys from the two stroke rows.",
        "Read the password across the top, above LIMIT and OPEN. Follow the two left strike sockets to the paired result sockets on their right."),
    "P024-A": Listening(
        "Use A–B–A to open a fill from PASS. Set LIMIT to 300 ms and OPEN to 50 ms. Choose ACC on HARD. "
        "Play at 0, 100 and 250 ms, holding ACC high from 248 to 252 ms. Repeat without accent for MISS. "
        "Set ANY before another phrase to hear it pass unaccented.",
        "Select ACC again. Brace HARD while flicking KEY2 twice with A, B and ACC patched. Leave the outer keys fixed. "
        "Try an accent on the first hit alone and move HARD to ANY during BUSY. Reject a PASS because the requirement was captured on entry.",
        "Choose when a final emphasis should count as part of the word. Core hears the order alone. An accent near the sampling edge needs a fresh test.",
        "Read the keys downward beside the timers. Reach right from KEY2 to HARD and follow ACC to the isolated last socket.",
        "Read the keys across. Move down from KEY2 to HARD without entering the slider strokes. Find ACC between B and RESET in the left column."),
    "P024-B": Listening(
        "Advance a filter from STEP and trigger a falling envelope with CLEAR. Set A–B–A, LIMIT 300 ms and OPEN 50 ms. "
        "Play at 0, 100 and 250 ms. Look for nominal 0.8, 1.6 and 2.4 V before loading. Hold the top through PASS, then return to zero.",
        "With leads in both stroke jacks, flip KEY2 twice and verify the original outer positions. Guard LIMIT throughout. "
        "Try A–A for MISS and zero STEP without CLEAR. Let A time out for MISS plus CLEAR. Hold RESET from idle for just one CLEAR.",
        "Keep for suspense during partial words. Core only indicates BUSY. Confusing CLEAR with every wrong note would fire an unwanted fall.",
        "Scan the vertical key column while holding LIMIT. STEP and CLEAR occupy a separate last row below the binary results.",
        "Span the horizontal word above both timers. STEP and CLEAR close the two columns together, well below RESET."),
    "P025-Core": Listening(
        "Use GROUP for a chorus and watch JOIN and COUNT on a scope. Set NEED to three, DWELL to 100 ms and HANG to 50 ms. "
        "Enable four held highs. Take USE3 OUT. COUNT should fall one step and the chorus should stay. Repeat at four and listen for release after HANG.",
        "Rest a hand on NEED and change only USE3 with all four plugs fitted. Check USE2 stays put. "
        "At three votes required, give three for 90 ms, two for 20 ms, then three. Expect the first JOIN and GROUP at 210 ms. Earlier suggests residual charge.",
        "Keep when extra votes should reinforce the line. A can veto the whole chorus on an extra high.",
        "Move down from each USE lever to its G socket. COUNT and GROUP sit on either side of JOIN in the gaps below. Pinch NEED from the right.",
        "Read the four voters downward. Move right from G3 to USE3, then across to NEED. The output row stays away from the upper dial."),
    "P025-A": Listening(
        "Hold four gates high with all four voters IN. Set NEED to three and EXACT to ONLY. Use DWELL 100 ms and HANG 50 ms. "
        "Remove USE3 for a chorus after the dwell. Bring it back. COUNT should rise to full while GROUP drops after HANG. Listen again on MIN.",
        "Keep NEED fixed while changing USE3. Repeat on ONLY with NEED at four for the opposite response. "
        "Guard USE3 while switching EXACT. Reject a second JOIN if a brief excess recovers during HANG, or a change to USE2.",
        "Choose for a deliberate silence on a crowded downbeat. The continuous dial needs checking near boundaries because a small movement can change the accepted count.",
        "Find EXACT below NEED and above the two right voters. Follow the four input columns down, then trace the centre JOIN socket.",
        "Keep EXACT on the far right away from all four switches. Reach across from the third voter to compare ONLY and MIN while watching COUNT."),
    "P025-B": Listening(
        "Set NEED to three, DWELL to 100 ms and HANG to 50 ms. Enable every voter. Pulse POLL with all four gates high, then lower the sources. "
        "Watch COUNT remain full. Take USE3 OUT for an immediate one-step reduction after settling. Poll again to clear the vote and hear GROUP release.",
        "Guard NEED and toggle only USE3 against a fresh four-high capture at three and at four required. "
        "Keep data stable for at least 1 ms either side of POLL. Reject any unpolled change from the sources. Watch for a split capture after a marginal edge.",
        "Keep for freezing a chord at the bar line while editing its membership. Core follows live levels and cannot retain a short vote through DWELL.",
        "Follow each voter down to its input. The separate black POLL socket ends the red result row at the right, clear of the hand over USE3.",
        "Trace the four voters down the left. POLL sits below the dial and above the results, away from the four source cables. Test a hanging lead past JOIN."),
}
