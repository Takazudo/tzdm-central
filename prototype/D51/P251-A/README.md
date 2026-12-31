# P251-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Will a single centre seed send a front to the boundary? Clock at 3 Hz and set SEED to 4/31 of five volts, RULE 90, LENGTH five and GROW full. Read CV on a meter. Reset when a birth touches the edge. Move the active boundary without nudging the rule number.

Choose Compact at 8 HP. It saves 5 HP. Keep GROW with RULE between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put GROW with RULE across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, move the active boundary without nudging the rule number. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p251-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep GROW with RULE between the left cable exits and the setup column. Follow the thumb vertically.

Try GROW with RULE. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / sGROW · 0.3 / 0.1.

Patch top to bottom at left. SEED → CLK → RST → CV → TRIG → EDGE. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Put GROW with RULE across the centre stroke. Approach from the side and let leads fall below both wrists.

Try GROW with RULE. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / iRST · 0.908 / 0.1.

Patch left to right below the hands. SEED → CLK → RST → CV → TRIG → EDGE. Drop leads vertically. Vertical leads cover 43.8% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C51 signal trace](../../C51/P251-A.md) · [All 165 fitted instances](../../C51/P251-A.csv) · [BOM](../../C51/P251-A-bom.md)

Parsed circuit digest `5a9b9053363707ba9dd8d3ff0cf5006da161dba563dc3cd9550aa8b325fa657b`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iSEED | tipSEED | SEED | Sample initial word on first edge | 5.45, 19.0 | 5.55, 107 |
| iCLK | tipCLK | CLK | Advance generation | 5.45, 37.0 | 16.458, 107 |
| kRULE | partkRULE | RULE | Select Wolfram number | 31.05, 48 | 9.2, 30 |
| sGROW | partsGROW | GROW | Enable updates from left | 16.25, 40 | 32.82, 59 |
| kLENGTH | partkLENGTH | LENGTH | Set row size | 31.05, 88 | 56.44, 59 |
| oCV | partoCV | CV | Population fraction | 5.45, 73.0 | 38.274, 107 |
| oTRIG | partoTRIG | TRIG | Single birth | 5.45, 91.0 | 49.182, 107 |
| iRST | tipRST | RST | Rearm seed | 5.45, 55.0 | 27.366, 107 |
| oEDGE | partoEDGE | EDGE | End cell changed | 5.45, 109.0 | 60.09, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLENGTH / neighbour · 0.25 / 0.05 | kLENGTH / neighbour · 0.2 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iSEED / support · 0.7 / 0.05 |
| column | iCLK / iRST · 18.0 / 13.68 | — |
| drape | iCLK / sGROW · 3.3 / 0.1 | iRST / sGROW · 25.701033 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sGROW GROW / oCV CV · 3.6332 / 0.05 | oTRIG TRIG / oEDGE EDGE · 4.343 / 0.05 |
| legend | iSEED SEED / iSEED · 0.6572 / 0.05 | oCV CV / oCV · 0.6044 / 0.05 |
| motion | kRULE / sGROW · 5.45 / 0.1 | kLENGTH / sGROW · 14.27 / 0.1 |
| plug | iCLK / sGROW · 2.45 / 0.1 | iCLK / iRST · 0.908 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iCLK / sGROW · 0.3 / 0.1 | iCLK / iRST · 0.908 / 0.1 |
| screw | oEDGE / M3-2 · 8.5 / 0.05 | iSEED / M3-2 · 10.5 / 0.05 |
| span | sGROW / kRULE · 77.439113 / 0 | sGROW / kRULE · 54.840585 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 54.54 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kRULE / sGROW · -9.0281 / 0.1 | column · iCLK / iRST · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kRULE / sGROW · -7.1551 / 0.1 | column · iCLK / iRST · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kRULE / sGROW · -5.3188 / 0.1 | column · iCLK / iRST · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kRULE / sGROW · -3.4827 / 0.1 | column · iCLK / iRST · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kRULE / sGROW · -1.5876 / 0.1 | column · iCLK / iRST · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iRST · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iRST · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iRST · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iRST · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kLENGTH / neighbour · -0.5064 / 0.05 |
