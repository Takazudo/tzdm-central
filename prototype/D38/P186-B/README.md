# P186-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a stereo image circulate after one strike? Set NOTE 220 Hz, WALK one turn/s, ROUND zero and TAIL 3 s. Trigger HIT and compare L and R. Select REV and pulse HOME halfway around. Set θ zero before evaluating the pickups. Reverse only the phase advance on later samples.

Choose Compact at 9 HP to save 2 HP. Follow the moving pair through a complete lap. Start at NOTE, then pinch between WALK and DIR in the right finger column. Find DIR 24 mm below the centre of WALK. Try Play for two independent hands. Set NOTE at the top. Move WALK with the right hand, keeping the other hand on DIR, 11 mm below the centre of WALK. The low rail takes the leads outside both arcs. Prefer to cue a fixed location during a reverse sweep.

## Try to reject the choice

With all leads hanging, sweep WALK to both ends while operating DIR. Reject a snag, hidden legend or unintended change. Require immediate home alignment then decreasing phase. Reject any restart of the underlying decay.

[Image assessment](../review.md#p186-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Follow the moving pair through a complete lap. Start at NOTE, then pinch between WALK and DIR in the right finger column. Find DIR 24 mm below the centre of WALK.

Try WALK with NOTE, WALK with DIR. Release the grip to read the marks. Closest simultaneous clearance in mm is kNOTE / sWALK · 0.504166 / 0.1.

Patch top to bottom at left. HIT → IN → HOME → L → R. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set NOTE at the top. Move WALK with the right hand, keeping the other hand on DIR, 11 mm below the centre of WALK. The low rail takes the leads outside both arcs.

Try WALK with NOTE, WALK with DIR. Release the grip to read the marks. Closest simultaneous clearance in mm is iHIT / iIN · 1.27 / 0.1.

Patch left to right below the hands. HIT → IN → HOME → L → R. Drop leads vertically. Vertical leads cover 39.9% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C38 signal trace](../../C38/P186-B.md) · [All 193 fitted instances](../../C38/P186-B.csv) · [BOM](../../C38/P186-B-bom.md)

Parsed circuit digest `27f3b9c8f5b25ed9ddb5eabb24850f92ab9ec4329aadc20385ffc4f3b15f00f4`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.45, 19.0 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 41.5 | 16.47, 108 |
| kNOTE | partkNOTE | NOTE | Tune unloaded fundamental 110…550 Hz | 36.02, 19 | 9.5, 20 |
| sWALK | partsWALK | WALK | Set travel rate 0…2 turns/s | 21.27, 37 | 49.48, 64 |
| kROUND | partkROUND | ROUND | Add second circumferential mode from 0…50 percent | 36.02, 82 | 9.5, 45 |
| kTAIL | partkTAIL | TAIL | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 103 | 32.48, 34 |
| oL | partoL | L | Left pickup | 5.45, 86.5 | 39.01, 108 |
| oR | partoR | R | Right pickup | 5.45, 109.0 | 50.28, 108 |
| iHOME | tipHOME | HOME | Reset pickup azimuth | 5.45, 64.0 | 27.74, 108 |
| tDIR | swDIR.panel | DIR · FWD · REV | Choose clockwise or reverse | 36.02, 61 | 32.48, 75 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kNOTE / neighbour · 0.3 / 0.05 | iHIT / neighbour · 0.2 / 0.05 |
| body | iHIT / support · 0.6 / 0.05 | iHIT / support · 0.35 / 0.05 |
| column | iHIT / iIN · 22.5 / 13.68 | — |
| drape | iHIT / sWALK · 8.32 / 0.1 | oR / sWALK · 21.261128 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tDIR FWD / tDIR DIR · 0.71475 / 0.05 | tDIR FWD / tDIR DIR · 0.71475 / 0.05 |
| legend | tDIR FWD / tDIR · 0.10485 / 0.05 | tDIR FWD / tDIR · 0.10485 / 0.05 |
| motion | kNOTE / sWALK · 5.654166 / 0.1 | sWALK / tDIR · 12.25 / 0.1 |
| plug | iIN / sWALK · 7.47 / 0.1 | iHIT / iIN · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kNOTE / sWALK · 0.504166 / 0.1 | iHIT / iIN · 1.27 / 0.1 |
| screw | kNOTE / M3-1 · 4.0 / 0.05 | iHIT / M3-2 · 9.5 / 0.05 |
| span | sWALK / tDIR · 60.060429 / 0 | sWALK / kNOTE · 33.52299 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kNOTE / sWALK · -8.92513 / 0.1 | column · iHIT / iHOME · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kNOTE / sWALK · -7.433637 / 0.1 | column · iHIT / iHOME · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kNOTE / sWALK · -5.911242 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kNOTE / sWALK · -4.356221 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kNOTE / sWALK · -2.730904 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kNOTE / sWALK · -1.09871 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iHIT / iIN · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kNOTE / neighbour · -0.3527 / 0.05 |
