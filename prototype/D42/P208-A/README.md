# P208-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I lift a ceiling while keeping my feet in the same place? Pulse IN, set SIZE .5 and ABS .4. Raise ROOF with HEIGHT at zero. Compare L and R. Patch a slow ±5 V sweep to SWAY and monitor MONO. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Pair the overhead stroke with ABS while holding the floor spacing steady. Trace the cable path first. Try ROOF with SIZE, ROOF with ABS, ROOF with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kABS / sROOF · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 5 HP. Run a finger up ROOF beside the cable column. Pinch SIZE then ABS on the right and descend to MIX. Play changes the grip sequence. Straddle ROOF with SIZE and ABS. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject movement of the floor peak, reversal of overhead timing or a vanished ceiling at full lift. Reject floor motion or a MONO polarity mismatch at zero SWAY.

[Image assessment](../review.md#p208-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up ROOF beside the cable column. Pinch SIZE then ABS on the right and descend to MIX.

Try ROOF with SIZE, ROOF with ABS, ROOF with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kABS / sROOF · 0.25 / 0.1.

Patch top to bottom at left. HEIGHT → IN → L → R → SWAY → MONO. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Straddle ROOF with SIZE and ABS. Ride the stroke with a thumb and reach right for MIX above the leads.

Try ROOF with SIZE, ROOF with ABS, ROOF with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iHEIGHT / iIN · 1.008 / 0.1.

Patch left to right below the hands. IN → HEIGHT → SWAY → L → R → MONO. Drop leads vertically. Vertical leads cover 43.1% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C42 signal trace](../../C42/P208-A.md) · [All 209 fitted instances](../../C42/P208-A.csv) · [BOM](../../C42/P208-A-bom.md)

Parsed circuit digest `e38d324565adbfe1cf458b45d37de65462180d3d3b0e769cd64706ed3bbb0a44`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 37.0 | 5.3, 108 |
| iHEIGHT | tipHEIGHT | HEIGHT | Offset roof | 5.45, 19.0 | 16.308, 108 |
| kSIZE | partkSIZE | SIZE | Floor spread | 31, 20 | 9.3, 21 |
| sROOF | partsROOF | ROOF | Add flight | 16.25, 35 | 32.82, 57 |
| kABS | partkABS | ABS | Absorb highs | 31, 49 | 56.34, 24 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 56.34, 77 |
| oL | partoL | L | Left after MIX | 5.45, 55.0 | 38.324, 108 |
| oR | partoR | R | Right after MIX | 5.45, 73.0 | 49.332, 108 |
| iSWAY | tipSWAY | SWAY | Tilt roof | 5.45, 91.0 | 27.316, 108 |
| oMONO | partoMONO | MONO | Wet half sum | 5.45, 109.0 | 60.34, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kABS / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iHEIGHT / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iHEIGHT / iIN · 18.0 / 13.68 | — |
| drape | iHEIGHT / sROOF · 3.3 / 0.1 | kMIX / oMONO · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sROOF ROOF / oL L · 5.8316 / 0.05 | iSWAY SWAY / iHEIGHT HEIGHT · 1.7884 / 0.05 |
| legend | iHEIGHT HEIGHT / iHEIGHT · 0.6572 / 0.05 | iSWAY SWAY / iSWAY · 0.6116 / 0.05 |
| motion | kABS / sROOF · 5.4 / 0.1 | kMIX / sROOF · 14.644852 / 0.1 |
| plug | iIN / sROOF · 2.45 / 0.1 | iHEIGHT / iIN · 1.008 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kABS / sROOF · 0.25 / 0.1 | iHEIGHT / iIN · 1.008 / 0.1 |
| screw | kSIZE / M3-1 · 5.0 / 0.05 | kABS / M3-1 · 9.0 / 0.05 |
| span | sROOF / kMIX · 24.389052 / 0 | sROOF / kSIZE · 48.610702 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 55.04 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kABS / sROOF · -7.1799 / 0.1 | column · iHEIGHT / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kABS / sROOF · -5.3498 / 0.1 | column · iHEIGHT / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kABS / sROOF · -3.5199 / 0.1 | column · iHEIGHT / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kABS / sROOF · -1.6312 / 0.1 | column · iHEIGHT / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iHEIGHT / iIN · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iHEIGHT / iIN · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iHEIGHT / iIN · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iHEIGHT / iIN · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kABS / neighbour · -0.4141 / 0.05 |
