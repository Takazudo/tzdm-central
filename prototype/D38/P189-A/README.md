# P189-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the lower head arrive after the impact and with opposite sign? Set NOTE 220 Hz, SHELL 4 ms, TAIL 1 s and DEPTH zero. Strike HIT and monitor OUT. Set DEPTH .5 and apply +5 V DEP. Compare BACK with OUT. Read back pressure before the depth mix. Clip the displaced observer to the bottom.

Choose Compact at 8 HP to save 3 HP. Run leads down the left seam. Hold DEPTH with the thumb and roll NOTE or TAIL along the right column. Try Play for two independent hands. Put the right hand on DEPTH. Reach across to NOTE above the fan of leads. Set TAIL separately before returning to the stroke. Prefer for checking propagation while moving the listener.

## Try to reject the choice

With all leads hanging, sweep DEPTH to both ends while operating TAIL. Reject a snag, hidden legend or unintended change. At full depth reject any pre-DAC difference above 10⁻⁶ or a DEP-dependent change in BACK.

[Image assessment](../review.md#p189-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run leads down the left seam. Hold DEPTH with the thumb and roll NOTE or TAIL along the right column.

Try DEPTH with NOTE, DEPTH with TAIL. Release the grip to read the marks. Closest simultaneous clearance in mm is kSHELL / sDEPTH · 0.25 / 0.1.

Patch top to bottom at left. HIT → IN → DEP → OUT → BACK. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put the right hand on DEPTH. Reach across to NOTE above the fan of leads. Set TAIL separately before returning to the stroke.

Try DEPTH with NOTE, DEPTH with TAIL. Release the grip to read the marks. Closest simultaneous clearance in mm is iDEP / iIN · 1.27 / 0.1.

Patch left to right below the hands. HIT → IN → DEP → OUT → BACK. Drop leads vertically. Vertical leads cover 43.8% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C38 signal trace](../../C38/P189-A.md) · [All 194 fitted instances](../../C38/P189-A.csv) · [BOM](../../C38/P189-A-bom.md)

Parsed circuit digest `54d7c587b6bb15869a3f54a3f1223a63bb6963be62b0d9014f8dc22c69e19115`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.45, 19.0 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 41.5 | 16.47, 108 |
| kNOTE | partkNOTE | NOTE | Tune unloaded fundamental 110…550 Hz | 31.0, 19.0 | 9.5, 20 |
| sDEPTH | partsDEPTH | DEPTH | Move between heads 0…1 | 16.25, 57 | 49.48, 53 |
| kSHELL | partkSHELL | SHELL | Lengthen shell transit 1…6 ms | 31.0, 61.0 | 32.48, 74 |
| kTAIL | partkTAIL | TAIL | Lengthen amplitude T60 from 0.1 to 3 s | 31.0, 103.0 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 86.5 | 39.01, 108 |
| iDEP | tipDEP | DEP | Offset depth by ±0.5 | 5.45, 64.0 | 27.74, 108 |
| oBACK | partoBACK | BACK | Inverted back pressure | 5.45, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kNOTE / neighbour · 0.3 / 0.05 | iHIT / neighbour · 0.2 / 0.05 |
| body | iDEP / support · 0.6 / 0.05 | iHIT / support · 0.35 / 0.05 |
| column | iDEP / iIN · 22.5 / 13.68 | — |
| drape | iDEP / sDEPTH · 3.3 / 0.1 | iDEP / kSHELL · 23.328816 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sDEPTH DEPTH / oOUT OUT · 0.2316 / 0.05 | oOUT OUT / oBACK BACK · 4.9964 / 0.05 |
| legend | iHIT HIT / iHIT · 0.71 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kSHELL / sDEPTH · 5.4 / 0.1 | kSHELL / sDEPTH · 8.5961 / 0.1 |
| plug | iDEP / sDEPTH · 2.45 / 0.1 | iDEP / iIN · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSHELL / sDEPTH · 0.25 / 0.1 | iDEP / iIN · 1.27 / 0.1 |
| screw | kNOTE / M3-1 · 4.0 / 0.05 | iHIT / M3-2 · 9.5 / 0.05 |
| span | sDEPTH / kTAIL · 41.999008 / 0 | sDEPTH / kNOTE · 42.338505 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSHELL / sDEPTH · -9.0466 / 0.1 | column · iDEP / iHIT · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSHELL / sDEPTH · -7.1799 / 0.1 | column · iDEP / iHIT · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSHELL / sDEPTH · -5.3498 / 0.1 | column · iDEP / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSHELL / sDEPTH · -3.5199 / 0.1 | column · iDEP / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSHELL / sDEPTH · -1.6312 / 0.1 | column · iDEP / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iDEP / iIN · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iDEP / iIN · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kNOTE / neighbour · -0.3527 / 0.05 |
