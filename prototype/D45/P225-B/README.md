# P225-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can an EQ lift start before the strike it belongs to? Feed two unequal attacks to IN. LOOK 40 ms, THR .2. Increase FLASH and monitor OUT. Choose ONCE and increase REL. Reset with SYNC. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Put THR alongside FLASH for finding which hits light the shelf. Trace the cable path first. Try FLASH with LOOK, FLASH with THR, FLASH with MIX, ONCE with FLASH, REL with FLASH. Release the grip to read the marks. Closest simultaneous clearance in mm is kREL / sFLASH · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up FLASH beside the cable column. Pinch LOOK then THR on the right and descend to MIX. Play changes the grip sequence. Straddle FLASH with LOOK and THR. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject an early dry peak, a missing lead on a qualifying second event or an advanced output when no threshold is crossed. Reject a second flash before reset or a displaced peak after changing REL.

[Image assessment](../review.md#p225-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up FLASH beside the cable column. Pinch LOOK then THR on the right and descend to MIX.

Try FLASH with LOOK, FLASH with THR, FLASH with MIX, ONCE with FLASH, REL with FLASH. Release the grip to read the marks. Closest simultaneous clearance in mm is kREL / sFLASH · 0.25 / 0.1.

Patch top to bottom at left. SYNC → IN → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle FLASH with LOOK and THR. Ride the stroke with a thumb and reach right for MIX above the leads.

Try FLASH with LOOK, FLASH with THR, FLASH with MIX, ONCE with FLASH, REL with FLASH. Release the grip to read the marks. Closest simultaneous clearance in mm is kTHR / sFLASH · 1.45 / 0.1.

Patch left to right below the hands. IN → SYNC → OUT. Drop leads vertically. Vertical leads cover 19.6% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C45 signal trace](../../C45/P225-B.md) · [All 183 fitted instances](../../C45/P225-B.csv) · [BOM](../../C45/P225-B-bom.md)

Parsed circuit digest `253bcd8ffda2cd27061b92ae88bd211593fea6ad35f83a127ca1553ee931b2be`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 45 | 5.3, 108 |
| iSYNC | tipSYNC | SYNC | Rearm and clear windows | 5.45, 19 | 25.25, 108 |
| kLOOK | partkLOOK | LOOK | Delay both legs | 31, 19 | 9.3, 21 |
| sFLASH | partsFLASH | FLASH | Boost shelf | 16.25, 69 | 25.25, 59 |
| kTHR | partkTHR | THR | Strike threshold | 31, 40 | 41.2, 49 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 103 | 41.2, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 109 | 45.2, 108 |
| tONCE | swONCE.panel | ONCE · ALL · ONCE | Repeat policy | 31, 61 | 9.3, 48 |
| kREL | partkREL | REL | Close window | 31, 82 | 9.3, 76 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLOOK / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iIN / iSYNC · 26.0 / 13.68 | — |
| drape | iIN / sFLASH · 3.3 / 0.1 | kMIX / oOUT · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tONCE ALL / tONCE ONCE · 0.6299 / 0.05 | tONCE ALL / tONCE ONCE · 0.6299 / 0.05 |
| legend | tONCE ONCE / tONCE · 0.16475 / 0.05 | tONCE ONCE / tONCE · 0.16475 / 0.05 |
| motion | kREL / sFLASH · 5.4 / 0.1 | kTHR / sFLASH · 6.6 / 0.1 |
| plug | iIN / sFLASH · 5.54973 / 0.1 | iIN / iSYNC · 9.95 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kREL / sFLASH · 0.25 / 0.1 | kTHR / sFLASH · 1.45 / 0.1 |
| screw | kLOOK / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sFLASH / kLOOK · 38.103625 / 0 | sFLASH / kLOOK · 49.412546 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kREL / sFLASH · -9.0466 / 0.1 | column · iIN / iSYNC · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kREL / sFLASH · -7.1799 / 0.1 | column · iIN / iSYNC · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kREL / sFLASH · -5.3498 / 0.1 | reach · kTHR / sFLASH · -6.604 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kREL / sFLASH · -3.5199 / 0.1 | reach · kTHR / sFLASH · -5.0248 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kREL / sFLASH · -1.6312 / 0.1 | reach · kTHR / sFLASH · -3.395 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kTHR / sFLASH · -1.7716 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kLOOK / neighbour · -0.6539 / 0.05 |
