# P217-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a keyed upper-band grit leave the bottom of a note intact? Send a bass-rich note to IN and a short audio key to KEY. SPLIT 900 Hz, SAG .3. Lift ASH on OUT. Sweep ASHCV with a ±5 V envelope and monitor GRIT separately. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Reach directly across from ASH to SAG. Keep SPLIT clear of that sweep. Trace the cable path first. Try ASH with SPLIT, ASH with SAG, ASH with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kSPLIT / sASH · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 3 HP. Run a finger up ASH beside the cable column. Pinch SPLIT then SAG on the right and descend to MIX. Play changes the grip sequence. Straddle ASH with SPLIT and SAG. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject a nonzero difference at ASH zero, any isolated KEY at OUT or a changed DC bass reference. Reject correlated clean highs on GRIT at minimum depth.

[Image assessment](../review.md#p217-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up ASH beside the cable column. Pinch SPLIT then SAG on the right and descend to MIX.

Try ASH with SPLIT, ASH with SAG, ASH with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kSPLIT / sASH · 0.25 / 0.1.

Patch top to bottom at left. KEY → IN → OUT → GRIT → ASHCV. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Straddle ASH with SPLIT and SAG. Ride the stroke with a thumb and reach right for MIX above the leads.

Try ASH with SPLIT, ASH with SAG, ASH with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iASHCV / iKEY · 1.22 / 0.1.

Patch left to right below the hands. IN → KEY → ASHCV → OUT → GRIT. Drop leads vertically. Vertical leads cover 43.6% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C44 signal trace](../../C44/P217-A.md) · [All 191 fitted instances](../../C44/P217-A.csv) · [BOM](../../C44/P217-A-bom.md)

Parsed circuit digest `21359a88cf2ac2c00e8b02af612ee6bac4d779d20b090384ad0b31c9d5579910`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 35 | 5.3, 108 |
| iKEY | tipKEY | KEY | Drive curvature | 5.45, 19 | 16.52, 108 |
| kSPLIT | partkSPLIT | SPLIT | Separate high | 31, 20 | 9.3, 21 |
| sASH | partsASH | ASH | Increase residual | 16.25, 34 | 27.74, 56 |
| kSAG | partkSAG | SAG | Drop grit | 31, 63 | 46.18, 42 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 46.18, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 52 | 38.96, 108 |
| iASHCV | tipASHCV | ASHCV | Offset ash | 5.45, 109 | 27.74, 108 |
| oGRIT | partoGRIT | GRIT | Residual only | 5.45, 89 | 50.18, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kMIX / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iASHCV / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iIN / iKEY · 16.0 / 13.68 | — |
| drape | iIN / sASH · 3.3 / 0.1 | kMIX / oGRIT · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sASH ASH / oOUT OUT · 7.6948 / 0.05 | oOUT OUT / iASHCV ASHCV · 3.7812 / 0.05 |
| legend | iKEY KEY / iKEY · 0.71 / 0.05 | iASHCV ASHCV / iASHCV · 0.6044 / 0.05 |
| motion | kSPLIT / sASH · 5.4 / 0.1 | kSAG / sASH · 9.09 / 0.1 |
| plug | iIN / sASH · 2.45 / 0.1 | iASHCV / iKEY · 1.22 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSPLIT / sASH · 0.25 / 0.1 | iASHCV / iKEY · 1.22 / 0.1 |
| screw | kSPLIT / M3-1 · 5.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sASH / kMIX · 23.405729 / 0 | sASH / kSPLIT · 51.473408 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSPLIT / sASH · -9.0466 / 0.1 | column · iASHCV / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPLIT / sASH · -7.1799 / 0.1 | column · iASHCV / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPLIT / sASH · -5.3498 / 0.1 | column · iASHCV / iKEY · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPLIT / sASH · -3.5199 / 0.1 | column · iASHCV / iKEY · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSPLIT / sASH · -1.6312 / 0.1 | column · iASHCV / iKEY · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iASHCV / iKEY · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iASHCV / iKEY · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kMIX / neighbour · -0.5348 / 0.05 |
