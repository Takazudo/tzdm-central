# P218-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can repeated accents damage the same moving spot without recording the note? Pulse IN periodically and patch a 5 V decay envelope to WORN. Set DRIVE two and HEAL one second. Raise WEAR. Raise HEALV to +5 V and patch ENV to a meter. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Pull WEAR back toward MIX to check healing on the next lap. Trace the cable path first. Try WEAR with DRIVE, WEAR with HEAL, WEAR with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kDRIVE / sWEAR · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 3 HP. Run a finger up WEAR beside the cable column. Pinch DRIVE then HEAL on the right and descend to MIX. Play changes the grip sequence. Straddle WEAR with DRIVE and HEAL. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject sound during silence, no periodic loss on the same cell or non-recovering gain after rest. Reject an ENV waveform copying signed IN or equal recovery at opposite CVs.

[Image assessment](../review.md#p218-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up WEAR beside the cable column. Pinch DRIVE then HEAL on the right and descend to MIX.

Try WEAR with DRIVE, WEAR with HEAL, WEAR with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kDRIVE / sWEAR · 0.25 / 0.1.

Patch top to bottom at left. WORN → IN → OUT → ENV → HEALV. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Straddle WEAR with DRIVE and HEAL. Ride the stroke with a thumb and reach right for MIX above the leads.

Try WEAR with DRIVE, WEAR with HEAL, WEAR with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iHEALV / iWORN · 1.22 / 0.1.

Patch left to right below the hands. IN → WORN → HEALV → OUT → ENV. Drop leads vertically. Vertical leads cover 45.5% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C44 signal trace](../../C44/P218-A.md) · [All 192 fitted instances](../../C44/P218-A.csv) · [BOM](../../C44/P218-A-bom.md)

Parsed circuit digest `dc3647f33b74388b2e81828437568808c1b47c2e7112ba1f1711348852176ea9`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 46 | 5.3, 108 |
| iWORN | tipWORN | WORN | Reinforce damage | 5.45, 19 | 16.52, 108 |
| kDRIVE | partkDRIVE | DRIVE | Detector gain | 31, 23 | 9.3, 28 |
| sWEAR | partsWEAR | WEAR | Damage amount | 16.25, 34 | 27.74, 64 |
| kHEAL | partkHEAL | HEAL | Recovery time | 31, 69 | 46.18, 32 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 46.18, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 78 | 38.96, 108 |
| iHEALV | tipHEALV | HEALV | Offset recovery | 5.45, 109 | 27.74, 108 |
| oENV | partoENV | ENV | Expose damage | 5.45, 94 | 50.18, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDRIVE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iHEALV / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iHEALV / oENV · 15.0 / 13.68 | — |
| drape | iIN / sWEAR · 3.3 / 0.1 | kMIX / oENV · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | kMIX MIX / iHEALV HEALV · 11.2684 / 0.05 | iWORN WORN / iHEALV HEALV · 2.6784 / 0.05 |
| legend | iWORN WORN / iWORN · 0.6116 / 0.05 | iHEALV HEALV / iHEALV · 0.6044 / 0.05 |
| motion | kDRIVE / sWEAR · 5.4 / 0.1 | kMIX / sWEAR · 9.09 / 0.1 |
| plug | iIN / sWEAR · 2.45 / 0.1 | iHEALV / iWORN · 1.22 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDRIVE / sWEAR · 0.25 / 0.1 | iHEALV / iWORN · 1.22 / 0.1 |
| screw | kDRIVE / M3-1 · 8.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sWEAR / kMIX · 23.405729 / 0 | sWEAR / kDRIVE · 50.533532 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kDRIVE / sWEAR · -9.0466 / 0.1 | column · iHEALV / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kDRIVE / sWEAR · -7.1799 / 0.1 | column · iHEALV / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kDRIVE / sWEAR · -5.3498 / 0.1 | column · iHEALV / iWORN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kDRIVE / sWEAR · -3.5199 / 0.1 | column · iHEALV / iWORN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDRIVE / sWEAR · -1.6312 / 0.1 | column · iHEALV / iWORN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iHEALV / iWORN · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iHEALV / iWORN · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kDRIVE / neighbour · -0.5348 / 0.05 |
