# P236-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a quiet scratch answer a louder sustained note? Feed alternating textures into IN with REC high. Start at 512 samples, bin 1 and unity speed. Select INV with EDGE at 25%. Raise roughness while compensating the read rate.

Choose Compact at 8 HP. It saves 2 HP. Keep ROUGH with RATE between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put ROUGH with RATE across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, raise roughness while compensating the read rate. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p236-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep ROUGH with RATE between the left cable exits and the setup column. Follow the thumb vertically.

Try ROUGH with RATE. Release the grip to read the marks. Closest simultaneous clearance in mm is iREC / sROUGH · 0.3 / 0.1.

Patch top to bottom at left. IN → REC → TRIG → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put ROUGH with RATE across the centre stroke. Approach from the side and let leads fall below both wrists.

Try ROUGH with RATE. Release the grip to read the marks. Closest simultaneous clearance in mm is kDUR / sROUGH · 1.55 / 0.1.

Patch left to right below the hands. IN → REC → TRIG → OUT. Drop leads vertically. Vertical leads cover 42.5% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C48 signal trace](../../C48/P236-B.md) · [All 184 fitted instances](../../C48/P236-B.csv) · [BOM](../../C48/P236-B-bom.md)

Parsed circuit digest `41b1d78d5bc0bfb12930f0b12f262406f058644c785a96438bb452a3eb5445da`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 19.0 | 5.55, 107 |
| iREC | tipREC | REC | Enable capture | 5.45, 49.0 | 18.683, 107 |
| iTRIG | tipTRIG | TRIG | Choose a grain | 5.45, 79.0 | 31.817, 107 |
| kDUR | partkDUR | DUR | Extend capture | 31.05, 47 | 41.3, 59 |
| sROUGH | partsROUGH | ROUGH | Select crossing bin | 16.25, 49 | 25.25, 48 |
| kRATE | partkRATE | RATE | Playback increment | 31.05, 21 | 9.2, 30 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 109.0 | 44.95, 107 |
| tINVERT | swINVERT.panel | INVERT · DIR · INV | Reverse bin order | 31.05, 73 | 9.2, 78 |
| kEDGE | partkEDGE | EDGE | Increase end fade | 31.05, 99 | 41.3, 24 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDUR / neighbour · 0.25 / 0.05 | kDUR / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.7 / 0.05 |
| column | iIN / iREC · 30.0 / 13.68 | — |
| drape | iIN / sROUGH · 3.3 / 0.1 | iIN / tINVERT · 19.556909 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sROUGH ROUGH / iTRIG TRIG · 0.662 / 0.05 | tINVERT DIR / tINVERT INVERT · 0.6845 / 0.05 |
| legend | tINVERT INV / tINVERT · 0.16475 / 0.05 | tINVERT INV / tINVERT · 0.16475 / 0.05 |
| motion | kDUR / sROUGH · 5.45 / 0.1 | kDUR / sROUGH · 6.7 / 0.1 |
| plug | iREC / sROUGH · 2.45 / 0.1 | iIN / iREC · 3.133 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iREC / sROUGH · 0.3 / 0.1 | kDUR / sROUGH · 1.55 / 0.1 |
| screw | kRATE / M3-1 · 6.0 / 0.05 | kEDGE / M3-1 · 9.0 / 0.05 |
| span | sROUGH / kRATE · 59.28783 / 0 | sROUGH / kRATE · 68.078936 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.4 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kDUR / sROUGH · -9.0281 / 0.1 | column · iIN / iREC · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kDUR / sROUGH · -7.1551 / 0.1 | column · iIN / iREC · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kDUR / sROUGH · -5.3188 / 0.1 | column · iIN / iREC · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kDUR / sROUGH · -3.4827 / 0.1 | column · iIN / iREC · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDUR / sROUGH · -1.5876 / 0.1 | column · iIN / iREC · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kDUR / sROUGH · -1.6918 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kDUR / neighbour · -0.7437 / 0.05 |
