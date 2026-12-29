# Bend Table · A

**Proposal on physical hold. All listening and hand tests remain unrun.**

Sweep CV up from 0 to 3 V and back at 10 V/s. Patch CURVE to a filter and SLOPE to a monitor. Centre SHIFT and minimize SMTH. Set LOW at 20% and BACK at 60%. Listen at 1 V for roughly 1 V going up and 3 V coming down.

Unlike Core the return can brighten at the same CV. Both second-point lamps can light before selection. Direction needs sustained motion and can lag a reversal by about 83 ms here.

Red light follows each weighted contribution. A raised track can go dark away from its knot. SLOPE tests a rise in the delivered signal against its recent past and may miss a slow climb.

**Curation.** Keep for fast two-way gestures. Very slow turns can leave the previous branch selected.

## Compare at the same scale

Compact at 12 HP saves 6 HP against Play and 2 HP against the earlier 14 HP sketch. The contiguous contour survives the reduction. Play gives each fingertip extra lateral room while crossing.

**Try both fronts.** Cross LOW and HIGH without disturbing the ends, then span LOW and BACK with the ramp running. Reject confusion with END or loss of return contrast well after reversal.

### Compact · 12 HP

Scan the knots from the left seam. Drop to SMTH for rounding and the signed SHIFT for height. Pull the patch leads straight down from the foot to uncover both end stops. Read past END to reach the spare height on the right.

60.6 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Print artwork](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Leads and movement](Compact-plugged.svg) · [1:1 with ruler](Compact-print.svg)

### Play · 18 HP

Sweep four evenly spaced knots right of the cable stack. Fan the leads left, with the upper lead outside the lower plugs. Rest the second hand on the response dials below. BACK starts lower and farther right. Try it against LOW across the whole bank.

91.3 × 128.5 mm · https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[Print artwork](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Leads and movement](Play-plugged.svg) · [1:1 with ruler](Play-print.svg)

## Front and signal check

[Circuit and signal diagram](../../C14/P068-A.md) · [Population](../../C14/P068-A.csv) · [Contour paths and track ends](study.json) · [Drawing review](../review.md)

Both retain the same 10 fitted controls and sockets. Coordinates below are x, y in mm from the upper left. Parentheses give track rotation. Switch captions read top to bottom.

| ID | Print | Function | Range | MPN | Compact | Play |
| --- | --- | --- | --- | --- | --- | --- |
| kSMOOTH | SMTH | Round the corners | 0…10.15 ms pole | PTV09A-4025F-B104 | 11, 73 | 32, 90 |
| bSHIFT | SHIFT | Offset the result | ±0.5 V | PTV09A-4225F-B103 | 49.6, 73 | 59, 90 |
| sSTART | START | Height at 0 V | 0…5 V | PTL30-10R0-103B2 | 6, 35 (0°) | 22, 42 (0°) |
| sLOW | LOW | Height at 1 V | 0…5 V | PTL30-10R0-103B2 | 17.6, 35 (180°) | 37, 42 (180°) |
| sHIGH | HIGH | Height at 2 V | 0…5 V | PTL30-10R0-103B2 | 29.2, 35 (0°) | 52, 42 (0°) |
| sEND | END | Height at 3 V | 0…5 V | PTL30-10R0-103B2 | 40.8, 35 (180°) | 67, 42 (180°) |
| iCV | CV | Travel along the curve | 0…3 V | HYCW-PJ301CM-146B | 6, 107 | 7, 20 |
| oCURVE | CURVE | Smoothed contour plus offset | −0.5…5.5 V | HYCW-PJ301CM-146B | 30.3, 107 | 7, 48 |
| oSLOPE | SLOPE | High on positive output movement above threshold | 0/5 V | HYCW-PJ301CM-146B | 54.6, 107 | 7, 76 |
| sBACK | BACK | Descending height at 1 V | 0…5 V | PTL30-10R0-103B2 | 54, 35 (0°) | 84, 65 (0°) |

## Limiting pairs

Actual / required mm using the [review model](../../panel-tools/README.md). Span is room remaining inside 105 mm. Feature is the generator test threshold. Both pass the drawing check with no vertical cable warning.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sSTART / neighbour · 0.5 / 0.05 | sBACK / neighbour · 1.8 / 0.05 |
| body | iCV / support · 1.15 / 0.05 | iCV / support · 2.15 / 0.05 |
| centre | bSHIFT / label mask · 7.9 / 0.05 | bSHIFT / label mask · 11.2996 / 0.05 |
| column | — | iCV / oCURVE · 28 / 13.68 |
| drape | bSHIFT / oSLOPE · 23.3657 / 0.1 | iCV / sSTART · 7.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bSHIFT + / bSHIFT SHIFT · 0.7692 / 0.05 | bSHIFT + / bSHIFT SHIFT · 0.7692 / 0.05 |
| legend | iCV CV / iCV · 0.6044 / 0.05 | iCV CV / iCV · 0.6044 / 0.05 |
| motion | sEND / sHIGH · 4.9 / 0.1 | sEND / sHIGH · 8.3 / 0.1 |
| pitch | sEND / sHIGH · 11.6 / 9.7 | sEND / sHIGH · 15 / 9.7 |
| plug | iCV / oCURVE · 14.3 / 0.1 | oCURVE / sSTART · 6.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sEND / sHIGH · 0.6 / 0.1 | sEND / sHIGH · 4 / 0.1 |
| screw | sBACK / M3-1 · 8.25 / 0.05 | sEND / M3-1 · 19.3866 / 0.05 |
| span | sLOW / sBACK · 57.5109 / 0 | sLOW / sBACK · 33.7873 / 0 |
| strip | M3 / rail · 2.495 / 0 | M3 / rail · 2.605 / 0 |
| support | jack shoulders · 48.6 / 12 | jack shoulders · 56 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Rear rectangles first fit by area alone at 6 HP. Below that bound the support is too small. Each row reduces x spacing at fixed y without reducing parts, letters or hands. The last column repeats the trial with the Play grouping. Only these arrangements are ruled out.

| HP | Width and first limit | Compact actual / required mm | Play actual / required mm |
| --- | --- | --- | --- |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sHIGH / sLOW fails reach. | sHIGH / sLOW · -5.2575 / 0.1 | reach · bSHIFT / kSMOOTH · -9.1282 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sEND / sHIGH fails reach. | sEND / sHIGH · -4.2697 / 0.1 | reach · bSHIFT / kSMOOTH · -7.6022 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sEND / sHIGH fails reach. | sEND / sHIGH · -3.2858 / 0.1 | reach · bSHIFT / kSMOOTH · -6.0822 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sEND / sHIGH fails reach. | sEND / sHIGH · -2.3249 / 0.1 | reach · bSHIFT / kSMOOTH · -4.5976 / 0.1 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). sHIGH / sLOW fails reach. | sHIGH / sLOW · -1.3334 / 0.1 | reach · bSHIFT / kSMOOTH · -3.0657 / 0.1 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sHIGH / sLOW fails reach. | sHIGH / sLOW · -0.3801 / 0.1 | reach · sEND / sHIGH · -1.885 / 0.1 |
