# P138-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Alternate BELL endpoints on successive strikes. Hold DEC still while increasing DAMP. Raise BELL toward bow, then return to bell. Keep the whole decay fixed and vary only high-band loss.

Choose Compact at 6 HP. It saves 4 HP. Work down the right column from RATE to DEC and DAMP. Keep a finger on BELL to the left. Play changes the grip sequence. Follow a triangle from RATE through DAMP to DEC. Keep the whole right edge for BELL.

## Try to reject the choice

Retrigger through a loud tail. Reject if DAMP cannot turn during the blend without moving DEC or a release clicks.

[Image assessment](../review.md#p138-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Work down the right column from RATE to DEC and DAMP. Keep a finger on BELL to the left.

Try BELL with DAMP, BELL with DEC. Release the grip to read the marks. Closest simultaneous clearance in mm is kDEC / sBELL · 0.4 / 0.1.

Patch left to right below the hands. TRIG → ACC → OUT. Drop leads vertically. Vertical leads cover 51.1% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Follow a triangle from RATE through DAMP to DEC. Keep the whole right edge for BELL.

Try BELL with DAMP, BELL with DEC. Release the grip to read the marks. Closest simultaneous clearance in mm is kDAMP / sBELL · 4.0 / 0.1.

Patch left to right below the hands. TRIG → ACC → OUT. Drop leads vertically. Vertical leads cover 24.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C28 signal trace](../../C28/P138-Core.md) · [All 175 fitted instances](../../C28/P138-Core.csv) · [BOM](../../C28/P138-Core-bom.md)

Parsed circuit digest `ba3250f294c60b3d5dcd58b771ef5e02ed0014b6fd70ab6d742452bd56ad64bf`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iTRIG | tipTRIG | TRIG | Restart the ride | 5.2, 104 | 5.4, 108 |
| iACC | tipACC | ACC | Latch strike strength | 15.0, 108 | 25.25, 108 |
| kRATE | partkRATE | RATE | Increase read increment | 20.9, 19 | 12, 20 |
| sBELL | partsBELL | BELL | Fade from bell to bow | 6, 50 | 42.5, 51 |
| kDEC | partkDEC | DEC | Lengthen whole ride decay | 20.9, 49 | 11, 75 |
| kDAMP | partkDAMP | DAMP | Accelerate high-band loss | 20.9, 78 | 24, 49 |
| oOUT | partoOUT | OUT | Main mono audio | 24.8, 104 | 45.1, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kDAMP / neighbour · 0.1 / 0.05 | iTRIG / neighbour · 0.4 / 0.05 |
| body | iACC / iTRIG · 0.3 / 0.1 | iTRIG / support · 0.55 / 0.05 |
| drape | kDAMP / oOUT · 15.290873 / 0.1 | iTRIG / kDEC · 22.471779 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | iTRIG TRIG / iACC ACC · 3.9142 / 0.05 | sBELL BELL / kDAMP DAMP · 13.42 / 0.05 |
| legend | oOUT OUT / oOUT · 0.6404 / 0.05 | oOUT OUT / oOUT · 0.6404 / 0.05 |
| motion | kDEC / sBELL · 5.55 / 0.1 | kDAMP / sBELL · 9.15 / 0.1 |
| plug | iACC / iTRIG · 0.584895 / 0.1 | iACC / iTRIG · 9.85 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDEC / sBELL · 0.4 / 0.1 | kDAMP / sBELL · 4.0 / 0.1 |
| screw | kRATE / M3-1 · 4.0 / 0.05 | iTRIG / M3-2 · 9.5 / 0.05 |
| span | sBELL / kDAMP · 59.255356 / 0 | sBELL / kDEC · 54.672945 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 39.7 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iACC / iTRIG · 4.0 / 13.68 | column · iACC / iTRIG · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iACC / iTRIG · 4.0 / 13.68 | column · iACC / iTRIG · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iACC / iTRIG · 4.0 / 13.68 | reach · kDAMP / sBELL · -5.3416 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kDAMP / sBELL · -3.5099 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | reach · kDAMP / sBELL · -1.6196 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · iTRIG / neighbour · -0.6907 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · iTRIG / neighbour · -0.1539 / 0.05 |
