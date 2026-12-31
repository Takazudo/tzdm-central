# P184-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the hand change tuning halfway through a chord? Set ROOT 220 Hz, RATE 50 ms, DAMP 2 s and PEDAL zero. Pulse STRUM and monitor OUT. Change PEDAL to +2 semitones at 75 ms. Strings 3 and 5 rise. String 1 retains its old pitch.

Choose Compact at 6 HP to save 3 HP. Run leads below the stroke. Hold PEDAL with the thumb and roll ROOT or DAMP along the right column. Try Play for two independent hands. Put the right hand on PEDAL. Reach across to ROOT above the fan of leads. Set DAMP separately before returning to the stroke. Keep for mid-chord harmony changes.

## Try to reject the choice

With all leads hanging, sweep PEDAL to both ends while operating DAMP. Reject a snag, hidden legend or unintended change. Reject movement of string 1 before it is struck again or any pedal shift on even positions.

[Image assessment](../review.md#p184-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Run leads below the stroke. Hold PEDAL with the thumb and roll ROOT or DAMP along the right column.

Try PEDAL with ROOT, PEDAL with DAMP. Release the grip to read the marks. Closest simultaneous clearance in mm is kRATE / sPEDAL · 0.4 / 0.1.

Patch left to right below the hands. IN → STRUM → OUT. Drop leads vertically. Vertical leads cover 51.8% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Put the right hand on PEDAL. Reach across to ROOT above the fan of leads. Set DAMP separately before returning to the stroke.

Try PEDAL with ROOT, PEDAL with DAMP. Release the grip to read the marks. Closest simultaneous clearance in mm is kRATE / sPEDAL · 3.4461 / 0.1.

Patch left to right below the hands. IN → STRUM → OUT. Drop leads vertically. Vertical leads cover 31.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C37 signal trace](../../C37/P184-Core.md) · [All 175 fitted instances](../../C37/P184-Core.csv) · [BOM](../../C37/P184-Core-bom.md)

Parsed circuit digest `50507b1ea595972715024a5a082fb3d48e31e7638f522c9f834e8c259a2b78b7`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.2, 104 | 5.2, 108 |
| iSTRUM | tipSTRUM | STRUM | Excite the body on a rising edge | 15.0, 108 | 22.66, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 20.9, 19 | 9.5, 20 |
| sPEDAL | partsPEDAL | PEDAL | Raise future odd strings by 0…2 semitones | 6, 50 | 39.32, 53 |
| kRATE | partkRATE | RATE | Set rake gap 10…100 ms | 20.9, 49 | 22.32, 74 |
| kDAMP | partkDAMP | DAMP | Shorten amplitude T60 from 3 to 0.1 s | 20.9, 78 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDAMP / neighbour · 0.1 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / iSTRUM · 0.3 / 0.1 | iIN / support · 0.35 / 0.05 |
| drape | kDAMP / oOUT · 15.290873 / 0.1 | iSTRUM / kRATE · 23.0017 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iSTRUM STRUM · 2.6336 / 0.05 | sPEDAL PEDAL / kRATE RATE · 9.5696 / 0.05 |
| legend | iSTRUM STRUM / iIN · 0.537739 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kRATE / sPEDAL · 5.55 / 0.1 | kRATE / sPEDAL · 8.5961 / 0.1 |
| plug | iIN / iSTRUM · 0.584895 / 0.1 | iIN / iSTRUM · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kRATE / sPEDAL · 0.4 / 0.1 | kRATE / sPEDAL · 3.4461 / 0.1 |
| screw | kROOT / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sPEDAL / kROOT · 56.409132 / 0 | sPEDAL / kROOT · 48.278797 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iIN / iSTRUM · 4.0 / 13.68 | column · iIN / iSTRUM · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iSTRUM · 4.0 / 13.68 | column · iIN / iSTRUM · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iSTRUM · 4.0 / 13.68 | adjacent · kDAMP / neighbour · -3.7595 / 0.05 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kDAMP / neighbour · -2.7114 / 0.05 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kDAMP / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kDAMP / neighbour · -0.5523 / 0.05 |
