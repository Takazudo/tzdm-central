# P198-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a dense shake leave the same decay as a sparse one? Set ROOT 220 Hz, DRAG 10 ms, DENSE four and TAIL 1 s. Pulse SHAKE and monitor OUT. Set SEED 42 and apply RESET between two shakes. Latch the chosen seed on RESET, clear queue and modal state and veto simultaneous SHAKE. Otherwise advance the generator across shakes.

Choose Compact at 9 HP to save 1 HP. Run leads down the left seam. Hold DENSE with the thumb and roll ROOT or SEED along the right column. Try Play for two independent hands. Put the right hand on DENSE. Reach across to ROOT above the fan of leads. Set SEED separately before returning to the stroke. Prefer for precisely repeating a collision texture.

## Try to reject the choice

With all leads hanging, sweep DENSE to both ends while operating SEED. Reject a snag, hidden legend or unintended change. Require identical time lists following equal resets, a different list for 43 and no stale events.

[Image assessment](../review.md#p198-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold DENSE with the thumb and roll ROOT or SEED along the right column.

Try DENSE with ROOT, DENSE with SEED. Release the grip to read the marks. Closest simultaneous clearance in mm is kDRAG / sDENSE · 0.25 / 0.1.

Patch top to bottom at left. IN → SHAKE → RESET → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put the right hand on DENSE. Reach across to ROOT above the fan of leads. Set SEED separately before returning to the stroke.

Try DENSE with ROOT, DENSE with SEED. Release the grip to read the marks. Closest simultaneous clearance in mm is kSEED / sDENSE · 2.90869 / 0.1.

Patch left to right below the hands. IN → SHAKE → RESET → OUT. Drop leads vertically. Vertical leads cover 39.6% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C40 signal trace](../../C40/P198-B.md) · [All 186 fitted instances](../../C40/P198-B.csv) · [BOM](../../C40/P198-B-bom.md)

Parsed circuit digest `492419788beba1bf87f0e1ebb69fc3c253e6a8abfa08a22f736347b27508099c`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iSHAKE | tipSHAKE | SHAKE | Replace finite collision queue | 5.45, 49.0 | 18.567, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sDENSE | partsDENSE | DENSE | Select one to eight beads | 21.27, 57 | 44.5, 53 |
| kDRAG | partkDRAG | DRAG | Increase spacing 5…20 ms | 36.02, 47.0 | 27.5, 74 |
| kTAIL | partkTAIL | TAIL | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 75.0 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| kSEED | partkSEED | SEED | Select repeatable seed 1…255 | 36.02, 103.0 | 27.5, 34 |
| iRESET | tipRESET | RESET | Clear queue and restore seed | 5.45, 79.0 | 31.933, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDRAG / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iSHAKE · 30.0 / 13.68 | — |
| drape | iIN / sDENSE · 8.32 / 0.1 | iRESET / kDRAG · 23.287775 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sDENSE DENSE / iRESET RESET · 3.7332 / 0.05 | iSHAKE SHAKE / iRESET RESET · 4.9528 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kDRAG / sDENSE · 5.4 / 0.1 | kSEED / sDENSE · 8.05869 / 0.1 |
| plug | iSHAKE / sDENSE · 7.47 / 0.1 | iRESET / iSHAKE · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDRAG / sDENSE · 0.25 / 0.1 | kSEED / sDENSE · 2.90869 / 0.1 |
| screw | kROOT / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sDENSE / kSEED · 41.999008 / 0 | sDENSE / kROOT · 45.392429 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kDRAG / sDENSE · -9.6506 / 0.1 | column · iIN / iRESET · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kDRAG / sDENSE · -7.9907 / 0.1 | column · iIN / iSHAKE · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kDRAG / sDENSE · -6.3634 / 0.1 | column · iIN / iSHAKE · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kDRAG / sDENSE · -4.7361 / 0.1 | column · iIN / iSHAKE · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDRAG / sDENSE · -3.0567 / 0.1 | column · iIN / iSHAKE · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kDRAG / sDENSE · -1.3839 / 0.1 | adjacent · kROOT / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kROOT / neighbour · -0.4745 / 0.05 |
