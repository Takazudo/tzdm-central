# P177-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a vent shorten a tone without a trigger? Inject a short noise burst at IN. Set LEN 220 Hz, PITCH zero and LOSS 1 s. Listen to OUT. Sweep OPEN from sealed to full. The short path takes over while some energy leaves at the hole.

Choose Compact at 6 HP to save 3 HP. Shorten the tube and check when its return disappears. Start at LEN, then pinch between OPEN and LOSS in the left finger column. Find LOSS 21 mm above the centre of OPEN. Try Play for two independent hands. Set LEN at the top. Move OPEN with the left hand, keeping the other hand on LOSS, 2 mm above the centre of OPEN. The low rail takes the leads outside both arcs. Keep as a continuous fingering exercise.

## Try to reject the choice

With all leads hanging, sweep OPEN to both ends while operating LOSS. Reject a snag, hidden legend or unintended change. At 48 kHz require effective delays 218.18 and 130.91 samples within .02. Reject loop gain above (1−.25x)[(1−x)r^L+x r^(.6L)] or unity under modulation.

[Image assessment](../review.md#p177-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Shorten the tube and check when its return disappears. Start at LEN, then pinch between OPEN and LOSS in the left finger column. Find LOSS 21 mm above the centre of OPEN.

Try OPEN with LEN, OPEN with LOSS. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iPITCH · 0.584895 / 0.1.

Patch left to right below the hands. IN → PITCH → OUT. Drop leads vertically. Vertical leads cover 52.2% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Set LEN at the top. Move OPEN with the left hand, keeping the other hand on LOSS, 2 mm above the centre of OPEN. The low rail takes the leads outside both arcs.

Try OPEN with LEN, OPEN with LOSS. Release the grip to read the marks. Closest simultaneous clearance in mm is kLOSS / sOPEN · 2.5 / 0.1.

Patch left to right below the hands. IN → PITCH → OUT. Drop leads vertically. Vertical leads cover 34.1% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C36 signal trace](../../C36/P177-Core.md) · [All 167 fitted instances](../../C36/P177-Core.csv) · [BOM](../../C36/P177-Core-bom.md)

Parsed circuit digest `e1f765a091b5fbd93f870d846e09394a704949f590aa4e35de34e9887b636a5f`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.2, 104 | 5.2, 108 |
| iPITCH | tipPITCH | PITCH | Transpose root before tuning compensation | 15.0, 108 | 22.66, 108 |
| kLEN | partkLEN | LEN | Shorten tube from 110 to 550 Hz sealed | 9.1, 19 | 35.82, 20 |
| sOPEN | partsOPEN | OPEN | Set shunt fraction 0…1 | 24.0, 66 | 6.0, 38 |
| kLOSS | partkLOSS | LOSS | Shorten amplitude T60 from 3 to 0.1 s | 9.1, 45 | 23.0, 36 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLEN / neighbour · 0.1 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iIN / iPITCH · 0.3 / 0.1 | iIN / support · 0.35 / 0.05 |
| drape | oOUT / sOPEN · 15.264062 / 0.1 | iIN / sOPEN · 47.255844 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iPITCH PITCH · 3.248 / 0.05 | oOUT OUT / iPITCH PITCH · 10.908 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kLOSS / sOPEN · 6.620989 / 0.1 | kLOSS / sOPEN · 7.65 / 0.1 |
| plug | iIN / iPITCH · 0.584895 / 0.1 | iIN / iPITCH · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iIN / iPITCH · 0.584895 / 0.1 | kLOSS / sOPEN · 2.5 / 0.1 |
| screw | kLEN / M3-1 · 7.539095 / 0.05 | kLEN / M3-1 · 5.0 / 0.05 |
| span | sOPEN / kLEN · 40.991622 / 0 | sOPEN / kLEN · 60.336873 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iIN / iPITCH · 4.0 / 13.68 | column · iIN / iPITCH · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iPITCH · 4.0 / 13.68 | column · iIN / iPITCH · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iIN / iPITCH · 4.0 / 13.68 | reach · kLOSS / sOPEN · -5.1222 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kLOSS / sOPEN · -3.2467 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kLEN / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kLEN / neighbour · -0.5523 / 0.05 |
