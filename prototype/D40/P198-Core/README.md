# P198-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a dense shake leave the same decay as a sparse one? Set ROOT 220 Hz, DRAG 10 ms, DENSE four and TAIL 1 s. Pulse SHAKE and monitor OUT. Double DENSE to eight and repeat. Event count doubles while individual post-impact decay stays fixed.

Choose Compact at 6 HP to save 3 HP. Space the collisions while preserving a repeatable comparison. Start at ROOT, then pinch between DENSE and DRAG in the left finger column. Find DRAG 6 mm above the centre of DENSE. Try Play for two independent hands. Set ROOT at the top. Move DENSE with the left hand, keeping the other hand on DRAG, 37 mm below the centre of DENSE. The low rail takes the leads outside both arcs. Keep to separate impact density from decay.

## Try to reject the choice

With all leads hanging, sweep DENSE to both ends while operating DRAG. Reject a snag, hidden legend or unintended change. Require 16 then 32 events and −60 dB after one second on an isolated tail. Reject queue growth on retrigger.

[Image assessment](../review.md#p198-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Space the collisions while preserving a repeatable comparison. Start at ROOT, then pinch between DENSE and DRAG in the left finger column. Find DRAG 6 mm above the centre of DENSE.

Try DENSE with ROOT, DENSE with DRAG. Release the grip to read the marks. Closest simultaneous clearance in mm is kDRAG / sDENSE · 0.4 / 0.1.

Patch left to right below the hands. IN → SHAKE → OUT. Drop leads vertically. Vertical leads cover 51.2% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Set ROOT at the top. Move DENSE with the left hand, keeping the other hand on DRAG, 37 mm below the centre of DENSE. The low rail takes the leads outside both arcs.

Try DENSE with ROOT, DENSE with DRAG. Release the grip to read the marks. Closest simultaneous clearance in mm is kROOT / kTAIL · 7.0 / 0.1.

Patch left to right below the hands. IN → SHAKE → OUT. Drop leads vertically. Vertical leads cover 30.8% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C40 signal trace](../../C40/P198-Core.md) · [All 175 fitted instances](../../C40/P198-Core.csv) · [BOM](../../C40/P198-Core-bom.md)

Parsed circuit digest `19407cddebd6fd1a1e8fceae20f82fd1b2d5b3bb06ae199ca71812cfea34dfe2`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.2, 104 | 5.2, 108 |
| iSHAKE | tipSHAKE | SHAKE | Replace finite collision queue | 15.0, 108 | 22.66, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 9.1, 19 | 35.82, 20 |
| sDENSE | partsDENSE | DENSE | Select one to eight beads | 24.0, 66 | 6.0, 38 |
| kDRAG | partkDRAG | DRAG | Increase spacing 5…20 ms | 9.1, 60 | 23.0, 75 |
| kTAIL | partkTAIL | TAIL | Lengthen amplitude T60 from 0.1 to 3 s | 9.1, 81 | 35.82, 45 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDRAG / neighbour · 0.1 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / iSHAKE · 0.3 / 0.1 | iIN / support · 0.35 / 0.05 |
| drape | iIN / kTAIL · 12.328309 / 0.1 | iSHAKE / kDRAG · 22.001751 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iSHAKE SHAKE · 2.678 / 0.05 | oOUT OUT / iSHAKE SHAKE · 10.338 / 0.05 |
| legend | iSHAKE SHAKE / iIN · 0.516407 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kDRAG / sDENSE · 5.55 / 0.1 | kROOT / kTAIL · 13.0 / 0.1 |
| plug | iIN / iSHAKE · 0.584895 / 0.1 | iIN / iSHAKE · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDRAG / sDENSE · 0.4 / 0.1 | kROOT / kTAIL · 7.0 / 0.1 |
| screw | kROOT / M3-1 · 7.539095 / 0.05 | kROOT / M3-1 · 5.0 / 0.05 |
| span | sDENSE / kROOT · 40.991622 / 0 | sDENSE / kDRAG · 50.054004 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iIN / iSHAKE · 4.0 / 13.68 | column · iIN / iSHAKE · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iSHAKE · 4.0 / 13.68 | column · iIN / iSHAKE · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iSHAKE · 4.0 / 13.68 | adjacent · kROOT / neighbour · -3.7595 / 0.05 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kROOT / neighbour · -2.7114 / 0.05 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kROOT / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kROOT / neighbour · -0.5523 / 0.05 |
