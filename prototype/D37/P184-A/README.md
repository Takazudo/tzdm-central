# P184-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the hand change tuning halfway through a chord? Set ROOT 220 Hz, RATE 50 ms, DAMP 2 s and PEDAL zero. Pulse STRUM and monitor OUT. Send CLK 30 ms after STRUM and every 30 ms thereafter. Count STEP. First clock suppresses automatic stepping until the next STRUM. STRUM wins a coincident clock.

Choose Compact at 9 HP to save 2 HP. Move the pedal in time for the next string. Start at ROOT, then pinch between PEDAL and RATE in the right finger column. Find RATE 22 mm below the centre of PEDAL. Try Play for two independent hands. Set ROOT at the top. Move PEDAL with the right hand, keeping the other hand on RATE, 24 mm below the centre of PEDAL. The low rail takes the leads outside both arcs. Prefer to align the finger with an external clock.

## Try to reject the choice

With all leads hanging, sweep PEDAL to both ends while operating RATE. Reject a snag, hidden legend or unintended change. Require six clicks at 0…150 ms, no automatic strike at 50 ms and no seventh click.

[Image assessment](../review.md#p184-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Move the pedal in time for the next string. Start at ROOT, then pinch between PEDAL and RATE in the right finger column. Find RATE 22 mm below the centre of PEDAL.

Try PEDAL with ROOT, PEDAL with RATE. Release the grip to read the marks. Closest simultaneous clearance in mm is kRATE / sPEDAL · 1.721128 / 0.1.

Patch top to bottom at left. IN → STRUM → CLK → OUT → STEP. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set ROOT at the top. Move PEDAL with the right hand, keeping the other hand on RATE, 24 mm below the centre of PEDAL. The low rail takes the leads outside both arcs.

Try PEDAL with ROOT, PEDAL with RATE. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / iSTRUM · 1.27 / 0.1.

Patch left to right below the hands. IN → STRUM → CLK → OUT → STEP. Drop leads vertically. Vertical leads cover 42.3% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C37 signal trace](../../C37/P184-A.md) · [All 190 fitted instances](../../C37/P184-A.csv) · [BOM](../../C37/P184-A-bom.md)

Parsed circuit digest `0e6e126c99487c633d9c9ca8af612690d349eee2ee5a5a80b566edaab97e6736`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iSTRUM | tipSTRUM | STRUM | Excite the body on a rising edge | 5.45, 41.5 | 16.47, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 36.02, 19 | 9.5, 20 |
| sPEDAL | partsPEDAL | PEDAL | Raise future odd strings by 0…2 semitones | 21.27, 59 | 49.48, 51 |
| kRATE | partkRATE | RATE | Set rake gap 10…100 ms | 36.02, 81 | 32.48, 75 |
| kDAMP | partkDAMP | DAMP | Shorten amplitude T60 from 3 to 0.1 s | 36.02, 103 | 9.5, 45 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 86.5 | 39.01, 108 |
| iCLK | tipCLK | CLK | Take over next rake step | 5.45, 64.0 | 27.74, 108 |
| oSTEP | partoSTEP | STEP | Click per strike | 5.45, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDAMP / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iCLK / iSTRUM · 22.5 / 13.68 | — |
| drape | iCLK / sPEDAL · 8.32 / 0.1 | iCLK / kRATE · 22.33868 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sPEDAL PEDAL / oOUT OUT · 3.1188 / 0.05 | iSTRUM STRUM / iCLK CLK · 4.2896 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kRATE / sPEDAL · 6.871128 / 0.1 | kRATE / sPEDAL · 9.769689 / 0.1 |
| plug | iCLK / sPEDAL · 7.47 / 0.1 | iCLK / iSTRUM · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kRATE / sPEDAL · 1.721128 / 0.1 | iCLK / iSTRUM · 1.27 / 0.1 |
| screw | kROOT / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sPEDAL / kROOT · 47.814993 / 0 | sPEDAL / kROOT · 43.865207 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sPEDAL · -6.188611 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sPEDAL · -5.122714 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sPEDAL · -3.92802 / 0.1 | column · iCLK / iSTRUM · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kDAMP / neighbour · -2.8438 / 0.05 | column · iCLK / iSTRUM · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | adjacent · kDAMP / neighbour · -1.7849 / 0.05 | column · iCLK / iSTRUM · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | adjacent · kDAMP / neighbour · -0.7301 / 0.05 | column · iCLK / iSTRUM · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iSTRUM · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kDAMP / neighbour · -0.3527 / 0.05 |
