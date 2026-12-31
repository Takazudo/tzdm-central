# P216-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I add one knee at a time with an accent while keeping the body of the note? Feed a bipolar ramp to IN and a 0…5 V envelope to ACC. Set GAIN to two and KNEE halfway. Raise STAGE monitoring OUT. Choose EVEN and lower LEVEL. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Raise STAGE with the knee finger nearby and GAIN reachable on the same pass. Trace the cable path first. Try STAGE with GAIN, STAGE with KNEE, STAGE with MIX, EVEN with STAGE, LEVEL with STAGE. Release the grip to read the marks. Closest simultaneous clearance in mm is kKNEE / sSTAGE · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up STAGE beside the cable column. Pinch GAIN then KNEE on the right and descend to MIX. Play changes the grip sequence. Straddle STAGE with GAIN and KNEE. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject a negative slope, a missing knee break or sustained DC after release. Reject even residual on ODD with a symmetric ramp or a changed dry level.

[Image assessment](../review.md#p216-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up STAGE beside the cable column. Pinch GAIN then KNEE on the right and descend to MIX.

Try STAGE with GAIN, STAGE with KNEE, STAGE with MIX, EVEN with STAGE, LEVEL with STAGE. Release the grip to read the marks. Closest simultaneous clearance in mm is kKNEE / sSTAGE · 0.25 / 0.1.

Patch top to bottom at left. ACC → IN → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle STAGE with GAIN and KNEE. Ride the stroke with a thumb and reach right for MIX above the leads.

Try STAGE with GAIN, STAGE with KNEE, STAGE with MIX, EVEN with STAGE, LEVEL with STAGE. Release the grip to read the marks. Closest simultaneous clearance in mm is kKNEE / sSTAGE · 1.45 / 0.1.

Patch left to right below the hands. IN → ACC → OUT. Drop leads vertically. Vertical leads cover 20.3% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C44 signal trace](../../C44/P216-B.md) · [All 182 fitted instances](../../C44/P216-B.csv) · [BOM](../../C44/P216-B-bom.md)

Parsed circuit digest `dc676095b5e9e6f233d4d563afeff9459557778bfc35abef31b4a0aa159e4ffd`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 46 | 5.3, 108 |
| iACC | tipACC | ACC | Add one stage | 5.45, 19 | 25.25, 108 |
| kGAIN | partkGAIN | GAIN | Amplify | 31, 19 | 9.3, 21 |
| sSTAGE | partsSTAGE | STAGE | Engage knees | 16.25, 44 | 25.25, 46 |
| kKNEE | partkKNEE | KNEE | Reduce excess slope | 31, 40 | 41.2, 39 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 103 | 41.2, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 109 | 45.2, 108 |
| tEVEN | swEVEN.panel | EVEN · ODD · EVEN | Add even term | 31, 61 | 9.3, 48 |
| kLEVEL | partkLEVEL | LEVEL | Trim wet | 31, 82 | 9.3, 76 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kGAIN / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iACC / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iACC / iIN · 27.0 / 13.68 | — |
| drape | iACC / sSTAGE · 3.3 / 0.1 | kMIX / oOUT · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tEVEN ODD / tEVEN EVEN · 0.6581 / 0.05 | tEVEN ODD / tEVEN EVEN · 0.6581 / 0.05 |
| legend | tEVEN ODD / tEVEN · 0.1362 / 0.05 | tEVEN ODD / tEVEN · 0.1362 / 0.05 |
| motion | kKNEE / sSTAGE · 5.4 / 0.1 | kKNEE / sSTAGE · 6.6 / 0.1 |
| plug | iIN / sSTAGE · 2.45 / 0.1 | iACC / iIN · 9.95 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kKNEE / sSTAGE · 0.25 / 0.1 | kKNEE / sSTAGE · 1.45 / 0.1 |
| screw | kGAIN / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sSTAGE / kMIX · 29.299108 / 0 | sSTAGE / kMIX · 56.076948 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kKNEE / sSTAGE · -9.0466 / 0.1 | column · iACC / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kKNEE / sSTAGE · -7.1799 / 0.1 | column · iACC / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kKNEE / sSTAGE · -5.3498 / 0.1 | reach · kKNEE / sSTAGE · -6.604 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kKNEE / sSTAGE · -3.5199 / 0.1 | reach · kKNEE / sSTAGE · -5.0248 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kKNEE / sSTAGE · -1.6312 / 0.1 | reach · kKNEE / sSTAGE · -3.395 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kKNEE / sSTAGE · -1.7716 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kGAIN / neighbour · -0.6539 / 0.05 |
