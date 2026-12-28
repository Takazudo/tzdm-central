# Ordered Key · Core

**Proposed · physical hold · hand and bench tests NOT RUN**

**Curation.** Keep as the simplest three-hit lock. A adds an accent dependency that makes a wrong final hit harder to diagnose.

Use a different sound for MISS and PASS. Change KEY2 once while BUSY is high. Finish the old pattern, then try the new middle stroke after PASS ends.

The first correct hit stores the word and LIMIT. Timeout wins at equality. Simultaneous symbols miss. PASS ignores further strokes while open. RESET overrides even a coincident timeout.

Each slider’s red light follows the setting. Read height for value and watch the patched result for events. At the bottom the lamp may be dark.

Examples give logical ticks only. The 140 µs calculation against a 150 µs command target leaves 10 µs conditionally. Receiver delay, A3/A4 silicon, pull-free levels, fixed write phase and worst execution time remain on hold.

## Compare Compact and Play

Send PASS to a short fill, MISS to a click and BUSY to a monitor. Set LIMIT to 300 ms, OPEN to 50 ms and the keys to A–B–A. Play the word at 0, 100 and 250 ms. While BUSY, change KEY2 to A. The original word should still pass. Try A–A–A next.

Restore A–B–A and keep the outside keys steady with both stroke inputs patched. Flip KEY2 twice quickly while guarding LIMIT. After settling, check the original password. A–A should miss on stroke two. Finish A–B–A at 400 ms and expect a timeout at 300. The late A can start a new word.

Compact saves 4 HP against the 10 HP sketch and 8 HP against Play.

[Signal diagram and 11 front roles](../../C05/P024-Core.md) · [Parts](../../C05/P024-Core.csv) · [Paired movements and signal paths](study.json) · [Drawing review](../review.md)

### Compact · 6 HP

Edit the middle lever in a short horizontal row under the two timers. RESET and BUSY separate the keys from the two stroke rows.

Take A and B downward. Keep RESET apart from the performance leads so a swap cannot erase a partial word. Below the top row read each name above and to the right of its socket.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

30.0 × 128.5 mm · architecture/dimensions.mdx · project panel table

### Play · 14 HP

Read the password across the top, above LIMIT and OPEN. Follow the two left strike sockets to the paired result sockets on their right.

Run both cable columns vertically down the left, leaving the performance side free. Read lower names up and to the right.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

70.8 × 128.5 mm · architecture/dimensions.mdx · project panel table

## What limits the width

Both arrangements retain the same named controls, states and signal branches. The numbers give actual / required mm. Span gives room remaining inside 105 mm. Feature gives the tested threshold. See [motion assumptions](../../panel-tools/README.md) for the model behind each pair.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | iA / neighbour · 0.2 / 0.05 | iA / neighbour · 1 / 0.05 |
| body | iA / support · 0.35 / 0.05 | iA / support · 1.15 / 0.05 |
| column | iA / iB · 16 / 13.68 | iA / iB · 40 / 13.68 |
| drape | iRESET / tKEY1 · 5.30169 / 0.1 | oPASS / tKEY1 · 8.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tKEY3 A / tKEY3 KEY3 · 0.53 / 0.05 | tKEY3 A / tKEY3 KEY3 · 0.53 / 0.05 |
| legend | tKEY1 A / tKEY1 · 0.05 / 0.05 | tKEY1 A / tKEY1 · 0.05 / 0.05 |
| motion | tKEY1 / tKEY2 · 7.2 / 0.1 | tKEY1 / tKEY2 · 10.7 / 0.1 |
| pitch | sLIMIT / sOPEN · 15 / 9.7 | sLIMIT / sOPEN · 23 / 9.7 |
| plug | iA / oPASS · 3.7 / 0.1 | iA / oPASS · 6 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | tKEY1 / tKEY2 · 1 / 0.1 | tKEY1 / tKEY2 · 4.5 / 0.1 |
| screw | sOPEN / M3-1 · 6.25 / 0.05 | iRESET / M3-2 · 14.5 / 0.05 |
| span | tKEY2 / sLIMIT · 54.9845 / 0 | tKEY2 / sLIMIT · 34.6043 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 34.8093 / 12 | jack shoulders · 81.5843 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

### Narrower attempts

The first panel with enough support area for the rear rectangles alone is 4 HP. Keep y and all hardware sizes fixed. Compress only x centres in proportion to trial width. Even with the Play order at 5 HP, column fails at iA / oPASS · 0 / 13.68 mm. Other groupings could change the result.

| HP | Compact trial | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iA / oPASS fails column. | 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). tKEY1 / tKEY2 fails reach. | -0.6667 / 0.1 |
