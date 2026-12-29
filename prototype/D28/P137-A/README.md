# P137-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Modulate RATECV from a slow bipolar source. Send ENV to an external level monitor and repeat CH over OH. Listen for a changed first sample as the increment follows RATECV. Compare ENV with the accent and taper of each head. CH and OH take adjacent jacks. CH must win coincident strikes and close an open tail. Read CHD and OHD as decay controls. ACC latches strength.

Choose Compact at 8 HP. It saves 5 HP. Start at the stacked decays. Drop to RATE and move START independently of TONE. Play changes the grip sequence. Reserve the left lane for START. Read pitch and tone across the top, both decays across the bottom.

## Try to reject the choice

Patch all six ports and repeat START at maximum rate. Reject a snag on ENV, an out-of-range restart or an aliased attack.

[Image assessment](../review.md#p137-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Start at the stacked decays. Drop to RATE and move START independently of TONE.

Try RATE with START, CHD with OHD, START with OHD. Release the grip to read the marks. Closest simultaneous clearance in mm is kTONE / sSTART · 0.25 / 0.1.

Patch top to bottom at left. CH → OH → ACC → RATECV → ENV → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Reserve the left lane for START. Read pitch and tone across the top, both decays across the bottom.

Try RATE with START, CHD with OHD, START with OHD. Release the grip to read the marks. Closest simultaneous clearance in mm is iACC / iOH · 0.968 / 0.1.

Patch left to right below the hands. CH → OH → ACC → RATECV → ENV → OUT. Drop leads vertically. Vertical leads cover 46.7% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C28 signal trace](../../C28/P137-A.md) · [All 207 fitted instances](../../C28/P137-A.csv) · [BOM](../../C28/P137-A-bom.md)

Parsed circuit digest `824145dece123498b48961b39d09c87ba67a9c0006d08047a8786d399aee8563`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iCH | tipCH | CH | Start short articulation and retire open | 5.45, 19.0 | 5.4, 108 |
| iOH | tipOH | OH | Start long articulation | 5.45, 36 | 16.368, 108 |
| iACC | tipACC | ACC | Latch strike strength | 5.45, 55.0 | 27.336, 108 |
| kRATE | partkRATE | RATE | Increase read increment | 31, 73 | 31.82, 24 |
| sSTART | partsSTART | START | Skip the leading edge of either window | 16.25, 92 | 7, 53 |
| kCHD | partkCHD | CHD | Lengthen closed decay | 31, 20 | 31.82, 70 |
| kOHD | partkOHD | OHD | Lengthen open decay | 31, 43 | 55.64, 70 |
| kTONE | partkTONE | TONE | Open the reconstruction low-pass | 31, 96 | 55.64, 20 |
| oOUT | partoOUT | OUT | Main mono audio | 5.45, 109.0 | 60.24, 108 |
| iRATECV | tipRATECV | RATECV | Add rate before bounding | 5.45, 73.0 | 38.304, 108 |
| oENV | partoENV | ENV | Positive amplitude command | 5.45, 91.0 | 49.272, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kCHD / neighbour · 0.3 / 0.05 | iCH / neighbour · 0.4 / 0.05 |
| body | iACC / support · 0.6 / 0.05 | iCH / support · 0.55 / 0.05 |
| column | iCH / iOH · 17.0 / 13.68 | — |
| drape | iACC / sSTART · 3.3 / 0.1 | iACC / kCHD · 27.263641 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSTART START / kTONE TONE · 7.2304 / 0.05 | oENV ENV / iRATECV RATECV · 2.9664 / 0.05 |
| legend | iCH CH / iCH · 0.6716 / 0.05 | iRATECV RATECV / iRATECV · 0.6044 / 0.05 |
| motion | kTONE / sSTART · 5.4 / 0.1 | kCHD / kOHD · 11.82 / 0.1 |
| plug | oENV / sSTART · 2.45 / 0.1 | iACC / iOH · 0.968 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kTONE / sSTART · 0.25 / 0.1 | iACC / iOH · 0.968 / 0.1 |
| screw | kCHD / M3-1 · 5.0 / 0.05 | kTONE / M3-1 · 5.002918 / 0.05 |
| span | sSTART / kOHD · 39.078645 / 0 | sSTART / kOHD · 46.639807 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 54.84 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kTONE / sSTART · -7.1799 / 0.1 | column · iACC / iCH · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kTONE / sSTART · -5.3498 / 0.1 | column · iACC / iCH · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kTONE / sSTART · -3.5199 / 0.1 | column · iACC / iOH · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kTONE / sSTART · -1.6312 / 0.1 | column · iACC / iOH · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iACC / iOH · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iACC / iOH · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iACC / iOH · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iACC / iOH · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · iCH / neighbour · -0.0146 / 0.05 |
