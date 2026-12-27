# Near Unison · Core

**Proposed · physical hold · hand and bench tests NOT RUN**

Play a low drum from SOLOA, a thin one from SOLOB and a rim from MATCH. Feed A and B a repeating 15 ms flam. Park WIDTH at 2 ms and ride WINDOW up through 15 ms. Listen for the two late drums to give way to a single rim on the second strike.

CLEAR flushes waiting hits and truncates outputs. Use at least 8 ms between rises on each side. An exact deadline can still pair. The wait freezes on arrival and WIDTH on decision. Overlapping pulses on one output merge.

Keep for rehearsing together. One motion changes both players’ tolerance equally, whereas B needs two matched settings.

Each slider’s red light follows the setting. Read height for value and watch the patched result for events. At the bottom the lamp may be dark.

## Try both fronts

Rest a finger on WIDTH while crossing the seam in timing. With WINDOW at 20 ms send A at 0 and 10 ms, B at 15 ms. Expect MATCH at 15 and SOLOA at 30. Exchange sources for SOLOB. Reject a second rim, an early solo or a wider pulse.

Examples give logical ticks only. The 140 µs calculation against a 150 µs command target leaves 10 µs conditionally. Receiver delay, A3/A4 silicon, pull-free levels, fixed write phase and worst execution time remain on hold.

Compact saves 3 HP against the 10 HP sketch and 5 HP against Play.

[Signal diagram and 8 front roles](../../C05/P021-Core.md) · [Parts](../../C05/P021-Core.csv) · [Paired movements and signal paths](study.json) · [Drawing review](../review.md)

### Compact · 7 HP

Read each drummer vertically, from SOLO through its input. Keep the result and clear pair low. The short sideways move from WINDOW to WIDTH saves space but can change pulse length by mistake.

Dress the two players straight down and find the reset by its black nut beside MATCH. Below the top row read each name above and to the right of its socket.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

### Play · 12 HP

Reach up for WINDOW and down for WIDTH. The long diagonal separates two easily confused names. Trace MATCH at the head of the red column.

Run both cable columns vertically down the left, leaving the performance side free. Read lower names up and to the right.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

60.6 × 128.5 mm · architecture/dimensions.mdx · project panel table

## What limits the width

Both arrangements retain the same named controls, states and signal branches. The numbers give actual / required mm. Span gives room remaining inside 105 mm. Feature gives the tested threshold. See [motion assumptions](../../panel-tools/README.md) for the model behind each pair.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | iA / neighbour · 0.7 / 0.05 | iA / neighbour · 1 / 0.05 |
| body | iCLEAR / support · 0.77 / 0.05 | iA / support · 1.15 / 0.05 |
| column | iA / oMATCH · 16 / 13.68 | iA / iB · 40 / 13.68 |
| drape | oSOLOA / sWINDOW · 16.4782 / 0.1 | oMATCH / sWINDOW · 12.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sWINDOW WINDOW / sWIDTH WIDTH · 6.0236 / 0.05 | sWINDOW WINDOW / oSOLOA SOLOA · 1.8936 / 0.05 |
| legend | oMATCH MATCH / oMATCH · 0.612003 / 0.05 | oSOLOB SOLOB / oSOLOB · 0.597106 / 0.05 |
| motion | sWIDTH / sWINDOW · 10.3 / 0.1 | sWIDTH / sWINDOW · 21.9923 / 0.1 |
| pitch | sWIDTH / sWINDOW · 17 / 9.7 | — |
| plug | iA / iB · 5.6 / 0.1 | iA / oSOLOA · 6 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iA / iB · 5.6 / 0.1 | iA / oSOLOA · 6 / 0.1 |
| screw | oMATCH / M3-2 · 6.5 / 0.05 | sWINDOW / M3-1 · 9.59806 / 0.05 |
| span | sWINDOW / sWIDTH · 70.0822 / 0 | sWINDOW / sWIDTH · 16.8113 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 35.6 / 12 | jack shoulders · 81.5843 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

### Narrower attempts

The first panel with enough support area for the rear rectangles alone is 4 HP. Keep y and all hardware sizes fixed. Compress only x centres in proportion to trial width. Even with the Play order at 6 HP, column fails at iA / oSOLOA · 0 / 13.68 mm. Other groupings could change the result.

| HP | Compact trial | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iA / iB fails column. | 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iA / neighbour fails adjacent. | -0.9471 / 0.05 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iA / neighbour fails adjacent. | -0.1365 / 0.05 |
