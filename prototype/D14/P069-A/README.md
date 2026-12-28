# Interval Magnet · A

**Proposal on physical hold. All listening and hand tests remain unrun.**

Monitor TUNED and ERROR. Set ROOT to zero, TRIM centred, GRID at 12 and PULL halfway. Send a low then a rising SNAP at NOTE = 1 V. Bend to 1.06 V and change GRID to 6. TUNED should stay near 1.03 V until a new sample. Return GRID to 12 and trigger again for about 1.072 V.

A bend still gets through while its destination stays fixed. Before the first edge NOTE passes unchanged. Allow at least 1 ms each high and low.

Red lamps show settings. Read correction sign on an external bipolar meter at ERROR. Set STICK low for these tests. After changing GRID wait at least 10 ms.

**Curation.** Choose for clocked phrasing. Test an edge at a conversion boundary for double capture.

## Compare at the same scale

Compact at 8 HP saves 3 HP against Play and 2 HP against the earlier 10 HP sketch. Keep the short reach to the lever for one-hand changes. Play gives the origin its own vertical lane and a clearer approach to GRID.

**Try both fronts.** Patch SNAP beside NOTE and flip GRID while holding PULL. Reject a moved ROOT or TRIM, a lead blocking the throw or a target update before the next edge.

### Compact · 8 HP

Start at upper left and follow ROOT down to TRIM. Find GRID lower down by touch, with STICK above right. Let the foot row drop vertically below the throw. The stagger steps down to SNAP and ERROR. Pull each plug straight out.

40.3 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Print artwork](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Leads and movement](Compact-plugged.svg) · [1:1 with ruler](Compact-print.svg)

### Play · 11 HP

Run leads down the left seam and fan them left of TUNED and ERROR. TRIM sits under ROOT. The open space below the dials separates GRID from both references. The second jack separates NOTE from the two results.

55.48 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Print artwork](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Leads and movement](Play-plugged.svg) · [1:1 with ruler](Play-print.svg)

## Front and signal check

[Circuit and signal diagram](../../C14/P069-A.md) · [Population](../../C14/P069-A.csv) · [Contour paths and track ends](study.json) · [Drawing review](../review.md)

Both retain the same 9 fitted controls and sockets. Coordinates below are x, y in mm from the upper left. Parentheses give track rotation. Switch captions read top to bottom.

| ID | Print | Function | Range | MPN | Compact | Play |
| --- | --- | --- | --- | --- | --- | --- |
| sROOT | ROOT | Grid origin | 0…1 V | PTL30-10R0-103B2 | 6, 33 (0°) | 23, 38 (0°) |
| sPULL | PULL | Fraction corrected | 0…100% | PTL30-10R0-103B2 | 34.3, 33 (180°) | 44, 38 (180°) |
| kSTICK | STICK | Boundary memory each way | 0…10 mV | PTV09A-4025F-B104 | 31.1, 75 | 44, 76 |
| bTRIM | TRIM | Fine origin adjustment | ±41.67 mV | PTV09A-4225F-B103 | 9.2, 65 | 23, 76 |
| tGRID | GRID · 12 · 6 | Intervals per octave | 12 or 6 | 2MS1T1B1M2QES-5 | 10, 88 | 37, 103 |
| iNOTE | NOTE | Pitch before attraction | 0…4 V | HYCW-PJ301CM-146B | 5.1, 105 | 6, 18 |
| oTUNED | TUNED | Pitch plus applied correction | −0.12…4.12 V | HYCW-PJ301CM-146B | 25.167, 105 | 6, 76 |
| oERROR | ERROR | Applied correction including pull | ±4.12 V | HYCW-PJ301CM-146B | 35.2, 108 | 6, 105 |
| iSNAP | SNAP | Rising edge updates target | 0…5 V, ~1.83 V rise and 1.33 V fall | HYCW-PJ301CM-146B | 15.133, 108 | 6, 47 |

## Limiting pairs

Actual / required mm using the [review model](../../panel-tools/README.md). Span is room remaining inside 105 mm. Feature is the generator test threshold. Both pass the drawing check with no vertical cable warning.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | iNOTE / neighbour · 0.1 / 0.05 | iNOTE / neighbour · 1 / 0.05 |
| body | iNOTE / support · 0.25 / 0.05 | iNOTE / support · 1.15 / 0.05 |
| centre | bTRIM / label mask · 1.9 / 0.05 | bTRIM / label mask · 4.3996 / 0.05 |
| column | — | iNOTE / iSNAP · 29 / 13.68 |
| drape | iNOTE / tGRID · 8.14411 / 0.1 | bTRIM / iNOTE · 6 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tGRID 12 / tGRID GRID · 0.7054 / 0.05 | tGRID 12 / tGRID GRID · 0.7054 / 0.05 |
| legend | tGRID 6 / tGRID · 0.106 / 0.05 | tGRID 6 / tGRID · 0.106 / 0.05 |
| motion | bTRIM / sROOT · 7.70293 / 0.1 | bTRIM / kSTICK · 9 / 0.1 |
| pitch | sPULL / sROOT · 28.3 / 9.7 | sPULL / sROOT · 21 / 9.7 |
| plug | iNOTE / iSNAP · 0.471919 / 0.1 | bTRIM / oTUNED · 6 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iNOTE / iSNAP · 0.471919 / 0.1 | bTRIM / kSTICK · 3 / 0.1 |
| screw | sPULL / M3-1 · 6.25 / 0.05 | sPULL / M3-1 · 11.3314 / 0.05 |
| span | sPULL / tGRID · 27.6347 / 0 | sPULL / tGRID · 21.2569 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 30.2491 / 12 | jack shoulders · 87 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Rear rectangles first fit by area alone at 4 HP. Below that bound the support is too small. Each row reduces x spacing at fixed y without reducing parts, letters or hands. The last column repeats the trial with the Play grouping. Only these arrangements are ruled out.

| HP | Width and first limit | Compact actual / required mm | Play actual / required mm |
| --- | --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iNOTE / iSNAP fails column. | iNOTE / iSNAP · 3 / 13.68 | reach · bTRIM / kSTICK · -10.4297 / 0.1 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iNOTE / iSNAP fails column. | iNOTE / iSNAP · 3 / 13.68 | reach · bTRIM / kSTICK · -8.5371 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iNOTE / iSNAP fails column. | iNOTE / iSNAP · 3 / 13.68 | reach · bTRIM / kSTICK · -6.6445 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iNOTE / iSNAP fails column. | iNOTE / iSNAP · 3 / 13.68 | reach · bTRIM / kSTICK · -4.6915 / 0.1 |
