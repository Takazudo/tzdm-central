# P256-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I play the difference between two recorded impacts without losing the last tap? Pulse TAKE on two short sounds at IR. Excite IN with sparse impulses, LEN 513, TAPER zero and MORPH initially zero. Select NEXT and hit TAKE during the build. Blend the kernels without changing the capture taper.

Choose Compact at 8 HP. It saves 5 HP. Keep MORPH with TAPER between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put MORPH with TAPER across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, blend the kernels without changing the capture taper. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p256-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep MORPH with TAPER between the left cable exits and the setup column. Follow the thumb vertically.

Try MORPH with TAPER. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / sMORPH · 0.3 / 0.1.

Patch top to bottom at left. READY → TAKE → OUT → NEXT → IN → IR. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Put MORPH with TAPER across the centre stroke. Approach from the side and let leads fall below both wrists.

Try MORPH with TAPER. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iIR · 0.908 / 0.1.

Patch left to right below the hands. IN → IR → TAKE → NEXT → OUT → READY. Drop leads vertically. Vertical leads cover 44.8% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C52 signal trace](../../C52/P256-A.md) · [All 190 fitted instances](../../C52/P256-A.csv) · [BOM](../../C52/P256-A-bom.md)

Parsed circuit digest `b27866479d78a0014b68c5ed1e229db1c07d76dfd003da1fec941c02c300498c`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 91.0 | 5.55, 107 |
| iIR | tipIR | IR | Record impulse shape | 5.45, 109.0 | 16.458, 107 |
| iTAKE | tipTAKE | TAKE | Start one kernel | 5.45, 37.0 | 27.366, 107 |
| kLEN | partkLEN | LEN | Set kernel length | 31.05, 88 | 9.2, 59 |
| sMORPH | partsMORPH | MORPH | Blend A toward B | 16.25, 88 | 32.82, 44 |
| kTAPER | partkTAPER | TAPER | Cosine fade on tail | 31.05, 53 | 56.44, 35 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 55.0 | 49.182, 107 |
| iNEXT | tipNEXT | NEXT | Choose other destination | 5.45, 73.0 | 38.274, 107 |
| oREADY | partoREADY | READY | Both kernels complete | 5.45, 19.0 | 60.09, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLEN / neighbour · 0.25 / 0.05 | kLEN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.7 / 0.05 |
| column | iIN / iIR · 18.0 / 13.68 | — |
| drape | iIN / sMORPH · 3.3 / 0.1 | iIN / kLEN · 37.138576 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sMORPH MORPH / iIR IR · 4.786 / 0.05 | oREADY READY / oOUT OUT · 3.8196 / 0.05 |
| legend | oREADY READY / oREADY · 0.71 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kLEN / sMORPH · 5.45 / 0.1 | kLEN / sMORPH · 14.27 / 0.1 |
| plug | iIN / sMORPH · 2.45 / 0.1 | iIN / iIR · 0.908 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iIN / sMORPH · 0.3 / 0.1 | iIN / iIR · 0.908 / 0.1 |
| screw | iIR / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sMORPH / kTAPER · 52.615818 / 0 | sMORPH / kTAPER · 71.147867 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 54.54 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kLEN / sMORPH · -9.0281 / 0.1 | column · iIN / iIR · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kLEN / sMORPH · -7.1551 / 0.1 | column · iIN / iIR · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kLEN / sMORPH · -5.3188 / 0.1 | column · iIN / iIR · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kLEN / sMORPH · -3.4827 / 0.1 | column · iIN / iIR · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kLEN / sMORPH · -1.5876 / 0.1 | column · iIN / iIR · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iIN / iIR · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iIR · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iIN / iIR · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iIR · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kLEN / neighbour · -0.5064 / 0.05 |
