# P184-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the hand change tuning halfway through a chord? Set ROOT 220 Hz, RATE 50 ms, DAMP 2 s and PEDAL zero. Pulse STRUM and monitor OUT. Select REV then pulse STOP at 110 ms. Latch direction at STRUM. STOP cancels the cursor and drive without clearing the existing states.

Choose Compact at 9 HP to save 1 HP. Run leads down the left seam. Hold PEDAL with the thumb and roll ROOT or DIR along the right column. Try Play for two independent hands. Put the right hand on PEDAL. Reach across to ROOT above the fan of leads. Set DIR separately before returning to the stroke. Keep for a descending partial rake.

## Try to reject the choice

With all leads hanging, sweep PEDAL to both ends while operating DIR. Reject a snag, hidden legend or unintended change. Require only indices 6,5,4. Reject either a fourth strike or truncated prior decay.

[Image assessment](../review.md#p184-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold PEDAL with the thumb and roll ROOT or DIR along the right column.

Try PEDAL with ROOT, PEDAL with DIR. Release the grip to read the marks. Closest simultaneous clearance in mm is kRATE / sPEDAL · 0.25 / 0.1.

Patch top to bottom at left. IN → STRUM → STOP → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put the right hand on PEDAL. Reach across to ROOT above the fan of leads. Set DIR separately before returning to the stroke.

Try PEDAL with ROOT, PEDAL with DIR. Release the grip to read the marks. Closest simultaneous clearance in mm is iSTOP / iSTRUM · 3.366 / 0.1.

Patch left to right below the hands. IN → STRUM → STOP → OUT. Drop leads vertically. Vertical leads cover 37.5% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C37 signal trace](../../C37/P184-B.md) · [All 184 fitted instances](../../C37/P184-B.csv) · [BOM](../../C37/P184-B-bom.md)

Parsed circuit digest `416dc30057f7c6441a50e412d85b610247d988236bd42537afdf92d3cf9c74ca`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iSTRUM | tipSTRUM | STRUM | Excite the body on a rising edge | 5.45, 49.0 | 18.567, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sPEDAL | partsPEDAL | PEDAL | Raise future odd strings by 0…2 semitones | 21.27, 57 | 44.5, 53 |
| kRATE | partkRATE | RATE | Set rake gap 10…100 ms | 36.02, 47.0 | 27.5, 74 |
| kDAMP | partkDAMP | DAMP | Shorten amplitude T60 from 3 to 0.1 s | 36.02, 75.0 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| tDIR | swDIR.panel | DIR · FWD · REV | Choose ascending or descending rake | 36.02, 103.0 | 27.5, 34 |
| iSTOP | tipSTOP | STOP | Cancel pending strikes | 5.45, 79.0 | 31.933, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDAMP / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iSTRUM · 30.0 / 13.68 | — |
| drape | iIN / sPEDAL · 8.32 / 0.1 | iSTOP / kRATE · 23.287775 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tDIR FWD / tDIR DIR · 0.71475 / 0.05 | tDIR FWD / tDIR DIR · 0.71475 / 0.05 |
| legend | tDIR FWD / tDIR · 0.10485 / 0.05 | tDIR FWD / tDIR · 0.10485 / 0.05 |
| motion | kRATE / sPEDAL · 5.4 / 0.1 | kRATE / sPEDAL · 8.5961 / 0.1 |
| plug | iSTRUM / sPEDAL · 7.47 / 0.1 | iSTOP / iSTRUM · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kRATE / sPEDAL · 0.25 / 0.1 | iSTOP / iSTRUM · 3.366 / 0.1 |
| screw | kROOT / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sPEDAL / tDIR · 38.883701 / 0 | sPEDAL / kROOT · 45.392429 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sPEDAL · -9.6506 / 0.1 | column · iIN / iSTOP · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sPEDAL · -7.9907 / 0.1 | column · iIN / iSTRUM · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sPEDAL · -6.3634 / 0.1 | column · iIN / iSTRUM · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sPEDAL · -4.7361 / 0.1 | column · iIN / iSTRUM · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kRATE / sPEDAL · -3.0567 / 0.1 | column · iIN / iSTRUM · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sPEDAL · -1.3839 / 0.1 | adjacent · kDAMP / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kDAMP / neighbour · -0.4745 / 0.05 |
