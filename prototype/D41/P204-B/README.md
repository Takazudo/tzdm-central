# P204-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Will a hole in a held tone repeat even after I release the key? Feed a sustained note to IN and a 5 ms pulse to KEY. TIME 250 ms, FB .5, WIDTH 60 ms. Compare OUT during the hit and one period later. Assert INV before KEY with EDGE high. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Widen the key window against FB without touching the timing dial. Trace the cable path first. Try WIDTH with TIME, WIDTH with FB, WIDTH with MIX, EDGE with WIDTH. Release the grip to read the marks. Closest simultaneous clearance in mm is kEDGE / sWIDTH · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up WIDTH beside the cable column. Pinch TIME then FB on the right and descend to MIX. Play changes the grip sequence. Straddle WIDTH with TIME and FB. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Isolate the first and second write generations with unequal bursts. Reject damage to the earlier circulating burst when KEY rises. Reject sound from fresh input outside inverted windows or a full step at the boundary.

[Image assessment](../review.md#p204-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up WIDTH beside the cable column. Pinch TIME then FB on the right and descend to MIX.

Try WIDTH with TIME, WIDTH with FB, WIDTH with MIX, EDGE with WIDTH. Release the grip to read the marks. Closest simultaneous clearance in mm is kEDGE / sWIDTH · 0.25 / 0.1.

Patch top to bottom at left. IN → KEY → INV → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle WIDTH with TIME and FB. Ride the stroke with a thumb and reach right for MIX above the leads.

Try WIDTH with TIME, WIDTH with FB, WIDTH with MIX, EDGE with WIDTH. Release the grip to read the marks. Closest simultaneous clearance in mm is kEDGE / sWIDTH · 1.45 / 0.1.

Patch left to right below the hands. IN → KEY → INV → OUT. Drop leads vertically. Vertical leads cover 38.5% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C41 signal trace](../../C41/P204-B.md) · [All 186 fitted instances](../../C41/P204-B.csv) · [BOM](../../C41/P204-B-bom.md)

Parsed circuit digest `a760304815e730955244838dacf1500abc469d08d10280f42580ec2e999d2cd0`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 19.0 | 5.3, 108 |
| iKEY | tipKEY | KEY | Start hole | 5.45, 49.0 | 18.6, 108 |
| kTIME | partkTIME | TIME | Set loop | 31, 19 | 9.3, 21 |
| sWIDTH | partsWIDTH | WIDTH | Lengthen gap | 16.25, 62 | 25.25, 61 |
| kFB | partkFB | FB | Reinject read | 31, 47 | 41.2, 24 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 102 | 41.2, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 109.0 | 45.2, 108 |
| iINV | tipINV | INV | Reverse window | 5.45, 79.0 | 31.9, 108 |
| kEDGE | partkEDGE | EDGE | Soften edges | 31, 76 | 9.3, 76 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kEDGE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iIN / iKEY · 30.0 / 13.68 | — |
| drape | iIN / sWIDTH · 3.3 / 0.1 | kMIX / oOUT · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sWIDTH WIDTH / kEDGE EDGE · 6.8012 / 0.05 | sWIDTH WIDTH / kEDGE EDGE · 7.8116 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iINV INV / iINV · 0.6044 / 0.05 |
| motion | kEDGE / sWIDTH · 5.4 / 0.1 | kEDGE / sWIDTH · 6.6 / 0.1 |
| plug | iKEY / sWIDTH · 2.45 / 0.1 | iIN / iKEY · 3.3 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kEDGE / sWIDTH · 0.25 / 0.1 | kEDGE / sWIDTH · 1.45 / 0.1 |
| screw | kTIME / M3-1 · 4.0 / 0.05 | kFB / M3-1 · 9.0 / 0.05 |
| span | sWIDTH / kTIME · 44.911524 / 0 | sWIDTH / kTIME · 47.493783 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kEDGE / sWIDTH · -9.0466 / 0.1 | column · iIN / iINV · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kEDGE / sWIDTH · -7.1799 / 0.1 | column · iIN / iKEY · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kEDGE / sWIDTH · -5.3498 / 0.1 | column · iIN / iKEY · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kEDGE / sWIDTH · -3.5199 / 0.1 | column · iIN / iKEY · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kEDGE / sWIDTH · -1.6312 / 0.1 | column · iIN / iKEY · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kEDGE / sWIDTH · -1.7716 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kEDGE / neighbour · -0.6539 / 0.05 |
