# P180-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a flare shorten a ring by radiating it? Set LEN 220 Hz, WALL 1 s, FLARE .1 and pulse HIT. Follow OUT at the bell. Open FLARE to .9 after striking. The next bell emission rises relative to the returning wave.

Choose Compact at 6 HP to save 3 HP. Run leads below the stroke. Hold FLARE with the thumb and roll LEN or WALL along the right column. Try Play for two independent hands. Put the right hand on FLARE. Reach across to LEN above the fan of leads. Set WALL separately before returning to the stroke. Keep for shortening a sustained brass response.

## Try to reject the choice

With all leads hanging, sweep FLARE to both ends while operating WALL. Reject a snag, hidden legend or unintended change. Reject complementary power sum outside 1±.00001 before loss or any pitch step from flare alone.

[Image assessment](../review.md#p180-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Run leads below the stroke. Hold FLARE with the thumb and roll LEN or WALL along the right column.

Try FLARE with LEN, FLARE with WALL. Release the grip to read the marks. Closest simultaneous clearance in mm is kWALL / sFLARE · 0.4 / 0.1.

Patch left to right below the hands. IN → HIT → OUT. Drop leads vertically. Vertical leads cover 50.2% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Put the right hand on FLARE. Reach across to LEN above the fan of leads. Set WALL separately before returning to the stroke.

Try FLARE with LEN, FLARE with WALL. Release the grip to read the marks. Closest simultaneous clearance in mm is kWALL / sFLARE · 3.4461 / 0.1.

Patch left to right below the hands. IN → HIT → OUT. Drop leads vertically. Vertical leads cover 30.5% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C36 signal trace](../../C36/P180-Core.md) · [All 170 fitted instances](../../C36/P180-Core.csv) · [BOM](../../C36/P180-Core-bom.md)

Parsed circuit digest `b51aa0fd64860a07b53ee90eff18b6ab18d1548cd98797d93c99319a1fada61b`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.2, 104 | 5.2, 108 |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 15.0, 108 | 22.66, 108 |
| kLEN | partkLEN | LEN | Shorten horn from 110 to 550 Hz | 20.9, 19 | 9.5, 20 |
| sFLARE | partsFLARE | FLARE | Raise radiated power fraction 0.1…0.9 | 6, 50 | 39.32, 53 |
| kWALL | partkWALL | WALL | Shorten amplitude T60 from 3 to 0.1 s | 20.9, 49 | 22.32, 74 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLEN / neighbour · 0.1 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iHIT / iIN · 0.3 / 0.1 | iIN / support · 0.35 / 0.05 |
| drape | iIN / sFLARE · 31.258257 / 0.1 | iHIT / kWALL · 23.0017 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iHIT HIT · 4.9088 / 0.05 | sFLARE FLARE / kWALL WALL · 9.2408 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kWALL / sFLARE · 5.55 / 0.1 | kWALL / sFLARE · 8.5961 / 0.1 |
| plug | iHIT / iIN · 0.584895 / 0.1 | iHIT / iIN · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kWALL / sFLARE · 0.4 / 0.1 | kWALL / sFLARE · 3.4461 / 0.1 |
| screw | kLEN / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sFLARE / kLEN · 56.409132 / 0 | sFLARE / kLEN · 48.278797 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iIN · 4.0 / 13.68 | column · iHIT / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iIN · 4.0 / 13.68 | column · iHIT / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iHIT / iIN · 4.0 / 13.68 | adjacent · kLEN / neighbour · -3.7595 / 0.05 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kLEN / neighbour · -2.7114 / 0.05 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kLEN / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kLEN / neighbour · -0.5523 / 0.05 |
