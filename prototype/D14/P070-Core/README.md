# Motion Budget · Core

**Proposal on physical hold. All listening and hand tests remain unrun.**

Feed A, B and C with 1, 3 and 2 V. Route OA, OB and OC to three modulation depths and meter FREE. Set RELAX short and LIMIT to 4 V. Raise AWT and CWT fully, then push BWT up alone. FREE should fall from 1 V to zero and the three shares settle near 0.67, 2 and 1.33 V.

All three shapes yield in proportion. The priority option could leave the first voice at full depth.

Red weight lamps follow positive demand before allocation. LIMIT shows its setting. Read spare voltage at FREE, since no overload light is fitted. Start with weights down and allow a second after each move, checking for longer recovery.

**Curation.** Keep for linked swells. Test simultaneous attacks for servo overshoot.

## Compare at the same scale

Compact at 9 HP saves 6 HP against Play and 3 HP against the earlier 12 HP sketch. Every voice reads straight down. Play separates the input fan from the outputs when frequent repatching matters.

**Try both fronts.** Patch seven leads and brace LIMIT while raising BWT. Reject a snag on the centre lane or a change in OA to OC ratio after settling.

### Compact · 9 HP

Follow each weight down to its input and red output nut. Plug the low row first, then fan the upper leads to the left of each nut. The rightmost track sets the ceiling. RELAX slows ceiling changes. B and OB sit below the moving finger.

45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Print artwork](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Leads and movement](Compact-plugged.svg) · [1:1 with ruler](Compact-print.svg)

### Play · 15 HP

Bring A, B and C in down the left, pulling the leads aside before inserting FREE. Take the three shares below their weights. The offset right track and RELAX form a separate ceiling strip. Find B in the middle of the input trio and OB beneath the middle weight.

75.8 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Print artwork](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Leads and movement](Play-plugged.svg) · [1:1 with ruler](Play-print.svg)

## Front and signal check

[Circuit and signal diagram](../../C14/P070-Core.md) · [Population](../../C14/P070-Core.csv) · [Contour paths and track ends](study.json) · [Drawing review](../review.md)

Both retain the same 12 fitted controls and sockets. Coordinates below are x, y in mm from the upper left. Parentheses give track rotation. Switch captions read top to bottom.

| ID | Print | Function | Range | MPN | Compact | Play |
| --- | --- | --- | --- | --- | --- | --- |
| kRELAX | RELAX | Slow ceiling motion | 0…101.5 ms pole | PTV09A-4025F-B104 | 35, 69 | 64.8, 95 |
| sLIMIT | LIMIT | Common ceiling | 0…5 V | PTL30-10R0-103B2 | 39.5, 34 (180°) | 66.8, 48 (0°) |
| sAWT | AWT | Scale demand A | 0…100% | PTL30-10R0-103B2 | 5.8, 34 (0°) | 21, 41 (0°) |
| sBWT | BWT | Scale demand B | 0…100% | PTL30-10R0-103B2 | 17.02, 34 (180°) | 35, 41 (180°) |
| sCWT | CWT | Scale demand C | 0…100% | PTL30-10R0-103B2 | 28.24, 34 (0°) | 49, 41 (0°) |
| iA | A | Demand A, negatives rejected | −5…+5 V | HYCW-PJ301CM-146B | 5.8, 89 | 6, 18 |
| iB | B | Demand B, negatives rejected | −5…+5 V | HYCW-PJ301CM-146B | 17.02, 89 | 6, 41 |
| iC | C | Demand C, negatives rejected | −5…+5 V | HYCW-PJ301CM-146B | 28.24, 89 | 6, 64 |
| oOA | OA | Allocated share for A | 0…5 V settled | HYCW-PJ301CM-146B | 5.8, 110 | 21, 106 |
| oOB | OB | Allocated share for B | 0…5 V settled | HYCW-PJ301CM-146B | 17.02, 110 | 35, 106 |
| oOC | OC | Allocated share for C | 0…5 V settled | HYCW-PJ301CM-146B | 28.24, 110 | 49, 106 |
| oFREE | FREE | Unused positive allowance | 0…5 V | HYCW-PJ301CM-146B | 39.5, 96 | 6, 87 |

## Limiting pairs

Actual / required mm using the [review model](../../panel-tools/README.md). Span is room remaining inside 105 mm. Feature is the generator test threshold. Both pass the drawing check with no vertical cable warning.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sAWT / neighbour · 0.3 / 0.05 | iA / neighbour · 1 / 0.05 |
| body | iA / support · 0.95 / 0.05 | iA / support · 1.15 / 0.05 |
| column | iA / oOA · 21 / 13.68 | iA / iB · 23 / 13.68 |
| drape | iC / kRELAX · 10.1116 / 0.1 | iA / sAWT · 7.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | kRELAX RELAX / iC C · 3.8316 / 0.05 | sAWT AWT / iC C · 4.2368 / 0.05 |
| legend | iC C / iC · 0.6716 / 0.05 | oOA OA / oOA · 0.6572 / 0.05 |
| motion | sAWT / sBWT · 4.52 / 0.1 | sAWT / sBWT · 7.3 / 0.1 |
| pitch | sAWT / sBWT · 11.22 / 9.7 | sAWT / sBWT · 14 / 9.7 |
| plug | iA / iB · 1.22 / 0.1 | oOA / oOB · 4 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sAWT / sBWT · 0.22 / 0.1 | sAWT / sBWT · 3 / 0.1 |
| screw | sLIMIT / M3-1 · 7.25 / 0.05 | oOA / M3-2 · 14.545 / 0.05 |
| span | sLIMIT / sBWT · 67.1107 / 0 | sLIMIT / sBWT · 55.832 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 36.4923 / 12 | jack shoulders · 97.9439 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Rear rectangles first fit by area alone at 6 HP. Below that bound the support is too small. Each row reduces x spacing at fixed y without reducing parts, letters or hands. The last column repeats the trial with the Play grouping. Only these arrangements are ruled out.

| HP | Width and first limit | Compact actual / required mm | Play actual / required mm |
| --- | --- | --- | --- |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iA / iB fails column. | iA / iB · 0 / 13.68 | column · oOA / oOB · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iA / iB fails column. | iA / iB · 0 / 13.68 | column · oOA / oOB · 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sAWT / sBWT fails reach. | sAWT / sBWT · -1.0228 / 0.1 | column · oOA / oOB · 0 / 13.68 |
