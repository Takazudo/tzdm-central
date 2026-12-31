# P199-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a sheet chatter only on louder strokes? Set BASE 220 Hz, PAPER three, GAP .5 and TAIL 1 s. Drive IN or pulse HIT. Listen at OUT. Patch GAPCV −3 V at the .4 crest and take FLAP. Clip shifted gap to .2. Read the sheet separately before mixing.

Choose Compact at 9 HP to save 2 HP. Run leads down the left seam. Hold GAP with the thumb and roll BASE or TAIL along the right column. Try Play for two independent hands. Put the right hand on GAP. Reach across to BASE above the fan of leads. Set TAIL separately before returning to the stroke. Prefer for monitoring first contact under quiet drive.

## Try to reject the choice

With all leads hanging, sweep GAP to both ends while operating TAIL. Reject a snag, hidden legend or unintended change. Require .08 rad transfer and isolated 660 Hz response. Reject feedthrough at a gap of one.

[Image assessment](../review.md#p199-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold GAP with the thumb and roll BASE or TAIL along the right column.

Try GAP with BASE, GAP with TAIL. Release the grip to read the marks. Closest simultaneous clearance in mm is kPAPER / sGAP · 0.25 / 0.1.

Patch top to bottom at left. HIT → IN → GAPCV → OUT → FLAP. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put the right hand on GAP. Reach across to BASE above the fan of leads. Set TAIL separately before returning to the stroke.

Try GAP with BASE, GAP with TAIL. Release the grip to read the marks. Closest simultaneous clearance in mm is iGAPCV / iIN · 1.27 / 0.1.

Patch left to right below the hands. HIT → IN → GAPCV → OUT → FLAP. Drop leads vertically. Vertical leads cover 42.6% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C40 signal trace](../../C40/P199-A.md) · [All 194 fitted instances](../../C40/P199-A.csv) · [BOM](../../C40/P199-A-bom.md)

Parsed circuit digest `98a1094b3ecbe611f803d48d4b1e76ce158256384ea2a15a9c1287d50a8669c1`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.45, 19.0 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 41.5 | 16.47, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sGAP | partsGAP | GAP | Increase sheet clearance 0…1 | 21.27, 57 | 49.48, 53 |
| kPAPER | partkPAPER | PAPER | Tune sheet ratio 1.5…4 | 36.02, 61.0 | 32.48, 74 |
| kTAIL | partkTAIL | TAIL | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 103.0 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 86.5 | 39.01, 108 |
| iGAPCV | tipGAPCV | GAPCV | Offset gap by ±0.5 | 5.45, 64.0 | 27.74, 108 |
| oFLAP | partoFLAP | FLAP | Sheet displacement alone | 5.45, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iHIT / neighbour · 0.2 / 0.05 |
| body | iGAPCV / support · 0.6 / 0.05 | iHIT / support · 0.35 / 0.05 |
| column | iGAPCV / iIN · 22.5 / 13.68 | — |
| drape | iGAPCV / sGAP · 8.32 / 0.1 | iGAPCV / kPAPER · 23.328816 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sGAP GAP / oOUT OUT · 4.5228 / 0.05 | oOUT OUT / iGAPCV GAPCV · 3.8 / 0.05 |
| legend | iHIT HIT / iHIT · 0.71 / 0.05 | iGAPCV GAPCV / iGAPCV · 0.6044 / 0.05 |
| motion | kPAPER / sGAP · 5.4 / 0.1 | kPAPER / sGAP · 8.5961 / 0.1 |
| plug | iGAPCV / sGAP · 7.47 / 0.1 | iGAPCV / iIN · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kPAPER / sGAP · 0.25 / 0.1 | iGAPCV / iIN · 1.27 / 0.1 |
| screw | kBASE / M3-1 · 4.0 / 0.05 | iHIT / M3-2 · 9.5 / 0.05 |
| span | sGAP / kTAIL · 41.999008 / 0 | sGAP / kBASE · 42.338505 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kPAPER / sGAP · -9.6506 / 0.1 | column · iGAPCV / iHIT · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kPAPER / sGAP · -7.9907 / 0.1 | column · iGAPCV / iHIT · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kPAPER / sGAP · -6.3634 / 0.1 | column · iGAPCV / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kPAPER / sGAP · -4.7361 / 0.1 | column · iGAPCV / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kPAPER / sGAP · -3.0567 / 0.1 | column · iGAPCV / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kPAPER / sGAP · -1.3839 / 0.1 | column · iGAPCV / iIN · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iGAPCV / iIN · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.3527 / 0.05 |
