# P206-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a gate let a short room breathe into a longer one? Send a clap to IN, hold GATE, NEAR .3, FAR .7. Raise OPEN while comparing L to R. Choose LOCK and lift LEAK before releasing GATE. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Keep OPEN close to NEAR to compare the first room with the coupled pair. Trace the cable path first. Try OPEN with NEAR, OPEN with FAR, OPEN with MIX, LOCK with OPEN, LEAK with OPEN. Release the grip to read the marks. Closest simultaneous clearance in mm is kFAR / sOPEN · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up OPEN beside the cable column. Pinch NEAR then FAR on the right and descend to MIX. Play changes the grip sequence. Straddle OPEN with NEAR and FAR. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Close and reopen over a two-burst decay. Reject a growing combined peak envelope or far onset before the crossing delay. Reject drift after locking or a silent far bank with maximum leak.

[Image assessment](../review.md#p206-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up OPEN beside the cable column. Pinch NEAR then FAR on the right and descend to MIX.

Try OPEN with NEAR, OPEN with FAR, OPEN with MIX, LOCK with OPEN, LEAK with OPEN. Release the grip to read the marks. Closest simultaneous clearance in mm is kFAR / sOPEN · 0.25 / 0.1.

Patch top to bottom at left. GATE → IN → L → R. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle OPEN with NEAR and FAR. Ride the stroke with a thumb and reach right for MIX above the leads.

Try OPEN with NEAR, OPEN with FAR, OPEN with MIX, LOCK with OPEN, LEAK with OPEN. Release the grip to read the marks. Closest simultaneous clearance in mm is kFAR / sOPEN · 1.45 / 0.1.

Patch left to right below the hands. IN → GATE → L → R. Drop leads vertically. Vertical leads cover 40.3% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C42 signal trace](../../C42/P206-B.md) · [All 192 fitted instances](../../C42/P206-B.csv) · [BOM](../../C42/P206-B-bom.md)

Parsed circuit digest `7905b93e04453bd392f1b4dcc2c659ec660fbf82073aeb74541dbc194bdaf3ae`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 49.0 | 5.3, 108 |
| iGATE | tipGATE | GATE | Permit exchange | 5.45, 19.0 | 18.6, 108 |
| kNEAR | partkNEAR | NEAR | Near feedback | 31, 19 | 9.3, 21 |
| kFAR | partkFAR | FAR | Far feedback | 31, 40 | 41.2, 43 |
| sOPEN | partsOPEN | OPEN | Increase exchange | 16.25, 35 | 25.25, 38 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 103 | 41.2, 77 |
| oL | partoL | L | Left after MIX | 5.45, 79.0 | 31.9, 108 |
| oR | partoR | R | Right after MIX | 5.45, 109.0 | 45.2, 108 |
| tLOCK | swLOCK.panel | LOCK · FREE · LOCK | Hold exchange | 31, 61 | 9.3, 48 |
| kLEAK | partkLEAK | LEAK | Minimum exchange | 31, 82 | 9.3, 76 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kFAR / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iGATE / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iGATE / iIN · 30.0 / 13.68 | — |
| drape | iGATE / sOPEN · 3.3 / 0.1 | kMIX / oR · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tLOCK FREE / tLOCK LOCK · 0.7285 / 0.05 | tLOCK FREE / tLOCK LOCK · 0.7285 / 0.05 |
| legend | tLOCK FREE / tLOCK · 0.1725 / 0.05 | tLOCK FREE / tLOCK · 0.1725 / 0.05 |
| motion | kFAR / sOPEN · 5.4 / 0.1 | kFAR / sOPEN · 6.6 / 0.1 |
| plug | iIN / sOPEN · 2.45 / 0.1 | iGATE / iIN · 3.3 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kFAR / sOPEN · 0.25 / 0.1 | kFAR / sOPEN · 1.45 / 0.1 |
| screw | kNEAR / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sOPEN / kMIX · 20.453415 / 0 | sOPEN / kMIX · 48.453868 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kFAR / sOPEN · -7.1799 / 0.1 | column · iGATE / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kFAR / sOPEN · -5.3498 / 0.1 | column · iGATE / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kFAR / sOPEN · -3.5199 / 0.1 | column · iGATE / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kFAR / sOPEN · -1.6312 / 0.1 | column · iGATE / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kFAR / sOPEN · -1.7716 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kFAR / neighbour · -0.6539 / 0.05 |
