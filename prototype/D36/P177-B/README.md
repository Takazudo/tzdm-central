# P177-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a vent shorten a tone without a trigger? Inject a short noise burst at IN. Set LEN 220 Hz, PITCH zero and LOSS 1 s. Listen to OUT. At sealed aperture select CLOSED and increase TRIM to four samples. OPEN retains positive return. CLOSED negates it for a half-frequency fundamental. Add trim after nominal end compensation.

Choose Compact at 9 HP to save 1 HP. Shorten the tube and check when its return disappears. Start at LEN, then pinch between OPEN and TRIM in the right finger column. Find TRIM 24 mm below the centre of OPEN. Try Play for two independent hands. Set LEN at the top. Move OPEN with the right hand, keeping the other hand on TRIM, 11 mm below the centre of OPEN. The low rail takes the leads outside both arcs. Prefer for a register jump without changing the bore.

## Try to reject the choice

With all leads hanging, sweep OPEN to both ends while operating TRIM. Reject a snag, hidden legend or unintended change. Require 48000/(2×222.18) ≈108.02 Hz. Reject an unchanged sign or a second application of default correction.

[Image assessment](../review.md#p177-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Shorten the tube and check when its return disappears. Start at LEN, then pinch between OPEN and TRIM in the right finger column. Find TRIM 24 mm below the centre of OPEN.

Try OPEN with LEN, OPEN with TRIM. Release the grip to read the marks. Closest simultaneous clearance in mm is kLEN / sOPEN · 0.504166 / 0.1.

Patch top to bottom at left. IN → PITCH → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Set LEN at the top. Move OPEN with the right hand, keeping the other hand on TRIM, 11 mm below the centre of OPEN. The low rail takes the leads outside both arcs.

Try OPEN with LEN, OPEN with TRIM. Release the grip to read the marks. Closest simultaneous clearance in mm is kTRIM / sOPEN · 2.5 / 0.1.

Patch left to right below the hands. IN → PITCH → OUT. Drop leads vertically. Vertical leads cover 17.3% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C36 signal trace](../../C36/P177-B.md) · [All 177 fitted instances](../../C36/P177-B.csv) · [BOM](../../C36/P177-B-bom.md)

Parsed circuit digest `07237cc3436c43cf3fd087211a62e0407f805420164d048cdc06c520e0bde420`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iPITCH | tipPITCH | PITCH | Transpose root before tuning compensation | 5.45, 64.0 | 25.25, 108 |
| kLEN | partkLEN | LEN | Shorten tube from 110 to 550 Hz sealed | 36.02, 19 | 9.5, 20 |
| sOPEN | partsOPEN | OPEN | Set shunt fraction 0…1 | 21.27, 37 | 44.5, 64 |
| kLOSS | partkLOSS | LOSS | Shorten amplitude T60 from 3 to 0.1 s | 36.02, 82 | 9.5, 45 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| tEND | swEND.panel | END · OPEN · CLOSED | Choose reflection sign | 36.02, 103 | 27.5, 34 |
| kTRIM | partkTRIM | TRIM | Offset end correction by 0…4 samples | 36.02, 61 | 27.5, 75 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLEN / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iIN / iPITCH · 45.0 / 13.68 | — |
| drape | iIN / sOPEN · 8.32 / 0.1 | oOUT / sOPEN · 21.261128 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tEND OPEN / tEND END · 0.64475 / 0.05 | tEND OPEN / tEND END · 0.64475 / 0.05 |
| legend | tEND OPEN / tEND · 0.11475 / 0.05 | tEND OPEN / tEND · 0.11475 / 0.05 |
| motion | kLEN / sOPEN · 5.654166 / 0.1 | kTRIM / sOPEN · 7.65 / 0.1 |
| plug | iIN / sOPEN · 7.707238 / 0.1 | iIN / iPITCH · 10.05 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kLEN / sOPEN · 0.504166 / 0.1 | kTRIM / sOPEN · 2.5 / 0.1 |
| screw | kLEN / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sOPEN / kTRIM · 63.069999 / 0 | sOPEN / kLEN · 36.184577 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kLEN / sOPEN · -8.92513 / 0.1 | column · iIN / iPITCH · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kLEN / sOPEN · -7.433637 / 0.1 | column · iIN / iPITCH · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kLEN / sOPEN · -5.911242 / 0.1 | reach · kTRIM / sOPEN · -6.0842 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kLEN / sOPEN · -4.356221 / 0.1 | reach · kTRIM / sOPEN · -4.401 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kLEN / sOPEN · -2.730904 / 0.1 | reach · kTRIM / sOPEN · -2.6639 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kLEN / sOPEN · -1.09871 / 0.1 | adjacent · kLEN / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kLEN / neighbour · -0.4745 / 0.05 |
