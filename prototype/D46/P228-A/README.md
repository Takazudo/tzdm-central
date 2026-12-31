# P228-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I throw a narrow moving colour while keeping the rest of a chord steady? Feed a broadband burst to IN. Set LO 400 Hz and HI 2 kHz. Gate THROW while raising SEND, then cross the frequency controls. Monitor OUT. Sweep MID and patch BAND to a second insert. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Reach between adjacent cutoff dials while lifting SEND toward the upper edge. Trace the cable path first. Try SEND with LO, SEND with HI, SEND with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kLO / sSEND · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 3 HP. Run a finger up SEND beside the cable column. Pinch LO then HI on the right and descend to MIX. Play changes the grip sequence. Straddle SEND with LO and HI. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject discontinuous inversion on crossed boundaries, a vanished remainder or a tail with SEND always zero. Reject a moving span away from the clamps or a tail in BAND.

[Image assessment](../review.md#p228-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up SEND beside the cable column. Pinch LO then HI on the right and descend to MIX.

Try SEND with LO, SEND with HI, SEND with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kLO / sSEND · 0.25 / 0.1.

Patch top to bottom at left. THROW → IN → OUT → BAND → MID. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Straddle SEND with LO and HI. Ride the stroke with a thumb and reach right for MIX above the leads.

Try SEND with LO, SEND with HI, SEND with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iTHROW · 1.22 / 0.1.

Patch left to right below the hands. IN → THROW → MID → OUT → BAND. Drop leads vertically. Vertical leads cover 44.3% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C46 signal trace](../../C46/P228-A.md) · [All 194 fitted instances](../../C46/P228-A.csv) · [BOM](../../C46/P228-A-bom.md)

Parsed circuit digest `f34d5f9834686c548b2c54bfb69dd7c17a178bb39153e6b25d47a21b7ffedf8f`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 41.5 | 5.3, 108 |
| iTHROW | tipTHROW | THROW | Launch band | 5.45, 19.0 | 16.52, 108 |
| kLO | partkLO | LO | First pole | 31, 34 | 9.3, 21 |
| kHI | partkHI | HI | Second pole | 31, 56 | 46.18, 34 |
| sSEND | partsSEND | SEND | Band weight | 16.25, 34 | 27.74, 60 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 46.18, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 64.0 | 38.96, 108 |
| iMID | tipMID | MID | Translate edges | 5.45, 109.0 | 27.74, 108 |
| oBAND | partoBAND | BAND | Raw gated band | 5.45, 86.5 | 50.18, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kHI / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iIN / iTHROW · 22.5 / 13.68 | — |
| drape | iIN / sSEND · 3.3 / 0.1 | kMIX / oBAND · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSEND SEND / oOUT OUT · 0.6476 / 0.05 | iTHROW THROW / iMID MID · 3.6024 / 0.05 |
| legend | iTHROW THROW / iTHROW · 0.6116 / 0.05 | iTHROW THROW / iTHROW · 0.6116 / 0.05 |
| motion | kLO / sSEND · 5.4 / 0.1 | kMIX / sSEND · 9.172853 / 0.1 |
| plug | iIN / sSEND · 2.45 / 0.1 | iIN / iTHROW · 1.22 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kLO / sSEND · 0.25 / 0.1 | iIN / iTHROW · 1.22 / 0.1 |
| screw | iMID / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sSEND / kMIX · 23.405729 / 0 | sSEND / kLO · 47.701692 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kLO / sSEND · -9.0466 / 0.1 | column · iIN / iMID · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kLO / sSEND · -7.1799 / 0.1 | column · iIN / iMID · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kLO / sSEND · -5.3498 / 0.1 | column · iIN / iTHROW · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kLO / sSEND · -3.5199 / 0.1 | column · iIN / iTHROW · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kLO / sSEND · -1.6312 / 0.1 | column · iIN / iTHROW · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iIN / iTHROW · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iTHROW · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kHI / neighbour · -0.5348 / 0.05 |
