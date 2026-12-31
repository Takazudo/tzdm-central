# P251-Core · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Will a single centre seed send a front to the boundary? Clock at 3 Hz and set SEED to 4/31 of five volts, RULE 90, LENGTH five and GROW full. Read CV on a meter. Sweep GROW to full after seeding. Move the active boundary without nudging the rule number.

Choose Compact at 8 HP. It saves 2 HP. Keep GROW with RULE between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put GROW with RULE across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, move the active boundary without nudging the rule number. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p251-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep GROW with RULE between the left cable exits and the setup column. Follow the thumb vertically.

Try GROW with RULE. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / sGROW · 0.3 / 0.1.

Patch top to bottom at left. SEED → CLK → CV → TRIG. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put GROW with RULE across the centre stroke. Approach from the side and let leads fall below both wrists.

Try GROW with RULE. Release the grip to read the marks. Closest simultaneous clearance in mm is kLENGTH / sGROW · 1.55 / 0.1.

Patch left to right below the hands. SEED → CLK → CV → TRIG. Drop leads vertically. Vertical leads cover 28.7% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C51 signal trace](../../C51/P251-Core.md) · [All 150 fitted instances](../../C51/P251-Core.csv) · [BOM](../../C51/P251-Core-bom.md)

Parsed circuit digest `1c59261a20805430be4878e423b45ecfb8c9c596be9c542fdbb670fd7ac1b625`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iSEED | tipSEED | SEED | Sample initial word on first edge | 5.45, 19.0 | 5.55, 107 |
| iCLK | tipCLK | CLK | Advance generation | 5.45, 49.0 | 18.683, 107 |
| kRULE | partkRULE | RULE | Select Wolfram number | 31.05, 32 | 9.2, 30 |
| sGROW | partsGROW | GROW | Enable updates from left | 16.25, 40 | 25.25, 59 |
| kLENGTH | partkLENGTH | LENGTH | Set row size | 31.05, 88 | 41.3, 59 |
| oCV | partoCV | CV | Population fraction | 5.45, 79.0 | 31.817, 107 |
| oTRIG | partoTRIG | TRIG | Single birth | 5.45, 109.0 | 44.95, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLENGTH / neighbour · 0.25 / 0.05 | kLENGTH / neighbour · 0.2 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iSEED / support · 0.7 / 0.05 |
| column | iCLK / iSEED · 30.0 / 13.68 | — |
| drape | iCLK / sGROW · 3.3 / 0.1 | iCLK / sGROW · 25.901916 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sGROW GROW / oCV CV · 9.6332 / 0.05 | iSEED SEED / iCLK CLK · 7.3058 / 0.05 |
| legend | iSEED SEED / iSEED · 0.6572 / 0.05 | oCV CV / oCV · 0.6044 / 0.05 |
| motion | kRULE / sGROW · 5.45 / 0.1 | kLENGTH / sGROW · 6.7 / 0.1 |
| plug | iCLK / sGROW · 2.45 / 0.1 | iCLK / iSEED · 3.133 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iCLK / sGROW · 0.3 / 0.1 | kLENGTH / sGROW · 1.55 / 0.1 |
| screw | oTRIG / M3-2 · 8.5 / 0.05 | iSEED / M3-2 · 10.5 / 0.05 |
| span | sGROW / kRULE · 77.439113 / 0 | sGROW / kRULE · 57.929149 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.4 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kRULE / sGROW · -9.0281 / 0.1 | column · iCLK / iSEED · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kRULE / sGROW · -7.1551 / 0.1 | column · iCLK / iSEED · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kRULE / sGROW · -5.3188 / 0.1 | column · iCLK / iSEED · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kRULE / sGROW · -3.4827 / 0.1 | column · iCLK / iSEED · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kRULE / sGROW · -1.5876 / 0.1 | column · iCLK / iSEED · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kLENGTH / sGROW · -1.6918 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kLENGTH / neighbour · -0.7437 / 0.05 |
