# P222-Core · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I make a notch listen for only the ringing part of an external snare? Feed a broad signal into IN and isolated narrow bursts to SC. CENTER 1 kHz, REL 100 ms. Raise PINCH at OUT. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Trace the cable path first, then try Try PINCH with CENTER, PINCH with REL, PINCH with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kCENTER / sPINCH · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up PINCH beside the cable column. Pinch CENTER then REL on the right and descend to MIX. Play changes the grip sequence. Straddle PINCH with CENTER and REL. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject a dip from an equal-level key two octaves away or a changed bypass when SC is silent.

[Image assessment](../review.md#p222-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up PINCH beside the cable column. Pinch CENTER then REL on the right and descend to MIX.

Try PINCH with CENTER, PINCH with REL, PINCH with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kCENTER / sPINCH · 0.25 / 0.1.

Patch top to bottom at left. SC → IN → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle PINCH with CENTER and REL. Ride the stroke with a thumb and reach right for MIX above the leads.

Try PINCH with CENTER, PINCH with REL, PINCH with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kMIX / sPINCH · 3.233161 / 0.1.

Patch left to right below the hands. IN → SC → OUT. Drop leads vertically. Vertical leads cover 24.6% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C45 signal trace](../../C45/P222-Core.md) · [All 170 fitted instances](../../C45/P222-Core.csv) · [BOM](../../C45/P222-Core-bom.md)

Parsed circuit digest `7cf5533d9858c2985a6d3f510138cd515924680f2f930ea6b621f701cb4f5ecd`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 64.0 | 5.3, 108 |
| iSC | tipSC | SC | Band key | 5.45, 19.0 | 25.25, 108 |
| kCENTER | partkCENTER | CENTER | Key band | 31, 20 | 9.3, 21 |
| sPINCH | partsPINCH | PINCH | Removal fraction | 16.25, 34 | 25.25, 53 |
| kREL | partkREL | REL | Recover | 31, 57 | 41.2, 24 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 96 | 41.2, 76 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 109.0 | 45.2, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kCENTER / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iIN / iSC · 45.0 / 13.68 | — |
| drape | iSC / sPINCH · 3.3 / 0.1 | kMIX / oOUT · 21.249031 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sPINCH PINCH / iIN IN · 0.602 / 0.05 | sPINCH PINCH / kMIX MIX · 9.3416 / 0.05 |
| legend | iSC SC / iSC · 0.6572 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kCENTER / sPINCH · 5.4 / 0.1 | kMIX / sPINCH · 8.383161 / 0.1 |
| plug | iSC / sPINCH · 2.45 / 0.1 | iIN / iSC · 9.95 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kCENTER / sPINCH · 0.25 / 0.1 | kMIX / sPINCH · 3.233161 / 0.1 |
| screw | kCENTER / M3-1 · 5.0 / 0.05 | kREL / M3-1 · 9.0 / 0.05 |
| span | sPINCH / kMIX · 26.354434 / 0 | sPINCH / kCENTER · 55.13052 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kCENTER / sPINCH · -9.0466 / 0.1 | column · iIN / iSC · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kCENTER / sPINCH · -7.1799 / 0.1 | column · iIN / iSC · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kCENTER / sPINCH · -5.3498 / 0.1 | adjacent · kCENTER / neighbour · -4.396 / 0.05 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kCENTER / sPINCH · -3.5199 / 0.1 | adjacent · kCENTER / neighbour · -3.4752 / 0.05 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kCENTER / sPINCH · -1.6312 / 0.1 | adjacent · kCENTER / neighbour · -2.525 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kCENTER / neighbour · -1.5784 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kCENTER / neighbour · -0.6539 / 0.05 |
