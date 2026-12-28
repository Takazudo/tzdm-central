# Gate Vote · B

**Proposed · physical hold · hand and bench tests NOT RUN**

**Curation.** Keep for freezing a chord at the bar line while editing its membership. Core follows live levels and cannot retain a short vote through DWELL.

Set NEED to four. Capture four high gates on POLL and release the keys. Once GROUP opens, take USE3 out before the next poll. Listen for the chorus to stop after HANG.

Allow 25 ms for a switch and at least 8 ms each for a full timing reset and release recovery. Watch the short JOIN pulse on a scope. Recovery within HANG keeps GROUP high without another JOIN. COUNT targets 1.25 V per included high before loading.

Each slider’s red light follows the setting. Read height for value and watch the patched result for events. At the bottom the lamp may be dark.

Turn NEED clockwise from minimum. Aim for 10% of travel for one vote, 35% for two, 65% for three and 90% for four. There are no clicks. Stay more than three percentage points away from the nominal transitions at 20%, 50% and 80%. The standard drawing shows NEED alone. Shaft calibration and scale printing remain on hold.

## Compare Compact and Play

Set NEED to three, DWELL to 100 ms and HANG to 50 ms. Enable every voter. Pulse POLL with all four gates high, then lower the sources. Watch COUNT remain full. Take USE3 OUT for an immediate one-step reduction after settling. Poll again to clear the vote and hear GROUP release.

Guard NEED and toggle only USE3 against a fresh four-high capture at three and at four required. Keep data stable for at least 1 ms either side of POLL. Reject any unpolled change from the sources. Watch for a split capture after a marginal edge.

[Compact dial study](Compact-NEED.svg) and [Play dial study](Play-NEED.svg) show the proposed four settings. The nominal regions are 0–20%, 20–50%, 50–80% and 80–100%.

Compact saves 5 HP against the 16 HP sketch and 5 HP against Play.

[Signal diagram and 15 front roles](../../C05/P025-B.md) · [Parts](../../C05/P025-B.csv) · [Paired movements and signal paths](study.json) · [Drawing review](../review.md)

### Compact · 11 HP

Follow each voter down to its input. The separate black POLL socket ends the red result row at the right, clear of the hand over USE3.

Route each high down beneath its own switch. Bring the three results out below the voters.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

55.48 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

### Play · 16 HP

Trace the four voters down the left. POLL sits below the dial and above the results, away from the four source cables. Test a hanging lead past JOIN.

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
| legend | iPOLL POLL / iPOLL · 0.0572 / 0.05 | tUSE1 IN / tUSE1 · 0.11475 / 0.05 |
| motion | sDWELL / sHANG · 7.3 / 0.1 | kNEED / sHANG · 6.65 / 0.1 |
| pitch | sDWELL / sHANG · 14 / 9.7 | sDWELL / sHANG · 16 / 9.7 |
| plug | iPOLL / oGROUP · 1.7 / 0.1 | oCOUNT / oGROUP · 6 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iPOLL / oGROUP · 1.7 / 0.1 | kNEED / sHANG · 1.5 / 0.1 |
| screw | oCOUNT / M3-2 · 8.66161 / 0.05 | sHANG / M3-1 · 16.2269 / 0.05 |
| span | tUSE3 / kNEED · 59.3492 / 0 | tUSE3 / kNEED · 40.9809 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 50.5371 / 12 | jack shoulders · 106.607 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

### Narrower attempts

The first panel with enough support area for the rear rectangles alone is 5 HP. Keep y and all hardware sizes fixed. Compress only x centres in proportion to trial width. Even with the Play order at 10 HP, reach fails at kNEED / sHANG · -4.5124 / 0.1 mm. Other groupings could change the result.

| HP | Compact trial | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iG1 / iG2 fails column. | 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iG1 / iG2 fails column. | 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iG1 / iG2 fails column. | 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). iG2 / iG3 fails column. | 0 / 13.68 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iG1 / neighbour fails adjacent. | -0.7523 / 0.05 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). iG1 / neighbour fails adjacent. | -0.2668 / 0.05 |
