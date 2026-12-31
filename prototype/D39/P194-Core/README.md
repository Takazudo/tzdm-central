# P194-Core · 6 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a ringing note climb without another strike? Set ROOT 220 Hz, GIVE 45°, LOSS 3 s and STEP one. Pulse IN once then send CLK only. Monitor OUT. Repeat CLK over the decaying chord. The first isolated source splits power equally. Occupied destinations can interfere but total energy falls.

Choose Compact at 6 HP to save 3 HP. Choose the next destination before transferring the motion. Start at ROOT, then pinch between GIVE and STEP in the left finger column. Find STEP 3 mm below the centre of GIVE. Try Play for two independent hands. Set ROOT at the top. Move GIVE with the left hand, keeping the other hand on STEP, 28 mm above the centre of GIVE. The low rail takes the leads outside both arcs. Keep for a clocked melodic tail with no retrigger.

## Try to reject the choice

With all leads hanging, sweep GIVE to both ends while operating STEP. Reject a snag, hidden legend or unintended change. Reject any increase above 10⁻¹² in squared norm after excitation stops over 10000 transfers, including full and zero angle.

[Image assessment](../review.md#p194-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 6 HP · 30.0 × 128.5 mm

Choose the next destination before transferring the motion. Start at ROOT, then pinch between GIVE and STEP in the left finger column. Find STEP 3 mm below the centre of GIVE.

Try GIVE with ROOT, GIVE with STEP. Release the grip to read the marks. Closest simultaneous clearance in mm is kSTEP / sGIVE · 0.4 / 0.1.

Patch left to right below the hands. IN → CLK → OUT. Drop leads vertically. Vertical leads cover 52.8% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 9 HP · 45.32 × 128.5 mm

Set ROOT at the top. Move GIVE with the left hand, keeping the other hand on STEP, 28 mm above the centre of GIVE. The low rail takes the leads outside both arcs.

Try GIVE with ROOT, GIVE with STEP. Release the grip to read the marks. Closest simultaneous clearance in mm is kROOT / kSTEP · 2.502497 / 0.1.

Patch left to right below the hands. IN → CLK → OUT. Drop leads vertically. Vertical leads cover 31.4% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C39 signal trace](../../C39/P194-Core.md) · [All 175 fitted instances](../../C39/P194-Core.csv) · [BOM](../../C39/P194-Core-bom.md)

Parsed circuit digest `54747072b0fccc6e10c072868340981e78f49f779e477dbcb676cbdf20490d72`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Inject external audio before resonance | 5.2, 104 | 5.2, 108 |
| iCLK | tipCLK | CLK | Transfer motion on each edge | 15.0, 108 | 22.66, 108 |
| kROOT | partkROOT | ROOT | Tune unloaded fundamental 110…550 Hz | 9.1, 19 | 35.82, 20 |
| sGIVE | partsGIVE | GIVE | Set transfer angle 0…90 degrees | 24.0, 36 | 6.0, 64 |
| kLOSS | partkLOSS | LOSS | Shorten amplitude T60 from 3 to 0.1 s | 9.1, 81 | 35.82, 53 |
| kSTEP | partkSTEP | STEP | Advance address 1…3 positions | 9.1, 39 | 23.0, 36 |
| oOUT | partoOUT | OUT | Main body mix | 24.8, 104 | 40.12, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLOSS / neighbour · 0.1 / 0.05 | iIN / neighbour · 0.2 / 0.05 |
| body | iCLK / iIN · 0.3 / 0.1 | iIN / support · 0.35 / 0.05 |
| drape | iIN / kLOSS · 12.328309 / 0.1 | iIN / sGIVE · 21.261128 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iCLK CLK · 4.586 / 0.05 | oOUT OUT / iCLK CLK · 12.246 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kSTEP / sGIVE · 5.55 / 0.1 | kROOT / kSTEP · 8.502497 / 0.1 |
| plug | iCLK / iIN · 0.584895 / 0.1 | iCLK / iIN · 7.46 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSTEP / sGIVE · 0.4 / 0.1 | kROOT / kSTEP · 2.502497 / 0.1 |
| screw | kROOT / M3-1 · 7.539095 / 0.05 | kROOT / M3-1 · 5.0 / 0.05 |
| span | sGIVE / kROOT · 69.47434 / 0 | sGIVE / kROOT · 38.66905 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 34.92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | column · iCLK / iIN · 4.0 / 13.68 | column · iCLK / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | column · iCLK / iIN · 4.0 / 13.68 | column · iCLK / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | column · iCLK / iIN · 4.0 / 13.68 | adjacent · kLOSS / neighbour · -3.7595 / 0.05 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kLOSS / neighbour · -2.7114 / 0.05 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kLOSS / neighbour · -1.6297 / 0.05 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kLOSS / neighbour · -0.5523 / 0.05 |
