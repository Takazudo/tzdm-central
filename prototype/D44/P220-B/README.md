# P220-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a left attack soften a separate right tone without crossing the audio? Feed unequal isolated bursts to IN and a low steady probe to AUX. DRIVE two and REL 200 ms. Raise SAG. Monitor L and R separately. Select SOLO and raise BIAS. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Keep REL level with SAG so the follower can be released with the same hand. Trace the cable path first. Try SAG with DRIVE, SAG with REL, SAG with MIX, LINK with SAG, BIAS with SAG. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / sSAG · 0.3 / 0.1.

Choose Compact at 8 HP. It saves 2 HP. Run a finger up SAG beside the cable column. Pinch DRIVE then REL on the right and descend to MIX. Play changes the grip sequence. Straddle SAG with DRIVE and REL. Ride the stroke with a thumb and reach right for MIX above the leads.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject a right waveform when AUX is open, or an unchanged right probe under a strong left attack. Reject right droop from a left hit in SOLO or loss of left sensitivity to BIAS.

[Image assessment](../review.md#p220-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run a finger up SAG beside the cable column. Pinch DRIVE then REL on the right and descend to MIX.

Try SAG with DRIVE, SAG with REL, SAG with MIX, LINK with SAG, BIAS with SAG. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / sSAG · 0.3 / 0.1.

Patch top to bottom at left. AUX → IN → L → R. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Straddle SAG with DRIVE and REL. Ride the stroke with a thumb and reach right for MIX above the leads.

Try SAG with DRIVE, SAG with REL, SAG with MIX, LINK with SAG, BIAS with SAG. Release the grip to read the marks. Closest simultaneous clearance in mm is kBIAS / sSAG · 1.685333 / 0.1.

Patch left to right below the hands. IN → AUX → L → R. Drop leads vertically. Vertical leads cover 41.2% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C44 signal trace](../../C44/P220-B.md) · [All 191 fitted instances](../../C44/P220-B.csv) · [BOM](../../C44/P220-B-bom.md)

Parsed circuit digest `a0a87fa527dae1facdd6ea63ec004ca336b10e5c97a1dd979bc19e0dcf92b273`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 49.0 | 5.3, 108 |
| iAUX | tipAUX | AUX | Independent right audio | 5.45, 19.0 | 18.6, 108 |
| kDRIVE | partkDRIVE | DRIVE | Pre-gain | 31, 19 | 9.3, 21 |
| sSAG | partsSAG | SAG | Max rail loss | 16.25, 63 | 25.25, 58 |
| kREL | partkREL | REL | Rail recovery | 31, 40 | 41.2, 32 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 103 | 41.2, 77 |
| oL | partoL | L | Left after MIX | 5.45, 79.0 | 31.9, 108 |
| oR | partoR | R | Right after MIX | 5.45, 109.0 | 45.2, 108 |
| tLINK | swLINK.panel | LINK · LINK · SOLO | Share supply | 31, 61 | 9.3, 48 |
| kBIAS | partkBIAS | BIAS | Increase left load | 31, 82 | 9.3, 76 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBIAS / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iAUX / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iAUX / iIN · 30.0 / 13.68 | — |
| drape | iAUX / sSAG · 3.3 / 0.1 | kMIX / oR · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tLINK LINK / tLINK LINK · 0.64475 / 0.05 | tLINK LINK / tLINK LINK · 0.64475 / 0.05 |
| legend | tLINK LINK / tLINK · 0.11475 / 0.05 | tLINK LINK / tLINK · 0.11475 / 0.05 |
| motion | kBIAS / sSAG · 5.869231 / 0.1 | kBIAS / sSAG · 6.835333 / 0.1 |
| plug | iIN / sSAG · 2.45 / 0.1 | iAUX / iIN · 3.3 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iIN / sSAG · 0.3 / 0.1 | kBIAS / sSAG · 1.685333 / 0.1 |
| screw | kDRIVE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sSAG / kDRIVE · 43.941626 / 0 | sSAG / kDRIVE · 50.369743 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kBIAS / sSAG · -6.275259 / 0.1 | column · iAUX / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kBIAS / sSAG · -4.611185 / 0.1 | column · iAUX / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kBIAS / sSAG · -2.897194 / 0.1 | column · iAUX / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kBIAS / sSAG · -1.095952 / 0.1 | column · iAUX / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBIAS / neighbour · -1.5784 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBIAS / neighbour · -0.6539 / 0.05 |
