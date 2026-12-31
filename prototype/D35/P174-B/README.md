# P174-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the rim stay bright when the vessel tips? Set BASE 330 Hz, TAIL 1 s, FILL .5 and TILT centre. Strike HIT and monitor OUT. Raise GRAB as a second HIT lands and monitor RIM. Zero the two walls and block their drive while leaving the separate lip feed live.

Choose Compact at 9 HP to save 2 HP. Rock the walls and track the return of the liquid. Start at BASE, then pinch between FILL and TILT in the left finger column. Find TILT 24 mm below the centre of FILL. Try Play for two independent hands. Set BASE at the top. Move FILL with the left hand, keeping the other hand on TILT, 12 mm above the centre of FILL. The low rail takes the leads outside both arcs. Prefer when the rim must answer through a palm mute.

## Try to reject the choice

With all leads hanging, sweep FILL to both ends while operating TILT. Reject a snag, hidden legend or unintended change. Reject wall residue above −80 dB or failure to retrigger 1023 Hz on RIM.

[Image assessment](../review.md#p174-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Rock the walls and track the return of the liquid. Start at BASE, then pinch between FILL and TILT in the left finger column. Find TILT 24 mm below the centre of FILL.

Try FILL with BASE, FILL with TILT. Release the grip to read the marks. Closest simultaneous clearance in mm is kBASE / sFILL · 0.504166 / 0.1.

Patch top to bottom at right. IN → HIT → GRAB → OUT → RIM. Drop leads vertically. Vertical leads cover 18.8% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set BASE at the top. Move FILL with the left hand, keeping the other hand on TILT, 12 mm above the centre of FILL. The low rail takes the leads outside both arcs.

Try FILL with BASE, FILL with TILT. Release the grip to read the marks. Closest simultaneous clearance in mm is iGRAB / iHIT · 1.27 / 0.1.

Patch left to right below the hands. IN → HIT → GRAB → OUT → RIM. Drop leads vertically. Vertical leads cover 38.4% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C35 signal trace](../../C35/P174-B.md) · [All 190 fitted instances](../../C35/P174-B.csv) · [BOM](../../C35/P174-B-bom.md)

Parsed circuit digest `25c8581fb62bdd5c8a04013c945a1a9fec0aaddc0dd96adbb41554931f646bf3`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 19.0 | 5.2, 108 |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 39.87, 41.5 | 16.47, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 9.3, 19 | 45.98, 20 |
| sFILL | partsFILL | FILL | Set liquid fraction 0…1 | 24.05, 37 | 6.0, 64 |
| kTILT | partkTILT | TILT | Move equilibrium from −1 to +1 | 9.3, 61 | 23.0, 52 |
| kTAIL | partkTAIL | TAIL | Lengthen amplitude T60 from 0.1 to 3 s | 9.3, 103 | 45.98, 82 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 86.5 | 39.01, 108 |
| oRIM | partoRIM | RIM | Dry lip alone | 39.87, 109.0 | 50.28, 108 |
| iGRAB | tipGRAB | GRAB | Stop both wall modes | 39.87, 64.0 | 27.74, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iGRAB / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iGRAB / iHIT · 22.5 / 13.68 | — |
| drape | iHIT / sFILL · 8.32 / 0.1 | kTAIL / oRIM · 15.353178 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sFILL FILL / iGRAB GRAB · 2.8444 / 0.05 | oOUT OUT / iGRAB GRAB · 4.9256 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kBASE / sFILL · 5.654166 / 0.1 | kTILT / sFILL · 7.65 / 0.1 |
| plug | iHIT / sFILL · 7.47 / 0.1 | iGRAB / iHIT · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kBASE / sFILL · 0.504166 / 0.1 | iGRAB / iHIT · 1.27 / 0.1 |
| screw | iIN / M3-1 · 8.0 / 0.05 | kBASE / M3-1 · 5.0 / 0.05 |
| span | sFILL / kTILT · 63.069999 / 0 | sFILL / kBASE · 33.52299 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kBASE / sFILL · -8.92513 / 0.1 | column · iGRAB / iHIT · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kBASE / sFILL · -7.433637 / 0.1 | column · iGRAB / iHIT · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kBASE / sFILL · -5.911242 / 0.1 | column · iGRAB / iHIT · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kBASE / sFILL · -4.356221 / 0.1 | column · iGRAB / iHIT · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kBASE / sFILL · -2.730904 / 0.1 | column · iGRAB / iHIT · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kBASE / sFILL · -1.09871 / 0.1 | column · iGRAB / iHIT · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iGRAB / iHIT · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.3527 / 0.05 |
