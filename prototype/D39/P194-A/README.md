# P194-A · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a ringing note climb without another strike? Set ROOT 220 Hz, GIVE 45°, LOSS 3 s and STEP one. Pulse IN once then send CLK only. Monitor OUT. Set GIVE 90° then pulse RST with CLK. Monitor LAST. Reset to zero and invalidate the last tap before handling any clock. RST vetoes the coincident transfer. Subsequent clock taps destination after rotation.

Choose Compact at 9 HP to save 2 HP. Choose the next destination before transferring the motion. Start at ROOT, then pinch between GIVE and STEP in the right finger column. Find STEP 44 mm below the centre of GIVE. Try Play for two independent hands. Set ROOT at the top. Move GIVE with the right hand, keeping the other hand on STEP, 11 mm below the centre of GIVE. The low rail takes the leads outside both arcs. Prefer to track the transferred pitch alone.

## Try to reject the choice

With all leads hanging, sweep GIVE to both ends while operating STEP. Reject a snag, hidden legend or unintended change. Reject a reset click, changed stored energy or LAST feed before the next clock. Expect index one after it.

[Image assessment](../review.md#p194-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Choose the next destination before transferring the motion. Start at ROOT, then pinch between GIVE and STEP in the right finger column. Find STEP 44 mm below the centre of GIVE.

Try GIVE with ROOT, GIVE with STEP. Release the grip to read the marks. Closest simultaneous clearance in mm is kROOT / sGIVE · 0.504166 / 0.1.

Patch top to bottom at left. IN → CLK → RST → OUT → LAST. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Set ROOT at the top. Move GIVE with the right hand, keeping the other hand on STEP, 11 mm below the centre of GIVE. The low rail takes the leads outside both arcs.

Try GIVE with ROOT, GIVE with STEP. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / iIN · 1.27 / 0.1.

Patch left to right below the hands. IN → CLK → RST → OUT → LAST. Drop leads vertically. Vertical leads cover 41.5% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C39 signal trace](../../C39/P194-A.md) · [All 190 fitted instances](../../C39/P194-A.csv) · [BOM](../../C39/P194-A-bom.md)

Parsed circuit digest `974ddd68e798070dc5cd20a45e712408004da6454cdfaffa4a3b07fef262378f`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iCLK | tipCLK | CLK | Transfer motion on each edge | 5.45, 41.5 | 16.47, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 36.02, 19 | 9.5, 20 |
| sGIVE | partsGIVE | GIVE | Set transfer angle 0…90 degrees | 21.27, 37 | 49.48, 64 |
| kLOSS | partkLOSS | LOSS | Shorten amplitude T60 from 3 to 0.1 s | 36.02, 103 | 9.5, 45 |
| kSTEP | partkSTEP | STEP | Advance address 1…3 positions | 36.02, 81 | 32.48, 75 |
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
| drape | iCLK / sGIVE · 8.32 / 0.1 | oLAST / sGIVE · 21.261128 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sGIVE GIVE / iRST RST · 4.3428 / 0.05 | oOUT OUT / oLAST LAST · 5.4164 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kROOT / sGIVE · 5.654166 / 0.1 | kSTEP / sGIVE · 7.65 / 0.1 |
| plug | iCLK / sGIVE · 7.47 / 0.1 | iCLK / iIN · 1.27 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kROOT / sGIVE · 0.504166 / 0.1 | iCLK / iIN · 1.27 / 0.1 |
| screw | kROOT / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sGIVE / kSTEP · 43.941626 / 0 | sGIVE / kROOT · 33.52299 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 45.08 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sGIVE · -8.92513 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sGIVE · -7.433637 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sGIVE · -5.911242 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sGIVE · -4.356221 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kROOT / sGIVE · -2.730904 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sGIVE · -1.09871 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iIN · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kLOSS / neighbour · -0.3527 / 0.05 |
