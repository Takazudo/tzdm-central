# Choke Latch · A

**Proposed · physical hold · hand and bench tests NOT RUN**

**Curation.** Choose for overlapping decay with exclusive gates. A long fade can mask a perfectly good break, so judge gate timing on OPEN as well as by ear.

Start with a short FADE so you can hear the gap. Lengthen the tail until it bridges the silence. Check OPEN1 and OPEN2 separately to tell overlapping tails from overlapping gates.

A life starts at opening. A replacement samples GAP once. New hits during that gap replace the pending voice without moving its deadline. Natural timeout also starts a gap, without CUT. KILL clears outputs and pending starts but respects the break.

Each slider’s red light follows the setting. Read height for value and watch the patched result for events. At the bottom the lamp may be dark.

Examples give logical ticks only. The 140 µs calculation against a 150 µs command target leaves 10 µs conditionally. Receiver delay, A3/A4 silicon, pull-free levels, fixed write phase and worst execution time remain on hold.

## Compare Compact and Play

Feed two gain controls from E1 and E2 and scope the corresponding OPEN gates. Set LIFE1 and LIFE2 to 500 ms and GAP to 20 ms. Turn FADE to 100 ms. Strike A at zero and B at 100 ms. B should open at 120 while the first tail is still audible, near half at 150 ms.

Pinch FADE while guarding GAP. Change FADE during a release. The running tail should keep its captured duration. Reopen A while B decays and check only A restarts. Tie the strikes at minimum GAP and reverse AWINS without nudging either life.

Compact saves 1 HP against the 12 HP sketch and 4 HP against Play.

[Signal diagram and 13 front roles](../../C05/P023-A.md) · [Parts](../../C05/P023-A.csv) · [Paired movements and signal paths](study.json) · [Drawing review](../review.md)

### Compact · 11 HP

Find FADE under AWINS beside the slider bank. The E pair sits below the corresponding A and B inputs, with KILL and CUT last.

Take KILL and CUT down together and keep the voice leads on their numbered sides. Below the top row read each name above and to the right of its socket.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

55.48 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

### Play · 15 HP

Reach between the life limits for GAP and pinch FADE on its right. Read OPEN1 and OPEN2 above E1 and E2 in the red stack.

Run both cable columns vertically down the left, leaving the performance side free. Read lower names up and to the right.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

75.8 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

## What limits the width

Both arrangements retain the same named controls, states and signal branches. The numbers give actual / required mm. Span gives room remaining inside 105 mm. Feature gives the tested threshold. See [motion assumptions](../../panel-tools/README.md) for the model behind each pair.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sLIFE1 / neighbour · 0.5 / 0.05 | kFADE / neighbour · 0.35 / 0.05 |
| body | iKILL / support · 0.77 / 0.05 | iA / support · 1.15 / 0.05 |
| column | iA / oE1 · 16 / 13.68 | iA / iB · 28 / 13.68 |
| drape | oOPEN1 / sLIFE2 · 7.36556 / 0.1 | oE1 / tAWINS · 11.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tAWINS A / tAWINS AWINS · 0.48 / 0.05 | tAWINS A / tAWINS AWINS · 0.48 / 0.05 |
| legend | tAWINS A / tAWINS · 0.05 / 0.05 | tAWINS A / tAWINS · 0.05 / 0.05 |
| motion | sGAP / sLIFE2 · 4.85 / 0.1 | kFADE / sGAP · 5.45 / 0.1 |
| pitch | sGAP / sLIFE2 · 11.55 / 9.7 | sLIFE1 / sLIFE2 · 24 / 9.7 |
| plug | iA / iB · 5.6 / 0.1 | iA / oOPEN1 · 6 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kFADE / sGAP · 0.4 / 0.1 | kFADE / sGAP · 0.3 / 0.1 |
| screw | tAWINS / M3-1 · 5.42525 / 0.05 | sLIFE2 / M3-1 · 8.28707 / 0.05 |
| span | tAWINS / sGAP · 69.2927 / 0 | sLIFE1 / sLIFE2 · 66.1896 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 50.4714 / 12 | jack shoulders · 85.5102 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

### Narrower attempts

The first panel with enough support area for the rear rectangles alone is 5 HP. Keep y and all hardware sizes fixed. Compress only x centres in proportion to trial width. Even with the Play order at 10 HP, reach fails at kFADE / sGAP · -4.6398 / 0.1 mm. Other groupings could change the result.

| HP | Compact trial | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iA / iB fails column. | 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iA / iB fails column. | 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kFADE / sGAP fails reach. | -5.0573 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). kFADE / sGAP fails reach. | -3.6768 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kFADE / sGAP fails reach. | -2.3286 / 0.1 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). kFADE / sGAP fails reach. | -0.9374 / 0.1 |
