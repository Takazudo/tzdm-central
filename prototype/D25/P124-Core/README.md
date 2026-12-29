# P124-Core · Cross Stitch

**Proposed patch · Physical hold · Hardware tests NOT RUN**

Patch X to a slow 0–5 V triangle source and LEFT and RIGHT to two filter cutoffs. Take JOIN to a rim. At 1 and 4 V, the outputs meet at 2.5 V each halfway through the trade, yet the rim should stay quiet. Match the sources to get the rim on a clock.

Both red tips identify the source column. JOIN compares their voltages before the trade, within a nominal 100 mV window.

**Curation.** Audition Core for two moving voices with a constant pair sum at each step. Margins sorts values instead. Check each endpoint as well as the sum because errors can cancel.

## Compare both fronts at 4 px/mm

Draw two opposite staircases. Match A1 to B1 by sight to bring in an accent once per lap.

Compact saves 4 HP against Play. The two banks share exact axes even by the cable column. Play sends the output bundle away from X. Retain the sketch width of 12 HP.

Both use the same 14 controls in the [signal diagram and interface table](../../C25/P124-Core.md). Names match the legends in both views. The [drawing inputs](study.json) list each directed branch, grip pair and lamp orientation. Compare by column after inserting the last lead and again after lifting the fingers.

Risk. Multiplier offset affects individual endpoints even when the shared error cancels in the sum.

Proposed rejection test. Fit X, JOIN and both outputs. Compare equal fractions along A1 and B1. Move A1 alone. Reject a disturbed B1, lost row alignment, or a JOIN caused only by crossing the outputs.

### Compact · 12 HP · 60.6 mm

Read the two rows across from X. Both traded outputs sit in the same left column.

Patch from the foot up. From left to right the strings read top down as CLK → RST → X → LEFT → RIGHT → JOIN. Let leads fall straight past the offset names.

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg)

| Test | Limiting pair · actual / required (mm) | Basis |
|---|---|---|
| adjacent | iCLK / neighbour · 0.25 / 0.05 | continuous obstacle flush to either module seam |
| body | iCLK / support · 0.4 / 0.05 | 109.8 high support inset 0.1 per side |
| column | iCLK / iRST · 18.4 / 13.68 | jack column pitch |
| drape | iCLK / sA1 · 7.25 / 0.1 | hanging Ø4 cable vs hand, lever or indicator |
| feature | white / thin · 0.15 / 0.15 | certified lower threshold of generator thin test |
| label | sB1 B1 / oJOIN JOIN · 4.2652 / 0.05 | separate label boxes |
| legend | iCLK CLK / iCLK · 0.6716 / 0.05 | legend vs swept silhouette |
| motion | sA1 / sA2 · 4.833 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| pitch | sA1 / sA2 · 11.533 / 9.7 | no zero-room MIX4 exception |
| plug | iRST / sA1 · 6.4 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| print | white / edge · 0.6 / 0.6 | draw bounds |
| reach | sA1 / sA2 · 0.533 / 0.1 | simultaneous grip across both strokes |
| screw | oJOIN / M3-2 · 7.5 / 0.05 | full Ø6 head sweep vs hand or hardware |
| span | sA1 / sB1 · 23.5 / 0 | remaining two-finger span at opposite stops |
| strip | M3 / rail · 2.495 / 0 | 5.08 threaded strip play |
| support | jack shoulders · 92 / 12 | minimum proposed support span at 10 mm |
| web | M3-1 / edge · 0.905 / 0.8 | metal from opening to edge |

### Play · 16 HP · 80.9 mm

Put LEFT and RIGHT on the far side from X. Match the four source pairs in the centre.

Patch from the foot up. From left to right the strings read top down as CLK → RST → X and LEFT → RIGHT → JOIN. Let leads fall straight past the offset names.

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg)

| Test | Limiting pair · actual / required (mm) | Basis |
|---|---|---|
| adjacent | iCLK / neighbour · 1.5 / 0.05 | continuous obstacle flush to either module seam |
| body | iCLK / support · 1.65 / 0.05 | 109.8 high support inset 0.1 per side |
| column | iCLK / iRST · 19 / 13.68 | jack column pitch |
| drape | iCLK / sA1 · 7 / 0.1 | hanging Ø4 cable vs hand, lever or indicator |
| feature | white / thin · 0.15 / 0.15 | certified lower threshold of generator thin test |
| label | sA4 A4 / oRIGHT RIGHT · 2.0052 / 0.05 | separate label boxes |
| legend | iCLK CLK / iCLK · 0.6716 / 0.05 | legend vs swept silhouette |
| motion | sA2 / sA3 · 6.266 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| pitch | sA2 / sA3 · 12.966 / 9.7 | no zero-room MIX4 exception |
| plug | iCLK / sA1 · 6.15 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| print | white / edge · 0.6 / 0.6 | draw bounds |
| reach | sA2 / sA3 · 1.966 / 0.1 | simultaneous grip across both strokes |
| screw | oLEFT / M3-1 · 10 / 0.05 | full Ø6 head sweep vs hand or hardware |
| span | sA1 / sB1 · 16.5 / 0 | remaining two-finger span at opposite stops |
| strip | M3 / rail · 2.485 / 0 | 5.08 threaded strip play |
| support | jack shoulders · 111.15 / 12 | minimum proposed support span at 10 mm |
| web | M3-1 / edge · 0.905 / 0.8 | metal from opening to edge |

## Width search

At 8 HP the total rear rectangles first fit by area alone. Below it the support area fails even with no gaps. The first series contracts the Compact x coordinates only. The second keeps fixed edge offsets and refits both banks. Each rejection concerns one arrangement. A clear preliminary screen can still fail print or handling. Wider Play spacing is for comparison.

| HP | Contracted trial | Limiting actual / required (mm) |
|---|---|---|
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sA3 / sA4 fails reach. | sA3 / sA4 · -3.3304 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sA1 / sA2 fails reach. | sA1 / sA2 · -2.375 / 0.1 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). sA1 / sA2 fails reach. | sA1 / sA2 · -1.3892 / 0.1 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sA1 / sA2 fails reach. | sA1 / sA2 · -0.4414 / 0.1 |

| Edge offsets kept | HP | Width (mm) | Screen · actual / required (mm) |
|---|---|---|---|
| Compact | 11 | 55.48 | reach · sA2 / sA3 · -1.174 / 0.1 |
| Play | 11 | 55.48 | reach · sA1 / sA2 · -6.507 / 0.1 |
| Play | 12 | 60.6 | reach · sA1 / sA2 · -4.8 / 0.1 |
| Play | 13 | 65.64 | reach · sA1 / sA2 · -3.12 / 0.1 |
| Play | 14 | 70.8 | reach · sA1 / sA2 · -1.4 / 0.1 |
| Play | 15 | 75.8 | Grip screen clear. Retain the wider spacing for comparison. |

See [review conditions](../review.md) for width sources, print scale and limits. Independent review pending.
