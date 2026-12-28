# Choke Latch · B

**Proposed · physical hold · hand and bench tests NOT RUN**

**Curation.** Keep for a protected sustain with audible refusals. Core would cut the held sound, even on a repeat from the same player.

Set LOCK to HOLD and tap the other voice in time with the sustain. Listen for LOST on each refused strike. Leave a rest after the sustain to catch any stray restart.

A life starts at opening. A replacement samples GAP once. New hits during that gap replace the pending voice without moving its deadline. Natural timeout also starts a gap, without CUT. KILL clears outputs and pending starts but respects the break.

Each slider’s red light follows the setting. Read height for value and watch the patched result for events. At the bottom the lamp may be dark.

Examples give logical ticks only. The 140 µs calculation against a 150 µs command target leaves 10 µs conditionally. Receiver delay, A3/A4 silicon, pull-free levels, fixed write phase and worst execution time remain on hold.

## Compare Compact and Play

Patch a muted knock to LOST and sustained tones to OPEN1 and OPEN2. Choose HOLD, both lives 500 ms and GAP 20 ms. Start A at zero. B at 100 and A at 110 ms should knock twice while A keeps playing. Wait past 520 ms and check neither strike reappears.

Feed a common pulse to both inputs. Keep LOCK stable while flipping AWINS at minimum GAP in FREE. Then restore 20 ms and HOLD. Start A at zero and try a fresh B at 510 after A times out at 500. Expect B at 520. Reject a LOCK that blocks a gap request or stores a refused attack.

Compact saves 3 HP against the 12 HP sketch and 6 HP against Play.

[Signal diagram and 12 front roles](../../C05/P023-B.md) · [Parts](../../C05/P023-B.csv) · [Paired movements and signal paths](study.json) · [Drawing review](../review.md)

### Compact · 9 HP

Keep AWINS above LOCK on the right. Follow CUT across from KILL, then find LOST alone on the last tier.

Take KILL and CUT down together and keep the voice leads on their numbered sides. Below the top row read each name above and to the right of its socket.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

### Play · 15 HP

Use the two switches on opposite sides of GAP. LOST ends the right column so a refusal can be repatched without moving the strike leads.

Run both cable columns vertically down the left, leaving the performance side free. Read lower names up and to the right.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

75.8 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

## What limits the width

Both arrangements retain the same named controls, states and signal branches. The numbers give actual / required mm. Span gives room remaining inside 105 mm. Feature gives the tested threshold. See [motion assumptions](../../panel-tools/README.md) for the model behind each pair.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sLIFE1 / neighbour · 0.5 / 0.05 | iA / neighbour · 1 / 0.05 |
| body | oLOST / support · 0.77 / 0.05 | iA / support · 1.15 / 0.05 |
| column | iA / iKILL · 16 / 13.68 | iA / iB · 28 / 13.68 |
| drape | oOPEN2 / sGAP · 7.51341 / 0.1 | oCUT / tAWINS · 11.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tAWINS A / tAWINS AWINS · 0.48 / 0.05 | tAWINS A / tAWINS AWINS · 0.48 / 0.05 |
| legend | tAWINS A / tAWINS · 0.05 / 0.05 | tAWINS A / tAWINS · 0.05 / 0.05 |
| motion | sGAP / sLIFE2 · 4.85 / 0.1 | sGAP / tAWINS · 6.9 / 0.1 |
| pitch | sGAP / sLIFE2 · 11.55 / 9.7 | sLIFE1 / sLIFE2 · 24 / 9.7 |
| plug | iA / iB · 5.6 / 0.1 | iA / oOPEN1 · 6 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sGAP / tAWINS · 0.4 / 0.1 | sGAP / tAWINS · 1.65 / 0.1 |
| screw | tAWINS / M3-1 · 5.3 / 0.05 | sLIFE2 / M3-1 · 8.28707 / 0.05 |
| span | tAWINS / sGAP · 70.9242 / 0 | sLIFE1 / sLIFE2 · 66.1896 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 50.4714 / 12 | jack shoulders · 85.5102 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

### Narrower attempts

The first panel with enough support area for the rear rectangles alone is 5 HP. Keep y and all hardware sizes fixed. Compress only x centres in proportion to trial width. Even with the Play order at 8 HP, column fails at iA / oOPEN1 · 0 / 13.68 mm. Other groupings could change the result.

| HP | Compact trial | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iA / iB fails column. | 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sGAP / sLIFE2 fails reach. | -3.3544 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sGAP / sLIFE2 fails reach. | -2.0393 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sGAP / tAWINS fails reach. | -0.752 / 0.1 |
