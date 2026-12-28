# Downbeat Request · Core

**Proposed · physical hold · hand and bench tests NOT RUN**

**Curation.** Keep for single fills. It avoids the second-beat commitment and the chance of leaving TWICE in TWO.

Listen for the difference between a missed beat and an expired request. With no beat arriving, PEND should stay high until EXPIRE runs out. LATE marks the lost cue.

Both thresholds stay live. Allow 25 ms between lever changes, 8 ms to recharge and at least 1 ms away from the beat and expiry edges. A second request cannot refresh a pending one. Beats during PLAY are ignored. CANCEL overrides even playback.

Each slider’s red light follows the setting. Read height for value and watch the patched result for events. At the bottom the lamp may be dark.

## Compare Compact and Play

Put a fill on PLAY, watch PEND and send LATE to a pulse monitor. Patch ASK, BEAT and CANCEL. Set LENGTH to 50 ms and EXPIRE to 500 ms. Lift ARM from REST to ASK before a beat and leave it up. PEND should fall on the beat and only one fill should sound. Return to REST before asking again.

Reach ARM with EXPIRE high and its cap guarded. Bend a lead toward the lever. Return EXPIRE to 500 ms. Try ASK at 0 and 100 ms with beats at 200 and 400. Expect one PLAY. Cancel a new request before the beat, then leave a fresh one for 600 ms with no beat. Expect LATE alone on expiry.

Compact saves 4 HP against the 10 HP sketch and 6 HP against Play.

[Signal diagram and 9 front roles](../../C05/P022-Core.md) · [Parts](../../C05/P022-Core.csv) · [Paired movements and signal paths](study.json) · [Drawing review](../review.md)

### Compact · 6 HP

Find the lone lever by touch below the timing pair. The nearest plugs are CANCEL and PEND. Read the red column down to PLAY and LATE.

Bring the request and clock leads down separately. Leave a loose CANCEL loop outside the throw. Below the top row read each name above and to the right of its socket.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

30.0 × 128.5 mm · architecture/dimensions.mdx · project panel table

### Play · 12 HP

Drop directly from EXPIRE to ARM. Keep LENGTH to its right. Follow the left column from ASK to CANCEL while cueing with the right hand.

Run both cable columns vertically down the left, leaving the performance side free. Read lower names up and to the right.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

60.6 × 128.5 mm · architecture/dimensions.mdx · project panel table

## What limits the width

Both arrangements retain the same named controls, states and signal branches. The numbers give actual / required mm. Span gives room remaining inside 105 mm. Feature gives the tested threshold. See [motion assumptions](../../panel-tools/README.md) for the model behind each pair.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | iASK / neighbour · 0.2 / 0.05 | sLENGTH / neighbour · 0.6 / 0.05 |
| body | iASK / support · 0.35 / 0.05 | iASK / support · 1.15 / 0.05 |
| column | iASK / iBEAT · 16 / 13.68 | iASK / iBEAT · 40 / 13.68 |
| drape | oPEND / tARM · 5.92779 / 0.1 | oPEND / sEXPIRE · 9.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tARM ASK / tARM ARM · 0.6999 / 0.05 | tARM ASK / tARM ARM · 0.6999 / 0.05 |
| legend | tARM ASK / tARM · 0.1362 / 0.05 | tARM ASK / tARM · 0.1362 / 0.05 |
| motion | sEXPIRE / sLENGTH · 8.3 / 0.1 | sEXPIRE / sLENGTH · 8.8 / 0.1 |
| pitch | sEXPIRE / sLENGTH · 15 / 9.7 | sEXPIRE / sLENGTH · 15.5 / 9.7 |
| plug | iASK / oPLAY · 3.7 / 0.1 | iASK / oPEND · 6 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | oPEND / tARM · 2.92779 / 0.1 | sEXPIRE / sLENGTH · 4.5 / 0.1 |
| screw | sLENGTH / M3-1 · 6.25 / 0.05 | iCANCEL / M3-2 · 14.5 / 0.05 |
| span | tARM / sEXPIRE · 54.9845 / 0 | tARM / sEXPIRE · 43.55 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 34.8093 / 12 | jack shoulders · 81.5843 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

### Narrower attempts

The first panel with enough support area for the rear rectangles alone is 4 HP. Keep y and all hardware sizes fixed. Compress only x centres in proportion to trial width. Even with the Play order at 5 HP, column fails at iASK / oPEND · 0 / 13.68 mm. Other groupings could change the result.

| HP | Compact trial | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iASK / oPLAY fails column. | 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iASK / neighbour fails adjacent. | -0.6667 / 0.05 |
