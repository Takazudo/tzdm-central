# P258-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Will a single attack return intact when the three spectral ages meet? Send isolated clicks to IN. Set SPAN eight, RATE four and TILE zero. Compare OUT with an equally delayed copy. Pulse RST one hop before a wrap. Hold the age limit while aligning the tiles.

Choose Compact at 8 HP. It saves 3 HP. Keep TILE with SPAN between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put TILE with SPAN across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, hold the age limit while aligning the tiles. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p258-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep TILE with SPAN between the left cable exits and the setup column. Follow the thumb vertically.

Try TILE with SPAN. Release the grip to read the marks. Closest simultaneous clearance in mm is iRST / sTILE · 0.3 / 0.1.

Patch top to bottom at left. IN → FREEZ → RST → OUT → WRAP. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put TILE with SPAN across the centre stroke. Approach from the side and let leads fall below both wrists.

Try TILE with SPAN. Release the grip to read the marks. Closest simultaneous clearance in mm is iFREEZ / iIN · 1.095 / 0.1.

Patch left to right below the hands. IN → FREEZ → RST → OUT → WRAP. Drop leads vertically. Vertical leads cover 45.9% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C52 signal trace](../../C52/P258-A.md) · [All 182 fitted instances](../../C52/P258-A.csv) · [BOM](../../C52/P258-A-bom.md)

Parsed circuit digest `a22dcc1600f0f79781203ee2e541b12b817bb4b4d423e49c6c382f7a40d99917`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 19.0 | 5.55, 107 |
| iFREEZ | tipFREEZ | FREEZ | Stop writing frames | 5.45, 41.5 | 16.645, 107 |
| kSPAN | partkSPAN | SPAN | Choose age range | 31.05, 32 | 46.28, 32 |
| sTILE | partsTILE | TILE | Separate three ages | 16.25, 76 | 27.74, 57 |
| kRATE | partkRATE | RATE | Advance every selected interval | 31.05, 88 | 9.2, 59 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 86.5 | 38.835, 107 |
| iRST | tipRST | RST | Home read head | 5.45, 64.0 | 27.74, 107 |
| oWRAP | partoWRAP | WRAP | Age wrap | 5.45, 109.0 | 49.93, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kRATE / neighbour · 0.25 / 0.05 | kRATE / neighbour · 0.2 / 0.05 |
| body | iFREEZ / support · 0.6 / 0.05 | iIN / support · 0.7 / 0.05 |
| column | iFREEZ / iIN · 22.5 / 13.68 | — |
| drape | iFREEZ / sTILE · 3.3 / 0.1 | iRST / sTILE · 27.25 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sTILE TILE / oWRAP WRAP · 3.6644 / 0.05 | oWRAP WRAP / oOUT OUT · 4.3282 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | oWRAP WRAP / oWRAP · 0.6116 / 0.05 |
| motion | kRATE / sTILE · 5.45 / 0.1 | kRATE / sTILE · 9.19 / 0.1 |
| plug | iRST / sTILE · 2.45 / 0.1 | iFREEZ / iIN · 1.095 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iRST / sTILE · 0.3 / 0.1 | iFREEZ / iIN · 1.095 / 0.1 |
| screw | oWRAP / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sTILE / kSPAN · 43.929528 / 0 | sTILE / kSPAN · 60.685283 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.38 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sTILE · -9.0281 / 0.1 | column · iFREEZ / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sTILE · -7.1551 / 0.1 | column · iFREEZ / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sTILE · -5.3188 / 0.1 | column · iFREEZ / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sTILE · -3.4827 / 0.1 | column · iFREEZ / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kRATE / sTILE · -1.5876 / 0.1 | column · iFREEZ / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iFREEZ / iIN · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iFREEZ / iIN · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kRATE / neighbour · -0.6258 / 0.05 |
