# P203-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I remove bounce two while still throwing sound to bounce three? Strike IN once and listen at OUT. Set CLK to 150 BPM, SPAN to half a beat, FB to .5 and SKIP to full. Pulse RESET before a new strike. Send TAP to a second channel. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Centre SKIP near the feedback finger so a missing return can be restored immediately. Trace the cable path first. Try SKIP with SPAN, SKIP with FB, SKIP with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kMIX / sSKIP · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 3 HP. Run a finger up SKIP beside the cable column. Pinch SPAN then FB on the right and descend to MIX. Play changes the grip sequence. Straddle SKIP with SPAN and FB. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. At wet MIX look at 200, 400 and 600 ms after converter delay. Reject audible bounce two or loss of three. Reject residue after reset or a missing second TAP when OUT skips.

[Image assessment](../review.md#p203-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up SKIP beside the cable column. Pinch SPAN then FB on the right and descend to MIX.

Try SKIP with SPAN, SKIP with FB, SKIP with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kMIX / sSKIP · 0.25 / 0.1.

Patch top to bottom at left. IN → CLK → RESET → OUT → TAP. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Straddle SKIP with SPAN and FB. Ride the stroke with a thumb and reach right for MIX above the leads.

Try SKIP with SPAN, SKIP with FB, SKIP with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / iIN · 1.22 / 0.1.

Patch left to right below the hands. IN → CLK → RESET → OUT → TAP. Drop leads vertically. Vertical leads cover 41.8% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C41 signal trace](../../C41/P203-A.md) · [All 190 fitted instances](../../C41/P203-A.csv) · [BOM](../../C41/P203-A-bom.md)

Parsed circuit digest `b2c5abff26fafd4bd394b28419d73d8d3f5c91104f34ef85044f601c060effdb`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 19.0 | 5.3, 108 |
| iCLK | tipCLK | CLK | Set beat | 5.45, 41.5 | 16.52, 108 |
| kSPAN | partkSPAN | SPAN | Choose bounce interval | 31, 20 | 9.3, 27 |
| sSKIP | partsSKIP | SKIP | Close even gate | 16.25, 86 | 27.74, 57 |
| kFB | partkFB | FB | Feed both lines | 31, 57 | 46.18, 24 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 99 | 46.18, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 86.5 | 38.96, 108 |
| iRESET | tipRESET | RESET | Clear history | 5.45, 64.0 | 27.74, 108 |
| oTAP | partoTAP | TAP | Even before gate | 5.45, 109.0 | 50.18, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kFB / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iCLK / iIN · 22.5 / 13.68 | — |
| drape | iCLK / sSKIP · 3.3 / 0.1 | kMIX / oTAP · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSKIP SKIP / oTAP TAP · 2.8316 / 0.05 | oOUT OUT / iRESET RESET · 4.4424 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kMIX / sSKIP · 5.4 / 0.1 | kMIX / sSKIP · 9.691956 / 0.1 |
| plug | oOUT / sSKIP · 2.45 / 0.1 | iCLK / iIN · 1.22 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kMIX / sSKIP · 0.25 / 0.1 | iCLK / iIN · 1.22 / 0.1 |
| screw | kSPAN / M3-1 · 5.0 / 0.05 | kFB / M3-1 · 9.0 / 0.05 |
| span | sSKIP / kSPAN · 22.422007 / 0 | sSKIP / kFB · 53.346383 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kMIX / sSKIP · -9.0466 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kMIX / sSKIP · -7.1799 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kMIX / sSKIP · -5.3498 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kMIX / sSKIP · -3.5199 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kMIX / sSKIP · -1.6312 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iIN · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iIN · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kFB / neighbour · -0.5348 / 0.05 |
