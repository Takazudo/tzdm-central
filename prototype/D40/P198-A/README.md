# P198-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a dense shake leave the same decay as a sparse one? Set ROOT 220 Hz, DRAG 10 ms, DENSE four and TAIL 1 s. Pulse SHAKE and monitor OUT. Apply DENS +5 V and listen at LAST. Clip count at eight. Route only the last selected bead, including its four scheduled strikes.

Choose Compact at 9 HP to save 2 HP. Run leads down the left seam. Hold DENSE with the thumb and roll ROOT or TAIL along the right column. Try Play for two independent hands. Put the right hand on DENSE. Reach across to ROOT above the fan of leads. Set TAIL separately before returning to the stroke. Keep for contrasting a single bead with the curtain.

## Try to reject the choice

With all leads hanging, sweep DENSE to both ends while operating TAIL. Reject a snag, hidden legend or unintended change. Require ratio 1.91 at maximum and four direct excitations. Reject monitor reassignment before the next SHAKE.

[Image assessment](../review.md#p198-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold DENSE with the thumb and roll ROOT or TAIL along the right column.

Try DENSE with ROOT, DENSE with TAIL. Release the grip to read the marks. Closest simultaneous clearance in mm is kDRAG / sDENSE · 0.25 / 0.1.

Patch top to bottom at left. IN → SHAKE → DENS → OUT → LAST. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put the right hand on DENSE. Reach across to ROOT above the fan of leads. Set TAIL separately before returning to the stroke.

Try DENSE with ROOT, DENSE with TAIL. Release the grip to read the marks. Closest simultaneous clearance in mm is iDENS / iSHAKE · 1.27 / 0.1.

Patch left to right below the hands. IN → SHAKE → DENS → OUT → LAST. Drop leads vertically. Vertical leads cover 45.1% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C40 signal trace](../../C40/P198-A.md) · [All 194 fitted instances](../../C40/P198-A.csv) · [BOM](../../C40/P198-A-bom.md)

Parsed circuit digest `5294ccad1316e7c374333eefb2cb9d5f44d73818aad755bbd7422cbe7fc53a40`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iSHAKE | tipSHAKE | SHAKE | Replace finite collision queue | 5.45, 41.5 | 16.47, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sDENSE | partsDENSE | DENSE | Select one to eight beads | 21.27, 57 | 49.48, 53 |
| kDRAG | partkDRAG | DRAG | Increase spacing 5…20 ms | 36.02, 61.0 | 32.48, 74 |
| kTAIL | partkTAIL | TAIL | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 103.0 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 86.5 | 39.01, 108 |
| iDENS | tipDENS | DENS | Offset count by ±4 | 5.45, 64.0 | 27.74, 108 |
| oLAST | partoLAST | LAST | Final active bead alone | 5.45, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDRAG / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iDENS / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iDENS / iSHAKE · 22.5 / 13.68 | — |
| drape | iDENS / sDENSE · 8.32 / 0.1 | iDENS / kDRAG · 23.328816 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sDENSE DENSE / oOUT OUT · 2.9556 / 0.05 | iSHAKE SHAKE / iDENS DENS · 3.3176 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iDENS DENS / iDENS · 0.626 / 0.05 |
| motion | kDRAG / sDENSE · 5.4 / 0.1 | kDRAG / sDENSE · 8.5961 / 0.1 |
| plug | iDENS / sDENSE · 7.47 / 0.1 | iDENS / iSHAKE · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDRAG / sDENSE · 0.25 / 0.1 | iDENS / iSHAKE · 1.27 / 0.1 |
| screw | kROOT / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sDENSE / kTAIL · 41.999008 / 0 | sDENSE / kROOT · 42.338505 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kDRAG / sDENSE · -9.6506 / 0.1 | column · iDENS / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kDRAG / sDENSE · -7.9907 / 0.1 | column · iDENS / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kDRAG / sDENSE · -6.3634 / 0.1 | column · iDENS / iSHAKE · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kDRAG / sDENSE · -4.7361 / 0.1 | column · iDENS / iSHAKE · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDRAG / sDENSE · -3.0567 / 0.1 | column · iDENS / iSHAKE · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kDRAG / sDENSE · -1.3839 / 0.1 | column · iDENS / iSHAKE · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iDENS / iSHAKE · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kROOT / neighbour · -0.3527 / 0.05 |
