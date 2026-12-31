# P193-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can repeated notes dull themselves? Set BASE 220 Hz, WEAR .5 and HEAL 1 s. Send two equal narrow bursts at BASE to IN. Use HIT for a broad reference. Monitor OUT. Set SKEW 1.5 and pulse CLEAN over a repeat. Linearly scale dose from unity to 1.5 across the bank. Clear age and discard the coincident dose without clearing resonant states.

Choose Compact at 8 HP to save 1 HP. Balance local fatigue against recovery between notes. Start at BASE, then pinch between WEAR and SKEW in the right finger column. Find SKEW 4 mm below the centre of WEAR. Try Play for two independent hands. Set BASE at the top. Move WEAR with the right hand, keeping the other hand on SKEW, 28 mm above the centre of WEAR. The low rail takes the leads outside both arcs. Keep for restoring brightness mid-phrase.

## Try to reject the choice

With all leads hanging, sweep WEAR to both ends while operating SKEW. Reject a snag, hidden legend or unintended change. Require .5 and .75 on the ends for unit doses before reset. Reject a remaining age or lost tail immediately after CLEAN.

[Image assessment](../review.md#p193-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Balance local fatigue against recovery between notes. Start at BASE, then pinch between WEAR and SKEW in the right finger column. Find SKEW 4 mm below the centre of WEAR.

Try WEAR with BASE, WEAR with SKEW. Release the grip to read the marks. Closest simultaneous clearance in mm is kSKEW / sWEAR · 0.25 / 0.1.

Patch top to bottom at left. IN → HIT → CLEAN → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Set BASE at the top. Move WEAR with the right hand, keeping the other hand on SKEW, 28 mm above the centre of WEAR. The low rail takes the leads outside both arcs.

Try WEAR with BASE, WEAR with SKEW. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLEAN / iHIT · 1.64 / 0.1.

Patch left to right below the hands. IN → HIT → CLEAN → OUT. Drop leads vertically. Vertical leads cover 40.9% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C39 signal trace](../../C39/P193-B.md) · [All 181 fitted instances](../../C39/P193-B.csv) · [BOM](../../C39/P193-B-bom.md)

Parsed circuit digest `a3fe3b9a163534c60e62bdd6496f0e417bfb913561ff25fe59aec3879b03d1bd`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.45, 49.0 | 16.84, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 31.0, 19 | 9.5, 20 |
| sWEAR | partsWEAR | WEAR | Raise fatigue per unit dose 0…1 | 16.25, 37 | 39.32, 64 |
| kHEAL | partkHEAL | HEAL | Set recovery time 0.1…4 s | 31.0, 103 | 9.5, 53 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 40.12, 108 |
| iCLEAN | tipCLEAN | CLEAN | Clear fatigue only | 5.45, 79.0 | 28.48, 108 |
| kSKEW | partkSKEW | SKEW | Weight high-band dose 0.5…1.5 | 31.0, 41 | 22.32, 36 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iCLEAN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iCLEAN / iHIT · 30.0 / 13.68 | — |
| drape | iHIT / sWEAR · 3.3 / 0.1 | oOUT / sWEAR · 21.261128 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sWEAR WEAR / kSKEW SKEW · 7.216 / 0.05 | oOUT OUT / iCLEAN CLEAN · 4.6464 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iCLEAN CLEAN / iCLEAN · 0.626 / 0.05 |
| motion | kSKEW / sWEAR · 5.4 / 0.1 | kBASE / kSKEW · 8.502497 / 0.1 |
| plug | iHIT / sWEAR · 2.45 / 0.1 | iCLEAN / iHIT · 1.64 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSKEW / sWEAR · 0.25 / 0.1 | iCLEAN / iHIT · 1.64 / 0.1 |
| screw | kBASE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sWEAR / kBASE · 68.625215 / 0 | sWEAR / kBASE · 38.66905 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSKEW / sWEAR · -9.0466 / 0.1 | column · iCLEAN / iHIT · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSKEW / sWEAR · -7.1799 / 0.1 | column · iCLEAN / iHIT · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSKEW / sWEAR · -5.3498 / 0.1 | column · iCLEAN / iHIT · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSKEW / sWEAR · -3.5199 / 0.1 | column · iCLEAN / iHIT · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSKEW / sWEAR · -1.6312 / 0.1 | column · iCLEAN / iHIT · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBASE / neighbour · -0.5523 / 0.05 |
