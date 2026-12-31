# P194-B · 9 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a ringing note climb without another strike? Set ROOT 220 Hz, GIVE 45°, LOSS 3 s and STEP one. Pulse IN once then send CLK only. Monitor OUT. Select REV and set LAG 20 ms. Latch a backward pair and apply θ/N per frame for N rounded frames. Ignore clocks while busy. Advance after the final increment.

Choose Compact at 9 HP to save 1 HP. Choose the next destination before transferring the motion. Start at ROOT, then pinch between GIVE and LAG in the left finger column. Find LAG 3 mm below the centre of GIVE. Try Play for two independent hands. Set ROOT at the top. Move GIVE with the left hand, keeping the other hand on LAG, 44 mm below the centre of GIVE. The low rail takes the leads outside both arcs. Keep for a gradual backward handoff.

## Try to reject the choice

With all leads hanging, sweep GIVE to both ends while operating LAG. Reject a snag, hidden legend or unintended change. At 48 kHz require 960 rotations ending on index five for STEP one. Reject any gain during a second clock inside the ramp.

[Image assessment](../review.md#p194-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 9 HP · 45.32 × 128.5 mm

Choose the next destination before transferring the motion. Start at ROOT, then pinch between GIVE and LAG in the left finger column. Find LAG 3 mm below the centre of GIVE.

Try GIVE with ROOT, GIVE with LAG. Release the grip to read the marks. Closest simultaneous clearance in mm is kLAG / sGIVE · 0.25 / 0.1.

Patch top to bottom at right. IN → CLK → OUT. Drop leads vertically. Vertical leads cover 18.7% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Set ROOT at the top. Move GIVE with the left hand, keeping the other hand on LAG, 44 mm below the centre of GIVE. The low rail takes the leads outside both arcs.

Try GIVE with ROOT, GIVE with LAG. Release the grip to read the marks. Closest simultaneous clearance in mm is kLOSS / tDIR · 2.3 / 0.1.

Patch left to right below the hands. IN → CLK → OUT. Drop leads vertically. Vertical leads cover 16.7% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C39 signal trace](../../C39/P194-B.md) · [All 183 fitted instances](../../C39/P194-B.csv) · [BOM](../../C39/P194-B-bom.md)

Parsed circuit digest `381ce2492060f3ec6f67db7e150248fd6e02738fe2340a9b144ec682f4067a6f`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 39.87, 19.0 | 5.2, 108 |
| iCLK | tipCLK | CLK | Transfer motion on each edge | 39.87, 64.0 | 25.25, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 9.3, 27 | 41.0, 20 |
| sGIVE | partsGIVE | GIVE | Set transfer angle 0…90 degrees | 24.05, 81 | 6.0, 38 |
| kLOSS | partkLOSS | LOSS | Shorten amplitude T60 from 3 to 0.1 s | 9.3, 46 | 41.0, 45 |
| kSTEP | partkSTEP | STEP | Advance address 1…3 positions | 9.3, 65 | 23.0, 32 |
| oOUT | partoOUT | OUT | Main body mix | 39.87, 109.0 | 45.3, 108 |
| tDIR | swDIR.panel | DIR · FWD · REV | Choose forward or reverse | 9.3, 103 | 41.0, 64 |
| kLAG | partkLAG | LAG | Spread rotation over 1…20 ms | 9.3, 84 | 23.0, 82 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLAG / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.35 / 0.05 |
| column | iCLK / iIN · 45.0 / 13.68 | — |
| drape | iCLK / sGIVE · 8.32 / 0.1 | iCLK / kLAG · 15.097174 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tDIR FWD / tDIR DIR · 0.71475 / 0.05 | tDIR FWD / tDIR DIR · 0.71475 / 0.05 |
| legend | tDIR FWD / tDIR · 0.10485 / 0.05 | tDIR FWD / tDIR · 0.10485 / 0.05 |
| motion | kLAG / sGIVE · 5.4 / 0.1 | kSTEP / sGIVE · 7.65 / 0.1 |
| plug | iCLK / sGIVE · 7.566498 / 0.1 | iCLK / iIN · 10.05 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kLAG / sGIVE · 0.25 / 0.1 | kLOSS / tDIR · 2.3 / 0.1 |
| screw | iIN / M3-1 · 8.0 / 0.05 | kROOT / M3-1 · 5.0 / 0.05 |
| span | sGIVE / kROOT · 34.196575 / 0 | sGIVE / kLAG · 43.359409 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 40.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kLAG / sGIVE · -9.6506 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kLAG / sGIVE · -7.9907 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kLAG / sGIVE · -6.3634 / 0.1 | reach · kSTEP / sGIVE · -6.0842 / 0.1 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kLAG / sGIVE · -4.7361 / 0.1 | reach · kSTEP / sGIVE · -4.401 / 0.1 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kLAG / sGIVE · -3.0567 / 0.1 | reach · kSTEP / sGIVE · -2.6639 / 0.1 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | reach · kLAG / sGIVE · -1.3839 / 0.1 | adjacent · kLOSS / neighbour · -1.4188 / 0.05 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kLOSS / neighbour · -0.4745 / 0.05 |
