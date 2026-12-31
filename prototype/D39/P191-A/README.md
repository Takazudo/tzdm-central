# P191-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can felt travel over a chord after drive stops? Set ROOT 220 Hz, RATE zero, WIDTH one and RING 3 s. Send a burst to IN then STEP while monitoring OUT. Pulse RST and give six STEP edges. Monitor WRAP. RST returns to zero without damping and wins a tie. Only a natural crossing emits a click.

Choose Compact at 8 HP to save 3 HP. Run leads down the left seam. Hold WIDTH with the thumb and roll ROOT or RATE along the right column. Try Play for two independent hands. Put the right hand on WIDTH. Reach across to ROOT above the fan of leads. Set RATE separately before returning to the stroke. Prefer to mark an exact six-step cycle.

## Try to reject the choice

With all leads hanging, sweep WIDTH to both ends while operating RATE. Reject a snag, hidden legend or unintended change. Require one click on step six. Reject a false wrap or extra damping at reset.

[Image assessment](../review.md#p191-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run leads down the left seam. Hold WIDTH with the thumb and roll ROOT or RATE along the right column.

Try WIDTH with ROOT, WIDTH with RATE. Release the grip to read the marks. Closest simultaneous clearance in mm is kRING / sWIDTH · 0.25 / 0.1.

Patch top to bottom at left. IN → STEP → RST → OUT → WRAP. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put the right hand on WIDTH. Reach across to ROOT above the fan of leads. Set RATE separately before returning to the stroke.

Try WIDTH with ROOT, WIDTH with RATE. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iSTEP · 1.27 / 0.1.

Patch left to right below the hands. IN → STEP → RST → OUT → WRAP. Drop leads vertically. Vertical leads cover 46.3% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C39 signal trace](../../C39/P191-A.md) · [All 190 fitted instances](../../C39/P191-A.csv) · [BOM](../../C39/P191-A-bom.md)

Parsed circuit digest `af8aa49b878b2cd990ee7d7980d6fd16a8b69f4f01abc50294f6bcbca20f9026`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iSTEP | tipSTEP | STEP | Advance felt by one position | 5.45, 41.5 | 16.47, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 31.0, 19.0 | 9.5, 20 |
| sWIDTH | partsWIDTH | WIDTH | Cover 1…3 adjacent bands | 16.25, 57 | 49.48, 53 |
| kRING | partkRING | RING | Lengthen amplitude T60 from 0.1 to 3 s | 31.0, 61.0 | 32.48, 74 |
| kRATE | partkRATE | RATE | Free advance 0…8 steps/s | 31.0, 103.0 | 9.5, 50 |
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
| drape | iIN / sWIDTH · 3.3 / 0.1 | iRST / kRING · 23.328816 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sWIDTH WIDTH / oOUT OUT · 0.1332 / 0.05 | oWRAP WRAP / oOUT OUT · 4.5032 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | oWRAP WRAP / oWRAP · 0.6116 / 0.05 |
| motion | kRING / sWIDTH · 5.4 / 0.1 | kRING / sWIDTH · 8.5961 / 0.1 |
| plug | iRST / sWIDTH · 2.45 / 0.1 | iIN / iSTEP · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kRING / sWIDTH · 0.25 / 0.1 | iIN / iSTEP · 1.27 / 0.1 |
| screw | kROOT / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sWIDTH / kRATE · 41.999008 / 0 | sWIDTH / kROOT · 42.338505 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kRING / sWIDTH · -9.0466 / 0.1 | column · iIN / iRST · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kRING / sWIDTH · -7.1799 / 0.1 | column · iIN / iRST · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kRING / sWIDTH · -5.3498 / 0.1 | column · iIN / iSTEP · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kRING / sWIDTH · -3.5199 / 0.1 | column · iIN / iSTEP · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kRING / sWIDTH · -1.6312 / 0.1 | column · iIN / iSTEP · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iIN / iSTEP · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iSTEP · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kRATE / neighbour · -0.3527 / 0.05 |
