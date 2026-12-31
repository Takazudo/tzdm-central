# P191-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can felt travel over a chord after drive stops? Set ROOT 220 Hz, RATE zero, WIDTH one and RING 3 s. Send a burst to IN then STEP while monitoring OUT. Send three steps a tenth of a second apart. Only indices 1,2,3 lose an extra 12.04 dB.

Choose Compact at 6 HP to save 3 HP. Run leads below the stroke. Hold WIDTH with the thumb and roll ROOT or RATE along the right column. Try Play for two independent hands. Put the right hand on WIDTH. Reach across to ROOT above the fan of leads. Set RATE separately before returning to the stroke. Keep for subtractive chord rhythms.

## Try to reject the choice

With all leads hanging, sweep WIDTH to both ends while operating RATE. Reject a snag, hidden legend or unintended change. After factoring out RING reject any change outside the selected set or any rebound on the next step.

[Image assessment](../review.md#p191-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Run leads below the stroke. Hold WIDTH with the thumb and roll ROOT or RATE along the right column.

Try WIDTH with ROOT, WIDTH with RATE. Release the grip to read the marks. Closest simultaneous clearance in mm is kRING / sWIDTH · 0.4 / 0.1.

Patch left to right below the hands. IN → STEP → OUT. Drop leads vertically. Vertical leads cover 52.7% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Put the right hand on WIDTH. Reach across to ROOT above the fan of leads. Set RATE separately before returning to the stroke.

Try WIDTH with ROOT, WIDTH with RATE. Release the grip to read the marks. Closest simultaneous clearance in mm is kRING / sWIDTH · 3.4461 / 0.1.

Patch left to right below the hands. IN → STEP → OUT. Drop leads vertically. Vertical leads cover 34.4% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C39 signal trace](../../C39/P191-Core.md) · [All 175 fitted instances](../../C39/P191-Core.csv) · [BOM](../../C39/P191-Core-bom.md)

Parsed circuit digest `c1c5c4b3e7314bd916c5ee9e0775b66e164603d885354fa94826357e88b6db1f`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.2, 104 | 5.2, 108 |
| iSTEP | tipSTEP | STEP | Advance felt by one position | 15.0, 108 | 22.66, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 20.9, 19 | 9.5, 20 |
| sWIDTH | partsWIDTH | WIDTH | Cover 1…3 adjacent bands | 6, 50 | 39.32, 53 |
| kRING | partkRING | RING | Lengthen amplitude T60 from 0.1 to 3 s | 20.9, 49 | 22.32, 74 |
| kRATE | partkRATE | RATE | Free advance 0…8 steps/s | 20.9, 78 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kRATE / neighbour · 0.1 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / iSTEP · 0.3 / 0.1 | iIN / support · 0.35 / 0.05 |
| drape | kRATE / oOUT · 15.290873 / 0.1 | iSTEP / kRING · 23.0017 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iSTEP STEP · 3.9692 / 0.05 | sWIDTH WIDTH / kRING RING · 9.013 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kRING / sWIDTH · 5.55 / 0.1 | kRING / sWIDTH · 8.5961 / 0.1 |
| plug | iIN / iSTEP · 0.584895 / 0.1 | iIN / iSTEP · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kRING / sWIDTH · 0.4 / 0.1 | kRING / sWIDTH · 3.4461 / 0.1 |
| screw | kROOT / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sWIDTH / kROOT · 56.409132 / 0 | sWIDTH / kROOT · 48.278797 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iIN / iSTEP · 4.0 / 13.68 | column · iIN / iSTEP · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iSTEP · 4.0 / 13.68 | column · iIN / iSTEP · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iSTEP · 4.0 / 13.68 | adjacent · kRATE / neighbour · -3.7595 / 0.05 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kRATE / neighbour · -2.7114 / 0.05 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kRATE / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kRATE / neighbour · -0.5523 / 0.05 |
