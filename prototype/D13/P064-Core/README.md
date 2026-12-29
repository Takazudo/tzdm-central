# Signed Interaction · Core

**Proposed · physical hold · hand and bench tests NOT RUN**

Send a slow bipolar wave to X, a rising envelope to Y, PROD to filter modulation and MASK to a meter. Start ROUND low, AMOUNT up and XA centred. Bias YB slightly negative. Listen for a fading movement that returns reversed as Y crosses the offset.

The wet path can disappear completely. B can keep X going at this point. Multiplier feedthrough can leave motion even at a nominal null.

AMOUNT glows red for positive scaled product only. A dark cap can mean negative motion. Check MASK as well.

**Curation.** Shortlist as a sign lesson once feedthrough is low enough to hear the erasure.

## Compare at equal height

Compact preserves the full gesture at 8 HP in the screen. It saves 4 HP against the 12 HP sketch and saves 4 HP against Play. Pinch the two offsets side by side above ROUND and AMOUNT. Centre each against the top bar. Play offers another reach. Walk down the XA and YB column with two fingers. Take AMOUNT separately on the right.

**Try both.** Patch all four leads. Hold YB just off centre and bring XA to its click. Reject a dragged pointer. With both offsets zero compare all four ±2 V input combinations for a positive MASK and negative PROD only with opposite signs.

### Compact · 8 HP

Pinch the two offsets side by side above ROUND and AMOUNT. Centre each against the top bar.

Patch X and Y on the left of the low bank. Drop PROD and MASK on the right to keep both biases free.

40.3 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 12 HP

Walk down the XA and YB column with two fingers. Take AMOUNT separately on the right.

Connect X above Y in the left stack and take the lower two leads away below the product section.

60.6 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Follow the signal

[Circuit and playing states](../../C13/P064-Core.md) · [Population](../../C13/P064-Core.csv) · [Paths and polarity](study.json) · [Review](../review.md)

Both drawings keep each legend and all switch positions. Arrows list upper then lower states. No label ink lies beneath the modelled vertical leads. Test oblique drape separately.

| Control | Legend | Function |
| --- | --- | --- |
| sAMOUNT | AMOUNT | Level of the shaped product. |
| kROUND | ROUND | Blend from linear to symmetric diode compression. |
| bXA | XA | Shift X before multiplication. |
| bYB | YB | Shift Y before multiplication. |
| iX | X | First operand. |
| iY | Y | Second operand. |
| oPROD | PROD | Signed depth output. |
| oMASK | MASK | Magnitude after depth, excluding any dry path. |

## Limiting dimensions

Actual / required in mm. Span shows room remaining within 105 mm. Feature is a checked threshold. See [screen assumptions](../../panel-tools/README.md) for the proposed envelopes.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | iX / neighbour · 0.3 / 0.05 | iX / neighbour · 2 / 0.05 |
| body | iX / iY · 0.4 / 0.1 | iX / support · 2.15 / 0.05 |
| centre | bXA / label mask · 4.4 / 0.05 | bYB / label mask · 6 / 0.05 |
| column | — | iX / iY · 29.3333 / 13.68 |
| drape | oMASK / sAMOUNT · 26.6184 / 0.1 | bXA / iX · 9 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oPROD PROD / oMASK MASK · 2.4144 / 0.05 | bXA + / bXA XA · 2.8284 / 0.05 |
| legend | oMASK MASK / oMASK · 0.6572 / 0.05 | iX X / iX · 0.71 / 0.05 |
| motion | bXA / bYB · 8 / 0.1 | bXA / bYB · 11 / 0.1 |
| plug | iX / iY · 0.344564 / 0.1 | kROUND / oPROD · 9.00278 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iX / iY · 0.344564 / 0.1 | bXA / bYB · 5 / 0.1 |
| screw | bYB / M3-1 · 5.01112 / 0.05 | oMASK / M3-2 · 9.5 / 0.05 |
| span | sAMOUNT / kROUND · 78.5886 / 0 | sAMOUNT / kROUND · 65.1307 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 29.8511 / 12 | jack shoulders · 88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

At 3 HP the sum of the rear rectangles first fits by area on a support inset 0.1 mm each side and 109.8 mm high. Hold y, part sizes, type and hand reserves fixed. Reduce only the x coordinates in proportion to width. Each failure rejects that arrangement alone.

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 3 | same bank at reduced pitch, 14.9 mm (architecture/dimensions.mdx · project panel table). iX / oPROD fails column. | 0 / 13.68 |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iX / iY fails column. | 3 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iX / iY fails column. | 3 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iX / iY fails column. | 3 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iX / iY fails column. | 3 / 13.68 |
