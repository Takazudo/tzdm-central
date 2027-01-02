# P211-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I revolve two equal Hertz offsets while leaving the original pitch centre in place? Patch a 440 Hz test signal to IN. Centre SHIFT and set FB to zero, RATE open. Raise SPIN after checking L and R with SHIFT at +10 Hz. Trigger RST near a circulation crossing. Patch UP to a third strip. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Set the detent first, then turn FB with the SPIN hand still centred. Trace the cable path first. Try SPIN with SHIFT, SPIN with FB, SPIN with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is bSHIFT / sSPIN · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 5 HP. Run a finger up SPIN beside the cable column. Pinch SHIFT then FB on the right and descend to MIX. Play changes the grip sequence. Straddle SPIN with SHIFT and FB. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Freeze SPIN and cross zero. Reject reversed 450 and 430 Hz order at +10 or residual offset at detent. Reject an interrupted UP phase or leakage of the circulating blend onto UP.

[Image assessment](../review.md#p211-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up SPIN beside the cable column. Pinch SHIFT then FB on the right and descend to MIX.

Try SPIN with SHIFT, SPIN with FB, SPIN with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is bSHIFT / sSPIN · 0.25 / 0.1.

Patch top to bottom at left. RATE → IN → L → R → UP → RST. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Straddle SPIN with SHIFT and FB. Ride the stroke with a thumb and reach right for MIX above the leads.

Try SPIN with SHIFT, SPIN with FB, SPIN with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iRATE · 1.008 / 0.1.

Patch left to right below the hands. IN → RATE → RST → L → R → UP. Drop leads vertically. Vertical leads cover 42.7% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C43 signal trace](../../C43/P211-A.md) · [All 212 fitted instances](../../C43/P211-A.csv) · [BOM](../../C43/P211-A-bom.md)

Parsed circuit digest `84dac4b795d0a7595371d420257e29c3a364fb89da1a8efc5af59d579c8bbd66`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 37.0 | 5.3, 108 |
| iRATE | tipRATE | RATE | Offset translation | 5.45, 19.0 | 16.308, 108 |
| bSHIFT | partbSHIFT | SHIFT | Signed displacement | 31, 26 | 9.3, 21 |
| sSPIN | partsSPIN | SPIN | Circulation rate | 16.25, 34 | 32.82, 45 |
| kFB | partkFB | FB | Return mean | 31, 60 | 56.34, 36 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 56.34, 77 |
| oL | partoL | L | Left after MIX | 5.45, 55.0 | 38.324, 108 |
| oR | partoR | R | Right after MIX | 5.45, 73.0 | 49.332, 108 |
| iRST | tipRST | RST | Reorient orbit | 5.45, 109.0 | 27.316, 108 |
| oUP | partoUP | UP | Positive branch | 5.45, 91.0 | 60.34, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | bSHIFT / neighbour · 0.3 / 0.05 | bSHIFT / neighbour · 0.3 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| centre | bSHIFT / label mask · 11.299587 / 0.05 | bSHIFT / label mask · 5.4 / 0.05 |
| column | iIN / iRATE · 18.0 / 13.68 | — |
| drape | iIN / sSPIN · 3.3 / 0.1 | kMIX / oUP · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bSHIFT + / bSHIFT SHIFT · 0.7692 / 0.05 | bSHIFT + / bSHIFT SHIFT · 0.7692 / 0.05 |
| legend | iRATE RATE / iRATE · 0.71 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | bSHIFT / sSPIN · 5.4 / 0.1 | kFB / sSPIN · 14.17 / 0.1 |
| plug | iIN / sSPIN · 2.45 / 0.1 | iIN / iRATE · 1.008 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | bSHIFT / sSPIN · 0.25 / 0.1 | iIN / iRATE · 1.008 / 0.1 |
| screw | iRST / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sSPIN / kMIX · 23.405729 / 0 | sSPIN / kMIX · 52.219768 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 55.04 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · bSHIFT / sSPIN · -7.1799 / 0.1 | column · iIN / iRATE · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · bSHIFT / sSPIN · -5.3498 / 0.1 | column · iIN / iRATE · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · bSHIFT / sSPIN · -3.5199 / 0.1 | column · iIN / iRATE · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · bSHIFT / sSPIN · -1.6312 / 0.1 | column · iIN / iRATE · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iIN / iRATE · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iRATE · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iIN / iRATE · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iRATE · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · bSHIFT / neighbour · -0.4141 / 0.05 |
