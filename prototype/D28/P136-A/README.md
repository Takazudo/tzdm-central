# P136-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Take RAW separately, sweep METALCV across zero, then strike alternating closed and open hats. Hold the spread of the six sources. Follow the pitch voltage at METAL and compare the free RAW sum with OUT. CH and OH take adjacent jacks. CH must win coincident strikes and close an open tail. Read CHD and OHD as decay controls. ACC latches strength.

Choose Compact at 8 HP. It saves 5 HP. Catch SPREAD high beside METAL and CUT, then descend to the two decay knobs. Play changes the grip sequence. Bracket SPREAD with pitch and filter. Split the two decays across the lower row.

## Try to reject the choice

Leave both outputs patched. Reject if reaching METAL tugs METALCV or RAW follows the shared filter.

[Image assessment](../review.md#p136-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Catch SPREAD high beside METAL and CUT, then descend to the two decay knobs.

Try METAL with SPREAD, CHD with OHD, SPREAD with CUT. Release the grip to read the marks. Closest simultaneous clearance in mm is kCUT / sSPREAD · 0.25 / 0.1.

Patch top to bottom at left. CH → OH → ACC → METALCV → RAW → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Bracket SPREAD with pitch and filter. Split the two decays across the lower row.

Try METAL with SPREAD, CHD with OHD, SPREAD with CUT. Release the grip to read the marks. Closest simultaneous clearance in mm is iACC / iMETALCV · 0.968 / 0.1.

Patch left to right below the hands. CH → OH → ACC → METALCV → RAW → OUT. Drop leads vertically. Vertical leads cover 45.6% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C28 signal trace](../../C28/P136-A.md) · [All 207 fitted instances](../../C28/P136-A.csv) · [BOM](../../C28/P136-A-bom.md)

Parsed circuit digest `1ed9df6f36d57be773efe4256258d6555887e622e57025e82971296e83becaf5`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iCH | tipCH | CH | Start short articulation and retire open | 5.45, 19.0 | 5.4, 108 |
| iOH | tipOH | OH | Start long articulation | 5.45, 36 | 16.368, 108 |
| iACC | tipACC | ACC | Latch strike strength | 5.45, 55.0 | 27.336, 108 |
| kMETAL | partkMETAL | METAL | Transpose all six phases | 31, 20 | 10, 21 |
| sSPREAD | partsSPREAD | SPREAD | Separate the six log frequencies | 16.25, 39 | 32.82, 43 |
| kCUT | partkCUT | CUT | Raise shared high-pass corner | 31, 43 | 55.64, 26 |
| kCHD | partkCHD | CHD | Lengthen closed decay | 31, 73 | 10, 75 |
| kOHD | partkOHD | OHD | Lengthen open decay | 31, 96 | 55.64, 75 |
| oOUT | partoOUT | OUT | Main mono audio | 5.45, 109.0 | 60.24, 108 |
| iMETALCV | tipMETALCV | METALCV | Add common pitch | 5.45, 73.0 | 38.304, 108 |
| oRAW | partoRAW | RAW | Continuous unfiltered six-way sum | 5.45, 91.0 | 49.272, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kCHD / neighbour · 0.3 / 0.05 | iCH / neighbour · 0.4 / 0.05 |
| body | iACC / support · 0.6 / 0.05 | iCH / support · 0.55 / 0.05 |
| column | iCH / iOH · 17.0 / 13.68 | — |
| drape | iCH / sSPREAD · 3.3 / 0.1 | iCH / kCHD · 22.319064 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSPREAD SPREAD / iMETALCV METALCV · 4.6116 / 0.05 | oRAW RAW / iMETALCV METALCV · 1.542 / 0.05 |
| legend | iCH CH / iCH · 0.6716 / 0.05 | iMETALCV METALCV / iMETALCV · 0.6044 / 0.05 |
| motion | kCUT / sSPREAD · 5.4 / 0.1 | kCUT / sSPREAD · 13.537003 / 0.1 |
| plug | iOH / sSPREAD · 2.45 / 0.1 | iACC / iMETALCV · 0.968 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kCUT / sSPREAD · 0.25 / 0.1 | iACC / iMETALCV · 0.968 / 0.1 |
| screw | kMETAL / M3-1 · 5.0 / 0.05 | iCH / M3-2 · 9.5 / 0.05 |
| span | kMETAL / sSPREAD · 67.708915 / 0 | kCHD / kOHD · 59.36 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 54.84 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kCUT / sSPREAD · -7.1799 / 0.1 | column · iACC / iCH · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kCUT / sSPREAD · -5.3498 / 0.1 | column · iACC / iCH · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kCUT / sSPREAD · -3.5199 / 0.1 | column · iACC / iMETALCV · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kCUT / sSPREAD · -1.6312 / 0.1 | column · iACC / iMETALCV · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iACC / iMETALCV · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iACC / iMETALCV · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iACC / iMETALCV · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iACC / iMETALCV · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · iCH / neighbour · -0.0146 / 0.05 |
