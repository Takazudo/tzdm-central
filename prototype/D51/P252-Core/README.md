# P252-Core · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a short voltage walk keep recurring after the player stops teaching? Send a stepped 0…5 V sequence into IN and clock CLK at 4 Hz. Hold LEARN high for ten edges, BINS four, MEM eight and TEMP zero. Teach alternating low and high bins then lower MEM. Adjust memory while flattening the transition weights.

Choose Compact at 8 HP. It saves 2 HP. Keep MEM with TEMP between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put MEM with TEMP across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, adjust memory while flattening the transition weights. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p252-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep MEM with TEMP between the left cable exits and the setup column. Follow the thumb vertically.

Try MEM with TEMP. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / sMEM · 0.3 / 0.1.

Patch top to bottom at left. IN → CLK → LEARN → CV. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put MEM with TEMP across the centre stroke. Approach from the side and let leads fall below both wrists.

Try MEM with TEMP. Release the grip to read the marks. Closest simultaneous clearance in mm is kBINS / sMEM · 1.55 / 0.1.

Patch left to right below the hands. IN → CLK → LEARN → CV. Drop leads vertically. Vertical leads cover 29.4% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C51 signal trace](../../C51/P252-Core.md) · [All 150 fitted instances](../../C51/P252-Core.csv) · [BOM](../../C51/P252-Core-bom.md)

Parsed circuit digest `0bf090b048658f161f4e4393e9ba761787deb4ce95fa6f96e90ff63b4b4302e3`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Quantize training level | 5.45, 19.0 | 5.55, 107 |
| iCLK | tipCLK | CLK | Advance one state | 5.45, 49.0 | 18.683, 107 |
| iLEARN | tipLEARN | LEARN | Write while high | 5.45, 79.0 | 31.817, 107 |
| kBINS | partkBINS | BINS | Set state count | 31.05, 88 | 9.2, 59 |
| sMEM | partsMEM | MEM | Set history length | 16.25, 49 | 25.25, 58 |
| kTEMP | partkTEMP | TEMP | Flatten weights | 31.05, 32 | 41.3, 31 |
| oCV | partoCV | CV | Selected bin centre | 5.45, 109.0 | 44.95, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBINS / neighbour · 0.25 / 0.05 | kBINS / neighbour · 0.2 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.7 / 0.05 |
| column | iCLK / iIN · 30.0 / 13.68 | — |
| drape | iCLK / sMEM · 3.3 / 0.1 | iCLK / sMEM · 26.882961 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sMEM MEM / iLEARN LEARN · 0.6644 / 0.05 | iLEARN LEARN / iCLK CLK · 6.3072 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | oCV CV / oCV · 0.6044 / 0.05 |
| motion | kTEMP / sMEM · 5.553104 / 0.1 | kBINS / sMEM · 6.7 / 0.1 |
| plug | iCLK / sMEM · 2.45 / 0.1 | iCLK / iIN · 3.133 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iCLK / sMEM · 0.3 / 0.1 | kBINS / sMEM · 1.55 / 0.1 |
| screw | oCV / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sMEM / kTEMP · 69.516166 / 0 | sMEM / kTEMP · 59.804148 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.4 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kTEMP / sMEM · -8.755073 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kTEMP / sMEM · -6.9495 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kTEMP / sMEM · -5.153507 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kTEMP / sMEM · -3.34458 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kTEMP / sMEM · -1.469552 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kBINS / sMEM · -1.6918 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBINS / neighbour · -0.7437 / 0.05 |
