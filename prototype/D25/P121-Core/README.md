# P121-Core · Shoreline

**Proposed patch · Physical hold · Hardware tests NOT RUN**

Run on RATE with CLK empty. Send CV through an attenuator to pitch, LOW to a kick and HIGH to a rim. Set V1–5 to 1, 4, 2, 5, 3 V. With SEA at zero and TIDE at 3 V, listen for kick, rim, kick, rim, rim. Raise TIDE just past the last note to give that beat to the kick.

The lit red fader marks the current pitch. It does not identify the drum.

**Curation.** Try this first for a two-drum kit. A single boundary rewrites the rhythm without touching five switches as on B. Check the actual crossover before relying on ties.

## Compare both fronts at 4 px/mm

Draw the melody once. Move TIDE to trade beats between two drums while V5 hovers near the split.

Compact saves 4 HP against Play. The left and right knobs leave a separate approach to TIDE without buying a side column. Retain the sketch width of 12 HP.

Both use the same 13 controls in the [signal diagram and interface table](../../C25/P121-Core.md). Names match the legends in both views. The [drawing inputs](study.json) list each directed branch, grip pair and lamp orientation. Compare by column after inserting the last lead and again after lifting the fingers.

Risk. A moving threshold during capture can violate setup. Comparator drift can move a near tie.

Proposed rejection test. Patch SEA and both voices. Ride TIDE past all five values while nudging V5. Reject a tempo change, a missed hit or two hits on one arrival. Repeat slowly around the nominal tie.

### Compact · 12 HP · 60.6 mm

Keep the five pitches together above RATE at left and TIDE at right.

Start at the output end. Read left to right by jack axis, CLK → RST → CV → LOW → HIGH → SEA. Drop leads below the bank so they cannot trail through a live stroke.

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg)

| Test | Limiting pair · actual / required (mm) | Basis |
|---|---|---|
| adjacent | iCLK / neighbour · 0.05 / 0.05 | continuous obstacle flush to either module seam |
| body | iCLK / support · 0.2 / 0.05 | 109.8 high support inset 0.1 per side |
| drape | iCLK / kRATE · 26.3296 / 0.1 | hanging Ø4 cable vs hand, lever or indicator |
| feature | white / thin · 0.15 / 0.15 | certified lower threshold of generator thin test |
| label | oLOW LOW / oHIGH HIGH · 3.5432 / 0.05 | separate label boxes |
| legend | oCV CV / oCV · 0.6044 / 0.05 | legend vs swept silhouette |
| motion | sV1 / sV2 · 5.35 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| pitch | sV1 / sV2 · 12.05 / 9.7 | no zero-room MIX4 exception |
| plug | iCLK / iRST · 0.1 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| print | white / edge · 0.6 / 0.6 | draw bounds |
| reach | iCLK / iRST · 0.1 / 0.1 | simultaneous grip across both strokes |
| screw | iCLK / M3-2 · 6.5 / 0.05 | full Ø6 head sweep vs hand or hardware |
| span | kTIDE / sV5 · 49.1206 / 0 | remaining two-finger span at opposite stops |
| strip | M3 / rail · 2.495 / 0 | 5.08 threaded strip play |
| support | jack shoulders · 50.5 / 12 | minimum proposed support span at 10 mm |
| web | M3-1 / edge · 0.905 / 0.8 | metal from opening to edge |

### Play · 16 HP · 80.9 mm

Stack RATE over TIDE on the right so the waterline has its own approach.

Start at the output end. Read left to right by jack axis, CLK → RST → CV → LOW → HIGH → SEA. Drop leads below the bank so they cannot trail through a live stroke.

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg)

| Test | Limiting pair · actual / required (mm) | Basis |
|---|---|---|
| adjacent | iCLK / neighbour · 0.05 / 0.05 | continuous obstacle flush to either module seam |
| body | iCLK / support · 0.2 / 0.05 | 109.8 high support inset 0.1 per side |
| drape | iSEA / kTIDE · 28.379 / 0.1 | hanging Ø4 cable vs hand, lever or indicator |
| feature | white / thin · 0.15 / 0.15 | certified lower threshold of generator thin test |
| label | oLOW LOW / oHIGH HIGH · 7.6032 / 0.05 | separate label boxes |
| legend | oCV CV / oCV · 0.6044 / 0.05 | legend vs swept silhouette |
| motion | kRATE / sV5 · 5.62707 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| pitch | sV1 / sV2 · 12.425 / 9.7 | no zero-room MIX4 exception |
| plug | iCLK / iRST · 4.16 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| print | white / edge · 0.6 / 0.6 | draw bounds |
| reach | kRATE / sV5 · 0.477066 / 0.1 | simultaneous grip across both strokes |
| screw | iCLK / M3-2 · 6.5 / 0.05 | full Ø6 head sweep vs hand or hardware |
| span | kTIDE / sV5 · 56.5303 / 0 | remaining two-finger span at opposite stops |
| strip | M3 / rail · 2.485 / 0 | 5.08 threaded strip play |
| support | jack shoulders · 70.8 / 12 | minimum proposed support span at 10 mm |
| web | M3-1 / edge · 0.905 / 0.8 | metal from opening to edge |

## Width search

At 6 HP the total rear rectangles first fit by area alone. Below it the support area fails even with no gaps. The first series contracts the Compact x coordinates only. The second keeps fixed edge offsets and refits both banks. Each rejection concerns one arrangement. A clear preliminary screen can still fail print or handling. Wider Play spacing is for comparison.

| HP | Contracted trial | Limiting actual / required (mm) |
|---|---|---|
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |

| Edge offsets kept | HP | Width (mm) | Screen · actual / required (mm) |
|---|---|---|---|
| Compact | 11 | 55.48 | reach · iCLK / iRST · -0.924 / 0.1 |
| Play | 11 | 55.48 | reach · sV1 / sV2 · -4.93 / 0.1 |
| Play | 12 | 60.6 | reach · sV1 / sV2 · -3.65 / 0.1 |
| Play | 13 | 65.64 | reach · sV1 / sV2 · -2.39 / 0.1 |
| Play | 14 | 70.8 | reach · sV1 / sV2 · -1.1 / 0.1 |
| Play | 15 | 75.8 | Grip screen clear. Retain the wider spacing for comparison. |

See [review conditions](../review.md) for width sources, print scale and limits. Independent review pending.
