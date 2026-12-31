# P219-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a fold be heard only where a peak actually turns back? Use alternating small and large bursts on IN and a 0…5 V envelope on FOLD. GAIN two and TONE 4 kHz. Raise DEPTH on OUT. Patch DEPCV at ±5 V and compare DIFF to OUT. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Set DEPTH beside GAIN to find the first fold before moving TONE. Trace the cable path first. Try DEPTH with GAIN, DEPTH with TONE, DEPTH with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kGAIN / sDEPTH · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 3 HP. Run a finger up DEPTH beside the cable column. Pinch GAIN then TONE on the right and descend to MIX. Play changes the grip sequence. Straddle DEPTH with GAIN and TONE. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject output inside the threshold at wet MIX or any notch before the first fold. Reject matching high-frequency attenuation on DIFF and OUT or a reversed depth command.

[Image assessment](../review.md#p219-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up DEPTH beside the cable column. Pinch GAIN then TONE on the right and descend to MIX.

Try DEPTH with GAIN, DEPTH with TONE, DEPTH with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kGAIN / sDEPTH · 0.25 / 0.1.

Patch top to bottom at left. FOLD → IN → OUT → DIFF → DEPCV. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Straddle DEPTH with GAIN and TONE. Ride the stroke with a thumb and reach right for MIX above the leads.

Try DEPTH with GAIN, DEPTH with TONE, DEPTH with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iDEPCV / iFOLD · 1.22 / 0.1.

Patch left to right below the hands. IN → FOLD → DEPCV → OUT → DIFF. Drop leads vertically. Vertical leads cover 43.6% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C44 signal trace](../../C44/P219-A.md) · [All 191 fitted instances](../../C44/P219-A.csv) · [BOM](../../C44/P219-A-bom.md)

Parsed circuit digest `0bc253ab0f7000240bca3bdc204f7b543056165019d56d5d084c8d54954e0d2b`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 49 | 5.3, 108 |
| iFOLD | tipFOLD | FOLD | Lower threshold | 5.45, 19 | 16.52, 108 |
| kGAIN | partkGAIN | GAIN | Amplify | 31, 32 | 9.3, 21 |
| sDEPTH | partsDEPTH | DEPTH | Amount of residual | 16.25, 34 | 27.74, 37 |
| kTONE | partkTONE | TONE | Filter corner | 31, 66 | 46.18, 48 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 46.18, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 65 | 38.96, 108 |
| iDEPCV | tipDEPCV | DEPCV | Offset depth | 5.45, 109 | 27.74, 108 |
| oDIFF | partoDIFF | DIFF | Before TONE | 5.45, 81 | 50.18, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kGAIN / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iDEPCV / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iIN / oOUT · 16.0 / 13.68 | — |
| drape | iFOLD / sDEPTH · 3.3 / 0.1 | kMIX / oDIFF · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sDEPTH DEPTH / oOUT OUT · 1.7316 / 0.05 | iFOLD FOLD / iDEPCV DEPCV · 3.4032 / 0.05 |
| legend | iFOLD FOLD / iFOLD · 0.6572 / 0.05 | iDEPCV DEPCV / iDEPCV · 0.6044 / 0.05 |
| motion | kGAIN / sDEPTH · 5.4 / 0.1 | kTONE / sDEPTH · 9.09 / 0.1 |
| plug | iFOLD / sDEPTH · 2.45 / 0.1 | iDEPCV / iFOLD · 1.22 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kGAIN / sDEPTH · 0.25 / 0.1 | iDEPCV / iFOLD · 1.22 / 0.1 |
| screw | iDEPCV / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sDEPTH / kMIX · 23.405729 / 0 | sDEPTH / kMIX · 46.754004 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kGAIN / sDEPTH · -9.0466 / 0.1 | column · iDEPCV / iFOLD · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kGAIN / sDEPTH · -7.1799 / 0.1 | column · iDEPCV / iFOLD · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kGAIN / sDEPTH · -5.3498 / 0.1 | column · iDEPCV / iFOLD · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kGAIN / sDEPTH · -3.5199 / 0.1 | column · iDEPCV / iFOLD · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kGAIN / sDEPTH · -1.6312 / 0.1 | column · iDEPCV / iFOLD · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iDEPCV / iFOLD · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iDEPCV / iFOLD · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kGAIN / neighbour · -0.5348 / 0.05 |
