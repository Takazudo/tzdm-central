# P198-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a dense shake leave the same decay as a sparse one? Set ROOT 220 Hz, DRAG 10 ms, DENSE four and TAIL 1 s. Pulse SHAKE and monitor OUT. Apply DENS +5 V and listen at LAST. Clip count at eight. Route only the last selected bead, including its four scheduled strikes.

Choose Compact at 9 HP to save 2 HP. Space the collisions while preserving a repeatable comparison. Start at ROOT, then pinch between DENSE and DRAG in the left finger column. Find DRAG 22 mm below the centre of DENSE. Try Play for two independent hands. Set ROOT at the top. Move DENSE with the left hand, keeping the other hand on DRAG, 24 mm below the centre of DENSE. The low rail takes the leads outside both arcs. Keep for contrasting a single bead with the curtain.

## Try to reject the choice

With all leads hanging, sweep DENSE to both ends while operating DRAG. Reject a snag, hidden legend or unintended change. Require ratio 1.91 at maximum and four direct excitations. Reject monitor reassignment before the next SHAKE.

[Image assessment](../review.md#p198-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Space the collisions while preserving a repeatable comparison. Start at ROOT, then pinch between DENSE and DRAG in the left finger column. Find DRAG 22 mm below the centre of DENSE.

Try DENSE with ROOT, DENSE with DRAG. Release the grip to read the marks. Closest simultaneous clearance in mm is kDRAG / sDENSE · 1.721128 / 0.1.

Patch top to bottom at right. IN → SHAKE → DENS → OUT → LAST. Drop leads vertically. Vertical leads cover 24.7% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set ROOT at the top. Move DENSE with the left hand, keeping the other hand on DRAG, 24 mm below the centre of DENSE. The low rail takes the leads outside both arcs.

Try DENSE with ROOT, DENSE with DRAG. Release the grip to read the marks. Closest simultaneous clearance in mm is iDENS / iSHAKE · 1.27 / 0.1.

Patch left to right below the hands. IN → SHAKE → DENS → OUT → LAST. Drop leads vertically. Vertical leads cover 45.1% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C40 signal trace](../../C40/P198-A.md) · [All 194 fitted instances](../../C40/P198-A.csv) · [BOM](../../C40/P198-A-bom.md)

Parsed circuit digest `597344cfa9011ce88e03c4fab324a0ad1f716556320dfb3e56133d77721b6ca9`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 19.0 | 5.2, 108 |
| iSHAKE | tipSHAKE | SHAKE | Replace finite collision queue | 39.87, 41.5 | 16.47, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 9.3, 19 | 45.98, 20 |
| sDENSE | partsDENSE | DENSE | Select one to eight beads | 24.05, 59 | 6.0, 51 |
| kDRAG | partkDRAG | DRAG | Increase spacing 5…20 ms | 9.3, 81 | 23.0, 75 |
| kTAIL | partkTAIL | TAIL | Lengthen amplitude T60 from 0.1 to 3 s | 9.3, 103 | 45.98, 45 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 86.5 | 39.01, 108 |
| iDENS | tipDENS | DENS | Offset count by ±4 | 39.87, 64.0 | 27.74, 108 |
| oLAST | partoLAST | LAST | Final active bead alone | 39.87, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDRAG / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iDENS / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iDENS / iSHAKE · 22.5 / 13.68 | — |
| drape | iDENS / sDENSE · 8.32 / 0.1 | iDENS / kDRAG · 22.33868 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sDENSE DENSE / oOUT OUT · 3.006 / 0.05 | iSHAKE SHAKE / iDENS DENS · 3.3176 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iDENS DENS / iDENS · 0.626 / 0.05 |
| motion | kDRAG / sDENSE · 6.871128 / 0.1 | kDRAG / sDENSE · 9.769689 / 0.1 |
| plug | iDENS / sDENSE · 7.47 / 0.1 | iDENS / iSHAKE · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDRAG / sDENSE · 1.721128 / 0.1 | iDENS / iSHAKE · 1.27 / 0.1 |
| screw | iIN / M3-1 · 8.0 / 0.05 | kROOT / M3-1 · 5.0 / 0.05 |
| span | sDENSE / kROOT · 47.814993 / 0 | sDENSE / kROOT · 43.865207 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kDRAG / sDENSE · -6.188611 / 0.1 | column · iDENS / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kDRAG / sDENSE · -5.122714 / 0.1 | column · iDENS / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kDRAG / sDENSE · -3.92802 / 0.1 | column · iDENS / iSHAKE · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kDRAG / neighbour · -2.8438 / 0.05 | column · iDENS / iSHAKE · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | adjacent · kDRAG / neighbour · -1.7849 / 0.05 | column · iDENS / iSHAKE · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | adjacent · kDRAG / neighbour · -0.7301 / 0.05 | column · iDENS / iSHAKE · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iDENS / iSHAKE · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kROOT / neighbour · -0.3527 / 0.05 |
