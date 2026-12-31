# P224-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can one hand bring two independent tremolo patterns into alignment only when both players answer? Feed uneven attacks to IN and AUX. Set RATE 2 Hz and CURVE one. Increase LOCK while monitoring L and R. Choose SWAP and increase LAG. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Release LOCK toward MIX to compare the stereo gains against dry. Trace the cable path first. Try LOCK with RATE, LOCK with CURVE, LOCK with MIX, SWAP with LOCK, LAG with LOCK. Release the grip to read the marks. Closest simultaneous clearance in mm is kLAG / sLOCK · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up LOCK beside the cable column. Pinch RATE then CURVE on the right and descend to MIX. Play changes the grip sequence. Straddle LOCK with RATE and CURVE. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject lock after an isolated hit, an unchanged phase gap under sustained competition or an audible unplugged side. Reject swapped programmes or unchanged time to lock at maximum LAG.

[Image assessment](../review.md#p224-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up LOCK beside the cable column. Pinch RATE then CURVE on the right and descend to MIX.

Try LOCK with RATE, LOCK with CURVE, LOCK with MIX, SWAP with LOCK, LAG with LOCK. Release the grip to read the marks. Closest simultaneous clearance in mm is kLAG / sLOCK · 0.25 / 0.1.

Patch top to bottom at left. AUX → IN → L → R. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle LOCK with RATE and CURVE. Ride the stroke with a thumb and reach right for MIX above the leads.

Try LOCK with RATE, LOCK with CURVE, LOCK with MIX, SWAP with LOCK, LAG with LOCK. Release the grip to read the marks. Closest simultaneous clearance in mm is kLAG / sLOCK · 1.45 / 0.1.

Patch left to right below the hands. IN → AUX → L → R. Drop leads vertically. Vertical leads cover 39.1% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C45 signal trace](../../C45/P224-B.md) · [All 191 fitted instances](../../C45/P224-B.csv) · [BOM](../../C45/P224-B-bom.md)

Parsed circuit digest `82edbf9dd7257c01340c2bbb0a745bb26d141b5de78cba329e3e89601c89c66d`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 49.0 | 5.3, 108 |
| iAUX | tipAUX | AUX | Right programme | 5.45, 19.0 | 18.6, 108 |
| kRATE | partkRATE | RATE | Free rate | 31, 19 | 9.3, 21 |
| sLOCK | partsLOCK | LOCK | Coupling | 16.25, 70 | 25.25, 68 |
| kCURVE | partkCURVE | CURVE | Envelope exponent | 31, 40 | 41.2, 24 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 103 | 41.2, 77 |
| oL | partoL | L | Left after MIX | 5.45, 79.0 | 31.9, 108 |
| oR | partoR | R | Right after MIX | 5.45, 109.0 | 45.2, 108 |
| tSWAP | swSWAP.panel | SWAP · OWN · SWAP | Exchange gains | 31, 61 | 9.3, 48 |
| kLAG | partkLAG | LAG | Pull time | 31, 82 | 9.3, 76 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kCURVE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iAUX / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iAUX / iIN · 30.0 / 13.68 | — |
| drape | iAUX / sLOCK · 3.3 / 0.1 | iAUX / sLOCK · 18.127817 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tSWAP OWN / tSWAP SWAP · 0.63275 / 0.05 | tSWAP OWN / tSWAP SWAP · 0.63275 / 0.05 |
| legend | tSWAP OWN / tSWAP · 0.10485 / 0.05 | tSWAP OWN / tSWAP · 0.10485 / 0.05 |
| motion | kLAG / sLOCK · 5.4 / 0.1 | kLAG / sLOCK · 6.6 / 0.1 |
| plug | oL / sLOCK · 2.45 / 0.1 | iAUX / iIN · 3.3 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kLAG / sLOCK · 0.25 / 0.1 | kLAG / sLOCK · 1.45 / 0.1 |
| screw | kRATE / M3-1 · 4.0 / 0.05 | kCURVE / M3-1 · 9.0 / 0.05 |
| span | sLOCK / kRATE · 37.127878 / 0 | sLOCK / kRATE · 40.739087 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kLAG / sLOCK · -7.1799 / 0.1 | column · iAUX / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kLAG / sLOCK · -5.3498 / 0.1 | column · iAUX / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kLAG / sLOCK · -3.5199 / 0.1 | column · iAUX / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kLAG / sLOCK · -1.6312 / 0.1 | column · iAUX / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kLAG / sLOCK · -1.7716 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kCURVE / neighbour · -0.6539 / 0.05 |
