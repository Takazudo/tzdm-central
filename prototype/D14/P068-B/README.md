# Bend Table · B

**Proposal on physical hold. All listening and hand tests remain unrun.**

Start HOLD low. Run a rising 0–3 V envelope into CV and patch CURVE to cutoff. With SHIFT centred, short SMTH and rising heights, gate HOLD high near LOW. Watch SLOPE fall as the sound parks. Release near HIGH for a jump to the current contour.

Core cannot sustain an interior height while the input keeps moving. The lamps here still trace excitation during the freeze.

Red light follows each weighted contribution. A raised track can go dark away from its knot. SLOPE tests a rise in the delivered signal against its recent past and may miss a slow climb.

**Curation.** Use for short rhythmic stops. Check drift and a possible SLOPE accent on positive release.

## Compare at the same scale

Compact at 9 HP saves 6 HP against Play and 3 HP against the earlier 12 HP sketch. The contiguous contour survives the reduction. Play gives each fingertip extra lateral room while crossing.

**Try both fronts.** Keep all four sockets patched. Cross LOW and HIGH together during HOLD. Reject movement at either endpoint, a following output during hold or a gate that stays high after the plateau settles.

### Compact · 9 HP

Scan the knots from the left seam. Drop to SMTH for rounding and the signed SHIFT for height. Pull the patch leads straight down from the foot to uncover both end stops. HOLD sits next to CV before the two outputs.

45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Print artwork](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Leads and movement](Compact-plugged.svg) · [1:1 with ruler](Compact-print.svg)

### Play · 15 HP

Sweep four evenly spaced knots right of the cable stack. Fan the leads left, with the upper lead outside the lower plugs. Rest the second hand on the response dials below. Reach the second socket for HOLD. The lower pair carry the result and its motion.

75.8 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Print artwork](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Leads and movement](Play-plugged.svg) · [1:1 with ruler](Play-print.svg)

## Front and signal check

[Circuit and signal diagram](../../C14/P068-B.md) · [Population](../../C14/P068-B.csv) · [Contour paths and track ends](study.json) · [Drawing review](../review.md)

Both retain the same 10 fitted controls and sockets. Coordinates below are x, y in mm from the upper left. Parentheses give track rotation. Switch captions read top to bottom.

| ID | Print | Function | Range | MPN | Compact | Play |
| --- | --- | --- | --- | --- | --- | --- |
| kSMOOTH | SMTH | Round the corners | 0…10.15 ms pole | PTV09A-4025F-B104 | 11, 73 | 32, 90 |
| bSHIFT | SHIFT | Offset the result | ±0.5 V | PTV09A-4225F-B103 | 34.32, 73 | 59, 90 |
| sSTART | START | Height at 0 V | 0…5 V | PTL30-10R0-103B2 | 5.8, 35 (0°) | 22, 42 (0°) |
| sLOW | LOW | Height at 1 V | 0…5 V | PTL30-10R0-103B2 | 17.02, 35 (180°) | 37, 42 (180°) |
| sHIGH | HIGH | Height at 2 V | 0…5 V | PTL30-10R0-103B2 | 28.24, 35 (0°) | 52, 42 (0°) |
| sEND | END | Height at 3 V | 0…5 V | PTL30-10R0-103B2 | 39.46, 35 (180°) | 67, 42 (180°) |
| iCV | CV | Travel along the curve | 0…3 V | HYCW-PJ301CM-146B | 6, 107 | 7, 20 |
| oCURVE | CURVE | Smoothed contour plus offset | −0.5…5.5 V | HYCW-PJ301CM-146B | 28.213, 107 | 7, 76 |
| oSLOPE | SLOPE | High on positive output movement above threshold | 0/5 V | HYCW-PJ301CM-146B | 39.32, 107 | 7, 104 |
| iHOLD | HOLD | High freezes output after smoothing | 0…5 V, ~1.83 V rise and 1.33 V fall | HYCW-PJ301CM-146B | 17.107, 107 | 7, 48 |

## Limiting pairs

Actual / required mm using the [review model](../../panel-tools/README.md). Span is room remaining inside 105 mm. Feature is the generator test threshold. Both pass the drawing check with no vertical cable warning.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sSTART / neighbour · 0.3 / 0.05 | iCV / neighbour · 2 / 0.05 |
| body | sSTART / support · 0.95 / 0.05 | iCV / support · 2.15 / 0.05 |
| centre | bSHIFT / label mask · 8.00528 / 0.05 | bSHIFT / label mask · 11.2996 / 0.05 |
| column | — | iCV / iHOLD · 28 / 13.68 |
| drape | bSHIFT / oSLOPE · 23.3657 / 0.1 | iCV / sSTART · 7.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bSHIFT + / bSHIFT SHIFT · 0.7692 / 0.05 | bSHIFT + / bSHIFT SHIFT · 0.7692 / 0.05 |
| legend | iCV CV / iCV · 0.6044 / 0.05 | iCV CV / iCV · 0.6044 / 0.05 |
| motion | sEND / sHIGH · 4.52 / 0.1 | sEND / sHIGH · 8.3 / 0.1 |
| pitch | sEND / sHIGH · 11.22 / 9.7 | sEND / sHIGH · 15 / 9.7 |
| plug | iHOLD / oCURVE · 1.106 / 0.1 | iHOLD / sSTART · 6.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sEND / sHIGH · 0.22 / 0.1 | sEND / sHIGH · 4 / 0.1 |
| screw | sEND / M3-1 · 8.25 / 0.05 | oSLOPE / M3-2 · 13.5 / 0.05 |
| span | sLOW / sHIGH · 72.5017 / 0 | sLOW / sHIGH · 71.011 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 33.32 / 12 | jack shoulders · 84 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Rear rectangles first fit by area alone at 5 HP. Below that bound the support is too small. Each row reduces x spacing at fixed y without reducing parts, letters or hands. The last column repeats the trial with the Play grouping. Only these arrangements are ruled out.

| HP | Width and first limit | Compact actual / required mm | Play actual / required mm |
| --- | --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iCV / iHOLD fails column. | iCV / iHOLD · 0 / 13.68 | reach · bSHIFT / kSMOOTH · -9.095 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iCV / iHOLD fails column. | iCV / iHOLD · 0 / 13.68 | reach · bSHIFT / kSMOOTH · -7.314 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCV / iHOLD fails column. | iCV / iHOLD · 0 / 13.68 | reach · bSHIFT / kSMOOTH · -5.476 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sEND / sHIGH fails reach. | sEND / sHIGH · -1.0228 / 0.1 | reach · bSHIFT / kSMOOTH · -3.6451 / 0.1 |
