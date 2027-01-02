# P186-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a stereo image circulate after one strike? Set NOTE 220 Hz, WALK one turn/s, ROUND zero and TAIL 3 s. Trigger HIT and compare L and R. Add RATE +5 V and listen to LAP. Clip the speed after summation. Detect completed turns on the unwrapped accumulator and trigger the GP12 2 ms pulse through a 4.7 µs pole and separate buffer.

Choose Compact at 9 HP to save 4 HP. Follow the moving pair through a complete lap. Start at NOTE, then pinch between WALK and ROUND in the right finger column. Find ROUND level with the centre of WALK. Try Play for two independent hands. Set NOTE at the top. Move WALK with the right hand, keeping the other hand on ROUND, 37 mm below the centre of WALK. The low rail takes the leads outside both arcs. Keep for marking the moving listening point.

## Try to reject the choice

With all leads hanging, sweep WALK to both ends while operating ROUND. Reject a snag, hidden legend or unintended change. Require two pulses in (0,1] s and none at zero speed. Reject a duplicate wrap at a block boundary.

[Image assessment](../review.md#p186-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Follow the moving pair through a complete lap. Start at NOTE, then pinch between WALK and ROUND in the right finger column. Find ROUND level with the centre of WALK.

Try WALK with NOTE, WALK with ROUND. Release the grip to read the marks. Closest simultaneous clearance in mm is kROUND / sWALK · 0.25 / 0.1.

Patch top to bottom at left. HIT → IN → RATE → L → R → LAP. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Set NOTE at the top. Move WALK with the right hand, keeping the other hand on ROUND, 37 mm below the centre of WALK. The low rail takes the leads outside both arcs.

Try WALK with NOTE, WALK with ROUND. Release the grip to read the marks. Closest simultaneous clearance in mm is iHIT / iIN · 1.048 / 0.1.

Patch left to right below the hands. HIT → IN → RATE → L → R → LAP. Drop leads vertically. Vertical leads cover 43.4% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C38 signal trace](../../C38/P186-A.md) · [All 199 fitted instances](../../C38/P186-A.csv) · [BOM](../../C38/P186-A-bom.md)

Parsed circuit digest `ccc83eae6fd8d0abe9455386e1aaa62848e0963a5c0acef2c27b79ab268e4fb3`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.45, 19.0 | 5.2, 108 |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 37.0 | 16.248, 108 |
| kNOTE | partkNOTE | NOTE | Tune unloaded fundamental 110…550 Hz | 36.02, 19 | 9.5, 20 |
| sWALK | partsWALK | WALK | Set travel rate 0…2 turns/s | 21.27, 81 | 59.64, 38 |
| kROUND | partkROUND | ROUND | Add second circumferential mode from 0…50 percent | 36.02, 81 | 42.64, 75 |
| kTAIL | partkTAIL | TAIL | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 103 | 9.5, 45 |
| oL | partoL | L | Left pickup | 5.45, 73.0 | 38.344, 108 |
| oR | partoR | R | Right pickup | 5.45, 91.0 | 49.392, 108 |
| iRATE | tipRATE | RATE | Offset rate by ±1 turn/s | 5.45, 55.0 | 27.296, 108 |
| oLAP | partoLAP | LAP | Pulse at each phase wrap | 5.45, 109.0 | 60.44, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kNOTE / neighbour · 0.3 / 0.05 | iHIT / neighbour · 0.2 / 0.05 |
| body | iHIT / support · 0.6 / 0.05 | iHIT / support · 0.35 / 0.05 |
| column | iHIT / iIN · 18.0 / 13.68 | — |
| drape | iHIT / sWALK · 8.32 / 0.1 | kROUND / oL · 22.278456 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sWALK WALK / oLAP LAP · 3.6156 / 0.05 | iRATE RATE / iIN IN · 6.5312 / 0.05 |
| legend | iHIT HIT / iHIT · 0.71 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kROUND / sWALK · 5.4 / 0.1 | kNOTE / kTAIL · 13.0 / 0.1 |
| plug | oL / sWALK · 7.47 / 0.1 | iHIT / iIN · 1.048 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kROUND / sWALK · 0.25 / 0.1 | iHIT / iIN · 1.048 / 0.1 |
| screw | kNOTE / M3-1 · 4.0 / 0.05 | iHIT / M3-2 · 9.5 / 0.05 |
| span | sWALK / kNOTE · 26.354434 / 0 | sWALK / kNOTE · 44.837037 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 55.24 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kROUND / sWALK · -7.9907 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kROUND / sWALK · -6.3634 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kROUND / sWALK · -4.7361 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kROUND / sWALK · -3.0567 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kROUND / sWALK · -1.3839 / 0.1 | column · iHIT / iIN · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iHIT / iIN · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iHIT / iIN · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iHIT / iIN · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kNOTE / neighbour · -0.2294 / 0.05 |
