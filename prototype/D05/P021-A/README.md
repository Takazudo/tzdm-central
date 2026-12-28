# Near Unison · A

**Proposed · physical hold · hand and bench tests NOT RUN**

**Curation.** Choose for a dialogue where the leader matters. Core saves two cables when only the clap is wanted.

Put the clap in the centre and the two bells on opposite sides. Listen for the bell to cross the stereo field as A moves from early to late. A dead tie should leave the clap alone.

CLEAR flushes waiting hits and truncates outputs. Use at least 8 ms between rises on each side. An exact deadline can still pair. The wait freezes on arrival and WIDTH on decision. Overlapping pulses on one output merge.

Each slider’s red light follows the setting. Read height for value and watch the patched result for events. At the bottom the lamp may be dark.

Examples give logical ticks only. The 140 µs calculation against a 150 µs command target leaves 10 µs conditionally. Receiver delay, A3/A4 silicon, pull-free levels, fixed write phase and worst execution time remain on hold.

## Compare Compact and Play

Patch the two solos to dry hits and MATCH to a clap. Add a left bell on LEAD and a right bell on LAG. Keep WIDTH at 2 ms and widen WINDOW to 20 ms. Move A from 10 ms ahead of B to 10 ms behind. The clap should remain while the bell changes side.

Keep the pulse fader still while moving the wait. With all eight leads in, trace both bells and feed one buffered pulse to both inputs. Expect only MATCH on a tie. A direction pulse there would turn timing uncertainty into a false accent.

The first 6 HP pass kept the two jack columns straight at 5.06 and 18.65 mm, with WINDOW and WIDTH at 8 and 22 mm and MATCH shifted 6.84 mm right. It cleared the generator and motion checks, yet only 0.0328 mm separated the nearest straight lead from MATCH and 0.058 mm from CLEAR. The selected 6 HP arrangement moves the players outwards and steps the two shared sockets inward. Read MATCH first on the left, then CLEAR 3 mm lower on the right. Both names now have over 0.5 mm to a straight lead.

Compact saves 6 HP against the 12 HP sketch and 6 HP against Play.

[Signal diagram and 10 front roles](../../C05/P021-A.md) · [Parts](../../C05/P021-A.csv) · [Paired movements and signal paths](study.json) · [Drawing review](../review.md)

### Compact · 6 HP

Follow A down to LEAD, then move right to LAG under B. Both describe A relative to B. MATCH stays below the directional pair.

Dress the drummer leads down the outside edges. Read each lower lane name inward from its socket. Find red MATCH above and left of black CLEAR.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

30.0 × 128.5 mm · architecture/dimensions.mdx · project panel table

### Play · 12 HP

Work WINDOW above WIDTH. Follow the left stack down past the players to MATCH, then compare LEAD and LAG at the foot of the right stack.

Run both cable columns vertically down the left, leaving the performance side free. Read lower names up and to the right.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

60.6 × 128.5 mm · architecture/dimensions.mdx · project panel table

## What limits the width

Both arrangements retain the same named controls, states and signal branches. The numbers give actual / required mm. Span gives room remaining inside 105 mm. Feature gives the tested threshold. See [motion assumptions](../../panel-tools/README.md) for the model behind each pair.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | iA / neighbour · 0.6 / 0.05 | iA / neighbour · 1 / 0.05 |
| body | sWIDTH / support · 0.4 / 0.05 | iA / support · 1.15 / 0.05 |
| column | iA / oLEAD · 15 / 13.68 | iA / iB · 28 / 13.68 |
| drape | oSOLOA / sWINDOW · 7.9377 / 0.1 | oSOLOA / sWINDOW · 12.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sWINDOW WINDOW / oSOLOA SOLOA · 1.066 / 0.05 | oMATCH MATCH / oLAG LAG · 6.4716 / 0.05 |
| legend | iCLEAR CLEAR / oMATCH · 0.484999 / 0.05 | oLAG LAG / oLAG · 0.595735 / 0.05 |
| motion | sWIDTH / sWINDOW · 7.3 / 0.1 | sWIDTH / sWINDOW · 21.9923 / 0.1 |
| pitch | sWIDTH / sWINDOW · 14 / 9.7 | — |
| plug | iCLEAR / oMATCH · 3.53662 / 0.1 | iA / oSOLOB · 6 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sWIDTH / sWINDOW · 3 / 0.1 | iA / oSOLOB · 6 / 0.1 |
| screw | sWIDTH / M3-1 · 5.75 / 0.05 | sWINDOW / M3-1 · 9.59806 / 0.05 |
| span | sWINDOW / sWIDTH · 71.4404 / 0 | sWINDOW / sWIDTH · 16.8113 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 50.5964 / 12 | jack shoulders · 85.5102 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

### Narrower attempts

The first panel with enough support area for the rear rectangles alone is 4 HP. Keep y and all hardware sizes fixed. Compress only x centres in proportion to trial width. Even with the Play order at 5 HP, column fails at iA / oSOLOB · 0 / 13.68 mm. Other groupings could change the result.

| HP | Compact trial | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iCLEAR / oMATCH fails column. | 3 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iCLEAR CLEAR / oMATCH fails legend. | -1.31109 / 0.05 |
