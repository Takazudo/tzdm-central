# P194-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a ringing note climb without another strike? Set ROOT 220 Hz, GIVE 45°, LOSS 3 s and STEP one. Pulse IN once then send CLK only. Monitor OUT. Select REV and set LAG 20 ms. Latch a backward pair and apply θ/N per frame for N rounded frames. Ignore clocks while busy. Advance after the final increment.

Choose Compact at 8 HP to save 2 HP. Run leads down the left seam. Hold GIVE with the thumb and roll ROOT or LAG along the right column. Try Play for two independent hands. Put the right hand on GIVE. Reach across to ROOT above the fan of leads. Set LAG separately before returning to the stroke. Keep for a gradual backward handoff.

## Try to reject the choice

With all leads hanging, sweep GIVE to both ends while operating LAG. Reject a snag, hidden legend or unintended change. At 48 kHz require 960 rotations ending on index five for STEP one. Reject any gain during a second clock inside the ramp.

[Image assessment](../review.md#p194-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Run leads down the left seam. Hold GIVE with the thumb and roll ROOT or LAG along the right column.

Try GIVE with ROOT, GIVE with LAG. Release the grip to read the marks. Closest simultaneous clearance in mm is kSTEP / sGIVE · 0.25 / 0.1.

Patch top to bottom at left. IN → CLK → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put the right hand on GIVE. Reach across to ROOT above the fan of leads. Set LAG separately before returning to the stroke.

Try GIVE with ROOT, GIVE with LAG. Release the grip to read the marks. Closest simultaneous clearance in mm is kLAG / kLOSS · 1.697716 / 0.1.

Patch left to right below the hands. IN → CLK → OUT. Drop leads vertically. Vertical leads cover 16.7% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C39 signal trace](../../C39/P194-B.md) · [All 183 fitted instances](../../C39/P194-B.csv) · [BOM](../../C39/P194-B-bom.md)

Parsed circuit digest `c69c7be7804de8ace15e7e54af160dd242e1a1256a1e61eadca80d0ac2528052`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.45, 19.0 | 5.2, 108 |
| iCLK | tipCLK | CLK | Transfer motion on each edge | 5.45, 64.0 | 25.25, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 31.0, 19.0 | 9.5, 20 |
| sGIVE | partsGIVE | GIVE | Set transfer angle 0…90 degrees | 16.25, 57 | 44.5, 53 |
| kLOSS | partkLOSS | LOSS | Shorten amplitude T60 from 3 to 0.1 s | 31.0, 40.0 | 27.5, 74 |
| kSTEP | partkSTEP | STEP | Advance address 1…3 positions | 31.0, 61.0 | 9.5, 50 |
| oOUT | partoOUT | OUT | Main body mix | 5.45, 109.0 | 45.3, 108 |
| tDIR | swDIR.panel | DIR · FWD · REV | Choose forward or reverse | 31.0, 82.0 | 27.5, 34 |
| kLAG | partkLAG | LAG | Spread rotation over 1…20 ms | 31.0, 103.0 | 9.5, 82 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLAG / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iCLK / iIN · 45.0 / 13.68 | — |
| drape | iCLK / sGIVE · 3.3 / 0.1 | iIN / kLAG · 15.353178 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tDIR FWD / tDIR DIR · 0.71475 / 0.05 | tDIR FWD / tDIR DIR · 0.71475 / 0.05 |
| legend | tDIR FWD / tDIR · 0.10485 / 0.05 | tDIR FWD / tDIR · 0.10485 / 0.05 |
| motion | kSTEP / sGIVE · 5.4 / 0.1 | kLAG / kLOSS · 7.697716 / 0.1 |
| plug | iCLK / sGIVE · 2.45 / 0.1 | iCLK / iIN · 10.05 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSTEP / sGIVE · 0.25 / 0.1 | kLAG / kLOSS · 1.697716 / 0.1 |
| screw | kROOT / M3-1 · 4.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sGIVE / kLAG · 41.999008 / 0 | sGIVE / kROOT · 45.392429 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSTEP / sGIVE · -9.0466 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSTEP / sGIVE · -7.1799 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSTEP / sGIVE · -5.3498 / 0.1 | reach · kLAG / kLOSS · -6.024853 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSTEP / sGIVE · -3.5199 / 0.1 | reach · kLAG / kLOSS · -4.645591 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSTEP / sGIVE · -1.6312 / 0.1 | reach · kLAG / kLOSS · -3.132047 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kLAG / kLOSS · -1.55819 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kLAG / neighbour · -0.4745 / 0.05 |
