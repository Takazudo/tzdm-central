# P121-A · Shoreline

**Proposed patch · Physical hold · Hardware tests NOT RUN**

Route HIGH and LOW to different drums and their mix to a panner. Scale bipolar DEPTH for its CV input. With TIDE at 3 V and SEA at zero, a 1 V step gives −2 V, a 4 V step +1 V. Move SEA after the hit. Its position can change while the chosen drum stays latched.

The lit red fader marks the current pitch. It does not identify the drum.

**Curation.** Prefer A when distance should move a sound between beats. Core gives the destination only. Check the panner range before exposing it to the proposed ±7.5 V extremes.

## Compare both fronts at 4 px/mm

Set a drum split with TIDE and pull V5 away from it to spread the hits across stereo.

Compact saves 4 HP against Play. The left and right knobs leave a separate approach to TIDE without buying a side column. Retain the sketch width of 12 HP.

Both use the same 14 controls in the [signal diagram and interface table](../../C25/P121-A.md). Names match the legends in both views. The [drawing inputs](study.json) list each directed branch, grip pair and lamp orientation. Compare by column after inserting the last lead and again after lifting the fingers.

Risk. A moving threshold during capture can violate setup. Comparator drift can move a near tie.

Proposed rejection test. Leave CLK empty and patch both drums, SEA and DEPTH. Sweep TIDE through V5 as the other hand raises V5. Reject contact with RATE or a snared DEPTH lead. Check pan direction at both extremes and one hit per beat.

### Compact · 12 HP · 60.6 mm

Keep the five pitches together above RATE at left and TIDE at right.

Fit the lower plugs before the staggered upper row. Read left to right by jack axis, CLK → RST → CV → DEPTH → LOW → HIGH → SEA. Drop leads below the bank so they cannot trail through a live stroke.

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg)

| Test | Limiting pair · actual / required (mm) | Basis |
|---|---|---|
| adjacent | iCLK / neighbour · 0.05 / 0.05 | continuous obstacle flush to either module seam |
| body | iCLK / support · 0.2 / 0.05 | 109.8 high support inset 0.1 per side |
| column | iCLK / iRST · 14 / 13.68 | jack column pitch |
| drape | iRST / kRATE · 12.2598 / 0.1 | hanging Ø4 cable vs hand, lever or indicator |
| feature | white / thin · 0.15 / 0.15 | certified lower threshold of generator thin test |
| label | kRATE RATE / iRST RST · 6.8316 / 0.05 | separate label boxes |
| legend | oCV CV / oCV · 0.6044 / 0.05 | legend vs swept silhouette |
| motion | sV1 / sV2 · 5.35 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| pitch | sV1 / sV2 · 12.05 / 9.7 | no zero-room MIX4 exception |
| plug | iRST / oCV · 6.3349 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| print | white / edge · 0.6 / 0.6 | draw bounds |
| reach | sV1 / sV2 · 1.05 / 0.1 | simultaneous grip across both strokes |
| screw | iCLK / M3-2 · 6.5 / 0.05 | full Ø6 head sweep vs hand or hardware |
| span | kTIDE / sV5 · 49.1206 / 0 | remaining two-finger span at opposite stops |
| strip | M3 / rail · 2.495 / 0 | 5.08 threaded strip play |
| support | jack shoulders · 50.5 / 12 | minimum proposed support span at 10 mm |
| web | M3-1 / edge · 0.905 / 0.8 | metal from opening to edge |

### Play · 16 HP · 80.9 mm

Stack RATE over TIDE on the right so the waterline has its own approach.

Start at the output end. Read left to right by jack axis, CLK → RST → CV → DEPTH → LOW → HIGH → SEA. Drop leads below the bank so they cannot trail through a live stroke.

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg)

| Test | Limiting pair · actual / required (mm) | Basis |
|---|---|---|
| adjacent | iCLK / neighbour · 0.05 / 0.05 | continuous obstacle flush to either module seam |
| body | iCLK / support · 0.2 / 0.05 | 109.8 high support inset 0.1 per side |
| drape | iSEA / kTIDE · 28.379 / 0.1 | hanging Ø4 cable vs hand, lever or indicator |
| feature | white / thin · 0.15 / 0.15 | certified lower threshold of generator thin test |
| label | oLOW LOW / oDEPTH DEPTH · 4.5688 / 0.05 | separate label boxes |
| legend | oCV CV / oCV · 0.6044 / 0.05 | legend vs swept silhouette |
| motion | kRATE / sV5 · 5.62707 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| pitch | sV1 / sV2 · 12.425 / 9.7 | no zero-room MIX4 exception |
| plug | iCLK / iRST · 1.8 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| print | white / edge · 0.6 / 0.6 | draw bounds |
| reach | kRATE / sV5 · 0.477066 / 0.1 | simultaneous grip across both strokes |
| screw | iCLK / M3-2 · 6.5 / 0.05 | full Ø6 head sweep vs hand or hardware |
| span | kTIDE / sV5 · 56.5303 / 0 | remaining two-finger span at opposite stops |
| strip | M3 / rail · 2.485 / 0 | 5.08 threaded strip play |
| support | jack shoulders · 70.8 / 12 | minimum proposed support span at 10 mm |
| web | M3-1 / edge · 0.905 / 0.8 | metal from opening to edge |

## Width search

At 7 HP the total rear rectangles first fit by area alone. Below it the support area fails even with no gaps. The first series contracts the Compact x coordinates only. The second keeps fixed edge offsets and refits both banks. Each rejection concerns one arrangement. A clear preliminary screen can still fail print or handling. Wider Play spacing is for comparison.

| HP | Contracted trial | Limiting actual / required (mm) |
|---|---|---|
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sV1 / sV2 fails reach. | sV1 / sV2 · -4.0086 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sV2 / sV3 fails reach. | sV2 / sV3 · -2.9866 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sV1 / sV2 fails reach. | sV1 / sV2 · -1.9884 / 0.1 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). sV1 / sV2 fails reach. | sV1 / sV2 · -0.9584 / 0.1 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / neighbour fails adjacent. | iCLK / neighbour · -0.3767 / 0.05 |

| Edge offsets kept | HP | Width (mm) | Screen · actual / required (mm) |
|---|---|---|---|
| Compact | 11 | 55.48 | reach · sV1 / sV2 · -0.23 / 0.1 |
| Play | 11 | 55.48 | reach · sV1 / sV2 · -4.93 / 0.1 |
| Play | 12 | 60.6 | reach · sV1 / sV2 · -3.65 / 0.1 |
| Play | 13 | 65.64 | reach · sV1 / sV2 · -2.39 / 0.1 |
| Play | 14 | 70.8 | reach · sV1 / sV2 · -1.1 / 0.1 |
| Play | 15 | 75.8 | Grip screen clear. Retain the wider spacing for comparison. |

See [review conditions](../review.md) for width sources, print scale and limits. Independent review pending.
