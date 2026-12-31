# P189-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the lower head arrive after the impact and with opposite sign? Set NOTE 220 Hz, SHELL 4 ms, TAIL 1 s and DEPTH zero. Strike HIT and monitor OUT. Sweep DEPTH from zero to one. Only the underside includes the delayed inverted injection.

Choose Compact at 6 HP to save 3 HP. Run leads below the stroke. Hold DEPTH with the thumb and roll NOTE or TAIL along the right column. Try Play for two independent hands. Put the right hand on DEPTH. Reach across to NOTE above the fan of leads. Set TAIL separately before returning to the stroke. Keep for a delayed underside attack.

## Try to reject the choice

With all leads hanging, sweep DEPTH to both ends while operating TAIL. Reject a snag, hidden legend or unintended change. At 48 kHz require first back excitation at sample 192 with negative sign and none earlier.

[Image assessment](../review.md#p189-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Run leads below the stroke. Hold DEPTH with the thumb and roll NOTE or TAIL along the right column.

Try DEPTH with NOTE, DEPTH with TAIL. Release the grip to read the marks. Closest simultaneous clearance in mm is kSHELL / sDEPTH · 0.4 / 0.1.

Patch left to right below the hands. HIT → IN → OUT. Drop leads vertically. Vertical leads cover 50.3% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Put the right hand on DEPTH. Reach across to NOTE above the fan of leads. Set TAIL separately before returning to the stroke.

Try DEPTH with NOTE, DEPTH with TAIL. Release the grip to read the marks. Closest simultaneous clearance in mm is kSHELL / sDEPTH · 3.4461 / 0.1.

Patch left to right below the hands. HIT → IN → OUT. Drop leads vertically. Vertical leads cover 30.8% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C38 signal trace](../../C38/P189-Core.md) · [All 175 fitted instances](../../C38/P189-Core.csv) · [BOM](../../C38/P189-Core-bom.md)

Parsed circuit digest `ebd5256968ddc27efd192f167c5d2973df3f905420aa8c34ac6e1342ebaf4e87`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.2, 104 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 15.0, 108 | 22.66, 108 |
| kNOTE | partkNOTE | NOTE | Tune unloaded fundamental 110…550 Hz | 20.9, 19 | 9.5, 20 |
| sDEPTH | partsDEPTH | DEPTH | Move between heads 0…1 | 6, 50 | 39.32, 53 |
| kSHELL | partkSHELL | SHELL | Lengthen shell transit 1…6 ms | 20.9, 49 | 22.32, 74 |
| kTAIL | partkTAIL | TAIL | Lengthen amplitude T60 from 0.1 to 3 s | 20.9, 78 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kNOTE / neighbour · 0.1 / 0.05 | iHIT / neighbour · 0.2 / 0.05 |
| body | iHIT / iIN · 0.3 / 0.1 | iHIT / support · 0.35 / 0.05 |
| drape | kTAIL / oOUT · 15.290873 / 0.1 | iIN / kSHELL · 23.0017 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iIN IN · 5.8628 / 0.05 | sDEPTH DEPTH / kSHELL SHELL · 8.576 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kSHELL / sDEPTH · 5.55 / 0.1 | kSHELL / sDEPTH · 8.5961 / 0.1 |
| plug | iHIT / iIN · 0.584895 / 0.1 | iHIT / iIN · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSHELL / sDEPTH · 0.4 / 0.1 | kSHELL / sDEPTH · 3.4461 / 0.1 |
| screw | kNOTE / M3-1 · 4.0 / 0.05 | iHIT / M3-2 · 9.5 / 0.05 |
| span | sDEPTH / kNOTE · 56.409132 / 0 | sDEPTH / kNOTE · 48.278797 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iIN · 4.0 / 13.68 | column · iHIT / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iIN · 4.0 / 13.68 | column · iHIT / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iIN · 4.0 / 13.68 | adjacent · kNOTE / neighbour · -3.7595 / 0.05 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kNOTE / neighbour · -2.7114 / 0.05 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kNOTE / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kNOTE / neighbour · -0.5523 / 0.05 |
