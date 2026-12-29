# P138-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Send TAIL to a separate return. Strike, then close with CHOKE during both attack and wash. Sweep the blend during overlapping strikes. Compare OUT against the isolated tail that fades in from 30 to 40 ms.

Choose Compact at 8 HP. It saves 3 HP. Work down the right column from RATE to DEC and DAMP. Keep a finger on BELL to the left. Play changes the grip sequence. Follow a triangle from RATE through DAMP to DEC. Keep the whole right edge for BELL.

## Try to reject the choice

With both outputs occupied, kill at onset and again in the wash. Reject a hidden CHOKE name, a caught plug or a click.

[Image assessment](../review.md#p138-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Work down the right column from RATE to DEC and DAMP. Keep a finger on BELL to the left.

Try BELL with DAMP, BELL with DEC. Release the grip to read the marks. Closest simultaneous clearance in mm is kRATE / sBELL · 0.25 / 0.1.

Patch top to bottom at left. TRIG → ACC → CHOKE → TAIL → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Follow a triangle from RATE through DAMP to DEC. Keep the whole right edge for BELL.

Try BELL with DAMP, BELL with DEC. Release the grip to read the marks. Closest simultaneous clearance in mm is iACC / iCHOKE · 1.17 / 0.1.

Patch left to right below the hands. TRIG → ACC → CHOKE → TAIL → OUT. Drop leads vertically. Vertical leads cover 49.3% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C28 signal trace](../../C28/P138-A.md) · [All 190 fitted instances](../../C28/P138-A.csv) · [BOM](../../C28/P138-A-bom.md)

Parsed circuit digest `c9d0410654d47e5c34e48604485aa16a17541fb11d7c8e3c8f87e56b5ed9df09`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iTRIG | tipTRIG | TRIG | Restart the ride | 5.45, 19.0 | 5.4, 108 |
| iACC | tipACC | ACC | Latch strike strength | 5.45, 41.5 | 16.57, 108 |
| kRATE | partkRATE | RATE | Increase read increment | 31, 19 | 12, 20 |
| sBELL | partsBELL | BELL | Fade from bell to bow | 16.25, 33.5 | 47.48, 51 |
| kDEC | partkDEC | DEC | Lengthen whole ride decay | 31, 49 | 11, 75 |
| kDAMP | partkDAMP | DAMP | Accelerate high-band loss | 31, 78 | 24, 49 |
| oOUT | partoOUT | OUT | Main mono audio | 5.45, 109.0 | 50.08, 108 |
| iCHOKE | tipCHOKE | CHOKE | Kill and inhibit while high | 5.45, 64.0 | 27.74, 108 |
| oTAIL | partoTAIL | TAIL | Isolate shaped ride after attack | 5.45, 86.5 | 38.91, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDAMP / neighbour · 0.3 / 0.05 | iTRIG / neighbour · 0.4 / 0.05 |
| body | iACC / support · 0.6 / 0.05 | iTRIG / support · 0.55 / 0.05 |
| column | iACC / iCHOKE · 22.5 / 13.68 | — |
| drape | iACC / sBELL · 3.3 / 0.1 | iACC / kDEC · 22.466773 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sBELL BELL / iCHOKE CHOKE · 1.2316 / 0.05 | oTAIL TAIL / iCHOKE CHOKE · 3.5884 / 0.05 |
| legend | iTRIG TRIG / iTRIG · 0.6572 / 0.05 | oOUT OUT / oOUT · 0.6404 / 0.05 |
| motion | kRATE / sBELL · 5.4 / 0.1 | kDAMP / sBELL · 14.13 / 0.1 |
| plug | iACC / sBELL · 2.45 / 0.1 | iACC / iCHOKE · 1.17 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kRATE / sBELL · 0.25 / 0.1 | iACC / iCHOKE · 1.17 / 0.1 |
| screw | kRATE / M3-1 · 4.0 / 0.05 | iTRIG / M3-2 · 9.5 / 0.05 |
| span | sBELL / kDAMP · 43.456316 / 0 | sBELL / kDEC · 51.414994 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.68 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sBELL · -9.0466 / 0.1 | column · iACC / iCHOKE · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sBELL · -7.1799 / 0.1 | column · iACC / iCHOKE · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sBELL · -5.3498 / 0.1 | column · iACC / iCHOKE · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sBELL · -3.5199 / 0.1 | column · iACC / iCHOKE · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kRATE / sBELL · -1.6312 / 0.1 | column · iACC / iCHOKE · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iACC / iCHOKE · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iACC / iCHOKE · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · iTRIG / neighbour · -0.0847 / 0.05 |
