# P214-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can three heads start in unison and separate between irregular accents? Send a sustained note to IN. RATE .5 Hz, SIZE 2 ms. Raise DRIFT, then pulse SYNC into the stereo tail. Hold PUSH at +5 V and listen separately to DIFF. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Open DRIFT against SIZE, then pull the wet blend down on resync. Trace the cable path first. Try DRIFT with RATE, DRIFT with SIZE, DRIFT with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kRATE / sDRIFT · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 5 HP. Run a finger up DRIFT beside the cable column. Pinch RATE then SIZE on the right and descend to MIX. Play changes the grip sequence. Straddle DRIFT with RATE and SIZE. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject a nonzero stereo difference at a completed reset, or a step in stored distance exceeding the slew limit. Reject a nonzero DIFF in unison or failure to reverse it when exchanging channels.

[Image assessment](../review.md#p214-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up DRIFT beside the cable column. Pinch RATE then SIZE on the right and descend to MIX.

Try DRIFT with RATE, DRIFT with SIZE, DRIFT with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kRATE / sDRIFT · 0.25 / 0.1.

Patch top to bottom at left. SYNC → IN → L → R → DIFF → PUSH. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Straddle DRIFT with RATE and SIZE. Ride the stroke with a thumb and reach right for MIX above the leads.

Try DRIFT with RATE, DRIFT with SIZE, DRIFT with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iSYNC · 1.008 / 0.1.

Patch left to right below the hands. IN → SYNC → PUSH → L → R → DIFF. Drop leads vertically. Vertical leads cover 42.9% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C43 signal trace](../../C43/P214-A.md) · [All 210 fitted instances](../../C43/P214-A.csv) · [BOM](../../C43/P214-A-bom.md)

Parsed circuit digest `224f59351650dfd1560c9ae8e98347fa3b00a4a2c26cd609416a373651ed3546`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 37.0 | 5.3, 108 |
| iSYNC | tipSYNC | SYNC | Align heads | 5.45, 19.0 | 16.308, 108 |
| kRATE | partkRATE | RATE | Central speed | 31, 20 | 9.3, 21 |
| sDRIFT | partsDRIFT | DRIFT | Detune outer speeds | 16.25, 34 | 32.82, 66 |
| kSIZE | partkSIZE | SIZE | Travel | 31, 68 | 56.34, 42 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 56.34, 77 |
| oL | partoL | L | Left after MIX | 5.45, 55.0 | 38.324, 108 |
| oR | partoR | R | Right after MIX | 5.45, 73.0 | 49.332, 108 |
| iPUSH | tipPUSH | PUSH | Offset divergence | 5.45, 109.0 | 27.316, 108 |
| oDIFF | partoDIFF | DIFF | Wet half difference | 5.45, 91.0 | 60.34, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kMIX / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iIN / iSYNC · 18.0 / 13.68 | — |
| drape | iIN / sDRIFT · 3.3 / 0.1 | iPUSH / sDRIFT · 19.810374 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sDRIFT DRIFT / oL L · 4.87 / 0.05 | iSYNC SYNC / iPUSH PUSH · 4.0012 / 0.05 |
| legend | iSYNC SYNC / iSYNC · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kRATE / sDRIFT · 5.4 / 0.1 | kMIX / sDRIFT · 14.17 / 0.1 |
| plug | iIN / sDRIFT · 2.45 / 0.1 | iIN / iSYNC · 1.008 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kRATE / sDRIFT · 0.25 / 0.1 | iIN / iSYNC · 1.008 / 0.1 |
| screw | kRATE / M3-1 · 5.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sDRIFT / kMIX · 23.405729 / 0 | sDRIFT / kRATE · 40.321929 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 55.04 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sDRIFT · -7.1799 / 0.1 | column · iIN / iPUSH · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sDRIFT · -5.3498 / 0.1 | column · iIN / iPUSH · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sDRIFT · -3.5199 / 0.1 | column · iIN / iSYNC · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kRATE / sDRIFT · -1.6312 / 0.1 | column · iIN / iSYNC · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iIN / iSYNC · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iSYNC · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iIN / iSYNC · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iSYNC · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kMIX / neighbour · -0.4141 / 0.05 |
