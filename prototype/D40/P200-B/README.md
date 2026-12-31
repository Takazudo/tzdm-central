# P200-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a clapper be caught and released after the hand leaves? Set NOTE 220 Hz, CATCH .6 and TIME 2 s. Pulse HIT then FREE and monitor OUT. Set BLEED two per second, wait .5 s then apply CLEAR with FREE and HIT. Multiply storage by exp(−BLEED/fs) each sample. CLEAR wins and zeros both axes and storage.

Choose Compact at 9 HP to save 2 HP. Hold the clapper while setting the loss before release. Start at NOTE, then pinch between CATCH and BLEED in the right finger column. Find BLEED 20 mm above the centre of CATCH. Try Play for two independent hands. Set NOTE at the top. Move CATCH with the right hand, keeping the other hand on BLEED, 14 mm below the centre of CATCH. The low rail takes the leads outside both arcs. Keep for fading a delayed release to silence.

## Try to reject the choice

With all leads hanging, sweep CATCH to both ends while operating BLEED. Reject a snag, hidden legend or unintended change. Require .36788 of initial displacement just before clear and zero energy afterwards. Reject any simultaneous retrigger.

[Image assessment](../review.md#p200-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Hold the clapper while setting the loss before release. Start at NOTE, then pinch between CATCH and BLEED in the right finger column. Find BLEED 20 mm above the centre of CATCH.

Try CATCH with NOTE, CATCH with BLEED. Release the grip to read the marks. Closest simultaneous clearance in mm is kBLEED / sCATCH · 0.995967 / 0.1.

Patch top to bottom at left. IN → HIT → FREE → CLEAR → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set NOTE at the top. Move CATCH with the right hand, keeping the other hand on BLEED, 14 mm below the centre of CATCH. The low rail takes the leads outside both arcs.

Try CATCH with NOTE, CATCH with BLEED. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLEAR / iFREE · 1.27 / 0.1.

Patch left to right below the hands. IN → HIT → FREE → CLEAR → OUT. Drop leads vertically. Vertical leads cover 39.2% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C40 signal trace](../../C40/P200-B.md) · [All 189 fitted instances](../../C40/P200-B.csv) · [BOM](../../C40/P200-B-bom.md)

Parsed circuit digest `1871b993b6336ba4c1dcf01cad3578725387745761019ecce1cefeead0f0f6a8`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19 | 5.2, 108 |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.45, 37 | 16.47, 108 |
| iFREE | tipFREE | FREE | Release stored deflection | 5.45, 55 | 27.74, 108 |
| kNOTE | partkNOTE | NOTE | Tune unloaded fundamental 110…550 Hz | 36.02, 19 | 9.5, 20 |
| sCATCH | partsCATCH | CATCH | Raise capture threshold 0.1…0.9 | 21.27, 81 | 49.48, 38 |
| kTIME | partkTIME | TIME | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 103 | 9.5, 82 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 50.28, 100 |
| iCLEAR | tipCLEAR | CLEAR | Erase all energy | 5.45, 73 | 39.01, 108 |
| kBLEED | partkBLEED | BLEED | Raise held loss 0…5 per second | 36.02, 61 | 32.48, 52 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBLEED / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iCLEAR / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iCLEAR / iFREE · 18.0 / 13.68 | — |
| drape | iCLEAR / sCATCH · 8.32 / 0.1 | iIN / kTIME · 15.353178 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sCATCH CATCH / oOUT OUT · 2.7084 / 0.05 | iFREE FREE / iCLEAR CLEAR · 3.9212 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kBLEED / sCATCH · 6.145967 / 0.1 | kBLEED / sCATCH · 7.65 / 0.1 |
| plug | iCLEAR / sCATCH · 7.47 / 0.1 | iCLEAR / iFREE · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kBLEED / sCATCH · 0.995967 / 0.1 | iCLEAR / iFREE · 1.27 / 0.1 |
| screw | kNOTE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sCATCH / kNOTE · 26.354434 / 0 | sCATCH / kNOTE · 53.000357 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.784347 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kBLEED / sCATCH · -7.711835 / 0.1 | column · iCLEAR / iFREE · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kBLEED / sCATCH · -6.441868 / 0.1 | column · iCLEAR / iFREE · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kBLEED / sCATCH · -5.078389 / 0.1 | column · iCLEAR / iFREE · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kBLEED / sCATCH · -3.641996 / 0.1 | column · iCLEAR / iFREE · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kBLEED / sCATCH · -2.11002 / 0.1 | column · iCLEAR / iFREE · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | adjacent · kBLEED / neighbour · -0.7301 / 0.05 | column · iCLEAR / iFREE · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLEAR / iFREE · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kNOTE / neighbour · -0.3527 / 0.05 |
