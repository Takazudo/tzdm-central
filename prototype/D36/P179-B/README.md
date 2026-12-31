# P179-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a reed keep speaking below its starting pressure? Hold GATE high, ROOT 220 Hz, REED .6, DRAG 1 s. Monitor OUT. With AIR one, switch PUSH to PULL then open VENT fully. Reverse the source sign after hysteresis. Vent reduces the command before smoothing.

Choose Compact at 9 HP to save 1 HP. Keep the trip point accessible on either breath. Start at ROOT, then pinch between AIR and VENT in the left finger column. Find VENT 1 mm below the centre of AIR. Try Play for two independent hands. Set ROOT at the top. Move AIR with the left hand, keeping the other hand on VENT, 27 mm above the centre of AIR. The low rail takes the leads outside both arcs. Prefer for reversing breath without clearing the room tone.

## Try to reject the choice

With all leads hanging, sweep AIR to both ends while operating VENT. Reject a snag, hidden legend or unintended change. At .5 settled retain the existing valve state. Reject a new onset there after releasing and reapplying GATE or a failure to invert drive.

[Image assessment](../review.md#p179-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Keep the trip point accessible on either breath. Start at ROOT, then pinch between AIR and VENT in the left finger column. Find VENT 1 mm below the centre of AIR.

Try AIR with ROOT, AIR with VENT. Release the grip to read the marks. Closest simultaneous clearance in mm is kVENT / sAIR · 0.25 / 0.1.

Patch top to bottom at right. IN → GATE → OUT. Drop leads vertically. Vertical leads cover 20.3% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Set ROOT at the top. Move AIR with the left hand, keeping the other hand on VENT, 27 mm above the centre of AIR. The low rail takes the leads outside both arcs.

Try AIR with ROOT, AIR with VENT. Release the grip to read the marks. Closest simultaneous clearance in mm is kDRAG / sAIR · 2.5 / 0.1.

Patch left to right below the hands. IN → GATE → OUT. Drop leads vertically. Vertical leads cover 18.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C36 signal trace](../../C36/P179-B.md) · [All 183 fitted instances](../../C36/P179-B.csv) · [BOM](../../C36/P179-B-bom.md)

Parsed circuit digest `cb44baae0e0caac367da913ec2f4c7ec9402e17e2a16557da459dd83f6cb99cc`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 19.0 | 5.2, 108 |
| iGATE | tipGATE | GATE | Supply bellows pressure while high | 39.87, 64.0 | 25.25, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 9.3, 19 | 41.0, 20 |
| sAIR | partsAIR | AIR | Set commanded pressure 0…1 | 24.05, 37 | 6.0, 64 |
| kREED | partkREED | REED | Raise speaking threshold 0.4…0.8 | 9.3, 57 | 41.0, 53 |
| kDRAG | partkDRAG | DRAG | Shorten amplitude T60 from 3 to 0.1 s | 9.3, 76 | 23.0, 69 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 109.0 | 45.3, 108 |
| tPULL | swPULL.panel | PULL · PUSH · PULL | Reverse bellows direction | 9.3, 95 | 41.0, 85 |
| kVENT | partkVENT | VENT | Bleed 0…50 percent of pressure | 9.3, 38 | 23.0, 37 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDRAG / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iGATE / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iGATE / iIN · 45.0 / 13.68 | — |
| drape | iIN / sAIR · 8.32 / 0.1 | oOUT / tPULL · 13.76154 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tPULL PUSH / tPULL PULL · 0.6881 / 0.05 | tPULL PUSH / tPULL PULL · 0.6881 / 0.05 |
| legend | tPULL PUSH / tPULL · 0.12465 / 0.05 | tPULL PUSH / tPULL · 0.12465 / 0.05 |
| motion | kVENT / sAIR · 5.4 / 0.1 | kDRAG / sAIR · 7.65 / 0.1 |
| plug | iIN / sAIR · 7.707238 / 0.1 | iGATE / iIN · 10.05 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kVENT / sAIR · 0.25 / 0.1 | kDRAG / sAIR · 2.5 / 0.1 |
| screw | iIN / M3-1 · 8.0 / 0.05 | kROOT / M3-1 · 5.0 / 0.05 |
| span | sAIR / kROOT · 68.625215 / 0 | sAIR / kROOT · 36.184577 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kVENT / sAIR · -9.6506 / 0.1 | column · iGATE / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kVENT / sAIR · -7.9907 / 0.1 | column · iGATE / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kVENT / sAIR · -6.3634 / 0.1 | reach · kDRAG / sAIR · -6.0842 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kVENT / sAIR · -4.7361 / 0.1 | reach · kDRAG / sAIR · -4.401 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kVENT / sAIR · -3.0567 / 0.1 | reach · kDRAG / sAIR · -2.6639 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kVENT / sAIR · -1.3839 / 0.1 | adjacent · kREED / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kREED / neighbour · -0.4745 / 0.05 |
