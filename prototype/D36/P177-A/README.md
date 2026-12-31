# P177-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a vent shorten a tone without a trigger? Inject a short noise burst at IN. Set LEN 220 Hz, PITCH zero and LOSS 1 s. Listen to OUT. Feed +5 V to HOLE from mid travel. Compare VENT to OUT. Clamp x then route .25x times the loss-weighted blend to the second DAC before the return split.

Choose Compact at 9 HP to save 2 HP. Run leads down the left seam. Hold OPEN with the thumb and roll LEN or LOSS along the right column. Try Play for two independent hands. Put the right hand on OPEN. Reach across to LEN above the fan of leads. Set LOSS separately before returning to the stroke. Keep for separately amplifying the side aperture.

## Try to reject the choice

With all leads hanging, sweep OPEN to both ends while operating LOSS. Reject a snag, hidden legend or unintended change. At x=0 VENT must be silent. At one require 1:3 vent to reflected magnitude for the same lossy read.

[Image assessment](../review.md#p177-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Run leads down the left seam. Hold OPEN with the thumb and roll LEN or LOSS along the right column.

Try OPEN with LEN, OPEN with LOSS. Release the grip to read the marks. Closest simultaneous clearance in mm is iHOLE / sOPEN · 5.32 / 0.1.

Patch top to bottom at left. IN → PITCH → HOLE → OUT → VENT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put the right hand on OPEN. Reach across to LEN above the fan of leads. Set LOSS separately before returning to the stroke.

Try OPEN with LEN, OPEN with LOSS. Release the grip to read the marks. Closest simultaneous clearance in mm is iHOLE / iPITCH · 1.27 / 0.1.

Patch left to right below the hands. IN → PITCH → HOLE → OUT → VENT. Drop leads vertically. Vertical leads cover 45.8% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C36 signal trace](../../C36/P177-A.md) · [All 186 fitted instances](../../C36/P177-A.csv) · [BOM](../../C36/P177-A-bom.md)

Parsed circuit digest `b2a1f970c79c7f32e5e8f043ae45141d382305022ae59cc5c3b0b7a82b9741e0`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iPITCH | tipPITCH | PITCH | Transpose root before tuning compensation | 5.45, 41.5 | 16.47, 108 |
| kLEN | partkLEN | LEN | Shorten tube from 110 to 550 Hz sealed | 36.02, 19.0 | 9.5, 20 |
| sOPEN | partsOPEN | OPEN | Set shunt fraction 0…1 | 21.27, 57 | 49.48, 53 |
| kLOSS | partkLOSS | LOSS | Shorten amplitude T60 from 3 to 0.1 s | 36.02, 103.0 | 32.48, 74 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 86.5 | 39.01, 108 |
| iHOLE | tipHOLE | HOLE | Offset aperture by ±0.5 | 5.45, 64.0 | 27.74, 108 |
| oVENT | partoVENT | VENT | Side radiation alone | 5.45, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLEN / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iHOLE / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iHOLE / iPITCH · 22.5 / 13.68 | — |
| drape | iHOLE / sOPEN · 8.32 / 0.1 | iHOLE / kLOSS · 23.328816 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sOPEN OPEN / oOUT OUT · 3.6 / 0.05 | iPITCH PITCH / iHOLE HOLE · 3.908 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | oVENT VENT / oVENT · 0.6044 / 0.05 |
| motion | kLEN / sOPEN · 17.763189 / 0.1 | kLOSS / sOPEN · 8.5961 / 0.1 |
| plug | iHOLE / sOPEN · 7.47 / 0.1 | iHOLE / iPITCH · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iHOLE / sOPEN · 5.32 / 0.1 | iHOLE / iPITCH · 1.27 / 0.1 |
| screw | kLEN / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sOPEN / kLOSS · 41.999008 / 0 | sOPEN / kLEN · 42.338505 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | legend · oVENT VENT / kLOSS · -6.0 / 0.05 | column · iHOLE / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kLEN / neighbour · -4.8959 / 0.05 | column · iHOLE / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kLEN / neighbour · -3.8698 / 0.05 | column · iHOLE / iPITCH · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | adjacent · kLEN / neighbour · -2.8438 / 0.05 | column · iHOLE / iPITCH · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | adjacent · kLEN / neighbour · -1.7849 / 0.05 | column · iHOLE / iPITCH · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | adjacent · kLEN / neighbour · -0.7301 / 0.05 | column · iHOLE / iPITCH · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iHOLE / iPITCH · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kLEN / neighbour · -0.3527 / 0.05 |
