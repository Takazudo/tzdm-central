# P199-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a sheet chatter only on louder strokes? Set BASE 220 Hz, PAPER three, GAP .5 and TAIL 1 s. Drive IN or pulse HIT. Listen at OUT. Set FLEX .6 and clamp over a .8 peak. Release without a fresh crossing. Clamp zeros paper and blocks rotation. Track contact even while pinned and require separation before another tap.

Choose Compact at 9 HP to save 1 HP. Run leads down the left seam. Hold GAP with the thumb and roll BASE or FLEX along the right column. Try Play for two independent hands. Put the right hand on GAP. Reach across to BASE above the fan of leads. Set FLEX separately before returning to the stroke. Keep for silently discarding a selected accent.

## Try to reject the choice

With all leads hanging, sweep GAP to both ends while operating FLEX. Reject a snag, hidden legend or unintended change. Reject a catch-up tap on release. Next fresh .8 crossing must rotate by .18 rad.

[Image assessment](../review.md#p199-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold GAP with the thumb and roll BASE or FLEX along the right column.

Try GAP with BASE, GAP with FLEX. Release the grip to read the marks. Closest simultaneous clearance in mm is kPAPER / sGAP · 0.25 / 0.1.

Patch top to bottom at left. HIT → IN → CLAMP → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put the right hand on GAP. Reach across to BASE above the fan of leads. Set FLEX separately before returning to the stroke.

Try GAP with BASE, GAP with FLEX. Release the grip to read the marks. Closest simultaneous clearance in mm is kFLEX / sGAP · 2.90869 / 0.1.

Patch left to right below the hands. HIT → IN → CLAMP → OUT. Drop leads vertically. Vertical leads cover 38.1% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C40 signal trace](../../C40/P199-B.md) · [All 186 fitted instances](../../C40/P199-B.csv) · [BOM](../../C40/P199-B-bom.md)

Parsed circuit digest `3387cda2d3d4c9803f580fd5e1df6ac392a3e9df09ae6c9bda2ef284cc06e58f`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.45, 19.0 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 49.0 | 18.567, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sGAP | partsGAP | GAP | Increase sheet clearance 0…1 | 21.27, 57 | 44.5, 53 |
| kPAPER | partkPAPER | PAPER | Tune sheet ratio 1.5…4 | 36.02, 47.0 | 27.5, 74 |
| kTAIL | partkTAIL | TAIL | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 75.0 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| iCLAMP | tipCLAMP | CLAMP | Pin sheet and inhibit taps | 5.45, 79.0 | 31.933, 108 |
| kFLEX | partkFLEX | FLEX | Set exchange angle coefficient 0.1…0.6 | 36.02, 103.0 | 27.5, 34 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iHIT / neighbour · 0.2 / 0.05 |
| body | iCLAMP / support · 0.6 / 0.05 | iHIT / support · 0.35 / 0.05 |
| column | iCLAMP / iIN · 30.0 / 13.68 | — |
| drape | iHIT / sGAP · 8.32 / 0.1 | iCLAMP / kPAPER · 23.287775 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sGAP GAP / iCLAMP CLAMP · 3.726 / 0.05 | oOUT OUT / iCLAMP CLAMP · 6.137 / 0.05 |
| legend | iHIT HIT / iHIT · 0.71 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kPAPER / sGAP · 5.4 / 0.1 | kFLEX / sGAP · 8.05869 / 0.1 |
| plug | iIN / sGAP · 7.47 / 0.1 | iCLAMP / iIN · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kPAPER / sGAP · 0.25 / 0.1 | kFLEX / sGAP · 2.90869 / 0.1 |
| screw | kBASE / M3-1 · 4.0 / 0.05 | iHIT / M3-2 · 9.5 / 0.05 |
| span | sGAP / kFLEX · 41.999008 / 0 | sGAP / kBASE · 45.392429 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kPAPER / sGAP · -9.6506 / 0.1 | column · iCLAMP / iHIT · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kPAPER / sGAP · -7.9907 / 0.1 | column · iCLAMP / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kPAPER / sGAP · -6.3634 / 0.1 | column · iCLAMP / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kPAPER / sGAP · -4.7361 / 0.1 | column · iCLAMP / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kPAPER / sGAP · -3.0567 / 0.1 | column · iCLAMP / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kPAPER / sGAP · -1.3839 / 0.1 | adjacent · kBASE / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBASE / neighbour · -0.4745 / 0.05 |
