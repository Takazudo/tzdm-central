# Downbeat Request · B

**Proposed · physical hold · hand and bench tests NOT RUN**

**Curation.** Choose for a prepared sound that needs its own entrance. Core leaves that gain change to a separate instrument.

Listen to SEND against a quiet, continuous tone from the same source. Move LENGTH between cues and listen at both ends of the burst for clicks.

Both thresholds stay live. Allow 25 ms between lever changes, 8 ms to recharge and at least 1 ms away from the beat and expiry edges. A second request cannot refresh a pending one. Beats during PLAY are ignored. CANCEL overrides even playback.

Each slider’s red light follows the setting. Read height for value and watch the patched result for events. At the bottom the lamp may be dark.

## Compare Compact and Play

Feed PASS a steady 2 V peak tone and monitor SEND beside PLAY. Set LENGTH to 50 ms, EXPIRE to 500 ms. Throw ARM once with ASK, BEAT and CANCEL connected. On the next eligible beat listen for a softened burst with positive polarity. Compare the sound at two lengths without changing the wait.

Shield EXPIRE while lifting ARM. Leave PASS and SEND dressed together. Cancel during the burst. PLAY should fall and SEND should soften closed. Listen for clicks and measure residual bleed during silence. A second burst from held ARM fails.

Compact saves 5 HP against the 12 HP sketch and 5 HP against Play.

[Signal diagram and 11 front roles](../../C05/P022-B.md) · [Parts](../../C05/P022-B.csv) · [Paired movements and signal paths](study.json) · [Drawing review](../review.md)

### Compact · 7 HP

Grab the lever to the left of the two sliders. The lowest pair carries audio, one black and one red, away from the manual throw.

Bring the request and clock leads down separately. Leave a loose CANCEL loop outside the throw. Below the top row read each name above and to the right of its socket.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

### Play · 12 HP

Use the lower lever below EXPIRE. PASS and SEND terminate the two cable columns to its left. Bend the SEND lead toward REST to test that clearance.

Run both cable columns vertically down the left, leaving the performance side free. Read lower names up and to the right.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

60.6 × 128.5 mm · architecture/dimensions.mdx · project panel table

## What limits the width

Both arrangements retain the same named controls, states and signal branches. The numbers give actual / required mm. Span gives room remaining inside 105 mm. Feature gives the tested threshold. See [motion assumptions](../../panel-tools/README.md) for the model behind each pair.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | iASK / neighbour · 0.7 / 0.05 | sLENGTH / neighbour · 0.6 / 0.05 |
| body | iPASS / support · 0.77 / 0.05 | iASK / support · 1.15 / 0.05 |
| column | iASK / iBEAT · 16 / 13.68 | iASK / iBEAT · 28 / 13.68 |
| drape | oPEND / sEXPIRE · 8.07442 / 0.1 | oPEND / sEXPIRE · 9.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sLENGTH LENGTH / oPEND PEND · 0.602 / 0.05 | tARM ASK / tARM ARM · 0.6999 / 0.05 |
| legend | tARM ASK / tARM · 0.1362 / 0.05 | tARM ASK / tARM · 0.1362 / 0.05 |
| motion | sEXPIRE / sLENGTH · 5.9 / 0.1 | sEXPIRE / sLENGTH · 8.8 / 0.1 |
| pitch | sEXPIRE / sLENGTH · 12.6 / 9.7 | sEXPIRE / sLENGTH · 15.5 / 9.7 |
| plug | iASK / oPLAY · 5.6 / 0.1 | iASK / oPEND · 6 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sEXPIRE / tARM · 1 / 0.1 | sEXPIRE / sLENGTH · 4.5 / 0.1 |
| screw | sLENGTH / M3-1 · 6.25 / 0.05 | iPASS / M3-2 · 10.5 / 0.05 |
| span | sEXPIRE / sLENGTH · 71.9998 / 0 | tARM / sEXPIRE · 43.55 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 50.4714 / 12 | jack shoulders · 85.5102 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

### Narrower attempts

The first panel with enough support area for the rear rectangles alone is 4 HP. Keep y and all hardware sizes fixed. Compress only x centres in proportion to trial width. Even with the Play order at 6 HP, column fails at iASK / oPEND · 0 / 13.68 mm. Other groupings could change the result.

| HP | Compact trial | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iASK / oPLAY fails column. | 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sEXPIRE / tARM fails reach. | -2.1786 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sEXPIRE / tARM fails reach. | -0.6144 / 0.1 |
