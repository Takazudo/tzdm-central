# P236-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a quiet scratch answer a louder sustained note? Feed alternating textures into IN with REC high. Start at 512 samples, bin 1 and unity speed. Patch RANGE to 5 V and HIT to an accent input. Raise roughness while compensating the read rate.

Choose Compact at 8 HP. It saves 5 HP. Keep ROUGH with RATE between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put ROUGH with RATE across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, raise roughness while compensating the read rate. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p236-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep ROUGH with RATE between the left cable exits and the setup column. Follow the thumb vertically.

Try ROUGH with RATE. Release the grip to read the marks. Closest simultaneous clearance in mm is iREC / sROUGH · 0.3 / 0.1.

Patch top to bottom at left. IN → REC → TRIG → RANGE → OUT → HIT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Put ROUGH with RATE across the centre stroke. Approach from the side and let leads fall below both wrists.

Try ROUGH with RATE. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iREC · 0.908 / 0.1.

Patch left to right below the hands. IN → REC → TRIG → RANGE → OUT → HIT. Drop leads vertically. Vertical leads cover 44.7% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C48 signal trace](../../C48/P236-A.md) · [All 190 fitted instances](../../C48/P236-A.csv) · [BOM](../../C48/P236-A-bom.md)

Parsed circuit digest `748000490d7bd6579519403fa1f2d426bd28dfdab427dc76f2b4a453ac7f1ffb`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 19.0 | 5.55, 107 |
| iREC | tipREC | REC | Enable capture | 5.45, 37.0 | 16.458, 107 |
| iTRIG | tipTRIG | TRIG | Choose a grain | 5.45, 55.0 | 27.366, 107 |
| kDUR | partkDUR | DUR | Extend capture | 31.05, 88 | 56.44, 59 |
| sROUGH | partsROUGH | ROUGH | Select crossing bin | 16.25, 43 | 32.82, 48 |
| kRATE | partkRATE | RATE | Playback increment | 31.05, 32 | 9.2, 30 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 91.0 | 49.182, 107 |
| iRANGE | tipRANGE | RANGE | Move target upward | 5.45, 73.0 | 38.274, 107 |
| oHIT | partoHIT | HIT | Exact match pulse | 5.45, 109.0 | 60.09, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDUR / neighbour · 0.25 / 0.05 | kDUR / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.7 / 0.05 |
| column | iIN / iREC · 18.0 / 13.68 | — |
| drape | iIN / sROUGH · 3.3 / 0.1 | iRANGE / sROUGH · 36.588645 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sROUGH ROUGH / iRANGE RANGE · 0.5948 / 0.05 | iTRIG TRIG / iRANGE RANGE · 3.215 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kRATE / sROUGH · 5.45 / 0.1 | kDUR / sROUGH · 14.27 / 0.1 |
| plug | iREC / sROUGH · 2.45 / 0.1 | iIN / iREC · 0.908 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iREC / sROUGH · 0.3 / 0.1 | iIN / iREC · 0.908 / 0.1 |
| screw | oHIT / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sROUGH / kRATE · 74.865261 / 0 | sROUGH / kRATE · 64.214379 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 54.54 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sROUGH · -9.0281 / 0.1 | column · iIN / iRANGE · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sROUGH · -7.1551 / 0.1 | column · iIN / iREC · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sROUGH · -5.3188 / 0.1 | column · iIN / iREC · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sROUGH · -3.4827 / 0.1 | column · iIN / iREC · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kRATE / sROUGH · -1.5876 / 0.1 | column · iIN / iREC · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iIN / iREC · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iREC · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iIN / iREC · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iREC · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kDUR / neighbour · -0.5064 / 0.05 |
