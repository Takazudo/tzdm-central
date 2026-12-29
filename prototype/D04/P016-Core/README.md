# Falling Echo · Core

**Proposed · physical hold · hand and hardware tests NOT RUN**

Strike HIT into a woodblock on TICK. Let ACC open its filter and LAST ring a bell. At GAP 160 ms, RATIO 0.5, LOSS 20% and FLOOR 30 ms, expect strokes at 160, 240 and 280 ms. Their accent targets are 5, 4 and 3.2 V. Only the third rings the bell.

Choose this over the split version for a single, uninterrupted roll with a separate end accent.

## Play it

Set the loss once. Pinch RATIO down and lift LOSS to shorten successive tails. Then hold GAP for the next launch while turning FLOOR up for the current one.

Read GAP and RATIO by the red wiper lights. LOSS reads the accent retained for the next bounce. Its light fades as you push up and can vanish with no stored accent.

**Try to break it.** With TICK and LAST occupied, move GAP down, then raise FLOOR. Reject if LOSS moves, if 20 ms produces a fourth gap at the original settings, or if a restart inherits the old accent.

**Curation.** Keep this as the first listening example. Compare the bell with the last block after a STOP and fresh HIT.

## Compare at the same height

Compact keeps 7 HP, saving 4 HP against Play and 7 HP against the 14 HP sketch. The change from a slider to a dial identifies the minimum by touch. Play is easier to read when adjusting only timing.

### Compact · 7 HP

Sweep the first two slots for timing. Drop from LOSS to the round FLOOR control to cut off the short intervals. Read ACC beside STOP above the bell and block leads.

Bring HIT and STOP in from below. Let their leads fall between the return labels. Keep the lower right free for LAST.

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 11 HP

FLOOR moves under GAP and RATIO. A wider gap to LOSS separates time from energy. Look below STOP for ACC before following TICK and LAST.

Run the leads down the left edge, with the returns below the launch inputs. Approach FLOOR from below the timing pair.

55.48 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Reading the drawing

[Signal diagram and 9 controls](../../C04/P016-Core.md) · [Parts by instance](../../C04/P016-Core.csv) · [Contour paths and track ends](study.json) · [Review and assumptions](../review.md)

Both alternatives use the same labels, switch positions and fittings. The two columns give limiting pair and actual / required distance in mm. Span reports room left inside 105 mm. Feature is the generator threshold.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | iHIT / neighbour · 0.3 / 0.05 | iHIT / neighbour · 1 / 0.05 |
| body | iHIT / support · 0.45 / 0.05 | iHIT / support · 1.15 / 0.05 |
| column | iHIT / oTICK · 18 / 13.68 | iHIT / iSTOP · 23 / 13.68 |
| drape | kFLOOR / oACC · 12.3876 / 0.1 | iHIT / kFLOOR · 6 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sRATIO RATIO / sLOSS LOSS · 4.1596 / 0.05 | sGAP GAP / oACC ACC · 4.776 / 0.05 |
| legend | iSTOP STOP / iSTOP · 0.6572 / 0.05 | iHIT HIT / iHIT · 0.71 / 0.05 |
| motion | sLOSS / sRATIO · 4.86 / 0.1 | sGAP / sRATIO · 5.3 / 0.1 |
| pitch | sLOSS / sRATIO · 11.56 / 9.7 | sGAP / sRATIO · 12 / 9.7 |
| plug | iSTOP / oACC · 1.6 / 0.1 | iSTOP / sGAP · 5.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sLOSS / sRATIO · 0.56 / 0.1 | sGAP / sRATIO · 1 / 0.1 |
| screw | oTICK / M3-2 · 7.6118 / 0.05 | oLAST / M3-2 · 7.5 / 0.05 |
| span | sGAP / kFLOOR · 52.1543 / 0 | sGAP / kFLOOR · 50.6671 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 25.6689 / 12 | jack shoulders · 92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

The rear envelopes first fit by area alone at 4 HP. Keep the Compact heights and compress only the horizontal positions. Each failed trial rules out that arrangement alone.

| HP | Width and failure | Limiting pair · actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iHIT / iSTOP fails column. | iHIT / iSTOP · 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iHIT / iSTOP fails column. | iHIT / iSTOP · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sLOSS / sRATIO fails reach. | sLOSS / sRATIO · -1.1366 / 0.1 |
