# P199-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a sheet chatter only on louder strokes? Set BASE 220 Hz, PAPER three, GAP .5 and TAIL 1 s. Drive IN or pulse HIT. Listen at OUT. Compare .4 and .8 normalized crests. Only the higher crest excites the paper.

Choose Compact at 6 HP to save 3 HP. Run leads below the stroke. Hold GAP with the thumb and roll BASE or TAIL along the right column. Try Play for two independent hands. Put the right hand on GAP. Reach across to BASE above the fan of leads. Set TAIL separately before returning to the stroke. Keep for velocity-dependent paper noise.

## Try to reject the choice

With all leads hanging, sweep GAP to both ends while operating TAIL. Reject a snag, hidden legend or unintended change. Require a first rotation .12 rad at .8 and none at .4. Reject any gain in joint energy or repeated impulses while contact remains latched.

[Image assessment](../review.md#p199-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Run leads below the stroke. Hold GAP with the thumb and roll BASE or TAIL along the right column.

Try GAP with BASE, GAP with TAIL. Release the grip to read the marks. Closest simultaneous clearance in mm is kPAPER / sGAP · 0.4 / 0.1.

Patch left to right below the hands. HIT → IN → OUT. Drop leads vertically. Vertical leads cover 51.4% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Put the right hand on GAP. Reach across to BASE above the fan of leads. Set TAIL separately before returning to the stroke.

Try GAP with BASE, GAP with TAIL. Release the grip to read the marks. Closest simultaneous clearance in mm is kPAPER / sGAP · 3.4461 / 0.1.

Patch left to right below the hands. HIT → IN → OUT. Drop leads vertically. Vertical leads cover 31.1% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C40 signal trace](../../C40/P199-Core.md) · [All 175 fitted instances](../../C40/P199-Core.csv) · [BOM](../../C40/P199-Core-bom.md)

Parsed circuit digest `ba463c1cd8aecadd62114b843cb66d7526ac2da1092f06189fc322b2d2364548`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.2, 104 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 15.0, 108 | 22.66, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 20.9, 19 | 9.5, 20 |
| sGAP | partsGAP | GAP | Increase sheet clearance 0…1 | 6, 50 | 39.32, 53 |
| kPAPER | partkPAPER | PAPER | Tune sheet ratio 1.5…4 | 20.9, 49 | 22.32, 74 |
| kTAIL | partkTAIL | TAIL | Lengthen amplitude T60 from 0.1 to 3 s | 20.9, 78 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.1 / 0.05 | iHIT / neighbour · 0.2 / 0.05 |
| body | iHIT / iIN · 0.3 / 0.1 | iHIT / support · 0.35 / 0.05 |
| drape | kTAIL / oOUT · 15.290873 / 0.1 | iIN / kPAPER · 23.0017 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iIN IN · 5.8628 / 0.05 | sGAP GAP / kPAPER PAPER · 9.8876 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kPAPER / sGAP · 5.55 / 0.1 | kPAPER / sGAP · 8.5961 / 0.1 |
| plug | iHIT / iIN · 0.584895 / 0.1 | iHIT / iIN · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kPAPER / sGAP · 0.4 / 0.1 | kPAPER / sGAP · 3.4461 / 0.1 |
| screw | kBASE / M3-1 · 4.0 / 0.05 | iHIT / M3-2 · 9.5 / 0.05 |
| span | sGAP / kBASE · 56.409132 / 0 | sGAP / kBASE · 48.278797 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iIN · 4.0 / 13.68 | column · iHIT / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iIN · 4.0 / 13.68 | column · iHIT / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iIN · 4.0 / 13.68 | adjacent · kBASE / neighbour · -3.7595 / 0.05 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -2.7114 / 0.05 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBASE / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.5523 / 0.05 |
