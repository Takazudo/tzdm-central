# P222-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I make a notch listen for only the ringing part of an external snare? Feed a broad signal into IN and isolated narrow bursts to SC. CENTER 1 kHz, REL 100 ms. Raise PINCH at OUT. Select WIDE and trim DEP. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Pair PINCH low with REL so a long notch can be blended out in one reach. Trace the cable path first. Try PINCH with CENTER, PINCH with REL, PINCH with MIX, DEP with PINCH, WIDE with PINCH. Release the grip to read the marks. Closest simultaneous clearance in mm is kMIX / sPINCH · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up PINCH beside the cable column. Pinch CENTER then REL on the right and descend to MIX. Play changes the grip sequence. Straddle PINCH with CENTER and REL. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject a dip from an equal-level key two octaves away or a changed bypass when SC is silent. Reject extra triggering by off-band keys or more attenuation than DEP permits.

[Image assessment](../review.md#p222-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up PINCH beside the cable column. Pinch CENTER then REL on the right and descend to MIX.

Try PINCH with CENTER, PINCH with REL, PINCH with MIX, DEP with PINCH, WIDE with PINCH. Release the grip to read the marks. Closest simultaneous clearance in mm is kMIX / sPINCH · 0.25 / 0.1.

Patch top to bottom at left. SC → IN → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle PINCH with CENTER and REL. Ride the stroke with a thumb and reach right for MIX above the leads.

Try PINCH with CENTER, PINCH with REL, PINCH with MIX, DEP with PINCH, WIDE with PINCH. Release the grip to read the marks. Closest simultaneous clearance in mm is kMIX / sPINCH · 1.45 / 0.1.

Patch left to right below the hands. IN → SC → OUT. Drop leads vertically. Vertical leads cover 19.2% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C45 signal trace](../../C45/P222-B.md) · [All 182 fitted instances](../../C45/P222-B.csv) · [BOM](../../C45/P222-B-bom.md)

Parsed circuit digest `15b57de53ff9a57d8a7b5b23d433052bf740b3ca49c49599ab0c8c4ca367dbea`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 84 | 5.3, 108 |
| iSC | tipSC | SC | Band key | 5.45, 19 | 25.25, 108 |
| kCENTER | partkCENTER | CENTER | Key band | 31, 19 | 9.3, 21 |
| sPINCH | partsPINCH | PINCH | Removal fraction | 16.25, 89 | 25.25, 68 |
| kREL | partkREL | REL | Recover | 31, 40 | 41.2, 49 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 103 | 41.2, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 109 | 45.2, 108 |
| kDEP | partkDEP | DEP | Depth ceiling | 31, 61 | 9.3, 48 |
| tWIDE | swWIDE.panel | WIDE · NAR · WIDE | Removal width | 31, 82 | 9.3, 76 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kCENTER / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iIN / oOUT · 25.0 / 13.68 | — |
| drape | iIN / sPINCH · 3.3 / 0.1 | iSC / sPINCH · 17.25 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tWIDE NAR / tWIDE WIDE · 0.6179 / 0.05 | tWIDE NAR / tWIDE WIDE · 0.6179 / 0.05 |
| legend | tWIDE NAR / tWIDE · 0.11475 / 0.05 | tWIDE NAR / tWIDE · 0.11475 / 0.05 |
| motion | kMIX / sPINCH · 5.4 / 0.1 | kMIX / sPINCH · 6.6 / 0.1 |
| plug | iIN / sPINCH · 2.45 / 0.1 | iIN / iSC · 9.95 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kMIX / sPINCH · 0.25 / 0.1 | kMIX / sPINCH · 1.45 / 0.1 |
| screw | kCENTER / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sPINCH / kCENTER · 18.483383 / 0 | sPINCH / kCENTER · 40.739087 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kMIX / sPINCH · -9.0466 / 0.1 | column · iIN / iSC · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kMIX / sPINCH · -7.1799 / 0.1 | column · iIN / iSC · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kMIX / sPINCH · -5.3498 / 0.1 | reach · kMIX / sPINCH · -6.604 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kMIX / sPINCH · -3.5199 / 0.1 | reach · kMIX / sPINCH · -5.0248 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kMIX / sPINCH · -1.6312 / 0.1 | reach · kMIX / sPINCH · -3.395 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kMIX / sPINCH · -1.7716 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kCENTER / neighbour · -0.6539 / 0.05 |
