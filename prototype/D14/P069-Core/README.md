# Interval Magnet · Core

**Proposal on physical hold. All listening and hand tests remain unrun.**

Feed NOTE at 1.06 V, patch TUNED to pitch and ERROR to a meter. Lower ROOT, centre TRIM and set PULL halfway. Flip GRID from 12 to 6. Expect about +12 mV then −30 mV of correction. Sweep PULL to hear a surviving bend straighten.

One hand scales both directions and the grid follows immediately after settling. SNAP would wait for an edge.

Red lamps show settings. Read correction sign on an external bipolar meter at ERROR. Set STICK low for these tests. After changing GRID wait at least 10 ms.

**Curation.** Keep for live bends after checking converter delay and chatter around half a step.

## Compare at the same scale

Compact at 7 HP saves 4 HP against Play and 3 HP against the earlier 10 HP sketch. Keep the short reach to the lever for one-hand changes. Play gives the origin its own vertical lane and a clearer approach to GRID.

**Try both fronts.** Keep a finger on half PULL through both GRID throws. Reject any movement at ROOT or TRIM, or unequal signs on ERROR and TUNED minus NOTE.

### Compact · 7 HP

Start at upper left and follow ROOT down to TRIM. Find GRID lower down by touch, with STICK above right. Let the foot row drop vertically below the throw. Reach diagonally from PULL to GRID below TRIM.

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Print artwork](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Leads and movement](Compact-plugged.svg) · [1:1 with ruler](Compact-print.svg)

### Play · 11 HP

Run leads down the left seam and fan them left of TUNED and ERROR. TRIM sits under ROOT. The open space below the dials separates GRID from both references. Drop past STICK to find GRID apart from the reference.

55.48 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Print artwork](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Leads and movement](Play-plugged.svg) · [1:1 with ruler](Play-print.svg)

## Front and signal check

[Circuit and signal diagram](../../C14/P069-Core.md) · [Population](../../C14/P069-Core.csv) · [Contour paths and track ends](study.json) · [Drawing review](../review.md)

Both retain the same 8 fitted controls and sockets. Coordinates below are x, y in mm from the upper left. Parentheses give track rotation. Switch captions read top to bottom.

| ID | Print | Function | Range | MPN | Compact | Play |
| --- | --- | --- | --- | --- | --- | --- |
| sROOT | ROOT | Grid origin | 0…1 V | PTL30-10R0-103B2 | 6, 33 (0°) | 23, 38 (0°) |
| sPULL | PULL | Fraction corrected | 0…100% | PTL30-10R0-103B2 | 29.16, 33 (180°) | 44, 38 (180°) |
| kSTICK | STICK | Boundary memory each way | 0…10 mV | PTV09A-4025F-B104 | 25.96, 75 | 44, 76 |
| bTRIM | TRIM | Fine origin adjustment | ±41.67 mV | PTV09A-4225F-B103 | 9.2, 65 | 23, 76 |
| tGRID | GRID · 12 · 6 | Intervals per octave | 12 or 6 | 2MS1T1B1M2QES-5 | 10, 88 | 37, 103 |
| iNOTE | NOTE | Pitch before attraction | 0…4 V | HYCW-PJ301CM-146B | 5.1, 108 | 6, 18 |
| oTUNED | TUNED | Pitch plus applied correction | −0.12…4.12 V | HYCW-PJ301CM-146B | 17.58, 108 | 6, 47 |
| oERROR | ERROR | Applied correction including pull | ±4.12 V | HYCW-PJ301CM-146B | 30.06, 108 | 6, 76 |

## Limiting pairs

Actual / required mm using the [review model](../../panel-tools/README.md). Span is room remaining inside 105 mm. Feature is the generator test threshold. Both pass the drawing check with no vertical cable warning.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | iNOTE / neighbour · 0.1 / 0.05 | iNOTE / neighbour · 1 / 0.05 |
| body | iNOTE / support · 0.25 / 0.05 | iNOTE / support · 1.15 / 0.05 |
| centre | bTRIM / label mask · 1.9 / 0.05 | bTRIM / label mask · 4.432 / 0.05 |
| column | — | iNOTE / oTUNED · 29 / 13.68 |
| drape | iNOTE / tGRID · 11 / 0.1 | bTRIM / iNOTE · 6 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tGRID 12 / tGRID GRID · 0.7054 / 0.05 | tGRID 12 / tGRID GRID · 0.7054 / 0.05 |
| legend | tGRID 6 / tGRID · 0.106 / 0.05 | tGRID 6 / tGRID · 0.106 / 0.05 |
| motion | bTRIM / kSTICK · 7.5166 / 0.1 | bTRIM / kSTICK · 9 / 0.1 |
| pitch | sPULL / sROOT · 23.16 / 9.7 | sPULL / sROOT · 21 / 9.7 |
| plug | iNOTE / oTUNED · 2.48 / 0.1 | bTRIM / oERROR · 6 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | bTRIM / kSTICK · 1.5166 / 0.1 | bTRIM / kSTICK · 3 / 0.1 |
| screw | sPULL / M3-1 · 6.25 / 0.05 | sPULL / M3-1 · 11.3314 / 0.05 |
| span | sPULL / tGRID · 29.0921 / 0 | sPULL / tGRID · 21.2569 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 24.96 / 12 | jack shoulders · 58 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Rear rectangles first fit by area alone at 4 HP. Below that bound the support is too small. Each row reduces x spacing at fixed y without reducing parts, letters or hands. The last column repeats the trial with the Play grouping. Only these arrangements are ruled out.

| HP | Width and first limit | Compact actual / required mm | Play actual / required mm |
| --- | --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iNOTE / oTUNED fails column. | iNOTE / oTUNED · 0 / 13.68 | reach · bTRIM / kSTICK · -10.4297 / 0.1 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iNOTE / oTUNED fails column. | iNOTE / oTUNED · 0 / 13.68 | reach · bTRIM / kSTICK · -8.5371 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). bTRIM / neighbour fails adjacent. | bTRIM / neighbour · -1.1502 / 0.05 | reach · bTRIM / kSTICK · -6.6445 / 0.1 |
