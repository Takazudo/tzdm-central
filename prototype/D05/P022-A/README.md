# Downbeat Request · A

**Proposed · physical hold · hand and bench tests NOT RUN**

**Curation.** Keep for paired pickups. Core needs another request. Here a missing second beat can leave a cue waiting, so keep CANCEL accessible.

Watch PEND between the two replies. If the clock stops after the first hit, use CANCEL before restarting it to avoid a surprise second hit.

Both thresholds stay live. Allow 25 ms between lever changes, 8 ms to recharge and at least 1 ms away from the beat and expiry edges. A second request cannot refresh a pending one. Beats during PLAY are ignored. CANCEL overrides even playback.

Each slider’s red light follows the setting. Read height for value and watch the patched result for events. At the bottom the lamp may be dark.

## Compare Compact and Play

Set TWICE to TWO, EXPIRE to 500 ms and LENGTH to 50 ms. Use PLAY to strike a tom. Lift ARM once and watch PEND across beats 200 ms apart. The first hit should leave a second pending. Return TWICE to ONE after the first hit. The second accepted beat should still play and clear PEND.

Protect TWICE with a fingertip while throwing ARM through a full stroke. Keep all inputs patched. Delay the second beat beyond EXPIRE and check it still plays. Repeat with CANCEL in the wait. Reject a surviving hit or a third strike.

Compact saves 4 HP against the 10 HP sketch and 6 HP against Play.

[Signal diagram and 10 front roles](../../C05/P022-A.md) · [Parts](../../C05/P022-A.csv) · [Paired movements and signal paths](study.json) · [Drawing review](../review.md)

### Compact · 6 HP

The two switch tips sit over the first plug tier. Work ARM below EXPIRE and locate TWICE under LENGTH before committing the cue.

Bring the request and clock leads down separately. Leave a loose CANCEL loop outside the throw. Below the top row read each name above and to the right of its socket.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

30.0 × 128.5 mm · architecture/dimensions.mdx · project panel table

### Play · 12 HP

Pull the switches away from the plugs into their own lower row. Follow PEND at the top right of the cable bank through both beats.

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
| drape | iCANCEL / tARM · 5.52206 / 0.1 | oPEND / sEXPIRE · 9.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tTWICE TWO / tTWICE TWICE · 0.63275 / 0.05 | tTWICE TWO / tTWICE TWICE · 0.63275 / 0.05 |
| legend | tTWICE TWO / tTWICE · 0.10485 / 0.05 | tTWICE TWO / tTWICE · 0.10485 / 0.05 |
| motion | sEXPIRE / tARM · 7.8 / 0.1 | sEXPIRE / sLENGTH · 8.8 / 0.1 |
| pitch | sEXPIRE / sLENGTH · 15 / 9.7 | sEXPIRE / sLENGTH · 15.5 / 9.7 |
| plug | iASK / oPLAY · 3.7 / 0.1 | iASK / oPEND · 6 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iCANCEL / tARM · 2.52206 / 0.1 | sEXPIRE / sLENGTH · 4.5 / 0.1 |
| screw | sLENGTH / M3-1 · 6.25 / 0.05 | iCANCEL / M3-2 · 14.5 / 0.05 |
| span | tARM / sEXPIRE · 55.55 / 0 | tARM / sEXPIRE · 43.55 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 34.8093 / 12 | jack shoulders · 81.5843 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

### Narrower attempts

The first panel with enough support area for the rear rectangles alone is 4 HP. Keep y and all hardware sizes fixed. Compress only x centres in proportion to trial width. Even with the Play order at 5 HP, column fails at iASK / oPEND · 0 / 13.68 mm. Other groupings could change the result.

| HP | Compact trial | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iASK / oPLAY fails column. | 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iASK / neighbour fails adjacent. | -0.6667 / 0.05 |
