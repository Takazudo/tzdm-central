# P194-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a ringing note climb without another strike? Set ROOT 220 Hz, GIVE 45°, LOSS 3 s and STEP one. Pulse IN once then send CLK only. Monitor OUT. Set GIVE 90° then pulse RST with CLK. Monitor LAST. Reset to zero and invalidate the last tap before handling any clock. RST vetoes the coincident transfer. Subsequent clock taps destination after rotation.

Choose Compact at 8 HP to save 3 HP. Run leads down the left seam. Hold GIVE with the thumb and roll ROOT or STEP along the right column. Try Play for two independent hands. Put the right hand on GIVE. Reach across to ROOT above the fan of leads. Set STEP separately before returning to the stroke. Prefer to track the transferred pitch alone.

## Try to reject the choice

With all leads hanging, sweep GIVE to both ends while operating STEP. Reject a snag, hidden legend or unintended change. Reject a reset click, changed stored energy or LAST feed before the next clock. Expect index one after it.

[Image assessment](../review.md#p194-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run leads down the left seam. Hold GIVE with the thumb and roll ROOT or STEP along the right column.

Try GIVE with ROOT, GIVE with STEP. Release the grip to read the marks. Closest simultaneous clearance in mm is kLOSS / sGIVE · 0.25 / 0.1.

Patch top to bottom at left. IN → CLK → RST → OUT → LAST. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put the right hand on GIVE. Reach across to ROOT above the fan of leads. Set STEP separately before returning to the stroke.

Try GIVE with ROOT, GIVE with STEP. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / iIN · 1.27 / 0.1.

Patch left to right below the hands. IN → CLK → RST → OUT → LAST. Drop leads vertically. Vertical leads cover 41.5% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C39 signal trace](../../C39/P194-A.md) · [All 190 fitted instances](../../C39/P194-A.csv) · [BOM](../../C39/P194-A-bom.md)

Parsed circuit digest `540d9bac223aacdb632b99d9b6fccc9062829368856dbee95244ba61025d590e`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iCLK | tipCLK | CLK | Transfer motion on each edge | 5.45, 41.5 | 16.47, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 31.0, 19.0 | 9.5, 20 |
| sGIVE | partsGIVE | GIVE | Set transfer angle 0…90 degrees | 16.25, 57 | 49.48, 53 |
| kLOSS | partkLOSS | LOSS | Shorten amplitude T60 from 3 to 0.1 s | 31.0, 61.0 | 32.48, 74 |
| kSTEP | partkSTEP | STEP | Advance address 1…3 positions | 31.0, 103.0 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 86.5 | 39.01, 108 |
| iRST | tipRST | RST | Reset address without striking | 5.45, 64.0 | 27.74, 108 |
| oLAST | partoLAST | LAST | Last destination alone | 5.45, 109.0 | 50.28, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLOSS / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iCLK / iIN · 22.5 / 13.68 | — |
| drape | iCLK / sGIVE · 3.3 / 0.1 | iRST / kLOSS · 23.328816 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sGIVE GIVE / oOUT OUT · 0.126 / 0.05 | oOUT OUT / oLAST LAST · 5.4164 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kLOSS / sGIVE · 5.4 / 0.1 | kLOSS / sGIVE · 8.5961 / 0.1 |
| plug | iRST / sGIVE · 2.45 / 0.1 | iCLK / iIN · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kLOSS / sGIVE · 0.25 / 0.1 | iCLK / iIN · 1.27 / 0.1 |
| screw | kROOT / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sGIVE / kSTEP · 41.999008 / 0 | sGIVE / kROOT · 42.338505 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sGIVE · -9.0466 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sGIVE · -7.1799 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sGIVE · -5.3498 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOSS / sGIVE · -3.5199 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kLOSS / sGIVE · -1.6312 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iIN · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iIN · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kROOT / neighbour · -0.3527 / 0.05 |
