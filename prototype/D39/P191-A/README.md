# P191-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can felt travel over a chord after drive stops? Set ROOT 220 Hz, RATE zero, WIDTH one and RING 3 s. Send a burst to IN then STEP while monitoring OUT. Pulse RST and give six STEP edges. Monitor WRAP. RST returns to zero without damping and wins a tie. Only a natural crossing emits a click.

Choose Compact at 9 HP to save 2 HP. Step the felt only after choosing the occupied width. Start at ROOT, then pinch between WIDTH and RATE in the right finger column. Find RATE level with the centre of WIDTH. Try Play for two independent hands. Set ROOT at the top. Move WIDTH with the right hand, keeping the other hand on RATE, 37 mm below the centre of WIDTH. The low rail takes the leads outside both arcs. Prefer to mark an exact six-step cycle.

## Try to reject the choice

With all leads hanging, sweep WIDTH to both ends while operating RATE. Reject a snag, hidden legend or unintended change. Require one click on step six. Reject a false wrap or extra damping at reset.

[Image assessment](../review.md#p191-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Step the felt only after choosing the occupied width. Start at ROOT, then pinch between WIDTH and RATE in the right finger column. Find RATE level with the centre of WIDTH.

Try WIDTH with ROOT, WIDTH with RATE. Release the grip to read the marks. Closest simultaneous clearance in mm is kRATE / sWIDTH · 0.25 / 0.1.

Patch top to bottom at left. IN → STEP → RST → OUT → WRAP. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set ROOT at the top. Move WIDTH with the right hand, keeping the other hand on RATE, 37 mm below the centre of WIDTH. The low rail takes the leads outside both arcs.

Try WIDTH with ROOT, WIDTH with RATE. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iSTEP · 1.27 / 0.1.

Patch left to right below the hands. IN → STEP → RST → OUT → WRAP. Drop leads vertically. Vertical leads cover 46.3% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C39 signal trace](../../C39/P191-A.md) · [All 190 fitted instances](../../C39/P191-A.csv) · [BOM](../../C39/P191-A-bom.md)

Parsed circuit digest `41feba7a93119549e5d1b3e87e873a491fc69f424f684ed1788a475e771a645e`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iSTEP | tipSTEP | STEP | Advance felt by one position | 5.45, 41.5 | 16.47, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 36.02, 19 | 9.5, 20 |
| sWIDTH | partsWIDTH | WIDTH | Cover 1…3 adjacent bands | 21.27, 81 | 49.48, 38 |
| kRING | partkRING | RING | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 103 | 9.5, 45 |
| kRATE | partkRATE | RATE | Free advance 0…8 steps/s | 36.02, 81 | 32.48, 75 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 86.5 | 39.01, 108 |
| iRST | tipRST | RST | Return to first band | 5.45, 64.0 | 27.74, 108 |
| oWRAP | partoWRAP | WRAP | Click at wrap | 5.45, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kRATE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iSTEP · 22.5 / 13.68 | — |
| drape | iIN / sWIDTH · 8.32 / 0.1 | iRST / kRATE · 22.33868 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sWIDTH WIDTH / oWRAP WRAP · 0.6292 / 0.05 | oWRAP WRAP / oOUT OUT · 4.5032 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | oWRAP WRAP / oWRAP · 0.6116 / 0.05 |
| motion | kRATE / sWIDTH · 5.4 / 0.1 | kRING / kROOT · 13.0 / 0.1 |
| plug | oOUT / sWIDTH · 7.47 / 0.1 | iIN / iSTEP · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kRATE / sWIDTH · 0.25 / 0.1 | iIN / iSTEP · 1.27 / 0.1 |
| screw | kROOT / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sWIDTH / kROOT · 26.354434 / 0 | sWIDTH / kRATE · 50.054004 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sWIDTH · -9.6506 / 0.1 | column · iIN / iRST · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sWIDTH · -7.9907 / 0.1 | column · iIN / iRST · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sWIDTH · -6.3634 / 0.1 | column · iIN / iSTEP · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sWIDTH · -4.7361 / 0.1 | column · iIN / iSTEP · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kRATE / sWIDTH · -3.0567 / 0.1 | column · iIN / iSTEP · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sWIDTH · -1.3839 / 0.1 | column · iIN / iSTEP · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iSTEP · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kRING / neighbour · -0.3527 / 0.05 |
