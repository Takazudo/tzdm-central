# P247-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can one rest soften just one accent on the next pass? Send percussion to IN and matching eighth notes to CLK. Set STEPS four, LEARN half and FORGET quarter. Monitor CV and ACC. Raise SWING in HOLD then shorten the clock period abruptly. Balance decay and learning without brushing the clock lead.

Choose Compact at 8 HP. It saves 2 HP. Keep LEARN with FORGET between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put LEARN with FORGET across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, balance decay and learning without brushing the clock lead. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p247-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep LEARN with FORGET between the left cable exits and the setup column. Follow the thumb vertically.

Try LEARN with FORGET. Release the grip to read the marks. Closest simultaneous clearance in mm is oCV / sLEARN · 0.3 / 0.1.

Patch top to bottom at left. IN → CLK → CV → ACC. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put LEARN with FORGET across the centre stroke. Approach from the side and let leads fall below both wrists.

Try LEARN with FORGET. Release the grip to read the marks. Closest simultaneous clearance in mm is kSTEPS / sLEARN · 1.55 / 0.1.

Patch left to right below the hands. IN → CLK → CV → ACC. Drop leads vertically. Vertical leads cover 41.6% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C50 signal trace](../../C50/P247-B.md) · [All 185 fitted instances](../../C50/P247-B.csv) · [BOM](../../C50/P247-B-bom.md)

Parsed circuit digest `8e183acb320467efa2b20c9965d5844a42797ffb53be9875ab12cadbb84a860c`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 19.0 | 5.55, 107 |
| iCLK | tipCLK | CLK | Index accent steps | 5.45, 49.0 | 18.683, 107 |
| kSTEPS | partkSTEPS | STEPS | Set length | 31.05, 47 | 41.3, 59 |
| sLEARN | partsLEARN | LEARN | Weight new strengths | 16.25, 67 | 25.25, 46 |
| kFORGET | partkFORGET | FORGET | Decay on absence | 31.05, 21 | 9.2, 30 |
| oCV | partoCV | CV | Stored strength | 5.45, 79.0 | 31.817, 107 |
| oACC | partoACC | ACC | Strong step | 5.45, 109.0 | 44.95, 107 |
| tHOLD | swHOLD.panel | HOLD · RUN · HOLD | Freeze learning | 31.05, 73 | 9.2, 78 |
| kSWING | partkSWING | SWING | Delay odd read | 31.05, 99 | 41.3, 24 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kFORGET / neighbour · 0.25 / 0.05 | kFORGET / neighbour · 0.2 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.7 / 0.05 |
| column | iCLK / iIN · 30.0 / 13.68 | — |
| drape | iCLK / sLEARN · 3.3 / 0.1 | iIN / tHOLD · 19.556909 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tHOLD RUN / tHOLD HOLD · 0.67075 / 0.05 | tHOLD RUN / tHOLD HOLD · 0.67075 / 0.05 |
| legend | tHOLD RUN / tHOLD · 0.11475 / 0.05 | tHOLD RUN / tHOLD · 0.11475 / 0.05 |
| motion | kSTEPS / sLEARN · 6.193568 / 0.1 | kSTEPS / sLEARN · 6.7 / 0.1 |
| plug | oCV / sLEARN · 2.45 / 0.1 | iCLK / iIN · 3.133 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | oCV / sLEARN · 0.3 / 0.1 | kSTEPS / sLEARN · 1.55 / 0.1 |
| screw | kFORGET / M3-1 · 6.0 / 0.05 | kSWING / M3-1 · 9.0 / 0.05 |
| span | sLEARN / kFORGET · 41.987283 / 0 | sLEARN / kFORGET · 69.869315 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.4 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSTEPS / sLEARN · -7.254023 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSTEPS / sLEARN · -5.752997 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSTEPS / sLEARN · -4.162837 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSTEPS / sLEARN · -2.502359 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · oCV / sLEARN · -1.0775 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kSTEPS / sLEARN · -1.6918 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kFORGET / neighbour · -0.7437 / 0.05 |
