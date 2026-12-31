# P242-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can an asymmetric orbit keep moving at constant speed? View X and Y together. Set FREQ 55 Hz, ECC 60%, SPIN zero and SHAPE 20%. Add full ECCCV and observe LAP at 55 Hz. Pinch ECC as the SHAPE fader reaches the tight bend.

Choose Compact at 8 HP. It saves 5 HP. Keep SHAPE with ECC between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put SHAPE with ECC across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, pinch ECC as the SHAPE fader reaches the tight bend. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p242-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep SHAPE with ECC between the left cable exits and the setup column. Follow the thumb vertically.

Try SHAPE with ECC. Release the grip to read the marks. Closest simultaneous clearance in mm is kFREQ / sSHAPE · 0.3 / 0.1.

Patch top to bottom at left. VOCT → SYNC → ECCCV → X → Y → LAP. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Put SHAPE with ECC across the centre stroke. Approach from the side and let leads fall below both wrists.

Try SHAPE with ECC. Release the grip to read the marks. Closest simultaneous clearance in mm is iECCCV / iSYNC · 0.908 / 0.1.

Patch left to right below the hands. VOCT → SYNC → ECCCV → X → Y → LAP. Drop leads vertically. Vertical leads cover 44.3% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C49 signal trace](../../C49/P242-A.md) · [All 198 fitted instances](../../C49/P242-A.csv) · [BOM](../../C49/P242-A-bom.md)

Parsed circuit digest `649c2b73a9b446cb69694fb31ccef2a5328b7b13453ea60c6ffd19e54d104082`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iVOCT | tipVOCT | VOCT | Transpose both axes | 5.45, 19.0 | 5.55, 107 |
| iSYNC | tipSYNC | SYNC | Home both coordinates | 5.45, 37.0 | 16.458, 107 |
| kFREQ | partkFREQ | FREQ | Traversal rate | 31.05, 60 | 9.2, 59 |
| sSHAPE | partsSHAPE | SHAPE | Introduce third harmonic | 16.25, 73 | 32.82, 53 |
| kECC | partkECC | ECC | Compress vertical radius | 31.05, 24 | 56.44, 28 |
| kSPIN | partkSPIN | SPIN | Rotate coordinates | 31.05, 96 | 56.44, 78 |
| oX | partoX | X | Resynthesized voice | 5.45, 73.0 | 38.274, 107 |
| oY | partoY | Y | Resynthesized voice | 5.45, 91.0 | 49.182, 107 |
| iECCCV | tipECCCV | ECCCV | Compress further | 5.45, 55.0 | 27.366, 107 |
| oLAP | partoLAP | LAP | Natural wrap pulse | 5.45, 109.0 | 60.09, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kECC / neighbour · 0.25 / 0.05 | kECC / neighbour · 0.2 / 0.05 |
| body | iECCCV / support · 0.6 / 0.05 | iVOCT / support · 0.7 / 0.05 |
| column | iECCCV / iSYNC · 18.0 / 13.68 | — |
| drape | iECCCV / sSHAPE · 3.3 / 0.1 | kSPIN / oLAP · 18.228796 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSHAPE SHAPE / oLAP LAP · 6.6116 / 0.05 | iSYNC SYNC / iECCCV ECCCV · 2.934 / 0.05 |
| legend | iVOCT VOCT / iVOCT · 0.6044 / 0.05 | iECCCV ECCCV / iECCCV · 0.6044 / 0.05 |
| motion | kFREQ / sSHAPE · 5.45 / 0.1 | kFREQ / sSHAPE · 14.27 / 0.1 |
| plug | oX / sSHAPE · 2.45 / 0.1 | iECCCV / iSYNC · 0.908 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kFREQ / sSHAPE · 0.3 / 0.1 | iECCCV / iSYNC · 0.908 / 0.1 |
| screw | oLAP / M3-2 · 8.5 / 0.05 | iVOCT / M3-2 · 10.5 / 0.05 |
| span | sSHAPE / kECC · 39.06744 / 0 | sSHAPE / kECC · 58.331307 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 54.54 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kFREQ / sSHAPE · -7.1551 / 0.1 | column · iECCCV / iSYNC · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kFREQ / sSHAPE · -5.3188 / 0.1 | column · iECCCV / iSYNC · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kFREQ / sSHAPE · -3.4827 / 0.1 | column · iECCCV / iSYNC · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kFREQ / sSHAPE · -1.5876 / 0.1 | column · iECCCV / iSYNC · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iECCCV / iSYNC · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iECCCV / iSYNC · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iECCCV / iSYNC · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iECCCV / iSYNC · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kECC / neighbour · -0.5064 / 0.05 |
