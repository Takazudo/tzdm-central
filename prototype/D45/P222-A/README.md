# P222-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I make a notch listen for only the ringing part of an external snare? Feed a broad signal into IN and isolated narrow bursts to SC. CENTER 1 kHz, REL 100 ms. Raise PINCH at OUT. Sweep FREQ ±5 V and watch DIP. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Pair PINCH low with REL so a long notch can be blended out in one reach. Trace the cable path first. Try PINCH with CENTER, PINCH with REL, PINCH with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kCENTER / sPINCH · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 3 HP. Run a finger up PINCH beside the cable column. Pinch CENTER then REL on the right and descend to MIX. Play changes the grip sequence. Straddle PINCH with CENTER and REL. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject a dip from an equal-level key two octaves away or a changed bypass when SC is silent. Reject divergent centres or DIP driven by an IN burst with silent SC.

[Image assessment](../review.md#p222-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up PINCH beside the cable column. Pinch CENTER then REL on the right and descend to MIX.

Try PINCH with CENTER, PINCH with REL, PINCH with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kCENTER / sPINCH · 0.25 / 0.1.

Patch top to bottom at left. SC → IN → OUT → DIP → FREQ. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Straddle PINCH with CENTER and REL. Ride the stroke with a thumb and reach right for MIX above the leads.

Try PINCH with CENTER, PINCH with REL, PINCH with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iFREQ / iSC · 1.22 / 0.1.

Patch left to right below the hands. IN → SC → FREQ → OUT → DIP. Drop leads vertically. Vertical leads cover 43.1% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C45 signal trace](../../C45/P222-A.md) · [All 192 fitted instances](../../C45/P222-A.csv) · [BOM](../../C45/P222-A-bom.md)

Parsed circuit digest `ed7b2fcd61fd5836d598f3a20c5ff7b6b76b0abb798538a672f3578d51c007cd`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 41.5 | 5.3, 108 |
| iSC | tipSC | SC | Band key | 5.45, 19.0 | 16.52, 108 |
| kCENTER | partkCENTER | CENTER | Key band | 31, 19 | 9.3, 21 |
| sPINCH | partsPINCH | PINCH | Removal fraction | 16.25, 34 | 27.74, 68 |
| kREL | partkREL | REL | Recover | 31, 75 | 46.18, 49 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 46.18, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 64.0 | 38.96, 108 |
| iFREQ | tipFREQ | FREQ | Tune both filters | 5.45, 109.0 | 27.74, 108 |
| oDIP | partoDIP | DIP | Subtraction | 5.45, 86.5 | 50.18, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kCENTER / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iFREQ / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iFREQ / oDIP · 22.5 / 13.68 | — |
| drape | iIN / sPINCH · 3.3 / 0.1 | iFREQ / sPINCH · 17.25 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sPINCH PINCH / oOUT OUT · 0.6476 / 0.05 | oOUT OUT / iFREQ FREQ · 4.9884 / 0.05 |
| legend | iSC SC / iSC · 0.6572 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kCENTER / sPINCH · 5.4 / 0.1 | kMIX / sPINCH · 9.09 / 0.1 |
| plug | iIN / sPINCH · 2.45 / 0.1 | iFREQ / iSC · 1.22 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kCENTER / sPINCH · 0.25 / 0.1 | iFREQ / iSC · 1.22 / 0.1 |
| screw | kCENTER / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sPINCH / kMIX · 23.405729 / 0 | sPINCH / kCENTER · 40.076229 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kCENTER / sPINCH · -9.0466 / 0.1 | column · iFREQ / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kCENTER / sPINCH · -7.1799 / 0.1 | column · iFREQ / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kCENTER / sPINCH · -5.3498 / 0.1 | column · iFREQ / iSC · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kCENTER / sPINCH · -3.5199 / 0.1 | column · iFREQ / iSC · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kCENTER / sPINCH · -1.6312 / 0.1 | column · iFREQ / iSC · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iFREQ / iSC · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iFREQ / iSC · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kCENTER / neighbour · -0.5348 / 0.05 |
