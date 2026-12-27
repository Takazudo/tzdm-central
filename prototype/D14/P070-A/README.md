# Motion Budget · A

**Proposal on physical hold. All listening and hand tests remain unrun.**

Patch 2 V to A and B and 1 V to C. Send OA to the lead filter, OB and OC to two backing voices and FREE to a meter. Start in ALL with LIMIT at 3 V and RELAX short. Set AWT halfway and CWT full. Raise BWT alone. FREE should reach zero near halfway. Finish with all three weights full.

In ALL, expect 1.2, 1.2 and 0.6 V after settling. Flip LOCK down to A1ST. The lead should brighten as OA rises to 2 V. OB and OC should fall to about 0.67 and 0.33 V. Core cannot reserve that first share.

Red weight lamps follow positive demand before allocation. LIMIT shows its setting. Read spare voltage at FREE, since no overload light is fitted. Start with weights down and allow a second after each move, checking for longer recovery.

**Curation.** Choose A1ST when the lead must cut through. Lower LIMIT below the lead demand, then restore ALL and check for delayed recovery after the backing voices fall silent.

## Compare at the same scale

Compact at 9 HP saves 6 HP against Play and 3 HP against the earlier 12 HP sketch. Every voice reads straight down. Play separates the input fan from the outputs when frequent repatching matters.

**Try both fronts.** Fit all seven leads. Hold LIMIT as BWT crosses halfway, then switch LOCK both ways with the weights full. Reject a brushed AWT, a hidden A1ST or backing voices that fail to recover in their two-to-one ratio.

### Compact · 9 HP

Follow each weight down to its input and red output nut. Plug the low row first, then fan the upper leads to the left of each nut. The rightmost track sets the ceiling. RELAX slows ceiling changes. Reach LOCK under AWT from the left. Keep clear of the A plug directly below.

45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Print artwork](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Leads and movement](Compact-plugged.svg) · [1:1 with ruler](Compact-print.svg)

### Play · 15 HP

Bring A, B and C in down the left, pulling the leads aside before inserting FREE. Take the three shares below their weights. The offset right track and RELAX form a separate ceiling strip. Reach up between OA and OB for LOCK. Its lower position points toward their gap.

75.8 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Print artwork](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Leads and movement](Play-plugged.svg) · [1:1 with ruler](Play-print.svg)

## Front and signal check

[Circuit and signal diagram](../../C14/P070-A.md) · [Population](../../C14/P070-A.csv) · [Contour paths and track ends](study.json) · [Drawing review](../review.md)

Both retain the same 13 fitted controls and sockets. Coordinates below are x, y in mm from the upper left. Parentheses give track rotation. Switch captions read top to bottom.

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
| tALOCK | LOCK · ALL · A1ST | Give A first claim | shared or A first | 2MS1T1B1M2QES-5 | 9, 69 | 28, 79 |

## Limiting pairs

Actual / required mm using the [review model](../../panel-tools/README.md). Span is room remaining inside 105 mm. Feature is the generator test threshold. Both pass the drawing check with no vertical cable warning.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sAWT / neighbour · 0.3 / 0.05 | iA / neighbour · 1 / 0.05 |
| body | iA / support · 0.95 / 0.05 | iA / support · 1.15 / 0.05 |
| column | iA / oOA · 21 / 13.68 | iA / iB · 23 / 13.68 |
| drape | iC / kRELAX · 10.1116 / 0.1 | iA / sAWT · 7.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tALOCK ALL / tALOCK LOCK · 0.6559 / 0.05 | tALOCK ALL / tALOCK LOCK · 0.6559 / 0.05 |
| legend | tALOCK A1ST / tALOCK · 0.1499 / 0.05 | tALOCK A1ST / tALOCK · 0.1499 / 0.05 |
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
