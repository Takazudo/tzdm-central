# Choke Latch · Core

**Proposed · physical hold · hand and bench tests NOT RUN**

**Curation.** Keep for dry, mutually exclusive chops. A can leave audible tails across the same gate break.

Give the two voices different pitches. Trigger both together, reverse AWINS and try again. Listen for the pitch to change while the two LIFE settings stay fixed.

A life starts at opening. A replacement samples GAP once. New hits during that gap replace the pending voice without moving its deadline. Natural timeout also starts a gap, without CUT. KILL clears outputs and pending starts but respects the break.

Each slider’s red light follows the setting. Read height for value and watch the patched result for events. At the bottom the lamp may be dark.

Examples give logical ticks only. The 140 µs calculation against a 150 µs command target leaves 10 µs conditionally. Receiver delay, A3/A4 silicon, pull-free levels, fixed write phase and worst execution time remain on hold.

## Compare Compact and Play

Drive two sustained sounds from OPEN1 and OPEN2 and a click from CUT. Set both LIFE sliders to 500 ms, GAP to 20 ms. Play A at zero, B at 100 ms, then A at 110 ms. Expect a click at 100, both gates low through the break and only voice one back at 120 ms.

Hold GAP at minimum and flip AWINS between fresh simultaneous strikes. Check the winner swaps without moving either life. Repeat the longer break with KILL during silence. Reject a delayed opening or an obsolete B.

Compact saves 3 HP against the 10 HP sketch and 8 HP against Play.

[Signal diagram and 10 front roles](../../C05/P023-Core.md) · [Parts](../../C05/P023-Core.csv) · [Paired movements and signal paths](study.json) · [Drawing review](../review.md)

### Compact · 7 HP

Follow the LIFE pair across to GAP and down to AWINS. OPEN1 and OPEN2 start the two jack lanes, directly above A and B.

Take KILL and CUT down together and keep the voice leads on their numbered sides. Below the top row read each name above and to the right of its socket.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

### Play · 15 HP

Spread the life limits across the top. Drop between them to GAP, beside the tie switch. The left and right stacks align strike and gate by row.

Run both cable columns vertically down the left, leaving the performance side free. Read lower names up and to the right.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

75.8 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

## What limits the width

Both arrangements retain the same named controls, states and signal branches. The numbers give actual / required mm. Span gives room remaining inside 105 mm. Feature gives the tested threshold. See [motion assumptions](../../panel-tools/README.md) for the model behind each pair.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sLIFE1 / neighbour · 0.5 / 0.05 | iA / neighbour · 1 / 0.05 |
| body | iKILL / support · 0.77 / 0.05 | iA / support · 1.15 / 0.05 |
| column | iA / iKILL · 16 / 13.68 | iA / iB · 40 / 13.68 |
| drape | oOPEN2 / tAWINS · 7.06945 / 0.1 | oOPEN1 / sLIFE1 · 11.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tAWINS A / tAWINS AWINS · 0.48 / 0.05 | tAWINS A / tAWINS AWINS · 0.48 / 0.05 |
| legend | tAWINS A / tAWINS · 0.05 / 0.05 | tAWINS A / tAWINS · 0.05 / 0.05 |
| motion | sGAP / sLIFE2 · 4.85 / 0.1 | sGAP / tAWINS · 6.9 / 0.1 |
| pitch | sGAP / sLIFE2 · 11.55 / 9.7 | sLIFE1 / sLIFE2 · 24 / 9.7 |
| plug | iA / iB · 5.6 / 0.1 | iA / oOPEN1 · 6 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sGAP / sLIFE2 · 0.55 / 0.1 | sGAP / tAWINS · 1.65 / 0.1 |
| screw | sGAP / M3-1 · 6.25 / 0.05 | sLIFE2 / M3-1 · 8.28707 / 0.05 |
| span | tAWINS / sGAP · 55.5378 / 0 | sLIFE1 / sLIFE2 · 66.1896 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 35.6 / 12 | jack shoulders · 81.5843 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

### Narrower attempts

The first panel with enough support area for the rear rectangles alone is 4 HP. Keep y and all hardware sizes fixed. Compress only x centres in proportion to trial width. Even with the Play order at 6 HP, column fails at iA / oOPEN1 · 0 / 13.68 mm. Other groupings could change the result.

| HP | Compact trial | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iA / iB fails column. | 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sGAP / sLIFE2 fails reach. | -2.7876 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sLIFE1 / sLIFE2 fails reach. | -1.1451 / 0.1 |
