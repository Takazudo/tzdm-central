# P138-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Set REV before each hit. Sweep RATECV during a reverse pass and flip direction again mid-decay. Set FWD or REV before the next attack, then ride the balance as RATECV moves the increment. Direction latches on strike.

Choose Compact at 8 HP. It saves 2 HP. Work down the right column from RATE to DEC and DAMP. Keep a finger on BELL to the left. Play changes the grip sequence. Follow a triangle from RATE through DAMP to DEC. Keep the whole right edge for BELL.

## Try to reject the choice

Reach from RATE to REV mid-tail. Reject an accidental blend change, instant in-flight reversal, bad last address or sound after reset.

[Image assessment](../review.md#p138-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Work down the right column from RATE to DEC and DAMP. Keep a finger on BELL to the left.

Try BELL with DAMP, BELL with DEC, REV with RATE. Release the grip to read the marks. Closest simultaneous clearance in mm is iACC / sBELL · 0.3 / 0.1.

Patch top to bottom at left. TRIG → ACC → RATECV → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Follow a triangle from RATE through DAMP to DEC. Keep the whole right edge for BELL.

Try BELL with DAMP, BELL with DEC, REV with RATE. Release the grip to read the marks. Closest simultaneous clearance in mm is iACC / iTRIG · 3.233 / 0.1.

Patch left to right below the hands. TRIG → ACC → RATECV → OUT. Drop leads vertically. Vertical leads cover 42.5% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C28 signal trace](../../C28/P138-B.md) · [All 187 fitted instances](../../C28/P138-B.csv) · [BOM](../../C28/P138-B-bom.md)

Parsed circuit digest `1d63dcce6842dc0fca8ef9893331ef25ec052f814e072274d1c18f301e9ffbb6`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iTRIG | tipTRIG | TRIG | Restart the ride | 5.45, 19.0 | 5.4, 108 |
| iACC | tipACC | ACC | Latch strike strength | 5.45, 49.0 | 18.633, 108 |
| kRATE | partkRATE | RATE | Increase read increment | 31, 19 | 12, 20 |
| sBELL | partsBELL | BELL | Fade from bell to bow | 16.25, 38 | 42.5, 51 |
| kDEC | partkDEC | DEC | Lengthen whole ride decay | 31, 69 | 11, 75 |
| kDAMP | partkDAMP | DAMP | Accelerate high-band loss | 31, 94 | 24, 49 |
| oOUT | partoOUT | OUT | Main mono audio | 5.45, 109.0 | 45.1, 108 |
| iRATECV | tipRATECV | RATECV | Add rate before bounding | 5.45, 79.0 | 31.867, 108 |
| tREV | swREV.panel | REV · FWD · REV | Latch read direction on strike | 31, 43 | 33, 19 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDAMP / neighbour · 0.3 / 0.05 | iTRIG / neighbour · 0.4 / 0.05 |
| body | iACC / support · 0.6 / 0.05 | iTRIG / support · 0.55 / 0.05 |
| column | iACC / iRATECV · 30.0 / 13.68 | — |
| drape | iACC / sBELL · 3.3 / 0.1 | iTRIG / kDEC · 22.471779 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tREV FWD / tREV REV · 0.62675 / 0.05 | tREV FWD / tREV REV · 0.62675 / 0.05 |
| legend | tREV FWD / tREV · 0.10485 / 0.05 | tREV FWD / tREV · 0.10485 / 0.05 |
| motion | kRATE / sBELL · 5.869231 / 0.1 | kDAMP / sBELL · 9.15 / 0.1 |
| plug | iACC / sBELL · 2.45 / 0.1 | iACC / iTRIG · 3.233 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iACC / sBELL · 0.3 / 0.1 | iACC / iTRIG · 3.233 / 0.1 |
| screw | kRATE / M3-1 · 4.0 / 0.05 | tREV / M3-1 · 7.497141 / 0.05 |
| span | sBELL / kDAMP · 32.239262 / 0 | sBELL / kDEC · 54.672945 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.7 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sBELL · -7.881687 / 0.1 | column · iACC / iRATECV · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sBELL · -6.275259 / 0.1 | column · iACC / iRATECV · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sBELL · -4.611185 / 0.1 | column · iACC / iRATECV · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kRATE / sBELL · -2.897194 / 0.1 | column · iACC / iRATECV · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kRATE / sBELL · -1.095952 / 0.1 | column · iACC / iRATECV · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · iTRIG / neighbour · -0.6907 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · iTRIG / neighbour · -0.1539 / 0.05 |
