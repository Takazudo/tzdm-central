# P136-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Hold a long OH, hit CH, then kill another OH with CHOKE. Repeat at each SOFT stop. Set OHD long enough to expose takeover. Compare a CH interruption with an external kill at either SOFT stop. CH and OH take adjacent jacks. CH must win coincident strikes and close an open tail. Read CHD and OHD as decay controls. ACC latches strength.

Choose Compact at 8 HP. It saves 3 HP. Catch SPREAD high beside METAL and CUT, then descend to the two decay knobs. Play changes the grip sequence. Bracket SPREAD with pitch and filter. Split the two decays across the lower row.

## Try to reject the choice

With CHOKE held, reach from OHD to SOFT. Reject if CHD moves or a new trigger escapes the veto.

[Image assessment](../review.md#p136-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Catch SPREAD high beside METAL and CUT, then descend to the two decay knobs.

Try METAL with SPREAD, CHD with OHD, SPREAD with CUT, SOFT with OHD. Release the grip to read the marks. Closest simultaneous clearance in mm is kCUT / sSPREAD · 0.25 / 0.1.

Patch top to bottom at left. CH → OH → ACC → CHOKE → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Bracket SPREAD with pitch and filter. Split the two decays across the lower row.

Try METAL with SPREAD, CHD with OHD, SPREAD with CUT, SOFT with OHD. Release the grip to read the marks. Closest simultaneous clearance in mm is kCHD / kSOFT · 1.07112 / 0.1.

Patch left to right below the hands. CH → OH → ACC → CHOKE → OUT. Drop leads vertically. Vertical leads cover 42.7% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C28 signal trace](../../C28/P136-B.md) · [All 201 fitted instances](../../C28/P136-B.csv) · [BOM](../../C28/P136-B-bom.md)

Parsed circuit digest `fc56c90a38129075045d4ba0dfb6c5f3c3426b47f7de234e3708a6537974d7a5`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iCH | tipCH | CH | Start short articulation and retire open | 5.45, 19.0 | 5.4, 108 |
| iOH | tipOH | OH | Start long articulation | 5.45, 36 | 16.57, 108 |
| iACC | tipACC | ACC | Latch strike strength | 5.45, 64.0 | 27.74, 108 |
| kMETAL | partkMETAL | METAL | Transpose all six phases | 31, 19 | 10, 21 |
| sSPREAD | partsSPREAD | SPREAD | Separate the six log frequencies | 16.25, 41 | 27.74, 43 |
| kCUT | partkCUT | CUT | Raise shared high-pass corner | 31, 39 | 45.48, 26 |
| kCHD | partkCHD | CHD | Lengthen closed decay | 31, 60 | 10, 75 |
| kOHD | partkOHD | OHD | Lengthen open decay | 31, 81 | 45.48, 75 |
| oOUT | partoOUT | OUT | Main mono audio | 5.45, 109.0 | 50.08, 108 |
| iCHOKE | tipCHOKE | CHOKE | Kill and inhibit while high | 5.45, 86.5 | 38.91, 108 |
| kSOFT | partkSOFT | SOFT | Slow the choke ramp | 31, 101 | 27.74, 82 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kCHD / neighbour · 0.3 / 0.05 | iCH / neighbour · 0.4 / 0.05 |
| body | iACC / support · 0.6 / 0.05 | iCH / support · 0.55 / 0.05 |
| column | iCH / iOH · 17.0 / 13.68 | — |
| drape | iCH / sSPREAD · 3.3 / 0.1 | iACC / kSOFT · 15.0 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSPREAD SPREAD / iACC ACC · 2.726 / 0.05 | iCHOKE CHOKE / iACC ACC · 3.7888 / 0.05 |
| legend | sSPREAD SPREAD / iACC · 0.629946 / 0.05 | oOUT OUT / oOUT · 0.6404 / 0.05 |
| motion | kCUT / sSPREAD · 5.4 / 0.1 | kCHD / kSOFT · 7.07112 / 0.1 |
| plug | iOH / sSPREAD · 2.45 / 0.1 | iACC / iCHOKE · 1.17 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kCUT / sSPREAD · 0.25 / 0.1 | kCHD / kSOFT · 1.07112 / 0.1 |
| screw | kMETAL / M3-1 · 4.0 / 0.05 | iCH / M3-2 · 9.5 / 0.05 |
| span | kMETAL / sSPREAD · 64.935989 / 0 | kMETAL / sSPREAD · 63.741424 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.68 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kCUT / sSPREAD · -7.1799 / 0.1 | column · iACC / iCH · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kCUT / sSPREAD · -5.3498 / 0.1 | column · iACC / iCHOKE · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kCUT / sSPREAD · -3.5199 / 0.1 | column · iACC / iCHOKE · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kCUT / sSPREAD · -1.6312 / 0.1 | column · iACC / iCHOKE · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iACC / iCHOKE · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iACC / iCHOKE · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kCHD / kSOFT · -0.400427 / 0.1 |
