# P195-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can one note ignore a fresh hit while its neighbours ring? Set BASE 220 Hz, DEC 1 s, PICK index two and BLUR zero. Feed IN, raise HOLD then repeat the burst. Monitor OUT. Set FADE 100 ms and apply DROP while HOLD is still high. DROP wins, disarms recapture until a new edge and ramps loss and drive from zero to full over FADE.

Choose Compact at 9 HP to save 1 HP. Run leads down the left seam. Hold PICK with the thumb and roll BASE or FADE along the right column. Try Play for two independent hands. Put the right hand on PICK. Reach across to BASE above the fan of leads. Set FADE separately before returning to the stroke. Keep for dissolving a sustained band without an abrupt hit.

## Try to reject the choice

With all leads hanging, sweep PICK to both ends while operating FADE. Reject a snag, hidden legend or unintended change. Halfway through require half injection and half log-loss. Reject immediate full release or recapture before rearm.

[Image assessment](../review.md#p195-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold PICK with the thumb and roll BASE or FADE along the right column.

Try PICK with BASE, PICK with FADE. Release the grip to read the marks. Closest simultaneous clearance in mm is kDEC / sPICK · 0.25 / 0.1.

Patch top to bottom at left. IN → HOLD → DROP → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put the right hand on PICK. Reach across to BASE above the fan of leads. Set FADE separately before returning to the stroke.

Try PICK with BASE, PICK with FADE. Release the grip to read the marks. Closest simultaneous clearance in mm is kFADE / sPICK · 2.90869 / 0.1.

Patch left to right below the hands. IN → HOLD → DROP → OUT. Drop leads vertically. Vertical leads cover 38.6% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C39 signal trace](../../C39/P195-B.md) · [All 186 fitted instances](../../C39/P195-B.csv) · [BOM](../../C39/P195-B-bom.md)

Parsed circuit digest `d6e85e457ce2b706cd7dc7fcd1ed3f02e8be3b0cd5bbef119409156a017d9fe6`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iHOLD | tipHOLD | HOLD | Latch and protect selected bands | 5.45, 49.0 | 18.567, 108 |
| kBASE | partkBASE | BASE | Tune unloaded fundamental 110…550 Hz | 36.02, 19.0 | 9.5, 20 |
| sPICK | partsPICK | PICK | Select one of six centres | 21.27, 57 | 44.5, 53 |
| kDEC | partkDEC | DEC | Lengthen amplitude T60 from 0.1 to 3 s | 36.02, 47.0 | 27.5, 74 |
| kBLUR | partkBLUR | BLUR | Include zero to two adjacent bands per side | 36.02, 75.0 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| iDROP | tipDROP | DROP | Release island before a new hold | 5.45, 79.0 | 31.933, 108 |
| kFADE | partkFADE | FADE | Set release span 5…200 ms | 36.02, 103.0 | 27.5, 34 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBASE / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iDROP / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iDROP / iHOLD · 30.0 / 13.68 | — |
| drape | iHOLD / sPICK · 8.32 / 0.1 | iDROP / kDEC · 23.287775 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sPICK PICK / iDROP DROP · 3.7788 / 0.05 | iHOLD HOLD / iDROP DROP · 6.0748 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kDEC / sPICK · 5.4 / 0.1 | kFADE / sPICK · 8.05869 / 0.1 |
| plug | iHOLD / sPICK · 7.47 / 0.1 | iDROP / iHOLD · 3.366 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDEC / sPICK · 0.25 / 0.1 | kFADE / sPICK · 2.90869 / 0.1 |
| screw | kBASE / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sPICK / kFADE · 41.999008 / 0 | sPICK / kBASE · 45.392429 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kDEC / sPICK · -9.6506 / 0.1 | column · iDROP / iHOLD · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kDEC / sPICK · -7.9907 / 0.1 | column · iDROP / iHOLD · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kDEC / sPICK · -6.3634 / 0.1 | column · iDROP / iHOLD · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kDEC / sPICK · -4.7361 / 0.1 | column · iDROP / iHOLD · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kDEC / sPICK · -3.0567 / 0.1 | column · iDROP / iHOLD · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kDEC / sPICK · -1.3839 / 0.1 | adjacent · kBASE / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBASE / neighbour · -0.4745 / 0.05 |
