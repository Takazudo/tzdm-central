# P180-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a flare shorten a ring by radiating it? Set LEN 220 Hz, WALL 1 s, FLARE .1 and pulse HIT. Follow OUT at the bell. Set MOUTH halfway and raise SEAL during HIT. Multiply p by mouth transmission squared. SEAL forces p zero without bypassing wall loss.

Choose Compact at 9 HP to save 1 HP. Change radiation without retuning the tube. Start at LEN, then pinch between FLARE and MOUTH in the left finger column. Find MOUTH 22 mm below the centre of FLARE. Try Play for two independent hands. Set LEN at the top. Move FLARE with the left hand, keeping the other hand on MOUTH, 24 mm below the centre of FLARE. The low rail takes the leads outside both arcs. Keep to store a muted breath for later release.

## Try to reject the choice

With all leads hanging, sweep FLARE to both ends while operating MOUTH. Reject a snag, hidden legend or unintended change. Reject nonzero bell output while sealed or unity return after wall loss. At .9 reopened require .225 power.

[Image assessment](../review.md#p180-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Change radiation without retuning the tube. Start at LEN, then pinch between FLARE and MOUTH in the left finger column. Find MOUTH 22 mm below the centre of FLARE.

Try FLARE with LEN, FLARE with MOUTH. Release the grip to read the marks. Closest simultaneous clearance in mm is kMOUTH / sFLARE · 1.721128 / 0.1.

Patch top to bottom at right. IN → HIT → SEAL → OUT. Drop leads vertically. Vertical leads cover 22.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Set LEN at the top. Move FLARE with the left hand, keeping the other hand on MOUTH, 24 mm below the centre of FLARE. The low rail takes the leads outside both arcs.

Try FLARE with LEN, FLARE with MOUTH. Release the grip to read the marks. Closest simultaneous clearance in mm is iHIT / iSEAL · 3.366 / 0.1.

Patch left to right below the hands. IN → HIT → SEAL → OUT. Drop leads vertically. Vertical leads cover 39.4% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C36 signal trace](../../C36/P180-B.md) · [All 181 fitted instances](../../C36/P180-B.csv) · [BOM](../../C36/P180-B-bom.md)

Parsed circuit digest `a87e8a4978aacc7ef000a73941840834d0de0fd17c45dc150134ba1bb6a6c26d`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 19.0 | 5.2, 108 |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 39.87, 49.0 | 18.567, 108 |
| kLEN | partkLEN | LEN | Shorten horn from 110 to 550 Hz | 9.3, 19 | 41.0, 20 |
| sFLARE | partsFLARE | FLARE | Raise radiated power fraction 0.1…0.9 | 24.05, 59 | 6.0, 51 |
| kWALL | partkWALL | WALL | Shorten amplitude T60 from 3 to 0.1 s | 9.3, 103 | 41.0, 45 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 109.0 | 45.3, 108 |
| kMOUTH | partkMOUTH | MOUTH | Scale mouth transmission 0…1 | 9.3, 81 | 23.0, 75 |
| iSEAL | tipSEAL | SEAL | Close bell while high | 39.87, 79.0 | 31.933, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLEN / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iHIT / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iHIT / iIN · 30.0 / 13.68 | — |
| drape | iHIT / sFLARE · 8.32 / 0.1 | iHIT / kMOUTH · 22.296419 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sFLARE FLARE / iSEAL SEAL · 5.7116 / 0.05 | oOUT OUT / iSEAL SEAL · 7.3694 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kMOUTH / sFLARE · 6.871128 / 0.1 | kMOUTH / sFLARE · 9.769689 / 0.1 |
| plug | iHIT / sFLARE · 7.47 / 0.1 | iHIT / iSEAL · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kMOUTH / sFLARE · 1.721128 / 0.1 | iHIT / iSEAL · 3.366 / 0.1 |
| screw | iIN / M3-1 · 8.0 / 0.05 | kLEN / M3-1 · 5.0 / 0.05 |
| span | sFLARE / kLEN · 47.814993 / 0 | sFLARE / kLEN · 46.999461 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kMOUTH / sFLARE · -6.188611 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kMOUTH / sFLARE · -5.122714 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kMOUTH / sFLARE · -3.92802 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kLEN / neighbour · -2.8438 / 0.05 | column · iHIT / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | adjacent · kLEN / neighbour · -1.7849 / 0.05 | column · iHIT / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | adjacent · kLEN / neighbour · -0.7301 / 0.05 | adjacent · kLEN / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kLEN / neighbour · -0.4745 / 0.05 |
