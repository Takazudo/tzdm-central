# P189-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the lower head arrive after the impact and with opposite sign? Set NOTE 220 Hz, SHELL 4 ms, TAIL 1 s and DEPTH zero. Strike HIT and monitor OUT. Set VENT .5 and pulse PALM 2 ms after a hit. Halve the feed before transit. Palm clears the top and vetoes new injection. Preserve the wave already travelling.

Choose Compact at 9 HP to save 1 HP. Compare underside arrival against head depth. Start at NOTE, then pinch between DEPTH and VENT in the right finger column. Find VENT 2 mm below the centre of DEPTH. Try Play for two independent hands. Set NOTE at the top. Move DEPTH with the right hand, keeping the other hand on VENT, 15 mm above the centre of DEPTH. The low rail takes the leads outside both arcs. Keep for separating a queued arrival from the struck skin.

## Try to reject the choice

With all leads hanging, sweep DEPTH to both ends while operating VENT. Reject a snag, hidden legend or unintended change. Require an arrival of −.3r^L at 4 ms with the top silent. Reject a second wave while muted.

[Image assessment](../review.md#p189-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Compare underside arrival against head depth. Start at NOTE, then pinch between DEPTH and VENT in the right finger column. Find VENT 2 mm below the centre of DEPTH.

Try DEPTH with NOTE, DEPTH with VENT. Release the grip to read the marks. Closest simultaneous clearance in mm is kVENT / sDEPTH · 0.25 / 0.1.

Patch top to bottom at left. HIT → IN → PALM → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Set NOTE at the top. Move DEPTH with the right hand, keeping the other hand on VENT, 15 mm above the centre of DEPTH. The low rail takes the leads outside both arcs.

Try DEPTH with NOTE, DEPTH with VENT. Release the grip to read the marks. Closest simultaneous clearance in mm is kVENT / sDEPTH · 2.5 / 0.1.

Patch left to right below the hands. HIT → IN → PALM → OUT. Drop leads vertically. Vertical leads cover 38.6% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C38 signal trace](../../C38/P189-B.md) · [All 186 fitted instances](../../C38/P189-B.csv) · [BOM](../../C38/P189-B-bom.md)

Parsed circuit digest `e35474f8d27bc80de0b2b998c52bf39c03600b76fd8686a445dfae30341ea9fb`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.45, 19.0 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 49.0 | 18.567, 108 |
| kNOTE | partkNOTE | NOTE | Tune unloaded fundamental 110…550 Hz | 36.02, 19 | 9.5, 20 |
| sDEPTH | partsDEPTH | DEPTH | Move between heads 0…1 | 21.27, 59 | 44.5, 51 |
| kSHELL | partkSHELL | SHELL | Lengthen shell transit 1…6 ms | 36.02, 40 | 9.5, 53 |
| kTAIL | partkTAIL | TAIL | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 103 | 27.5, 70 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| iPALM | tipPALM | PALM | Stop batter and block new feed | 5.45, 79.0 | 31.933, 108 |
| kVENT | partkVENT | VENT | Reduce transmission 0…100 percent | 36.02, 61 | 27.5, 36 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kNOTE / neighbour · 0.3 / 0.05 | iHIT / neighbour · 0.2 / 0.05 |
| body | iHIT / support · 0.6 / 0.05 | iHIT / support · 0.35 / 0.05 |
| column | iHIT / iIN · 30.0 / 13.68 | — |
| drape | iHIT / sDEPTH · 8.32 / 0.1 | iPALM / kTAIL · 27.257698 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sDEPTH DEPTH / iPALM PALM · 5.87 / 0.05 | oOUT OUT / iPALM PALM · 7.0982 / 0.05 |
| legend | iHIT HIT / iHIT · 0.71 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kVENT / sDEPTH · 5.4 / 0.1 | kVENT / sDEPTH · 7.65 / 0.1 |
| plug | iIN / sDEPTH · 7.47 / 0.1 | iIN / iPALM · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kVENT / sDEPTH · 0.25 / 0.1 | kVENT / sDEPTH · 2.5 / 0.1 |
| screw | kNOTE / M3-1 · 4.0 / 0.05 | iHIT / M3-2 · 9.5 / 0.05 |
| span | sDEPTH / kNOTE · 47.814993 / 0 | sDEPTH / kNOTE · 46.999461 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kVENT / sDEPTH · -9.6506 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kVENT / sDEPTH · -7.9907 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kVENT / sDEPTH · -6.3634 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kVENT / sDEPTH · -4.7361 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kVENT / sDEPTH · -3.0567 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kVENT / sDEPTH · -1.3839 / 0.1 | adjacent · kNOTE / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kNOTE / neighbour · -0.4745 / 0.05 |
