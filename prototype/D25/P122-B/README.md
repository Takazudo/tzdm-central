# P122-B · Bookends

**Proposed patch · Physical hold · Hardware tests NOT RUN**

Patch HEAD and TAIL to two voices, GO and MEET to indicators, SHIFT to a pulse source. At five, the first clock gives positions 1 and 5. One SHIFT gives 1 and 4 silently. The next clock gives 2 and 3. Reset to recover opposite ends.

The red lamp follows HEAD only. Count backwards for TAIL. The continuous SPAN dial requests three, four or five clockwise. Let two readings settle outside the ±0.02 hysteresis at each third before wrap.

**Curation.** Save B for moving phase against an unbroken forward line. A adds a reverse rhythm but cannot displace TAIL. Verify offset reduction at wrap and reset priority.

## Compare both fronts at 4 px/mm

Push TAIL one more step back between clocks with SHIFT, then bring the duet home with RST.

Compact saves 6 HP against Play. The HIT row stays continuous between the pitches and the two dials. Try Play if the thumb hides HIT3. Save 6 HP against the 18 HP sketch.

Both use the same 19 controls in the [signal diagram and interface table](../../C25/P122-B.md). Names match the legends in both views. The [drawing inputs](study.json) list each directed branch, grip pair and lamp orientation. Compare by column after inserting the last lead and again after lifting the fingers.

Risk. Two simultaneous updates could pulse a transient meeting or defeat reset.

Proposed rejection test. Keep requests at least 5 ms apart. With SHIFT connected, move SPAN from five to four while changing HIT3. Reject lost access, a moved RATE knob, a HEAD jump on SHIFT alone or a spurious GO or MEET.

The bare, plugged and paper views show 3, 4 and 5 around SPAN. Compare the original proofs below. Lift your hand to read the dial. Verify pointer alignment and calibration before relying on these positions.

### Compact · 12 HP · 60.6 mm

Keep each HIT under its pitch. Turn SPAN below the switches, to the right of RATE.

Fit the lower plugs before the staggered upper row. Read left to right by jack axis, CLK → RST → SHIFT → HEAD → TAIL → GO → MEET. Drop leads below the bank so they cannot trail through a live stroke.

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1∶1](Compact-print.svg)

[Original SPAN proof · bare](Compact-span-visual_evidence.svg) · [Original SPAN proof · plugged](Compact-span-plugged.svg) · [Original SPAN proof · print](Compact-span-print.svg)

| Test | Limiting pair · actual / required (mm) | Basis |
|---|---|---|
| adjacent | iCLK / neighbour · 0.05 / 0.05 | continuous obstacle flush to either module seam |
| body | iCLK / support · 0.2 / 0.05 | 109.8 high support inset 0.1 per side |
| column | iCLK / iRST · 14 / 13.68 | jack column pitch |
| drape | iRST / kRATE · 5.38636 / 0.1 | hanging Ø4 cable vs hand, lever or indicator |
| feature | white / thin · 0.15 / 0.15 | certified lower threshold of generator thin test |
| label | tHIT3 ON / tHIT3 HIT3 · 0.68275 / 0.05 | separate label boxes |
| legend | tHIT1 ON / tHIT1 · 0.11475 / 0.05 | legend vs swept silhouette |
| motion | sV1 / sV2 · 5.35 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| pitch | sV1 / sV2 · 12.05 / 9.7 | no zero-room MIX4 exception |
| plug | iRST / kRATE · 5.38636 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| print | white / edge · 0.6 / 0.6 | draw bounds |
| reach | kRATE / kSPAN · 0.4 / 0.1 | simultaneous grip across both strokes |
| screw | iCLK / M3-2 · 6.5 / 0.05 | full Ø6 head sweep vs hand or hardware |
| sector-edge | numbers / edge · 12.136 / 0.6 | print margin |
| sector-label | numbers / tHIT4 OFF · 2.61182 / 0.2 | existing name or state |
| sector-lead | numbers / oGO · 11.1609 / 0.15 | vertical Ø4 cable |
| sector-screw | numbers / M3-2 · 43.7954 / 0.1 | swept Ø6 head |
| sector-spacing | 3 / 4 · 10.2688 / 0.2 | Jost Bold numeral outlines |
| sector-sweep | numbers / kSPAN · 1.46017 / 0.15 | hardware including the Ø12 knob and full slider movement |
| sector-title | numbers / title · 39.3212 / 0.2 | logo and name fields |
| span | kSPAN / tHIT3 · 82.3476 / 0 | remaining two-finger span at opposite stops |
| strip | M3 / rail · 2.495 / 0 | 5.08 threaded strip play |
| support | jack shoulders · 50.5 / 12 | minimum proposed support span at 10 mm |
| web | M3-1 / edge · 0.905 / 0.8 | metal from opening to edge |

### Play · 18 HP · 91.3 mm

Bracket the five HIT columns with RATE high on the left and SPAN beside step five.

Start at the output end. Read left to right by jack axis, CLK → RST → SHIFT → HEAD → TAIL → GO → MEET. Drop leads below the bank so they cannot trail through a live stroke.

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1∶1](Play-print.svg)

[Original SPAN proof · bare](Play-span-visual_evidence.svg) · [Original SPAN proof · plugged](Play-span-plugged.svg) · [Original SPAN proof · print](Play-span-print.svg)

| Test | Limiting pair · actual / required (mm) | Basis |
|---|---|---|
| adjacent | iCLK / neighbour · 0.05 / 0.05 | continuous obstacle flush to either module seam |
| body | iCLK / support · 0.2 / 0.05 | 109.8 high support inset 0.1 per side |
| drape | oHEAD / tHIT3 · 22.3035 / 0.1 | hanging Ø4 cable vs hand, lever or indicator |
| feature | white / thin · 0.15 / 0.15 | certified lower threshold of generator thin test |
| label | tHIT3 ON / tHIT3 HIT3 · 0.68275 / 0.05 | separate label boxes |
| legend | tHIT1 ON / tHIT1 · 0.11475 / 0.05 | legend vs swept silhouette |
| motion | sV1 / sV2 · 4.45 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| pitch | sV1 / sV2 · 11.15 / 9.7 | no zero-room MIX4 exception |
| plug | iCLK / iRST · 3.533 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| print | white / edge · 0.6 / 0.6 | draw bounds |
| reach | sV1 / sV2 · 0.15 / 0.1 | simultaneous grip across both strokes |
| screw | iCLK / M3-2 · 6.5 / 0.05 | full Ø6 head sweep vs hand or hardware |
| sector-edge | numbers / edge · 2.03604 / 0.6 | print margin |
| sector-label | numbers / tHIT5 HIT5 · 2.7227 / 0.2 | existing name or state |
| sector-lead | numbers / oGO · 40.6445 / 0.15 | vertical Ø4 cable |
| sector-screw | numbers / M3-1 · 51.8665 / 0.1 | swept Ø6 head |
| sector-spacing | 3 / 4 · 10.2688 / 0.2 | Jost Bold numeral outlines |
| sector-sweep | numbers / kSPAN · 1.46017 / 0.15 | hardware including the Ø12 knob and full slider movement |
| sector-title | numbers / title · 54.814 / 0.2 | logo and name fields |
| span | kSPAN / tHIT3 · 67.5743 / 0 | remaining two-finger span at opposite stops |
| strip | M3 / rail · 2.605 / 0 | 5.08 threaded strip play |
| support | jack shoulders · 81.2 / 12 | minimum proposed support span at 10 mm |
| web | M3-1 / edge · 0.905 / 0.8 | metal from opening to edge |

## Width search

At 7 HP the total rear rectangles first fit by area alone. Below it the support area fails even with no gaps. The first series contracts the Compact x coordinates only. The second keeps fixed edge offsets and refits both banks. Each rejection concerns one arrangement. A clear preliminary screen can still fail print or handling. Wider Play spacing is for comparison.

| HP | Contracted trial | Limiting actual / required (mm) |
|---|---|---|
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kRATE / kSPAN fails reach. | kRATE / kSPAN · -7.3244 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). kRATE / kSPAN fails reach. | kRATE / kSPAN · -5.7636 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kRATE / kSPAN fails reach. | kRATE / kSPAN · -4.2394 / 0.1 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). kRATE / kSPAN fails reach. | kRATE / kSPAN · -2.6666 / 0.1 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kRATE / kSPAN fails reach. | kRATE / kSPAN · -1.1546 / 0.1 |

| Edge offsets kept | HP | Width (mm) | Screen · actual / required (mm) |
|---|---|---|---|
| Compact | 11 | 55.48 | reach · kRATE / kSPAN · -4.72 / 0.1 |
| Play | 11 | 55.48 | reach · sV1 / sV2 · -8.805 / 0.1 |
| Play | 12 | 60.6 | reach · sV1 / sV2 · -7.525 / 0.1 |
| Play | 13 | 65.64 | reach · sV1 / sV2 · -6.265 / 0.1 |
| Play | 14 | 70.8 | reach · sV1 / sV2 · -4.975 / 0.1 |
| Play | 15 | 75.8 | reach · sV1 / sV2 · -3.725 / 0.1 |
| Play | 16 | 80.9 | reach · sV1 / sV2 · -2.45 / 0.1 |
| Play | 17 | 85.96 | reach · sV1 / sV2 · -1.185 / 0.1 |

See [review conditions](../review.md) for width sources, print scale and limits. Independent review pending.
