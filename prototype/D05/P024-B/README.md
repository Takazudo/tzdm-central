# Ordered Key · B

**Proposed · physical hold · hand and bench tests NOT RUN**

**Curation.** Keep for suspense during partial words. Core only indicates BUSY. Confusing CLEAR with every wrong note would fire an unwanted fall.

Stop after the second correct stroke and listen to the filter hold its position. Compare the fall on timeout with the immediate drop in STEP on a wrong stroke.

The first correct hit stores the word and LIMIT. Timeout wins at equality. Simultaneous symbols miss. PASS ignores further strokes while open. RESET overrides even a coincident timeout.

Each slider’s red light follows the setting. Read height for value and watch the patched result for events. At the bottom the lamp may be dark.

Examples give logical ticks only. The 140 µs calculation against a 150 µs command target leaves 10 µs conditionally. Receiver delay, A3/A4 silicon, pull-free levels, fixed write phase and worst execution time remain on hold.

## Compare Compact and Play

Advance a filter from STEP and trigger a falling envelope with CLEAR. Set A–B–A, LIMIT 300 ms and OPEN 50 ms. Play at 0, 100 and 250 ms. Look for nominal 0.8, 1.6 and 2.4 V before loading. Hold the top through PASS, then return to zero.

With leads in both stroke jacks, flip KEY2 twice and verify the original outer positions. Guard LIMIT throughout. Try A–A for MISS and zero STEP without CLEAR. Let A time out for MISS plus CLEAR. Hold RESET from idle for just one CLEAR.

The former 8 HP layout also fits at 7 HP without shrinking the timer pitch. Leaving the jacks in place gives CLEAR only 0.068 mm to the nearest lead. Moving both columns left by 2.5 mm preserves at least 0.3956 mm across all names. At the next size down, two fader grips beside the key stack need at least 5.55 + 11.10 + 10.10 + 4.55 = 31.30 mm across their overlapping strokes. That exceeds the 30 mm available at 6 HP for this grouping.

Compact saves 5 HP against the 12 HP sketch and 7 HP against Play.

[Signal diagram and 13 front roles](../../C05/P024-B.md) · [Parts](../../C05/P024-B.csv) · [Paired movements and signal paths](study.json) · [Drawing review](../review.md)

### Compact · 7 HP

Scan the vertical key column while holding LIMIT. STEP and CLEAR occupy a separate last row below the binary results.

Take A and B downward. Keep RESET apart from the performance leads so a swap cannot erase a partial word. Below the top row read each name above and to the right of its socket.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

### Play · 14 HP

Span the horizontal word above both timers. STEP and CLEAR close the two columns together, well below RESET.

Run both cable columns vertically down the left, leaving the performance side free. Read lower names up and to the right.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

70.8 × 128.5 mm · architecture/dimensions.mdx · project panel table

## What limits the width

Both arrangements retain the same named controls, states and signal branches. The numbers give actual / required mm. Span gives room remaining inside 105 mm. Feature gives the tested threshold. See [motion assumptions](../../panel-tools/README.md) for the model behind each pair.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | tKEY1 / neighbour · 0.66 / 0.05 | iA / neighbour · 1 / 0.05 |
| body | oCLEAR / support · 0.77 / 0.05 | iA / support · 1.15 / 0.05 |
| column | iA / iB · 16 / 13.68 | iA / iB · 28 / 13.68 |
| drape | iRESET / sLIMIT · 7.30718 / 0.1 | oPASS / tKEY1 · 8.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tKEY3 A / tKEY3 KEY3 · 0.53 / 0.05 | tKEY3 A / tKEY3 KEY3 · 0.53 / 0.05 |
| legend | tKEY1 A / tKEY1 · 0.05 / 0.05 | tKEY1 A / tKEY1 · 0.05 / 0.05 |
| motion | sLIMIT / sOPEN · 5.3 / 0.1 | tKEY1 / tKEY2 · 10.7 / 0.1 |
| pitch | sLIMIT / sOPEN · 12 / 9.7 | sLIMIT / sOPEN · 23 / 9.7 |
| plug | iA / oPASS · 5.6 / 0.1 | iA / oPASS · 6 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | tKEY1 / tKEY2 · 0.6 / 0.1 | tKEY1 / tKEY2 · 4.5 / 0.1 |
| screw | tKEY1 / M3-1 · 2.3 / 0.05 | oSTEP / M3-2 · 10.5 / 0.05 |
| span | tKEY1 / tKEY3 · 66.6 / 0 | tKEY2 / sLIMIT · 34.6043 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 50.4714 / 12 | jack shoulders · 85.5102 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

### Narrower attempts

The first panel with enough support area for the rear rectangles alone is 4 HP. Keep y and all hardware sizes fixed. Compress only x centres in proportion to trial width. Even with the Play order at 6 HP, column fails at iA / oPASS · 0 / 13.68 mm. Other groupings could change the result.

| HP | Compact trial | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iA / oPASS fails column. | 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sLIMIT / sOPEN fails reach. | -2.4675 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sLIMIT / sOPEN fails reach. | -0.7611 / 0.1 |
