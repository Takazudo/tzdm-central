# P184-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the hand change tuning halfway through a chord? Set ROOT 220 Hz, RATE 50 ms, DAMP 2 s and PEDAL zero. Pulse STRUM and monitor OUT. Select REV then pulse STOP at 110 ms. Latch direction at STRUM. STOP cancels the cursor and drive without clearing the existing states.

Choose Compact at 9 HP to save 1 HP. Move the pedal in time for the next string. Start at ROOT, then pinch between PEDAL and DIR in the left finger column. Find DIR 1 mm below the centre of PEDAL. Try Play for two independent hands. Set ROOT at the top. Move PEDAL with the left hand, keeping the other hand on DIR, 37 mm below the centre of PEDAL. The low rail takes the leads outside both arcs. Keep for a descending partial rake.

## Try to reject the choice

With all leads hanging, sweep PEDAL to both ends while operating DIR. Reject a snag, hidden legend or unintended change. Require only indices 6,5,4. Reject either a fourth strike or truncated prior decay.

[Image assessment](../review.md#p184-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Move the pedal in time for the next string. Start at ROOT, then pinch between PEDAL and DIR in the left finger column. Find DIR 1 mm below the centre of PEDAL.

Try PEDAL with ROOT, PEDAL with DIR. Release the grip to read the marks. Closest simultaneous clearance in mm is kRATE / sPEDAL · 0.995967 / 0.1.

Patch top to bottom at right. IN → STRUM → STOP → OUT. Drop leads vertically. Vertical leads cover 19.8% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Set ROOT at the top. Move PEDAL with the left hand, keeping the other hand on DIR, 37 mm below the centre of PEDAL. The low rail takes the leads outside both arcs.

Try PEDAL with ROOT, PEDAL with DIR. Release the grip to read the marks. Closest simultaneous clearance in mm is kDAMP / sPEDAL · 2.5 / 0.1.

Patch left to right below the hands. IN → STRUM → STOP → OUT. Drop leads vertically. Vertical leads cover 37.5% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C37 signal trace](../../C37/P184-B.md) · [All 184 fitted instances](../../C37/P184-B.csv) · [BOM](../../C37/P184-B-bom.md)

Parsed circuit digest `3ae79994daa0cd6af6df1517122b005ad3fb266c0ac027f1d9a5e7109bb2df5f`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 19.0 | 5.2, 108 |
| iSTRUM | tipSTRUM | STRUM | Excite the body on a rising edge | 39.87, 49.0 | 18.567, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 9.3, 19 | 41.0, 20 |
| sPEDAL | partsPEDAL | PEDAL | Raise future odd strings by 0…2 semitones | 24.05, 81 | 6.0, 38 |
| kRATE | partkRATE | RATE | Set rake gap 10…100 ms | 9.3, 61 | 41.0, 45 |
| kDAMP | partkDAMP | DAMP | Shorten amplitude T60 from 3 to 0.1 s | 9.3, 103 | 23.0, 34 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 109.0 | 45.3, 108 |
| tDIR | swDIR.panel | DIR · FWD · REV | Choose ascending or descending rake | 9.3, 82 | 23.0, 75 |
| iSTOP | tipSTOP | STOP | Cancel pending strikes | 39.87, 79.0 | 31.933, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDAMP / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iSTRUM · 30.0 / 13.68 | — |
| drape | iIN / sPEDAL · 8.32 / 0.1 | iSTRUM / tDIR · 23.627919 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tDIR FWD / tDIR DIR · 0.71475 / 0.05 | tDIR FWD / tDIR DIR · 0.71475 / 0.05 |
| legend | tDIR FWD / tDIR · 0.10485 / 0.05 | tDIR FWD / tDIR · 0.10485 / 0.05 |
| motion | kRATE / sPEDAL · 6.145967 / 0.1 | kDAMP / sPEDAL · 7.65 / 0.1 |
| plug | iSTOP / sPEDAL · 7.47 / 0.1 | iSTOP / iSTRUM · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kRATE / sPEDAL · 0.995967 / 0.1 | kDAMP / sPEDAL · 2.5 / 0.1 |
| screw | iIN / M3-1 · 8.0 / 0.05 | kROOT / M3-1 · 5.0 / 0.05 |
| span | sPEDAL / kROOT · 26.354434 / 0 | sPEDAL / tDIR · 47.002565 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sPEDAL · -7.711835 / 0.1 | column · iIN / iSTOP · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sPEDAL · -6.441868 / 0.1 | column · iIN / iSTRUM · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sPEDAL · -5.078389 / 0.1 | column · iIN / iSTRUM · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sPEDAL · -3.641996 / 0.1 | column · iIN / iSTRUM · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kRATE / sPEDAL · -2.11002 / 0.1 | column · iIN / iSTRUM · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | adjacent · kDAMP / neighbour · -0.7301 / 0.05 | adjacent · kRATE / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kRATE / neighbour · -0.4745 / 0.05 |
