# Signed Interaction · B

**Proposed · physical hold · hand and bench tests NOT RUN**

Send a ±1 V triangle to X and a slow 0 to 2 V envelope to Y. Take PROD to pitch modulation and MASK to a meter. Centre XA, raise AMOUNT fully and start with ROUND low and BASE down. Set YB near −2 V so the envelope crosses the wet null near 1.02 V. Listen for the vibrato to disappear and return inverted. Lift BASE halfway and repeat. The triangle should continue through the wet null while MASK still falls.

BASE adds a fraction of buffered X to PROD alone, taken before XA. Its red lamp reads the positive dry wiper voltage. It can stay dark while negative X passes through. Unlike Core, PROD can cancel away from the wet null. Check headroom when both terms add.

AMOUNT glows red for positive scaled product only. A dark cap can mean negative motion. Check MASK as well.

**Curation.** Prefer for continuous vibrato after confirming clean separation of the dry and wet paths.

## Compare at equal height

Compact preserves the full gesture at 8 HP in the screen. It saves 4 HP against the 12 HP sketch and saves 6 HP against Play. Pinch the two offsets side by side above ROUND and AMOUNT. Centre each against the top bar. Play offers another reach. Walk down the XA and YB column with two fingers. Take AMOUNT separately on the right.

**Try both.** Fill all sockets. Return XA to its click while holding YB just off zero, then ride AMOUNT against BASE. Reject a dragged bias, crossed caps or MASK following BASE at fixed wet level.

### Compact · 8 HP

Pinch the two offsets side by side above ROUND and AMOUNT. Centre each against the top bar. BASE is the outer lane beside AMOUNT. Reach down and left for ROUND below the throws.

Patch X and Y on the left of the low bank. Drop PROD and MASK on the right to keep both biases free.

40.3 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 14 HP

Walk down the XA and YB column with two fingers. Take AMOUNT separately on the right. The dry and product throws sit on 15 mm centres.

Connect X above Y in the left stack and take the lower two leads away below the product section.

70.8 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Follow the signal

[Circuit and playing states](../../C13/P064-B.md) · [Population](../../C13/P064-B.csv) · [Paths and polarity](study.json) · [Review](../review.md)

Both drawings keep each legend and all switch positions. Arrows list upper then lower states. No label ink lies beneath the modelled vertical leads. Test oblique drape separately.

| Control | Legend | Function |
| --- | --- | --- |
| sAMOUNT | AMOUNT | Level of the shaped product. |
| kROUND | ROUND | Blend from linear to symmetric diode compression. |
| bXA | XA | Shift X before multiplication. |
| bYB | YB | Shift Y before multiplication. |
| iX | X | First operand. |
| iY | Y | Second operand. |
| oPROD | PROD | Signed depth output. Includes BASE. |
| oMASK | MASK | Magnitude after depth, excluding any dry path. |
| sBASE | BASE | Add a fraction of buffered X, ahead of XA, to PROD alone. |

## Limiting dimensions

Actual / required in mm. Span shows room remaining within 105 mm. Feature is a checked threshold. See [screen assumptions](../../panel-tools/README.md) for the proposed envelopes.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | iX / neighbour · 0.3 / 0.05 | sBASE / neighbour · 1.3 / 0.05 |
| body | iX / iY · 0.4 / 0.1 | sBASE / support · 1.95 / 0.05 |
| centre | bXA / label mask · 4.4 / 0.05 | bYB / label mask · 6 / 0.05 |
| column | — | iX / iY · 29.3333 / 13.68 |
| drape | iY / kROUND · 12.5805 / 0.1 | bXA / iX · 9 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oPROD PROD / oMASK MASK · 2.4144 / 0.05 | bXA + / bXA XA · 2.8284 / 0.05 |
| legend | sAMOUNT AMOUNT / kROUND · 0.446225 / 0.05 | iX X / iX · 0.71 / 0.05 |
| motion | sAMOUNT / sBASE · 5.3 / 0.1 | sAMOUNT / sBASE · 8.3 / 0.1 |
| pitch | sAMOUNT / sBASE · 12 / 9.7 | sAMOUNT / sBASE · 15 / 9.7 |
| plug | iX / iY · 0.344564 / 0.1 | kROUND / oPROD · 9.00278 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iX / iY · 0.344564 / 0.1 | sAMOUNT / sBASE · 4 / 0.1 |
| screw | bYB / M3-1 · 5.01112 / 0.05 | oMASK / M3-2 · 9.5 / 0.05 |
| span | sAMOUNT / sBASE · 72.2242 / 0 | sAMOUNT / sBASE · 71.011 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 29.8511 / 12 | jack shoulders · 88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

At 4 HP the sum of the rear rectangles first fits by area on a support inset 0.1 mm each side and 109.8 mm high. Hold y, part sizes, type and hand reserves fixed. Reduce only the x coordinates in proportion to width. Each failure rejects that arrangement alone.

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iX / iY fails column. | 3 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iX / iY fails column. | 3 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iX / iY fails column. | 3 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iX / iY fails column. | 3 / 13.68 |
