# P224-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can one hand bring two independent tremolo patterns into alignment only when both players answer? Feed uneven attacks to IN and AUX. Set RATE 2 Hz and CURVE one. Increase LOCK while monitoring L and R. Set CLK to 120 BPM. Read PHASE while the sources overlap. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Release LOCK toward MIX to compare the stereo gains against dry. Trace the cable path first. Try LOCK with RATE, LOCK with CURVE, LOCK with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kRATE / sLOCK · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 5 HP. Run a finger up LOCK beside the cable column. Pinch RATE then CURVE on the right and descend to MIX. Play changes the grip sequence. Straddle LOCK with RATE and CURVE. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject lock after an isolated hit, an unchanged phase gap under sustained competition or an audible unplugged side. Reject an instantaneous phase reset on a short doublet or incorrect PHASE at coincidence.

[Image assessment](../review.md#p224-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up LOCK beside the cable column. Pinch RATE then CURVE on the right and descend to MIX.

Try LOCK with RATE, LOCK with CURVE, LOCK with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kRATE / sLOCK · 0.25 / 0.1.

Patch top to bottom at left. AUX → IN → L → R → PHASE → CLK. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Straddle LOCK with RATE and CURVE. Ride the stroke with a thumb and reach right for MIX above the leads.

Try LOCK with RATE, LOCK with CURVE, LOCK with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iAUX / iCLK · 1.008 / 0.1.

Patch left to right below the hands. IN → AUX → CLK → L → R → PHASE. Drop leads vertically. Vertical leads cover 41.5% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C45 signal trace](../../C45/P224-A.md) · [All 205 fitted instances](../../C45/P224-A.csv) · [BOM](../../C45/P224-A-bom.md)

Parsed circuit digest `b764c5c13baf7459c9d443969b301ea2bf59e376df3192db00e34465175de7aa`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 37.0 | 5.3, 108 |
| iAUX | tipAUX | AUX | Right programme | 5.45, 19.0 | 16.308, 108 |
| kRATE | partkRATE | RATE | Free rate | 31, 29 | 9.3, 21 |
| sLOCK | partsLOCK | LOCK | Coupling | 16.25, 34 | 32.82, 68 |
| kCURVE | partkCURVE | CURVE | Envelope exponent | 31, 74 | 56.34, 24 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 56.34, 77 |
| oL | partoL | L | Left after MIX | 5.45, 55.0 | 38.324, 108 |
| oR | partoR | R | Right after MIX | 5.45, 73.0 | 49.332, 108 |
| iCLK | tipCLK | CLK | Synchronize | 5.45, 109.0 | 27.316, 108 |
| oPHASE | partoPHASE | PHASE | Gap over half lap | 5.45, 91.0 | 60.34, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kCURVE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iAUX / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iAUX / iIN · 18.0 / 13.68 | — |
| drape | iAUX / sLOCK · 3.3 / 0.1 | iCLK / sLOCK · 17.854615 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sLOCK LOCK / oL L · 4.8316 / 0.05 | iCLK CLK / iAUX AUX · 5.7592 / 0.05 |
| legend | iAUX AUX / iAUX · 0.6404 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kRATE / sLOCK · 5.4 / 0.1 | kMIX / sLOCK · 14.17 / 0.1 |
| plug | iAUX / sLOCK · 2.45 / 0.1 | iAUX / iCLK · 1.008 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kRATE / sLOCK · 0.25 / 0.1 | iAUX / iCLK · 1.008 / 0.1 |
| screw | iCLK / M3-2 · 8.5 / 0.05 | kCURVE / M3-1 · 9.0 / 0.05 |
| span | sLOCK / kMIX · 23.405729 / 0 | sLOCK / kRATE · 38.454881 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 55.04 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sLOCK · -7.1799 / 0.1 | column · iAUX / iCLK · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sLOCK · -5.3498 / 0.1 | column · iAUX / iCLK · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sLOCK · -3.5199 / 0.1 | column · iAUX / iCLK · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kRATE / sLOCK · -1.6312 / 0.1 | column · iAUX / iCLK · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iAUX / iCLK · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iAUX / iCLK · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iAUX / iCLK · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iAUX / iCLK · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kCURVE / neighbour · -0.4141 / 0.05 |
