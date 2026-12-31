# P179-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a reed keep speaking below its starting pressure? Hold GATE high, ROOT 220 Hz, REED .6, DRAG 1 s. Monitor OUT. Set AIR .3 and drive AIRCV +4 V. Monitor FLOW. Clip the sum then tap the signed drive before pressure integration into the body.

Choose Compact at 9 HP to save 2 HP. Keep the trip point accessible on either breath. Start at ROOT, then pinch between AIR and REED in the left finger column. Find REED 2 mm below the centre of AIR. Try Play for two independent hands. Set ROOT at the top. Move AIR with the left hand, keeping the other hand on REED, 1 mm below the centre of AIR. The low rail takes the leads outside both arcs. Keep for distinguishing valve onset from cavity latency.

## Try to reject the choice

With all leads hanging, sweep AIR to both ends while operating REED. Reject a snag, hidden legend or unintended change. Require flow after .6 is crossed at about 78 ms and no pilot at zero drive. Reject pickup leakage into FLOW.

[Image assessment](../review.md#p179-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Keep the trip point accessible on either breath. Start at ROOT, then pinch between AIR and REED in the left finger column. Find REED 2 mm below the centre of AIR.

Try AIR with ROOT, AIR with REED. Release the grip to read the marks. Closest simultaneous clearance in mm is kREED / sAIR · 0.25 / 0.1.

Patch top to bottom at right. IN → GATE → AIRCV → OUT → FLOW. Drop leads vertically. Vertical leads cover 22.8% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set ROOT at the top. Move AIR with the left hand, keeping the other hand on REED, 1 mm below the centre of AIR. The low rail takes the leads outside both arcs.

Try AIR with ROOT, AIR with REED. Release the grip to read the marks. Closest simultaneous clearance in mm is iAIRCV / iGATE · 1.27 / 0.1.

Patch left to right below the hands. IN → GATE → AIRCV → OUT → FLOW. Drop leads vertically. Vertical leads cover 44.6% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C36 signal trace](../../C36/P179-A.md) · [All 194 fitted instances](../../C36/P179-A.csv) · [BOM](../../C36/P179-A-bom.md)

Parsed circuit digest `a1bbf69c97de0a9f56e58a122641d043aa3043db6554e13501a9d6d98ea00f7a`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 19.0 | 5.2, 108 |
| iGATE | tipGATE | GATE | Supply bellows pressure while high | 39.87, 41.5 | 16.47, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 9.3, 19 | 45.98, 20 |
| sAIR | partsAIR | AIR | Set commanded pressure 0…1 | 24.05, 59 | 6.0, 51 |
| kREED | partkREED | REED | Raise speaking threshold 0.4…0.8 | 9.3, 61 | 23.0, 52 |
| kDRAG | partkDRAG | DRAG | Shorten amplitude T60 from 3 to 0.1 s | 9.3, 103 | 45.98, 82 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 86.5 | 39.01, 108 |
| iAIRCV | tipAIRCV | AIRCV | Offset pressure by ±0.5 | 39.87, 64.0 | 27.74, 108 |
| oFLOW | partoFLOW | FLOW | Monitor signed reed flow | 39.87, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDRAG / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iAIRCV / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iAIRCV / iGATE · 22.5 / 13.68 | — |
| drape | iAIRCV / sAIR · 8.32 / 0.1 | kDRAG / oFLOW · 15.353178 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sAIR AIR / oOUT OUT · 5.0892 / 0.05 | iGATE GATE / iAIRCV AIRCV · 3.56 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iAIRCV AIRCV / iAIRCV · 0.6044 / 0.05 |
| motion | kREED / sAIR · 5.4 / 0.1 | kREED / sAIR · 7.65 / 0.1 |
| plug | iAIRCV / sAIR · 7.47 / 0.1 | iAIRCV / iGATE · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kREED / sAIR · 0.25 / 0.1 | iAIRCV / iGATE · 1.27 / 0.1 |
| screw | iIN / M3-1 · 8.0 / 0.05 | kROOT / M3-1 · 5.0 / 0.05 |
| span | sAIR / kROOT · 47.814993 / 0 | sAIR / kROOT · 43.865207 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kREED / sAIR · -9.6506 / 0.1 | column · iAIRCV / iGATE · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kREED / sAIR · -7.9907 / 0.1 | column · iAIRCV / iGATE · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kREED / sAIR · -6.3634 / 0.1 | column · iAIRCV / iGATE · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kREED / sAIR · -4.7361 / 0.1 | column · iAIRCV / iGATE · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kREED / sAIR · -3.0567 / 0.1 | column · iAIRCV / iGATE · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kREED / sAIR · -1.3839 / 0.1 | column · iAIRCV / iGATE · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iAIRCV / iGATE · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kDRAG / neighbour · -0.3527 / 0.05 |
