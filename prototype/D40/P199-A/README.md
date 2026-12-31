# P199-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a sheet chatter only on louder strokes? Set BASE 220 Hz, PAPER three, GAP .5 and TAIL 1 s. Drive IN or pulse HIT. Listen at OUT. Patch GAPCV −3 V at the .4 crest and take FLAP. Clip shifted gap to .2. Read the sheet separately before mixing.

Choose Compact at 9 HP to save 2 HP. Check the tap threshold against the moving sheet. Start at BASE, then pinch between GAP and PAPER in the left finger column. Find PAPER 18 mm above the centre of GAP. Try Play for two independent hands. Set BASE at the top. Move GAP with the left hand, keeping the other hand on PAPER, 15 mm above the centre of GAP. The low rail takes the leads outside both arcs. Prefer for monitoring first contact under quiet drive.

## Try to reject the choice

With all leads hanging, sweep GAP to both ends while operating PAPER. Reject a snag, hidden legend or unintended change. Require .08 rad cumulative transfer for a calibrated .4 crest at 220 Hz within .0001 rad at 96 kHz and an isolated 660 Hz free sheet response. Reject feedthrough at a gap of one.

[Image assessment](../review.md#p199-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Check the tap threshold against the moving sheet. Start at BASE, then pinch between GAP and PAPER in the left finger column. Find PAPER 18 mm above the centre of GAP.

Try GAP with BASE, GAP with PAPER. Release the grip to read the marks. Closest simultaneous clearance in mm is kPAPER / sGAP · 0.504166 / 0.1.

Patch top to bottom at right. HIT → IN → GAPCV → OUT → FLAP. Drop leads vertically. Vertical leads cover 22.5% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set BASE at the top. Move GAP with the left hand, keeping the other hand on PAPER, 15 mm above the centre of GAP. The low rail takes the leads outside both arcs.

Try GAP with BASE, GAP with PAPER. Release the grip to read the marks. Closest simultaneous clearance in mm is iGAPCV / iIN · 1.27 / 0.1.

Patch left to right below the hands. HIT → IN → GAPCV → OUT → FLAP. Drop leads vertically. Vertical leads cover 42.6% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C40 signal trace](../../C40/P199-A.md) · [All 194 fitted instances](../../C40/P199-A.csv) · [BOM](../../C40/P199-A-bom.md)

Parsed circuit digest `2fcb9f06488fd2381ec003779671bcc2ecdb6eb86f28536443971ae26186ebd8`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 39.87, 19.0 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 41.5 | 16.47, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 9.3, 19 | 45.98, 20 |
| sGAP | partsGAP | GAP | Increase sheet clearance 0…1 | 24.05, 59 | 6.0, 51 |
| kPAPER | partkPAPER | PAPER | Tune sheet ratio 1.5…4 | 9.3, 41 | 23.0, 36 |
| kTAIL | partkTAIL | TAIL | Lengthen amplitude T60 from 0.1 to 3 s | 9.3, 103 | 45.98, 53 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 86.5 | 39.01, 108 |
| iGAPCV | tipGAPCV | GAPCV | Offset gap by ±0.5 | 39.87, 64.0 | 27.74, 108 |
| oFLAP | partoFLAP | FLAP | Sheet displacement alone | 39.87, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iHIT / neighbour · 0.2 / 0.05 |
| body | iGAPCV / support · 0.6 / 0.05 | iHIT / support · 0.35 / 0.05 |
| column | iGAPCV / iIN · 22.5 / 13.68 | — |
| drape | iGAPCV / sGAP · 8.32 / 0.1 | iHIT / sGAP · 34.257664 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sGAP GAP / oOUT OUT · 4.5972 / 0.05 | oOUT OUT / iGAPCV GAPCV · 3.8 / 0.05 |
| legend | iHIT HIT / iHIT · 0.71 / 0.05 | iGAPCV GAPCV / iGAPCV · 0.6044 / 0.05 |
| motion | kPAPER / sGAP · 5.654166 / 0.1 | kPAPER / sGAP · 7.65 / 0.1 |
| plug | iGAPCV / sGAP · 7.47 / 0.1 | iGAPCV / iIN · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kPAPER / sGAP · 0.504166 / 0.1 | iGAPCV / iIN · 1.27 / 0.1 |
| screw | iHIT / M3-1 · 8.0 / 0.05 | kBASE / M3-1 · 5.0 / 0.05 |
| span | sGAP / kBASE · 47.814993 / 0 | sGAP / kBASE · 43.865207 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kPAPER / sGAP · -8.92513 / 0.1 | column · iGAPCV / iHIT · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kPAPER / sGAP · -7.433637 / 0.1 | column · iGAPCV / iHIT · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kPAPER / sGAP · -5.911242 / 0.1 | column · iGAPCV / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kPAPER / sGAP · -4.356221 / 0.1 | column · iGAPCV / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kPAPER / sGAP · -2.730904 / 0.1 | column · iGAPCV / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kPAPER / sGAP · -1.09871 / 0.1 | column · iGAPCV / iIN · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iGAPCV / iIN · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.3527 / 0.05 |
