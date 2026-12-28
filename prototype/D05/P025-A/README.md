# Gate Vote · A

**Proposed · physical hold · hand and bench tests NOT RUN**

**Curation.** Choose for a deliberate silence on a crowded downbeat. The continuous dial needs checking near boundaries because a small movement can change the accepted count.

With EXACT at ONLY and NEED at three, let the fourth voice enter for longer than HANG. Take it out again and listen for the full DWELL before the chorus returns.

Allow 25 ms for a switch and at least 8 ms each for a full timing reset and release recovery. Watch the short JOIN pulse on a scope. Recovery within HANG keeps GROUP high without another JOIN. COUNT targets 1.25 V per included high before loading.

Each slider’s red light follows the setting. Read height for value and watch the patched result for events. At the bottom the lamp may be dark.

Turn NEED clockwise from minimum. Aim for 10% of travel for one vote, 35% for two, 65% for three and 90% for four. There are no clicks. Stay more than three percentage points away from the nominal transitions at 20%, 50% and 80%. The standard drawing shows NEED alone. Shaft calibration and scale printing remain on hold.

## Compare Compact and Play

Hold four gates high with all four voters IN. Set NEED to three and EXACT to ONLY. Use DWELL 100 ms and HANG 50 ms. Remove USE3 for a chorus after the dwell. Bring it back. COUNT should rise to full while GROUP drops after HANG. Listen again on MIN.

Keep NEED fixed while changing USE3. Repeat on ONLY with NEED at four for the opposite response. Guard USE3 while switching EXACT. Reject a second JOIN if a brief excess recovers during HANG, or a change to USE2.

[Compact dial study](Compact-NEED.svg) and [Play dial study](Play-NEED.svg) show the proposed four settings. The nominal regions are 0–20%, 20–50%, 50–80% and 80–100%.

Compact saves 6 HP against the 16 HP sketch and 6 HP against Play.

[Signal diagram and 15 front roles](../../C05/P025-A.md) · [Parts](../../C05/P025-A.csv) · [Paired movements and signal paths](study.json) · [Drawing review](../review.md)

### Compact · 10 HP

Find EXACT below NEED and above the two right voters. Follow the four input columns down, then trace the centre JOIN socket.

Route each high down beneath its own switch. Bring the three results out below the voters.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

50.5 × 128.5 mm · architecture/dimensions.mdx · project panel table

### Play · 16 HP

Keep EXACT on the far right away from all four switches. Reach across from the third voter to compare ONLY and MIN while watching COUNT.

Let the four gate leads fall down the left edge. Dress the results below the two timing hands.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

80.9 × 128.5 mm · https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

## What limits the width

Both arrangements retain the same named controls, states and signal branches. The numbers give actual / required mm. Span gives room remaining inside 105 mm. Feature gives the tested threshold. See [motion assumptions](../../panel-tools/README.md) for the model behind each pair.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | iG1 / neighbour · 0.2 / 0.05 | iG1 / neighbour · 1 / 0.05 |
| body | iG1 / support · 0.35 / 0.05 | iG1 / support · 1.15 / 0.05 |
| column | iG1 / oCOUNT · 23 / 13.68 | iG1 / iG2 · 26 / 13.68 |
| drape | iG1 / tUSE1 · 11.3 / 0.1 | iG1 / tUSE1 · 8.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tUSE1 IN / tUSE1 USE1 · 0.65675 / 0.05 | tUSE1 IN / tUSE1 USE1 · 0.65675 / 0.05 |
| legend | tEXACT ONLY / tEXACT · 0.11475 / 0.05 | tEXACT ONLY / tEXACT · 0.11475 / 0.05 |
| motion | sDWELL / sHANG · 7.3 / 0.1 | kNEED / sHANG · 6.65 / 0.1 |
| pitch | sDWELL / sHANG · 14 / 9.7 | sDWELL / sHANG · 16 / 9.7 |
| plug | iG2 / iG3 · 2.7 / 0.1 | oCOUNT / oGROUP · 6 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kNEED / sHANG · 2.5 / 0.1 | kNEED / sHANG · 1.5 / 0.1 |
| screw | kNEED / M3-1 · 8.19713 / 0.05 | sHANG / M3-1 · 16.2269 / 0.05 |
| span | tUSE3 / kNEED · 59.3492 / 0 | tUSE3 / kNEED · 40.9809 / 0 |
| strip | M3 / rail · 2.525 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 40.4709 / 12 | jack shoulders · 106.607 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

### Narrower attempts

The first panel with enough support area for the rear rectangles alone is 5 HP. Keep y and all hardware sizes fixed. Compress only x centres in proportion to trial width. Even with the Play order at 9 HP, column fails at oCOUNT / oGROUP · 0 / 13.68 mm. Other groupings could change the result.

| HP | Compact trial | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iG1 / iG2 fails column. | 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iG1 / iG2 fails column. | 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iG2 / iG3 fails column. | 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). kNEED / sHANG fails reach. | -0.9336 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iG1 / neighbour fails adjacent. | -0.3334 / 0.05 |
