# P247-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can one rest soften just one accent on the next pass? Send percussion to IN and matching eighth notes to CLK. Set STEPS four, LEARN half and FORGET quarter. Monitor CV and ACC. Pulse CLEAR with CLK and route LAP to a counter. Balance decay and learning without brushing the clock lead.

Choose Compact at 8 HP. It saves 5 HP. Keep LEARN with FORGET between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put LEARN with FORGET across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, balance decay and learning without brushing the clock lead. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p247-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep LEARN with FORGET between the left cable exits and the setup column. Follow the thumb vertically.

Try LEARN with FORGET. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLEAR / sLEARN · 0.3 / 0.1.

Patch top to bottom at left. IN → CLK → CLEAR → CV → ACC → LAP. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Put LEARN with FORGET across the centre stroke. Approach from the side and let leads fall below both wrists.

Try LEARN with FORGET. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLEAR / iCLK · 0.908 / 0.1.

Patch left to right below the hands. IN → CLK → CLEAR → CV → ACC → LAP. Drop leads vertically. Vertical leads cover 43.6% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C50 signal trace](../../C50/P247-A.md) · [All 192 fitted instances](../../C50/P247-A.csv) · [BOM](../../C50/P247-A-bom.md)

Parsed circuit digest `b0d0917aaa1cee79603b300fef50998b1a867c6506f257cb02cfb790b33b61a9`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 19.0 | 5.55, 107 |
| iCLK | tipCLK | CLK | Index accent steps | 5.45, 37.0 | 16.458, 107 |
| kSTEPS | partkSTEPS | STEPS | Set length | 31.05, 88 | 56.44, 59 |
| sLEARN | partsLEARN | LEARN | Weight new strengths | 16.25, 70 | 32.82, 46 |
| kFORGET | partkFORGET | FORGET | Decay on absence | 31.05, 32 | 9.2, 30 |
| oCV | partoCV | CV | Stored strength | 5.45, 73.0 | 38.274, 107 |
| oACC | partoACC | ACC | Strong step | 5.45, 91.0 | 49.182, 107 |
| iCLEAR | tipCLEAR | CLEAR | Erase pattern | 5.45, 55.0 | 27.366, 107 |
| oLAP | partoLAP | LAP | First step | 5.45, 109.0 | 60.09, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kFORGET / neighbour · 0.25 / 0.05 | kFORGET / neighbour · 0.2 / 0.05 |
| body | iCLEAR / support · 0.6 / 0.05 | iIN / support · 0.7 / 0.05 |
| column | iCLEAR / iCLK · 18.0 / 13.68 | — |
| drape | iCLEAR / sLEARN · 3.3 / 0.1 | kSTEPS / oLAP · 37.138576 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sLEARN LEARN / oACC ACC · 4.726 / 0.05 | iCLK CLK / iCLEAR CLEAR · 4.0968 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | oCV CV / oCV · 0.6044 / 0.05 |
| motion | kSTEPS / sLEARN · 5.703322 / 0.1 | kSTEPS / sLEARN · 14.27 / 0.1 |
| plug | iCLEAR / sLEARN · 2.45 / 0.1 | iCLEAR / iCLK · 0.908 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iCLEAR / sLEARN · 0.3 / 0.1 | iCLEAR / iCLK · 0.908 / 0.1 |
| screw | oLAP / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sLEARN / kFORGET · 49.731542 / 0 | sLEARN / kFORGET · 65.827728 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 54.54 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSTEPS / sLEARN · -8.375934 / 0.1 | column · iCLEAR / iCLK · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSTEPS / sLEARN · -6.657165 / 0.1 | column · iCLEAR / iCLK · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSTEPS / sLEARN · -4.915798 / 0.1 | column · iCLEAR / iCLK · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSTEPS / sLEARN · -3.144675 / 0.1 | column · iCLEAR / iCLK · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSTEPS / sLEARN · -1.298009 / 0.1 | column · iCLEAR / iCLK · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLEAR / iCLK · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLEAR / iCLK · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLEAR / iCLK · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLEAR / iCLK · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kFORGET / neighbour · -0.5064 / 0.05 |
