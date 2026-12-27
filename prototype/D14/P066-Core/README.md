# Octave Corral · Core

**Proposal on physical hold. All listening and hand tests remain unrun.**

Loop 0.08, 0.40 and 0.70 V into PITCH. Drive a bass oscillator from FOLD and meter SHIFT. Centre FINE, set a small GUARD and lift FLOOR from zero to 0.15 V. Only the first note should climb an octave.

A single octave keeps the bass compact where the two-octave option would leave wider jumps intact.

The red FLOOR lamp follows the coarse setting. Read the actual displacement at SHIFT. FINE moves the boundary, leaving the pitch class alone.

**Curation.** Keep as the first register exercise. Check loaded pitch error before relying on unison.

## Compare at the same scale

Compact at 6 HP saves 3 HP against Play and 2 HP against the earlier 8 HP sketch. A straight return from FLOOR to correction saves space. Play makes the fine adjustment a second-hand gesture.

**Try both fronts.** With all three leads in, steady FINE and work the bottom few millimetres of FLOOR. Reject contact with GUARD, multiple wraps or a change on either higher note.

### Compact · 6 HP

Follow the left sockets downward, leading each cord out to the left. Slide down the right column to FINE. GUARD sits a whole dial lower. FINE lies directly on the returning stroke.

30.0 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Print artwork](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Leads and movement](Compact-plugged.svg) · [1:1 with ruler](Compact-print.svg)

### Play · 9 HP

Take FINE with the left hand and ride FLOOR with the right. GUARD is below the left wrist. Let the low patch row fall away from both hands. The sideways pinch leaves the low end of FLOOR free.

45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Print artwork](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Leads and movement](Play-plugged.svg) · [1:1 with ruler](Play-print.svg)

## Front and signal check

[Circuit and signal diagram](../../C14/P066-Core.md) · [Population](../../C14/P066-Core.csv) · [Contour paths and track ends](study.json) · [Drawing review](../review.md)

Both retain the same 6 fitted controls and sockets. Coordinates below are x, y in mm from the upper left. Parentheses give track rotation. Switch captions read top to bottom.

| ID | Print | Function | Range | MPN | Compact | Play |
| --- | --- | --- | --- | --- | --- | --- |
| kGUARD | GUARD | Widen both switching margins | 0…23.0 mV per side | PTV09A-4025F-B104 | 20.6, 101 | 12, 71 |
| bFINE | FINE | Trim lower edge | ±49.5 mV | PTV09A-4225F-B103 | 20.6, 72 | 12, 37 |
| sFLOOR | FLOOR | Lower edge | 0…1 V | PTL30-10R0-103B2 | 20.6, 36 (0°) | 32, 44 (0°) |
| iPITCH | PITCH | Incoming melody | 0…3 V | HYCW-PJ301CM-146B | 5.6, 18 | 6, 107 |
| oFOLDED | FOLD | Melody plus SHIFT | −0.10…3.10 V | HYCW-PJ301CM-146B | 5.6, 43 | 22.66, 107 |
| oSHIFT | SHIFT | Signed transposition | −3…+2 V | HYCW-PJ301CM-146B | 5.6, 68 | 39.32, 107 |

## Limiting pairs

Actual / required mm using the [review model](../../panel-tools/README.md). Span is room remaining inside 105 mm. Feature is the generator test threshold. Both pass the drawing check with no vertical cable warning.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | bFINE / neighbour · 0.4 / 0.05 | iPITCH / neighbour · 1 / 0.05 |
| body | iPITCH / support · 0.75 / 0.05 | iPITCH / support · 1.15 / 0.05 |
| centre | bFINE / label mask · 3.38255 / 0.05 | bFINE / label mask · 11.2996 / 0.05 |
| column | iPITCH / oFOLDED · 25 / 13.68 | — |
| drape | bFINE / iPITCH · 4 / 0.1 | iPITCH / kGUARD · 25.4966 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bFINE + / bFINE FINE · 1.7256 / 0.05 | bFINE + / bFINE FINE · 1.7256 / 0.05 |
| legend | iPITCH PITCH / iPITCH · 0.6716 / 0.05 | oFOLDED FOLD / oFOLDED · 0.6572 / 0.05 |
| motion | bFINE / sFLOOR · 11.4 / 0.1 | bFINE / sFLOOR · 10.65 / 0.1 |
| plug | bFINE / oSHIFT · 4.52417 / 0.1 | iPITCH / oFOLDED · 6.66 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | bFINE / oSHIFT · 1.52418 / 0.1 | bFINE / sFLOOR · 5.5 / 0.1 |
| screw | sFLOOR / M3-1 · 9.25 / 0.05 | iPITCH / M3-2 · 10.5 / 0.05 |
| span | sFLOOR / bFINE · 53.75 / 0 | sFLOOR / bFINE · 75.0824 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 50 / 12 | jack shoulders · 33.32 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Rear rectangles first fit by area alone at 3 HP. Below that bound the support is too small. Each row reduces x spacing at fixed y without reducing parts, letters or hands. The last column repeats the trial with the Play grouping. Only these arrangements are ruled out.

| HP | Width and first limit | Compact actual / required mm | Play actual / required mm |
| --- | --- | --- | --- |
| 3 | same bank at reduced pitch, 14.9 mm (architecture/dimensions.mdx · project panel table). bFINE / oSHIFT fails reach. | bFINE / oSHIFT · -5.54408 / 0.1 | column · iPITCH / oFOLDED · 0 / 13.68 |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). bFINE / oSHIFT fails reach. | bFINE / oSHIFT · -3.22967 / 0.1 | column · iPITCH / oFOLDED · 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). bFINE / neighbour fails adjacent. | bFINE / neighbour · -1.1667 / 0.05 | column · iPITCH / oFOLDED · 0 / 13.68 |
