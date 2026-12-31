# P216-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I add one knee at a time with an accent while keeping the body of the note? Feed a bipolar ramp to IN and a 0…5 V envelope to ACC. Set GAIN to two and KNEE halfway. Raise STAGE monitoring OUT. Bias the ramp with ±5 V on BIAS and compare PRE to OUT. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Raise STAGE with the knee finger nearby and GAIN reachable on the same pass. Trace the cable path first. Try STAGE with GAIN, STAGE with KNEE, STAGE with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kGAIN / sSTAGE · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 3 HP. Run a finger up STAGE beside the cable column. Pinch GAIN then KNEE on the right and descend to MIX. Play changes the grip sequence. Straddle STAGE with GAIN and KNEE. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject a negative slope, a missing knee break or sustained DC after release. Reject an asymmetric PRE or unchanged positive breakpoint under bias.

[Image assessment](../review.md#p216-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up STAGE beside the cable column. Pinch GAIN then KNEE on the right and descend to MIX.

Try STAGE with GAIN, STAGE with KNEE, STAGE with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kGAIN / sSTAGE · 0.25 / 0.1.

Patch top to bottom at left. ACC → IN → OUT → PRE → BIAS. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Straddle STAGE with GAIN and KNEE. Ride the stroke with a thumb and reach right for MIX above the leads.

Try STAGE with GAIN, STAGE with KNEE, STAGE with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iACC / iBIAS · 1.22 / 0.1.

Patch left to right below the hands. IN → ACC → BIAS → OUT → PRE. Drop leads vertically. Vertical leads cover 43.6% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C44 signal trace](../../C44/P216-A.md) · [All 191 fitted instances](../../C44/P216-A.csv) · [BOM](../../C44/P216-A-bom.md)

Parsed circuit digest `dcd1746e734f0f4090cefa17c438d7b91f567b147c22aaef44ee5869e634f6a3`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 41.5 | 5.3, 108 |
| iACC | tipACC | ACC | Add one stage | 5.45, 19.0 | 16.52, 108 |
| kGAIN | partkGAIN | GAIN | Amplify | 31, 28 | 9.3, 21 |
| sSTAGE | partsSTAGE | STAGE | Engage knees | 16.25, 34 | 27.74, 46 |
| kKNEE | partkKNEE | KNEE | Reduce excess slope | 31, 50 | 46.18, 39 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 46.18, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 64.0 | 38.96, 108 |
| iBIAS | tipBIAS | BIAS | Offset knees | 5.45, 109.0 | 27.74, 108 |
| oPRE | partoPRE | PRE | Quarter pre-knee | 5.45, 86.5 | 50.18, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kGAIN / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iACC / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iACC / iIN · 22.5 / 13.68 | — |
| drape | iACC / sSTAGE · 3.3 / 0.1 | kMIX / oPRE · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSTAGE STAGE / oOUT OUT · 0.6788 / 0.05 | oOUT OUT / iBIAS BIAS · 5.4828 / 0.05 |
| legend | iACC ACC / iACC · 0.6716 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kGAIN / sSTAGE · 5.4 / 0.1 | kKNEE / sSTAGE · 9.09 / 0.1 |
| plug | iACC / sSTAGE · 2.45 / 0.1 | iACC / iBIAS · 1.22 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kGAIN / sSTAGE · 0.25 / 0.1 | iACC / iBIAS · 1.22 / 0.1 |
| screw | iBIAS / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sSTAGE / kMIX · 23.405729 / 0 | sSTAGE / kMIX · 55.209478 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kGAIN / sSTAGE · -9.0466 / 0.1 | column · iACC / iBIAS · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kGAIN / sSTAGE · -7.1799 / 0.1 | column · iACC / iBIAS · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kGAIN / sSTAGE · -5.3498 / 0.1 | column · iACC / iBIAS · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kGAIN / sSTAGE · -3.5199 / 0.1 | column · iACC / iBIAS · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kGAIN / sSTAGE · -1.6312 / 0.1 | column · iACC / iBIAS · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iACC / iBIAS · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iACC / iBIAS · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kGAIN / neighbour · -0.5348 / 0.05 |
