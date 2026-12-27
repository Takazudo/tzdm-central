# Elastic Unison · B

**Proposal on physical hold. All listening and hand tests remain unrun.**

Patch LEAD at 1 V and slide MATE from 1.4 V toward it. Send VOICE to a second oscillator and HELD to a gate display. Match the radii near 100 mV, lengthen SLIDE and gate PAUSE high mid-glide. Pull MATE away. The voice should stand still as HELD falls, then rejoin on low.

Freezing a point on the glide creates a third pitch. Core always finishes moving toward the selected source.

Red light follows each radius setting. HELD is a gate for an external indicator. Its edge can precede the end of a glide.

**Curation.** Use for short suspensions. Check charge steps and drift over 100 ms before asking for long holds.

## Compare at the same scale

Compact at 7 HP saves 4 HP against Play and 3 HP against the earlier 10 HP sketch. Close parallel tracks make matching easy. Choose Play for independent hands or frequent pitch swaps.

**Try both fronts.** Insert PAUSE low before starting. While it is high, pin CATCH and raise EXTRA. Reject a hidden MATE label, a snag on SLIDE or HELD freezing with VOICE.

### Compact · 7 HP

Trace the two inputs then the two results down the left edge. Dress the upper cords left before inserting the lower pair. Match the right tracks above SLIDE. The gate cable exits below HELD.

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Print artwork](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Leads and movement](Compact-plugged.svg) · [1:1 with ruler](Compact-print.svg)

### Play · 11 HP

Spread two fingers across the gap, then draw the hand down to SLIDE. Pitch sockets run left to right along the foot, with leads hanging below the comparison. PAUSE occupies the gap above the two pitch inlets. Dress its lead between them.

55.48 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Print artwork](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Leads and movement](Play-plugged.svg) · [1:1 with ruler](Play-print.svg)

## Front and signal check

[Circuit and signal diagram](../../C14/P067-B.md) · [Population](../../C14/P067-B.csv) · [Contour paths and track ends](study.json) · [Drawing review](../review.md)

Both retain the same 8 fitted controls and sockets. Coordinates below are x, y in mm from the upper left. Parentheses give track rotation. Switch captions read top to bottom.

| ID | Print | Function | Range | MPN | Compact | Play |
| --- | --- | --- | --- | --- | --- | --- |
| iLEAD | LEAD | Anchor pitch | 0…4 V | HYCW-PJ301CM-146B | 5.25, 18 | 7, 108 |
| iMATE | MATE | Free pitch | 0…4 V | HYCW-PJ301CM-146B | 5.25, 41 | 20.827, 108 |
| oVOICE | VOICE | Smoothed selection | 0…4.59 V | HYCW-PJ301CM-146B | 5.25, 64 | 34.653, 108 |
| oHELD | HELD | High while captured, independent of pause | 0/5 V | HYCW-PJ301CM-146B | 5.25, 87 | 48.48, 108 |
| sCATCH | CATCH | Enter inside this radius | 0…0.50 V | PTL30-10R0-103B2 | 18, 34 (0°) | 12, 42 (0°) |
| sEXTRA | EXTRA | Add to release radius | 0…0.50 V | PTL30-10R0-103B2 | 29.2, 34 (180°) | 41, 42 (180°) |
| kSLIDE | SLIDE | Smooth changes, direct at zero | 0…101.5 ms pole | PTV09A-4025F-B104 | 25, 79 | 32, 77 |
| iPAUSE | PAUSE | High stores the post-slide voltage | 0…5 V, ~1.83 V rise and 1.33 V fall | HYCW-PJ301CM-146B | 5.25, 110 | 14, 79 |

## Limiting pairs

Actual / required mm using the [review model](../../panel-tools/README.md). Span is room remaining inside 105 mm. Feature is the generator test threshold. Both pass the drawing check with no vertical cable warning.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | iLEAD / neighbour · 0.25 / 0.05 | iLEAD / neighbour · 2 / 0.05 |
| body | iLEAD / support · 0.4 / 0.05 | iLEAD / support · 2.15 / 0.05 |
| column | iLEAD / iMATE · 23 / 13.68 | iLEAD / iPAUSE · 29 / 13.68 |
| drape | iLEAD / sCATCH · 5.25 / 0.1 | iPAUSE / kSLIDE · 7.11077 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sCATCH CATCH / oVOICE VOICE · 0.6932 / 0.05 | oVOICE VOICE / iMATE MATE · 5.9732 / 0.05 |
| legend | iLEAD LEAD / iLEAD · 0.71 / 0.05 | oVOICE VOICE / oVOICE · 0.6044 / 0.05 |
| motion | sCATCH / sEXTRA · 4.5 / 0.1 | kSLIDE / sEXTRA · 12.354 / 0.1 |
| pitch | sCATCH / sEXTRA · 11.2 / 9.7 | sCATCH / sEXTRA · 29 / 9.7 |
| plug | iMATE / sCATCH · 4.4 / 0.1 | iMATE / oVOICE · 3.826 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sCATCH / sEXTRA · 0.2 / 0.1 | iMATE / oVOICE · 3.826 / 0.1 |
| screw | sEXTRA / M3-1 · 7.25 / 0.05 | iLEAD / M3-2 · 9.5 / 0.05 |
| span | sCATCH / sEXTRA · 72.5086 / 0 | sCATCH / sEXTRA · 62.9138 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 92 / 12 | jack shoulders · 45.0541 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Rear rectangles first fit by area alone at 4 HP. Below that bound the support is too small. Each row reduces x spacing at fixed y without reducing parts, letters or hands. The last column repeats the trial with the Play grouping. Only these arrangements are ruled out.

| HP | Width and first limit | Compact actual / required mm | Play actual / required mm |
| --- | --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). oHELD HELD / kSLIDE fails legend. | oHELD HELD / kSLIDE · -5.01295 / 0.05 | column · iLEAD / iMATE · 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sCATCH / sEXTRA fails reach. | sCATCH / sEXTRA · -3.0364 / 0.1 | column · iLEAD / iMATE · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sCATCH / sEXTRA fails reach. | sCATCH / sEXTRA · -1.4437 / 0.1 | column · iLEAD / iMATE · 0 / 13.68 |
