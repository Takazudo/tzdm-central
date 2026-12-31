# P218-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can repeated accents damage the same moving spot without recording the note? Pulse IN periodically and patch a 5 V decay envelope to WORN. Set DRIVE two and HEAL one second. Raise WEAR. Switch to WASH and increase GAP. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Pull WEAR back toward MIX to check healing on the next lap. Trace the cable path first. Try WEAR with DRIVE, WEAR with HEAL, WEAR with MIX, GAP with WEAR, WASH with WEAR. Release the grip to read the marks. Closest simultaneous clearance in mm is kMIX / sWEAR · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up WEAR beside the cable column. Pinch DRIVE then HEAL on the right and descend to MIX. Play changes the grip sequence. Straddle WEAR with DRIVE and HEAL. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject sound during silence, no periodic loss on the same cell or non-recovering gain after rest. Reject wider damage during WASH or identical footprints at both GAP extremes.

[Image assessment](../review.md#p218-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up WEAR beside the cable column. Pinch DRIVE then HEAL on the right and descend to MIX.

Try WEAR with DRIVE, WEAR with HEAL, WEAR with MIX, GAP with WEAR, WASH with WEAR. Release the grip to read the marks. Closest simultaneous clearance in mm is kMIX / sWEAR · 0.25 / 0.1.

Patch top to bottom at left. WORN → IN → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle WEAR with DRIVE and HEAL. Ride the stroke with a thumb and reach right for MIX above the leads.

Try WEAR with DRIVE, WEAR with HEAL, WEAR with MIX, GAP with WEAR, WASH with WEAR. Release the grip to read the marks. Closest simultaneous clearance in mm is kMIX / sWEAR · 1.45 / 0.1.

Patch left to right below the hands. IN → WORN → OUT. Drop leads vertically. Vertical leads cover 21.8% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C44 signal trace](../../C44/P218-B.md) · [All 182 fitted instances](../../C44/P218-B.csv) · [BOM](../../C44/P218-B-bom.md)

Parsed circuit digest `5ac5346af8cef91df9559448c2b3dcf286d282b7187d8dd521ef70e3d920e0c5`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 35 | 5.3, 108 |
| iWORN | tipWORN | WORN | Reinforce damage | 5.45, 19 | 25.25, 108 |
| kDRIVE | partkDRIVE | DRIVE | Detector gain | 31, 19 | 9.3, 28 |
| sWEAR | partsWEAR | WEAR | Damage amount | 16.25, 88 | 25.25, 64 |
| kHEAL | partkHEAL | HEAL | Recovery time | 31, 40 | 41.2, 32 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 103 | 41.2, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 109 | 45.2, 108 |
| kGAP | partkGAP | GAP | Widen damage | 31, 61 | 9.3, 48 |
| tWASH | swWASH.panel | WASH · WEAR · WASH | Recover only | 31, 82 | 9.3, 76 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDRIVE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iIN / iWORN · 16.0 / 13.68 | — |
| drape | iIN / sWEAR · 3.3 / 0.1 | kMIX / oOUT · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tWASH WEAR / tWASH WASH · 0.6179 / 0.05 | tWASH WEAR / tWASH WASH · 0.6179 / 0.05 |
| legend | tWASH WEAR / tWASH · 0.10485 / 0.05 | tWASH WEAR / tWASH · 0.10485 / 0.05 |
| motion | kMIX / sWEAR · 5.4 / 0.1 | kMIX / sWEAR · 6.6 / 0.1 |
| plug | oOUT / sWEAR · 3.885297 / 0.1 | iIN / iWORN · 9.95 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kMIX / sWEAR · 0.25 / 0.1 | kMIX / sWEAR · 1.45 / 0.1 |
| screw | kDRIVE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sWEAR / kDRIVE · 19.468573 / 0 | sWEAR / kDRIVE · 51.325378 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kMIX / sWEAR · -9.0466 / 0.1 | column · iIN / iWORN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kMIX / sWEAR · -7.1799 / 0.1 | column · iIN / iWORN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kMIX / sWEAR · -5.3498 / 0.1 | reach · kMIX / sWEAR · -6.604 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kMIX / sWEAR · -3.5199 / 0.1 | reach · kMIX / sWEAR · -5.0248 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kMIX / sWEAR · -1.6312 / 0.1 | reach · kMIX / sWEAR · -3.395 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kMIX / sWEAR · -1.7716 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kDRIVE / neighbour · -0.6539 / 0.05 |
