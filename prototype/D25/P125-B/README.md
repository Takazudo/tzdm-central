# P125-B · Footnotes

**Proposed patch · Physical hold · Hardware tests NOT RUN**

Leave only SET5 up. Send LINE to a filter, NOTE to pitch and MARK and BACK to contrasting drums. Hold READ high across the third arrival only. Expect MARK on three and five, BACK on four and NOTE at V3 until five. Next lap only five is marked.

The lit red fader follows LINE. Read the ON levers for marks and listen to NOTE for the last write.

**Curation.** Choose B for temporary fills over a stored pattern. A remembers history but cannot admit an outside gate. Check late edges around the sampling window.

## Compare both fronts at 4 px/mm

Use READ to borrow a single beat for the bass without leaving a switch up.

Compact saves 3 HP against Play. Putting each mark beneath its note keeps the underline visible while drawing pitches. Play leaves the low stops open to a hand arriving from below. Retain the sketch width of 14 HP.

Both use the same 19 controls in the [signal diagram and interface table](../../C25/P125-B.md). Names match the legends in both views. The [drawing inputs](study.json) list each directed branch, grip pair and lamp orientation. Compare by column after inserting the last lead and again after lifting the fingers.

Risk. READ can arrive in the decision aperture. A late edge must never cause a second write.

Proposed rejection test. Fit READ and the output leads. Hold V3 low, try SET3 before its visit, then lower it and repeat by gate alone. Finish bounce 5 ms early and keep READ stable 0.5 ms either side. Reject a blocked switch, a second write or any pulse on release alone.

### Compact · 14 HP · 70.8 mm

Read down each step from the note to its underline switch.

Fit the lower plugs before the staggered upper row. Read left to right by jack axis, CLK → RST → READ → LINE → NOTE → MARK → BACK. Drop leads below the bank so they cannot trail through a live stroke.

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg)

| Test | Limiting pair · actual / required (mm) | Basis |
|---|---|---|
| adjacent | iCLK / neighbour · 0.05 / 0.05 | continuous obstacle flush to either module seam |
| body | iCLK / support · 0.2 / 0.05 | 109.8 high support inset 0.1 per side |
| drape | iRST / tSET2 · 8.54661 / 0.1 | hanging Ø4 cable vs hand, lever or indicator |
| feature | white / thin · 0.15 / 0.15 | certified lower threshold of generator thin test |
| label | tSET1 ON / tSET1 SET1 · 0.67075 / 0.05 | separate label boxes |
| legend | tSET1 ON / tSET1 · 0.11475 / 0.05 | legend vs swept silhouette |
| motion | sV1 / sV2 · 4.98 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| pitch | sV1 / sV2 · 11.68 / 9.7 | no zero-room MIX4 exception |
| plug | iREAD / iRST · 7.27233 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| print | white / edge · 0.6 / 0.6 | draw bounds |
| reach | sV1 / sV2 · 0.68 / 0.1 | simultaneous grip across both strokes |
| screw | iCLK / M3-2 · 6.5 / 0.05 | full Ø6 head sweep vs hand or hardware |
| span | sV1 / tSET1 · 46.55 / 0 | remaining two-finger span at opposite stops |
| strip | M3 / rail · 2.515 / 0 | 5.08 threaded strip play |
| support | jack shoulders · 60.7 / 12 | minimum proposed support span at 10 mm |
| web | M3-1 / edge · 0.905 / 0.8 | metal from opening to edge |

### Play · 17 HP · 85.96 mm

Set the pattern across the top. Reach up from the jacks into the low ends of the six notes.

Start at the output end. Read left to right by jack axis, CLK → RST → READ → LINE → NOTE → MARK → BACK. Drop leads below the bank so they cannot trail through a live stroke.

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg)

| Test | Limiting pair · actual / required (mm) | Basis |
|---|---|---|
| adjacent | iCLK / neighbour · 0.05 / 0.05 | continuous obstacle flush to either module seam |
| body | iCLK / support · 0.2 / 0.05 | 109.8 high support inset 0.1 per side |
| drape | iCLK / sV1 · 27.269 / 0.1 | hanging Ø4 cable vs hand, lever or indicator |
| feature | white / thin · 0.15 / 0.15 | certified lower threshold of generator thin test |
| label | tSET1 ON / tSET1 SET1 · 0.67075 / 0.05 | separate label boxes |
| legend | tSET1 ON / tSET1 · 0.11475 / 0.05 | legend vs swept silhouette |
| motion | sV1 / sV2 · 8.012 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| pitch | sV1 / sV2 · 14.712 / 9.7 | no zero-room MIX4 exception |
| plug | iCLK / iRST · 2.643 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| print | white / edge · 0.6 / 0.6 | draw bounds |
| reach | iCLK / iRST · 2.643 / 0.1 | simultaneous grip across both strokes |
| screw | iCLK / M3-2 · 6.5 / 0.05 | full Ø6 head sweep vs hand or hardware |
| span | sV1 / tSET1 · 48.55 / 0 | remaining two-finger span at opposite stops |
| strip | M3 / rail · 2.475 / 0 | 5.08 threaded strip play |
| support | jack shoulders · 75.86 / 12 | minimum proposed support span at 10 mm |
| web | M3-1 / edge · 0.905 / 0.8 | metal from opening to edge |

## Width search

At 8 HP the total rear rectangles first fit by area alone. Below it the support area fails even with no gaps. The first series contracts the Compact x coordinates only. The second keeps fixed edge offsets and refits both banks. Each rejection concerns one arrangement. A clear preliminary screen can still fail print or handling. Wider Play spacing is for comparison.

| HP | Contracted trial | Limiting actual / required (mm) |
|---|---|---|
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sV2 / sV3 fails reach. | sV2 / sV3 · -4.3517 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sV1 / sV2 fails reach. | sV1 / sV2 · -3.5235 / 0.1 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). sV3 / sV4 fails reach. | sV3 / sV4 · -2.669 / 0.1 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sV2 / sV3 fails reach. | sV2 / sV3 · -1.8474 / 0.1 |
| 12 | same bank at reduced pitch, 60.6 mm (architecture/dimensions.mdx · project panel table). sV3 / sV4 fails reach. | sV3 / sV4 · -1.0028 / 0.1 |
| 13 | same bank at reduced pitch, 65.64 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / neighbour fails adjacent. | iCLK / neighbour · -0.3181 / 0.05 |

| Edge offsets kept | HP | Width (mm) | Screen · actual / required (mm) |
|---|---|---|---|
| Compact | 13 | 65.64 | reach · sV1 / sV2 · -0.352 / 0.1 |
| Play | 13 | 65.64 | reach · iREAD / iRST · -0.744 / 0.1 |
| Play | 14 | 70.8 | Grip screen clear. Retain the wider spacing for comparison. |
| Play | 15 | 75.8 | Grip screen clear. Retain the wider spacing for comparison. |
| Play | 16 | 80.9 | Grip screen clear. Retain the wider spacing for comparison. |

See [review conditions](../review.md) for width sources, print scale and limits. Independent review pending.
