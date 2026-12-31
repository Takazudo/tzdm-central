# P220-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a left attack soften a separate right tone without crossing the audio? Feed unequal isolated bursts to IN and a low steady probe to AUX. DRIVE two and REL 200 ms. Raise SAG. Monitor L and R separately. Raise SAGCV to +5 V and watch RAIL alongside R. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Trace the cable path first, then try Try SAG with DRIVE, SAG with REL, SAG with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kDRIVE / sSAG · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 5 HP. Run a finger up SAG beside the cable column. Pinch DRIVE then REL on the right and descend to MIX. Play changes the grip sequence. Straddle SAG with DRIVE and REL. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject a right waveform when AUX is open, or an unchanged right probe under a strong left attack. Reject RAIL moving upwards on overload or a dependence on MIX.

[Image assessment](../review.md#p220-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up SAG beside the cable column. Pinch DRIVE then REL on the right and descend to MIX.

Try SAG with DRIVE, SAG with REL, SAG with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kDRIVE / sSAG · 0.25 / 0.1.

Patch top to bottom at left. AUX → IN → L → R → RAIL → SAGCV. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Straddle SAG with DRIVE and REL. Ride the stroke with a thumb and reach right for MIX above the leads.

Try SAG with DRIVE, SAG with REL, SAG with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iAUX / iIN · 1.008 / 0.1.

Patch left to right below the hands. IN → AUX → SAGCV → L → R → RAIL. Drop leads vertically. Vertical leads cover 43.2% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C44 signal trace](../../C44/P220-A.md) · [All 204 fitted instances](../../C44/P220-A.csv) · [BOM](../../C44/P220-A-bom.md)

Parsed circuit digest `31f4006d3f13bb1a063d910c28a7c5181dc24b3f854d194e77375ee93fba8ffa`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 37.0 | 5.3, 108 |
| iAUX | tipAUX | AUX | Independent right audio | 5.45, 19.0 | 16.308, 108 |
| kDRIVE | partkDRIVE | DRIVE | Pre-gain | 31, 20 | 9.3, 21 |
| sSAG | partsSAG | SAG | Max rail loss | 16.25, 34 | 32.82, 45 |
| kREL | partkREL | REL | Rail recovery | 31, 57 | 56.34, 24 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 96 | 56.34, 76 |
| oL | partoL | L | Left after MIX | 5.45, 55.0 | 38.324, 108 |
| oR | partoR | R | Right after MIX | 5.45, 73.0 | 49.332, 108 |
| iSAGCV | tipSAGCV | SAGCV | Offset sag | 5.45, 109.0 | 27.316, 108 |
| oRAIL | partoRAIL | RAIL | Supply estimate | 5.45, 91.0 | 60.34, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDRIVE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iAUX / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iAUX / iIN · 18.0 / 13.68 | — |
| drape | iAUX / sSAG · 3.3 / 0.1 | kMIX / oRAIL · 21.249031 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSAG SAG / oL L · 4.7644 / 0.05 | iSAGCV SAGCV / iAUX AUX · 3.4984 / 0.05 |
| legend | iAUX AUX / iAUX · 0.6404 / 0.05 | iSAGCV SAGCV / iSAGCV · 0.6044 / 0.05 |
| motion | kDRIVE / sSAG · 5.4 / 0.1 | kREL / sSAG · 14.86266 / 0.1 |
| plug | iAUX / sSAG · 2.45 / 0.1 | iAUX / iIN · 1.008 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDRIVE / sSAG · 0.25 / 0.1 | iAUX / iIN · 1.008 / 0.1 |
| screw | kDRIVE / M3-1 · 5.0 / 0.05 | kREL / M3-1 · 9.0 / 0.05 |
| span | sSAG / kMIX · 26.354434 / 0 | sSAG / kMIX · 53.113076 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 55.04 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kDRIVE / sSAG · -7.1799 / 0.1 | column · iAUX / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kDRIVE / sSAG · -5.3498 / 0.1 | column · iAUX / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kDRIVE / sSAG · -3.5199 / 0.1 | column · iAUX / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDRIVE / sSAG · -1.6312 / 0.1 | column · iAUX / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iAUX / iIN · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iAUX / iIN · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iAUX / iIN · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iAUX / iIN · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kDRIVE / neighbour · -0.4141 / 0.05 |
