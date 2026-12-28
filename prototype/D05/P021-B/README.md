# Near Unison · B

**Proposed · physical hold · hand and bench tests NOT RUN**

**Curation.** Prefer for uneven response times between players. A reveals direction but cannot forgive one side more than the other.

Alternate which player starts each flam. Move WINA alone until the A-first pair splits. Leave WINB long enough to keep the B-first pair together.

CLEAR flushes waiting hits and truncates outputs. Use at least 8 ms between rises on each side. An exact deadline can still pair. The wait freezes on arrival and WIDTH on decision. Overlapping pulses on one output merge.

Each slider’s red light follows the setting. Read height for value and watch the patched result for events. At the bottom the lamp may be dark.

Examples give logical ticks only. The 140 µs calculation against a 150 µs command target leaves 10 µs conditionally. Receiver delay, A3/A4 silicon, pull-free levels, fixed write phase and worst execution time remain on hold.

## Compare Compact and Play

Use a 12 ms offset and monitor both solos plus MATCH. Set WIDTH once at 2 ms. Park WINB at 25 ms and lower WINA to 5 ms. A first should leave two separate hits. B first should give one MATCH because B can wait for late A.

Put one finger on each wait and reverse the allowances between phrases. Check the result reverses too. Keep WIDTH fixed. A shorter new allowance must neither retime a waiting strike nor hide an earlier deadline behind it.

Compact saves 3 HP against the 10 HP sketch and 7 HP against Play.

[Signal diagram and 9 front roles](../../C05/P021-B.md) · [Parts](../../C05/P021-B.csv) · [Paired movements and signal paths](study.json) · [Drawing review](../review.md)

### Compact · 7 HP

WINA and WINB sit together to the left of WIDTH. Trace the A and B sockets in the same order before sweeping the middle track.

Dress the two players straight down and find the reset by its black nut beside MATCH. Below the top row read each name above and to the right of its socket.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

### Play · 14 HP

Span the upper waiting pair with two fingers. Drop to the single lower fader only to edit the result. Compare the two solos in the right stack.

Run both cable columns vertically down the left, leaving the performance side free. Read lower names up and to the right.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

70.8 × 128.5 mm · architecture/dimensions.mdx · project panel table

## What limits the width

Both arrangements retain the same named controls, states and signal branches. The numbers give actual / required mm. Span gives room remaining inside 105 mm. Feature gives the tested threshold. See [motion assumptions](../../panel-tools/README.md) for the model behind each pair.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sWINA / neighbour · 0.5 / 0.05 | iA / neighbour · 1 / 0.05 |
| body | iCLEAR / support · 0.77 / 0.05 | iA / support · 1.15 / 0.05 |
| column | iA / oMATCH · 16 / 13.68 | iA / iB · 40 / 13.68 |
| drape | oSOLOA / sWINA · 16.2519 / 0.1 | oMATCH / sWINA · 11.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sWINB WINB / sWIDTH WIDTH · 3.2556 / 0.05 | sWINA WINA / oSOLOA SOLOA · 3.3944 / 0.05 |
| legend | oMATCH MATCH / oMATCH · 0.612003 / 0.05 | oSOLOB SOLOB / oSOLOB · 0.597106 / 0.05 |
| motion | sWIDTH / sWINB · 4.85 / 0.1 | sWINA / sWINB · 12.3 / 0.1 |
| pitch | sWIDTH / sWINB · 11.55 / 9.7 | sWINA / sWINB · 19 / 9.7 |
| plug | iA / iB · 5.6 / 0.1 | iA / oSOLOA · 6 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sWIDTH / sWINB · 0.55 / 0.1 | iA / oSOLOA · 6 / 0.1 |
| screw | oMATCH / M3-2 · 6.5 / 0.05 | sWINB / M3-1 · 7.28942 / 0.05 |
| span | sWINA / sWINB · 72.3863 / 0 | sWINB / sWIDTH · 17.2204 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 35.6 / 12 | jack shoulders · 81.5843 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

### Narrower attempts

The first panel with enough support area for the rear rectangles alone is 4 HP. Keep y and all hardware sizes fixed. Compress only x centres in proportion to trial width. Even with the Play order at 6 HP, column fails at iA / oSOLOA · 0 / 13.68 mm. Other groupings could change the result.

| HP | Compact trial | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iA / iB fails column. | 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sWIDTH / sWINB fails reach. | -2.7876 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sWINA / sWINB fails reach. | -1.1451 / 0.1 |
