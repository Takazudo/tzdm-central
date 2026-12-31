# P200-Core · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a clapper be caught and released after the hand leaves? Set NOTE 220 Hz, CATCH .6 and TIME 2 s. Pulse HIT then FREE and monitor OUT. Send FREE together with another HIT. Release into both axes before adding the new drive. FREE vetoes capture that sample.

Choose Compact at 8 HP to save 1 HP. Hold the clapper while setting the loss before release. Start at NOTE, then pinch between CATCH and TIME in the left finger column. Find TIME 11 mm above the centre of CATCH. Try Play for two independent hands. Set NOTE at the top. Move CATCH with the left hand, keeping the other hand on TIME, 15 mm above the centre of CATCH. The low rail takes the leads outside both arcs. Keep for a deliberate pause between hand and bell.

## Try to reject the choice

With all leads hanging, sweep CATCH to both ends while operating TIME. Reject a snag, hidden legend or unintended change. With no new input require monotonically nonincreasing energy including storage. Reject a lost simultaneous hit or release twice from the same store.

[Image assessment](../review.md#p200-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Hold the clapper while setting the loss before release. Start at NOTE, then pinch between CATCH and TIME in the left finger column. Find TIME 11 mm above the centre of CATCH.

Try CATCH with NOTE, CATCH with TIME. Release the grip to read the marks. Closest simultaneous clearance in mm is kTIME / sCATCH · 0.25 / 0.1.

Patch top to bottom at right. IN → HIT → FREE → OUT. Drop leads vertically. Vertical leads cover 13.4% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Set NOTE at the top. Move CATCH with the left hand, keeping the other hand on TIME, 15 mm above the centre of CATCH. The low rail takes the leads outside both arcs.

Try CATCH with NOTE, CATCH with TIME. Release the grip to read the marks. Closest simultaneous clearance in mm is iFREE / iHIT · 1.64 / 0.1.

Patch left to right below the hands. IN → HIT → FREE → OUT. Drop leads vertically. Vertical leads cover 26.3% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C40 signal trace](../../C40/P200-Core.md) · [All 176 fitted instances](../../C40/P200-Core.csv) · [BOM](../../C40/P200-Core-bom.md)

Parsed circuit digest `17571139c7ff73a0916b74bd638b715bef36277148c3279e92770828664fe0e6`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 34.85, 19.0 | 5.2, 108 |
| iHIT | tipHIT | HIT | Excite the body on a rising edge | 34.85, 49.0 | 16.84, 108 |
| iFREE | tipFREE | FREE | Release stored deflection | 34.85, 79.0 | 28.48, 108 |
| kNOTE | partkNOTE | NOTE | Tune unloaded fundamental 110…550 Hz | 9.3, 19 | 35.82, 20 |
| sCATCH | partsCATCH | CATCH | Raise capture threshold 0.1…0.9 | 24.05, 59 | 6.0, 51 |
| kTIME | partkTIME | TIME | Lengthen amplitude T60 from 0.1 to 3 s | 9.3, 48 | 23.0, 36 |
| oOUT | partoOUT | OUT | Main body mix | 34.85, 109.0 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kNOTE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iFREE / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iFREE / iHIT · 30.0 / 13.68 | — |
| drape | iHIT / sCATCH · 3.3 / 0.1 | iIN / sCATCH · 34.257664 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sCATCH CATCH / iFREE FREE · 5.7644 / 0.05 | oOUT OUT / iFREE FREE · 5.8884 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kTIME / sCATCH · 5.4 / 0.1 | kTIME / sCATCH · 7.65 / 0.1 |
| plug | iHIT / sCATCH · 2.45 / 0.1 | iFREE / iHIT · 1.64 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kTIME / sCATCH · 0.25 / 0.1 | iFREE / iHIT · 1.64 / 0.1 |
| screw | iIN / M3-1 · 8.0 / 0.05 | kNOTE / M3-1 · 5.0 / 0.05 |
| span | sCATCH / kNOTE · 47.814993 / 0 | sCATCH / kNOTE · 49.970055 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kTIME / sCATCH · -9.0466 / 0.1 | column · iFREE / iHIT · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kTIME / sCATCH · -7.1799 / 0.1 | column · iFREE / iHIT · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kTIME / sCATCH · -5.3498 / 0.1 | column · iFREE / iHIT · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kTIME / sCATCH · -3.5199 / 0.1 | column · iFREE / iHIT · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kTIME / sCATCH · -1.6312 / 0.1 | column · iFREE / iHIT · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kNOTE / neighbour · -0.5523 / 0.05 |
