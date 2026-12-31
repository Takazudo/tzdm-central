# P258-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Will a single attack return intact when the three spectral ages meet? Send isolated clicks to IN. Set SPAN eight, RATE four and TILE zero. Compare OUT with an equally delayed copy. Select BACK and rotate SEED at full TILE. Hold the age limit while aligning the tiles.

Choose Compact at 8 HP. It saves 2 HP. Keep TILE with SPAN between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put TILE with SPAN across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, hold the age limit while aligning the tiles. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p258-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep TILE with SPAN between the left cable exits and the setup column. Follow the thumb vertically.

Try TILE with SPAN. Release the grip to read the marks. Closest simultaneous clearance in mm is iFREEZ / sTILE · 0.3 / 0.1.

Patch top to bottom at left. IN → FREEZ → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put TILE with SPAN across the centre stroke. Approach from the side and let leads fall below both wrists.

Try TILE with SPAN. Release the grip to read the marks. Closest simultaneous clearance in mm is kRATE / sTILE · 1.55 / 0.1.

Patch left to right below the hands. IN → FREEZ → OUT. Drop leads vertically. Vertical leads cover 23.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C52 signal trace](../../C52/P258-B.md) · [All 178 fitted instances](../../C52/P258-B.csv) · [BOM](../../C52/P258-B-bom.md)

Parsed circuit digest `97c1a5e43d4c53eaa9f576f8e441a518e08f6537055cff8a8f7906ea0980385f`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 19.0 | 5.55, 107 |
| iFREEZ | tipFREEZ | FREEZ | Stop writing frames | 5.45, 64.0 | 25.25, 107 |
| kSPAN | partkSPAN | SPAN | Choose age range | 31.05, 21 | 41.3, 32 |
| sTILE | partsTILE | TILE | Separate three ages | 16.25, 79 | 25.25, 57 |
| kRATE | partkRATE | RATE | Advance every selected interval | 31.05, 47 | 9.2, 59 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 109.0 | 44.95, 107 |
| tBACK | swBACK.panel | BACK · FWD · BACK | Choose age direction | 31.05, 73 | 41.3, 78 |
| kSEED | partkSEED | SEED | Rotate group offsets | 31.05, 99 | 9.2, 24 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kRATE / neighbour · 0.25 / 0.05 | kRATE / neighbour · 0.2 / 0.05 |
| body | iFREEZ / support · 0.6 / 0.05 | iIN / support · 0.7 / 0.05 |
| column | iFREEZ / iIN · 45.0 / 13.68 | — |
| drape | iFREEZ / sTILE · 3.3 / 0.1 | oOUT / tBACK · 19.556909 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tBACK FWD / tBACK BACK · 0.68275 / 0.05 | tBACK FWD / tBACK BACK · 0.68275 / 0.05 |
| legend | tBACK FWD / tBACK · 0.10485 / 0.05 | tBACK FWD / tBACK · 0.10485 / 0.05 |
| motion | kSEED / sTILE · 6.193568 / 0.1 | kRATE / sTILE · 6.7 / 0.1 |
| plug | iFREEZ / sTILE · 2.45 / 0.1 | iFREEZ / iIN · 9.7 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iFREEZ / sTILE · 0.3 / 0.1 | kRATE / sTILE · 1.55 / 0.1 |
| screw | kSPAN / M3-1 · 6.0 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sTILE / kSPAN · 30.269802 / 0 | sTILE / kSPAN · 61.667968 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.4 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSEED / sTILE · -7.254023 / 0.1 | column · iFREEZ / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSEED / sTILE · -5.752997 / 0.1 | column · iFREEZ / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSEED / sTILE · -4.162837 / 0.1 | reach · kRATE / sTILE · -6.5545 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSEED / sTILE · -2.502359 / 0.1 | reach · kRATE / sTILE · -4.9653 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · iFREEZ / sTILE · -1.0775 / 0.1 | reach · kRATE / sTILE · -3.3254 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kRATE / sTILE · -1.6918 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kRATE / neighbour · -0.7437 / 0.05 |
