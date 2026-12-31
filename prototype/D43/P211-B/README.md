# P211-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I revolve two equal Hertz offsets while leaving the original pitch centre in place? Patch a 440 Hz test signal to IN. Centre SHIFT and set FB to zero, RATE open. Raise SPIN after checking L and R with SHIFT at +10 Hz. Toggle SWAP then halve DEEP. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Set the detent first, then turn FB with the SPIN hand still centred. Trace the cable path first. Try SPIN with SHIFT, SPIN with FB, SPIN with MIX, SWAP with SPIN, DEEP with SPIN. Release the grip to read the marks. Closest simultaneous clearance in mm is kFB / sSPIN · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up SPIN beside the cable column. Pinch SHIFT then FB on the right and descend to MIX. Play changes the grip sequence. Straddle SPIN with SHIFT and FB. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Freeze SPIN and cross zero. Reject reversed 450 and 430 Hz order at +10 or residual offset at detent. Reject a moving assignment at zero depth or a pitch change from SWAP.

[Image assessment](../review.md#p211-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up SPIN beside the cable column. Pinch SHIFT then FB on the right and descend to MIX.

Try SPIN with SHIFT, SPIN with FB, SPIN with MIX, SWAP with SPIN, DEEP with SPIN. Release the grip to read the marks. Closest simultaneous clearance in mm is kFB / sSPIN · 0.25 / 0.1.

Patch top to bottom at left. RATE → IN → L → R. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle SPIN with SHIFT and FB. Ride the stroke with a thumb and reach right for MIX above the leads.

Try SPIN with SHIFT, SPIN with FB, SPIN with MIX, SWAP with SPIN, DEEP with SPIN. Release the grip to read the marks. Closest simultaneous clearance in mm is kFB / sSPIN · 1.45 / 0.1.

Patch left to right below the hands. IN → RATE → L → R. Drop leads vertically. Vertical leads cover 36.2% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C43 signal trace](../../C43/P211-B.md) · [All 195 fitted instances](../../C43/P211-B.csv) · [BOM](../../C43/P211-B-bom.md)

Parsed circuit digest `d18945308dab5481c156efdc50a55cb721f6d7967f7899a4c95e966430b8f64a`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 49.0 | 5.3, 108 |
| iRATE | tipRATE | RATE | Offset translation | 5.45, 19.0 | 18.6, 108 |
| bSHIFT | partbSHIFT | SHIFT | Signed displacement | 31, 19 | 9.3, 21 |
| sSPIN | partsSPIN | SPIN | Circulation rate | 16.25, 55 | 25.25, 45 |
| kFB | partkFB | FB | Return mean | 31, 40 | 41.2, 36 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 103 | 41.2, 77 |
| oL | partoL | L | Left after MIX | 5.45, 79.0 | 31.9, 108 |
| oR | partoR | R | Right after MIX | 5.45, 109.0 | 45.2, 108 |
| tSWAP | swSWAP.panel | SWAP · LR · RL | Route sides | 31, 61 | 9.3, 48 |
| kDEEP | partkDEEP | DEEP | Pan extent | 31, 82 | 9.3, 76 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | bSHIFT / neighbour · 0.3 / 0.05 | bSHIFT / neighbour · 0.3 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| centre | bSHIFT / label mask · 11.299587 / 0.05 | bSHIFT / label mask · 5.4 / 0.05 |
| column | iIN / iRATE · 30.0 / 13.68 | — |
| drape | iIN / sSPIN · 3.3 / 0.1 | kMIX / oR · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tSWAP LR / tSWAP SWAP · 0.6905 / 0.05 | tSWAP LR / tSWAP SWAP · 0.6905 / 0.05 |
| legend | tSWAP LR / tSWAP · 0.1725 / 0.05 | tSWAP LR / tSWAP · 0.1725 / 0.05 |
| motion | kFB / sSPIN · 5.4 / 0.1 | kFB / sSPIN · 6.6 / 0.1 |
| plug | iIN / sSPIN · 2.45 / 0.1 | iIN / iRATE · 3.3 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kFB / sSPIN · 0.25 / 0.1 | kFB / sSPIN · 1.45 / 0.1 |
| screw | bSHIFT / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sSPIN / kMIX · 40.052906 / 0 | sSPIN / kMIX · 55.13052 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kFB / sSPIN · -7.1799 / 0.1 | column · iIN / iRATE · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kFB / sSPIN · -5.3498 / 0.1 | column · iIN / iRATE · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kFB / sSPIN · -3.5199 / 0.1 | column · iIN / iRATE · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kFB / sSPIN · -1.6312 / 0.1 | column · iIN / iRATE · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kFB / sSPIN · -1.7716 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · bSHIFT / neighbour · -0.6539 / 0.05 |
