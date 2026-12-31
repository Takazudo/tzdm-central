# P191-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can felt travel over a chord after drive stops? Set ROOT 220 Hz, RATE zero, WIDTH one and RING 3 s. Send a burst to IN then STEP while monitoring OUT. Select REV then send SKIP instead of STEP. Move backwards twice before dropping the felt. SKIP suppresses a simultaneous regular advance.

Choose Compact at 9 HP to save 1 HP. Run leads down the left seam. Hold WIDTH with the thumb and roll ROOT or DIR along the right column. Try Play for two independent hands. Put the right hand on WIDTH. Reach across to ROOT above the fan of leads. Set DIR separately before returning to the stroke. Keep for an intentionally uneven walk.

## Try to reject the choice

With all leads hanging, sweep WIDTH to both ends while operating DIR. Reject a snag, hidden legend or unintended change. Starting at zero require only index four to be damped. Reject an intermediate hit on five.

[Image assessment](../review.md#p191-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold WIDTH with the thumb and roll ROOT or DIR along the right column.

Try WIDTH with ROOT, WIDTH with DIR. Release the grip to read the marks. Closest simultaneous clearance in mm is kRING / sWIDTH · 0.25 / 0.1.

Patch top to bottom at left. IN → STEP → SKIP → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put the right hand on WIDTH. Reach across to ROOT above the fan of leads. Set DIR separately before returning to the stroke.

Try WIDTH with ROOT, WIDTH with DIR. Release the grip to read the marks. Closest simultaneous clearance in mm is iSKIP / iSTEP · 3.366 / 0.1.

Patch left to right below the hands. IN → STEP → SKIP → OUT. Drop leads vertically. Vertical leads cover 36.9% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C39 signal trace](../../C39/P191-B.md) · [All 184 fitted instances](../../C39/P191-B.csv) · [BOM](../../C39/P191-B-bom.md)

Parsed circuit digest `2da1535280e6837f45332524faf66948e76ed4c4a1ae47a745755ce359b8545f`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iSTEP | tipSTEP | STEP | Advance felt by one position | 5.45, 49.0 | 18.567, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sWIDTH | partsWIDTH | WIDTH | Cover 1…3 adjacent bands | 21.27, 57 | 44.5, 53 |
| kRING | partkRING | RING | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 47.0 | 27.5, 74 |
| kRATE | partkRATE | RATE | Free advance 0…8 steps/s | 36.02, 75.0 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| tDIR | swDIR.panel | DIR · FWD · REV | Choose forward or reverse | 36.02, 103.0 | 27.5, 34 |
| iSKIP | tipSKIP | SKIP | Advance two positions | 5.45, 79.0 | 31.933, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kRATE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iSTEP · 30.0 / 13.68 | — |
| drape | iIN / sWIDTH · 8.32 / 0.1 | iSKIP / kRING · 23.287775 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tDIR FWD / tDIR DIR · 0.71475 / 0.05 | tDIR FWD / tDIR DIR · 0.71475 / 0.05 |
| legend | tDIR FWD / tDIR · 0.10485 / 0.05 | tDIR FWD / tDIR · 0.10485 / 0.05 |
| motion | kRING / sWIDTH · 5.4 / 0.1 | kRING / sWIDTH · 8.5961 / 0.1 |
| plug | iSTEP / sWIDTH · 7.47 / 0.1 | iSKIP / iSTEP · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kRING / sWIDTH · 0.25 / 0.1 | iSKIP / iSTEP · 3.366 / 0.1 |
| screw | kROOT / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sWIDTH / tDIR · 38.883701 / 0 | sWIDTH / kROOT · 45.392429 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kRING / sWIDTH · -9.6506 / 0.1 | column · iIN / iSKIP · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kRING / sWIDTH · -7.9907 / 0.1 | column · iIN / iSTEP · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kRING / sWIDTH · -6.3634 / 0.1 | column · iIN / iSTEP · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kRING / sWIDTH · -4.7361 / 0.1 | column · iIN / iSTEP · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kRING / sWIDTH · -3.0567 / 0.1 | column · iIN / iSTEP · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kRING / sWIDTH · -1.3839 / 0.1 | adjacent · kRATE / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kRATE / neighbour · -0.4745 / 0.05 |
