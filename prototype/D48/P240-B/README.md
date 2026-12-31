# P240-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I replace the attack of a cycle without altering its tail? Feed alternating ramps into IN, ground VOCT and set TUNE 110 Hz, ARC 64, EDGE four. Listen after two DRAW pulses. Raise BLEED then select UNDO. Lengthen the painted arc while softening its edge.

Choose Compact at 8 HP. It saves 2 HP. Keep ARC with EDGE between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put ARC with EDGE across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, lengthen the painted arc while softening its edge. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p240-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep ARC with EDGE between the left cable exits and the setup column. Follow the thumb vertically.

Try ARC with EDGE. Release the grip to read the marks. Closest simultaneous clearance in mm is oOUT / sARC · 0.3 / 0.1.

Patch top to bottom at left. DRAW → VOCT → OUT → IN. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put ARC with EDGE across the centre stroke. Approach from the side and let leads fall below both wrists.

Try ARC with EDGE. Release the grip to read the marks. Closest simultaneous clearance in mm is kEDGE / sARC · 1.55 / 0.1.

Patch left to right below the hands. IN → DRAW → VOCT → OUT. Drop leads vertically. Vertical leads cover 43.5% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C48 signal trace](../../C48/P240-B.md) · [All 186 fitted instances](../../C48/P240-B.csv) · [BOM](../../C48/P240-B-bom.md)

Parsed circuit digest `b829a28bd3b264e9e02b68d679f8c1f2d2d459d9907b5128643f3e4b3dd28c8f`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 109.0 | 5.55, 107 |
| iDRAW | tipDRAW | DRAW | Write one sector | 5.45, 19.0 | 18.683, 107 |
| iVOCT | tipVOCT | VOCT | Transpose oscillator | 5.45, 49.0 | 31.817, 107 |
| kTUNE | partkTUNE | TUNE | Set base frequency | 31.05, 47 | 41.3, 59 |
| sARC | partsARC | ARC | Extend angular span | 16.25, 67 | 25.25, 40 |
| kEDGE | partkEDGE | EDGE | Set taper | 31.05, 21 | 9.2, 33 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 79.0 | 44.95, 107 |
| tUNDO | swUNDO.panel | UNDO · NOW · UNDO | Recall previous image | 31.05, 73 | 9.2, 78 |
| kBLEED | partkBLEED | BLEED | Retain old values | 31.05, 99 | 41.3, 24 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBLEED / neighbour · 0.25 / 0.05 | kBLEED / neighbour · 0.2 / 0.05 |
| body | iDRAW / support · 0.6 / 0.05 | iIN / support · 0.7 / 0.05 |
| column | iDRAW / iVOCT · 30.0 / 13.68 | — |
| drape | iDRAW / sARC · 3.3 / 0.1 | iIN / tUNDO · 19.556909 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tUNDO NOW / tUNDO UNDO · 0.64475 / 0.05 | tUNDO NOW / tUNDO UNDO · 0.64475 / 0.05 |
| legend | tUNDO NOW / tUNDO · 0.10485 / 0.05 | tUNDO NOW / tUNDO · 0.10485 / 0.05 |
| motion | kTUNE / sARC · 6.193568 / 0.1 | kEDGE / sARC · 6.7 / 0.1 |
| plug | oOUT / sARC · 2.45 / 0.1 | iDRAW / iIN · 3.133 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | oOUT / sARC · 0.3 / 0.1 | kEDGE / sARC · 1.55 / 0.1 |
| screw | kEDGE / M3-1 · 6.0 / 0.05 | kBLEED / M3-1 · 9.0 / 0.05 |
| span | sARC / kEDGE · 41.987283 / 0 | sARC / kEDGE · 77.565259 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.4 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kTUNE / sARC · -7.254023 / 0.1 | column · iDRAW / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kTUNE / sARC · -5.752997 / 0.1 | column · iDRAW / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kTUNE / sARC · -4.162837 / 0.1 | column · iDRAW / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kTUNE / sARC · -2.502359 / 0.1 | column · iDRAW / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · oOUT / sARC · -1.0775 / 0.1 | column · iDRAW / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kEDGE / sARC · -1.6918 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBLEED / neighbour · -0.7437 / 0.05 |
