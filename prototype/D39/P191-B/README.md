# P191-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can felt travel over a chord after drive stops? Set ROOT 220 Hz, RATE zero, WIDTH one and RING 3 s. Send a burst to IN then STEP while monitoring OUT. Select REV then send SKIP instead of STEP. Move backwards twice before dropping the felt. SKIP suppresses a simultaneous regular advance.

Choose Compact at 9 HP to save 1 HP. Step the felt only after choosing the occupied width. Start at ROOT, then pinch between WIDTH and DIR in the left finger column. Find DIR 9 mm below the centre of WIDTH. Try Play for two independent hands. Set ROOT at the top. Move WIDTH with the left hand, keeping the other hand on DIR, 12 mm above the centre of WIDTH. The low rail takes the leads outside both arcs. Keep for an intentionally uneven walk.

## Try to reject the choice

With all leads hanging, sweep WIDTH to both ends while operating DIR. Reject a snag, hidden legend or unintended change. Starting at zero require only index four to be damped. Reject an intermediate hit on five.

[Image assessment](../review.md#p191-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Step the felt only after choosing the occupied width. Start at ROOT, then pinch between WIDTH and DIR in the left finger column. Find DIR 9 mm below the centre of WIDTH.

Try WIDTH with ROOT, WIDTH with DIR. Release the grip to read the marks. Closest simultaneous clearance in mm is kROOT / sWIDTH · 0.504166 / 0.1.

Patch top to bottom at right. IN → STEP → SKIP → OUT. Drop leads vertically. Vertical leads cover 19.9% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Set ROOT at the top. Move WIDTH with the left hand, keeping the other hand on DIR, 12 mm above the centre of WIDTH. The low rail takes the leads outside both arcs.

Try WIDTH with ROOT, WIDTH with DIR. Release the grip to read the marks. Closest simultaneous clearance in mm is iSKIP / iSTEP · 3.366 / 0.1.

Patch left to right below the hands. IN → STEP → SKIP → OUT. Drop leads vertically. Vertical leads cover 36.9% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C39 signal trace](../../C39/P191-B.md) · [All 184 fitted instances](../../C39/P191-B.csv) · [BOM](../../C39/P191-B-bom.md)

Parsed circuit digest `43fc251428fe0d4325166915a7d1d0a4c59d3b0807a4592209744e43f3a0c972`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 19.0 | 5.2, 108 |
| iSTEP | tipSTEP | STEP | Advance felt by one position | 39.87, 49.0 | 18.567, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 9.3, 19 | 41.0, 20 |
| sWIDTH | partsWIDTH | WIDTH | Cover 1…3 adjacent bands | 24.05, 37 | 6.0, 64 |
| kRING | partkRING | RING | Lengthen amplitude T60 from 0.1 to 3 s | 9.3, 75 | 41.0, 82 |
| kRATE | partkRATE | RATE | Free advance 0…8 steps/s | 9.3, 103 | 41.0, 42 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 109.0 | 45.3, 108 |
| tDIR | swDIR.panel | DIR · FWD · REV | Choose forward or reverse | 9.3, 46 | 23.0, 52 |
| iSKIP | tipSKIP | SKIP | Advance two positions | 39.87, 79.0 | 31.933, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kRATE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iSTEP · 30.0 / 13.68 | — |
| drape | iIN / sWIDTH · 8.32 / 0.1 | kRING / oOUT · 15.353178 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tDIR FWD / tDIR DIR · 0.71475 / 0.05 | tDIR FWD / tDIR DIR · 0.71475 / 0.05 |
| legend | tDIR FWD / tDIR · 0.10485 / 0.05 | tDIR FWD / tDIR · 0.10485 / 0.05 |
| motion | kROOT / sWIDTH · 5.654166 / 0.1 | kRATE / kROOT · 10.0 / 0.1 |
| plug | iSTEP / sWIDTH · 7.47 / 0.1 | iSKIP / iSTEP · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kROOT / sWIDTH · 0.504166 / 0.1 | iSKIP / iSTEP · 3.366 / 0.1 |
| screw | iIN / M3-1 · 8.0 / 0.05 | kROOT / M3-1 · 5.0 / 0.05 |
| span | sWIDTH / kROOT · 68.625215 / 0 | sWIDTH / kROOT · 36.184577 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sWIDTH · -8.92513 / 0.1 | column · iIN / iSKIP · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sWIDTH · -7.433637 / 0.1 | column · iIN / iSTEP · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sWIDTH · -5.911242 / 0.1 | column · iIN / iSTEP · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sWIDTH · -4.356221 / 0.1 | column · iIN / iSTEP · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kROOT / sWIDTH · -2.730904 / 0.1 | column · iIN / iSTEP · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sWIDTH · -1.09871 / 0.1 | adjacent · kRATE / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kRATE / neighbour · -0.4745 / 0.05 |
