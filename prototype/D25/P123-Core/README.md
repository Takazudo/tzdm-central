# P123-Core · Margins

**Proposed patch · Physical hold · Hardware tests NOT RUN**

Send a slow triangle to IN and FIT to cutoff. Monitor EDGE and listen to FLOOR and CEIL as two pitches. Pause CLK on the first pair. At IN of 3 V, move the two bounds from 1 and 4 through 2 and 2 to 4 and 1 V. FIT should read 3, 2, 3 V and EDGE rise only in the middle of these three readings.

Both red tips light in the active column. HI and LO name physical rows. FLOOR and CEIL tell which voltage is lower and higher.

**Curation.** Try Core first to carve a contour out of an incoming phrase. Cross Stitch trades two sources but never limits an outside melody. Check EDGE chatter near equality.

## Compare both fronts at 4 px/mm

Bring HI1 and LO1 to the same voltage, then cross them. One beat flattens and opens again.

Compact saves 5 HP against Play. Keeping the patch on one side leaves the right hand free to close a pair. Play buys 7 mm more between facing stops. Save 2 HP against the 14 HP sketch.

Both use the same 15 controls in the [signal diagram and interface table](../../C25/P123-Core.md). Names match the legends in both views. The [drawing inputs](study.json) list each directed branch, grip pair and lamp orientation. Compare by column after inserting the last lead and again after lifting the fingers.

Risk. Near the crossing the two independent servos may exchange late. Offset or ripple can chatter EDGE.

Proposed rejection test. Fill every socket. Pull HI1 down and LO1 up to the inner physical stops. Move each alone, then set both to the same fractional height. Reject finger contact, exchanged column numbers or FLOOR above CEIL.

### Compact · 12 HP · 60.6 mm

Stack HI above LO. Keep the sorted limits next to each other on the left.

Patch from the foot up. From left to right the strings read top down as CLK → RST → IN → FLOOR → CEIL → FIT → EDGE. Let leads fall straight past the offset names.

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg)

| Test | Limiting pair · actual / required (mm) | Basis |
|---|---|---|
| adjacent | iCLK / neighbour · 0.25 / 0.05 | continuous obstacle flush to either module seam |
| body | iCLK / support · 0.4 / 0.05 | 109.8 high support inset 0.1 per side |
| column | iCLK / iRST · 15.333 / 13.68 | jack column pitch |
| drape | iCLK / sHI1 · 7.25 / 0.1 | hanging Ø4 cable vs hand, lever or indicator |
| feature | white / thin · 0.15 / 0.15 | certified lower threshold of generator thin test |
| label | sHI1 HI1 / oFLOOR FLOOR · 1.5852 / 0.05 | separate label boxes |
| legend | iCLK CLK / iCLK · 0.6716 / 0.05 | legend vs swept silhouette |
| motion | sHI1 / sHI2 · 4.833 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| pitch | sHI1 / sHI2 · 11.533 / 9.7 | no zero-room MIX4 exception |
| plug | iCLK / iRST · 5.333 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| print | white / edge · 0.6 / 0.6 | draw bounds |
| reach | sHI1 / sHI2 · 0.533 / 0.1 | simultaneous grip across both strokes |
| screw | oEDGE / M3-2 · 7.5 / 0.05 | full Ø6 head sweep vs hand or hardware |
| span | sLO1 / sHI1 · 23.5 / 0 | remaining two-finger span at opposite stops |
| strip | M3 / rail · 2.495 / 0 | 5.08 threaded strip play |
| support | jack shoulders · 92 / 12 | minimum proposed support span at 10 mm |
| web | M3-1 / edge · 0.905 / 0.8 | metal from opening to edge |

### Play · 17 HP · 85.96 mm

Read from input to output across four taller gaps between paired tracks.

Patch from the foot up. From left to right the strings read top down as CLK → RST → IN and FLOOR → CEIL → FIT → EDGE. Let leads fall straight past the offset names.

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg)

| Test | Limiting pair · actual / required (mm) | Basis |
|---|---|---|
| adjacent | iCLK / neighbour · 1.5 / 0.05 | continuous obstacle flush to either module seam |
| body | iCLK / support · 1.65 / 0.05 | 109.8 high support inset 0.1 per side |
| column | iCLK / iRST · 19 / 13.68 | jack column pitch |
| drape | iCLK / sHI1 · 7 / 0.1 | hanging Ø4 cable vs hand, lever or indicator |
| feature | white / thin · 0.15 / 0.15 | certified lower threshold of generator thin test |
| label | sLO4 LO4 / sLO3 LO3 · 9.6022 / 0.05 | separate label boxes |
| legend | oFLOOR FLOOR / oFLOOR · 0.6572 / 0.05 | legend vs swept silhouette |
| motion | sHI1 / sHI2 · 7.953 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| pitch | sHI1 / sHI2 · 14.653 / 9.7 | no zero-room MIX4 exception |
| plug | iCLK / sHI1 · 6.15 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| print | white / edge · 0.6 / 0.6 | draw bounds |
| reach | sHI1 / sHI2 · 3.653 / 0.1 | simultaneous grip across both strokes |
| screw | oFLOOR / M3-1 · 10 / 0.05 | full Ø6 head sweep vs hand or hardware |
| span | sLO1 / sHI1 · 16.5 / 0 | remaining two-finger span at opposite stops |
| strip | M3 / rail · 2.475 / 0 | 5.08 threaded strip play |
| support | jack shoulders · 114.312 / 12 | minimum proposed support span at 10 mm |
| web | M3-1 / edge · 0.905 / 0.8 | metal from opening to edge |

## Width search

At 8 HP the total rear rectangles first fit by area alone. Below it the support area fails even with no gaps. The first series contracts the Compact x coordinates only. The second keeps fixed edge offsets and refits both banks. Each rejection concerns one arrangement. A clear preliminary screen can still fail print or handling. Wider Play spacing is for comparison.

| HP | Contracted trial | Limiting actual / required (mm) |
|---|---|---|
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sHI3 / sHI4 fails reach. | sHI3 / sHI4 · -3.3304 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sHI1 / sHI2 fails reach. | sHI1 / sHI2 · -2.375 / 0.1 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). sHI1 / sHI2 fails reach. | sHI1 / sHI2 · -1.3892 / 0.1 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sHI1 / sHI2 fails reach. | sHI1 / sHI2 · -0.4414 / 0.1 |

| Edge offsets kept | HP | Width (mm) | Screen · actual / required (mm) |
|---|---|---|---|
| Compact | 11 | 55.48 | reach · sHI2 / sHI3 · -1.174 / 0.1 |
| Play | 11 | 55.48 | reach · sHI1 / sHI2 · -6.507 / 0.1 |
| Play | 12 | 60.6 | reach · sHI1 / sHI2 · -4.8 / 0.1 |
| Play | 13 | 65.64 | reach · sHI1 / sHI2 · -3.12 / 0.1 |
| Play | 14 | 70.8 | reach · sHI1 / sHI2 · -1.4 / 0.1 |
| Play | 15 | 75.8 | Grip screen clear. Retain the wider spacing for comparison. |
| Play | 16 | 80.9 | Grip screen clear. Retain the wider spacing for comparison. |

See [review conditions](../review.md) for width sources, print scale and limits. Independent review pending.
