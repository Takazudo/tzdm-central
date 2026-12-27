# Gate Fingerprint · held comparisons

**Physical hold.** The 0 legend is 0.024 mm from its own swept lever, below the 0.05 mm requirement. Each of the four switches uses that same mark. Moving the whole switch leaves the gap unchanged. Neither position has a selected width. Keep all four target bits. Recheck the proposed two-letter legends on the matching circuit before preparing art.

## P009-Core

Start with Core for an exact rhythmic signature. Keep B for the separate task of measuring resemblance.

Set BIT0 through BIT3 to 1101, newest first. After CLEAR feed DATA values 1, 0, 1, 1. Monitor CV on a filter and MATCH on a drum. Expect 1000, 0100, 1010 and 1101. With all weights full the last CV is nominally 3.75 V and the drum should strike once.

Set the word first. As the oldest note moves through memory, slide AGE2 under BIT2. The lamp follows its weight even when the bit is zero. Changing BIT2 alone cannot shift history.

Patch DATA and MATCH and flip BIT2 at both AGE2 stops. Reject if BIT1 moves or the switch itself fires MATCH. Hold levers stable for 50 ms before the next clock to separate contact bounce from a shifted word.

**Compact trial at 9 HP**

The target word sits above four age weights, with NOW always first. Input sockets gather under the newest end. Run the three input cords between CV and MATCH or outside CV. Keep the two readouts apart.

**Play trial at 14 HP**

Each switch drops below its weight. The oldest pair stays at right while all inputs move left. Hang CLEAR below CLK at left and take MATCH down from the far right.

[Circuit and population](../C02/P009-Core.md)

## P009-A

Keep A for a fill that rewrites just the next incoming gate. Core repeats the word whenever the player repeats the data.

Set 1101, INVERT to ON and all four weights high. Clear and clock 1, 0, 1, 1 for MATCH. Feed another 1. Expect 0110 with 2.5 V instead of the unaltered 1110 at 3.75 V. Follow with a zero to check that the flip expires.

Use the fourth age to locate BIT3, then reach for INVERT. Ride AGE2 and compare its red weight lamp with the actual gated CV. The oldest bit participates in the match even as it is about to leave.

Flip BIT2 at both ends of AGE2 with DATA and MATCH patched. Reject a neighbouring throw. After a match has armed the change, edit the target and allow it to settle. Verify that the pending change still occurs exactly once.

**Compact trial at 9 HP**

INVERT sits below the oldest lane, deliberately outside the four targets. MATCH lies on the same side. Bring CLEAR down between the two outputs. Take MATCH straight down so INVERT remains free above it.

**Play trial at 14 HP**

The word sits below the weight bank. INVERT drops another tier beyond the two output jacks. Route the left input stack and keep the bottom right free for the fill lever.

[Circuit and population](../C02/P009-A.md)

## P009-B

Choose B when a near miss deserves a softer second voice. The exact MATCH remains available for the main accent.

Set target 1101 and MIN near 3.125 V, between two and three nominal agreements. Clear and clock 0, 0, 1, 1 to reach 1100. Expect SCORE near 3.75 V and NEAR high without MATCH. Clear and try 1, 0, 1, 1 for all four agreements. Use SCORE to scale the secondary voice.

Set the threshold once, then work BIT2 and AGE2. The lamp follows weight while SCORE reacts to target switches immediately. Glance at a gate monitor for NEAR, which updates at the next judgement.

With both lower gates patched, flip BIT2 at either AGE2 stop and reach for MIN. Reject a bumped BIT1 or an immediate NEAR change between clocks. Measure the actual logic rail before setting a close threshold.

**Compact trial at 10 HP**

MIN sits at the right of the three incoming sockets. NEAR and MATCH sit between the two voltage outputs. Start with NEAR and MATCH. Drop CLK and CLEAR through the gaps without crossing the threshold knob.

**Play trial at 15 HP**

The lever row moves below the weights. MIN stands just above the output end nearest NEAR. Run the three incoming leads at left. Follow SCORE then NEAR along the output row.

[Circuit and population](../C02/P009-B.md)
