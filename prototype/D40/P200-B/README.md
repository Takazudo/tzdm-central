# P200-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a clapper be caught and released after the hand leaves? Set NOTE 220 Hz, CATCH .6 and TIME 2 s. Pulse HIT then FREE and monitor OUT. Set BLEED two per second, wait .5 s then apply CLEAR with FREE and HIT. Multiply storage by exp(−BLEED/fs) each sample. CLEAR wins and zeros both axes and storage.

Choose Compact at 9 HP to save 2 HP. Run leads down the left seam. Hold CATCH with the thumb and roll NOTE or BLEED along the right column. Try Play for two independent hands. Put the right hand on CATCH. Reach across to NOTE above the fan of leads. Set BLEED separately before returning to the stroke. Keep for fading a delayed release to silence.

## Try to reject the choice

With all leads hanging, sweep CATCH to both ends while operating BLEED. Reject a snag, hidden legend or unintended change. Require .36788 of initial displacement just before clear and zero energy afterwards. Reject any simultaneous retrigger.

[Image assessment](../review.md#p200-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold CATCH with the thumb and roll NOTE or BLEED along the right column.

Try CATCH with NOTE, CATCH with BLEED. Release the grip to read the marks. Closest simultaneous clearance in mm is kTIME / sCATCH · 0.25 / 0.1.

Patch top to bottom at left. IN → HIT → FREE → CLEAR → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put the right hand on CATCH. Reach across to NOTE above the fan of leads. Set BLEED separately before returning to the stroke.

Try CATCH with NOTE, CATCH with BLEED. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLEAR / iFREE · 1.27 / 0.1.

Patch left to right below the hands. IN → HIT → FREE → CLEAR → OUT. Drop leads vertically. Vertical leads cover 39.2% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C40 signal trace](../../C40/P200-B.md) · [All 189 fitted instances](../../C40/P200-B.csv) · [BOM](../../C40/P200-B-bom.md)

Parsed circuit digest `308a596c4516591a9909dff7d6b71e27ed1ce226c8f0981ee997b99f69e649f2`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 5.45, 41.5 | 16.47, 108 |
| iFREE | tipFREE | FREE | Release stored deflection | 5.45, 64.0 | 27.74, 108 |
| kNOTE | partkNOTE | NOTE | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sCATCH | partsCATCH | CATCH | Raise capture threshold 0.1…0.9 | 21.27, 57 | 49.48, 53 |
| kTIME | partkTIME | TIME | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 61.0 | 32.48, 74 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 50.28, 108 |
| iCLEAR | tipCLEAR | CLEAR | Erase all energy | 5.45, 86.5 | 39.01, 108 |
| kBLEED | partkBLEED | BLEED | Raise held loss 0…5 per second | 36.02, 103.0 | 9.5, 50 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBLEED / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iCLEAR / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iCLEAR / iFREE · 22.5 / 13.68 | — |
| drape | iFREE / sCATCH · 8.32 / 0.1 | iFREE / kTIME · 23.328816 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sCATCH CATCH / iCLEAR CLEAR · 0.126 / 0.05 | iFREE FREE / iCLEAR CLEAR · 3.9212 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kTIME / sCATCH · 5.4 / 0.1 | kTIME / sCATCH · 8.5961 / 0.1 |
| plug | iFREE / sCATCH · 7.47 / 0.1 | iCLEAR / iFREE · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kTIME / sCATCH · 0.25 / 0.1 | iCLEAR / iFREE · 1.27 / 0.1 |
| screw | kNOTE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sCATCH / kBLEED · 41.999008 / 0 | sCATCH / kNOTE · 42.338505 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kTIME / sCATCH · -9.6506 / 0.1 | column · iCLEAR / iFREE · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kTIME / sCATCH · -7.9907 / 0.1 | column · iCLEAR / iFREE · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kTIME / sCATCH · -6.3634 / 0.1 | column · iCLEAR / iFREE · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kTIME / sCATCH · -4.7361 / 0.1 | column · iCLEAR / iFREE · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kTIME / sCATCH · -3.0567 / 0.1 | column · iCLEAR / iFREE · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kTIME / sCATCH · -1.3839 / 0.1 | column · iCLEAR / iFREE · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLEAR / iFREE · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kBLEED / neighbour · -0.3527 / 0.05 |
