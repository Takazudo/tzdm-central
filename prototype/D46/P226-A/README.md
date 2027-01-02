# P226-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I replace just the last hit on a loop without erasing its pickup? Patch IN and quarter pulses to CLK at 150 BPM. Set LEN two, gate PUNCH over the last eighth and lift OVER on pass two. Monitor OUT. Send RST with a punch and check END against CLK. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs. Set LEN before punching and pull OVER toward MIX to check the stored pass. Trace the cable path first. Try OVER with LEN, OVER with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kLEN / sOVER · 0.25 / 0.1.

Choose Compact at 8 HP. It saves 5 HP. Sweep FADE beside RET, above the send hand. Reach down the right column from DELAY to MIX. Play changes the grip sequence. Sweep FADE between DELAY at upper left and MIX at lower right. Patch the return below both.

## Try to reject the choice

Reject if either hand grazes a lead, masks the end scale or moves MIX unintentionally. Reject changed words outside two disjoint punches or a period other than 800 ms at the starting tempo. Reject a stale hit or a spurious END at reset.

[Image assessment](../review.md#p226-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Sweep FADE beside RET, above the send hand. Reach down the right column from DELAY to MIX.

Try OVER with LEN, OVER with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is kLEN / sOVER · 0.25 / 0.1.

Patch top to bottom at left. PUNCH → IN → RST → OUT → END → CLK. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Sweep FADE between DELAY at upper left and MIX at lower right. Patch the return below both.

Try OVER with LEN, OVER with MIX. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / iPUNCH · 1.008 / 0.1.

Patch left to right below the hands. IN → PUNCH → CLK → RST → OUT → END. Drop leads vertically. Vertical leads cover 42.5% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C46 signal trace](../../C46/P226-A.md) · [All 194 fitted instances](../../C46/P226-A.csv) · [BOM](../../C46/P226-A-bom.md)

Parsed circuit digest `c054bbc4cae8abc944d517561d56f6574934354d0aaf6566c2c6284e08b52bf2`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Live programme | 5.45, 37.0 | 5.3, 108 |
| iPUNCH | tipPUNCH | PUNCH | Enable overdub | 5.45, 19.0 | 16.308, 108 |
| iCLK | tipCLK | CLK | Quarter edge | 5.45, 109.0 | 27.316, 108 |
| kLEN | partkLEN | LEN | Loop quarters | 31, 20 | 9.3, 21 |
| sOVER | partsOVER | OVER | New fraction | 16.25, 34 | 32.82, 45 |
| kMIX | partkMIX | MIX | Fade dry to wet | 31, 96 | 56.34, 77 |
| oOUT | partoOUT | OUT | Insert after MIX | 5.45, 73.0 | 49.332, 108 |
| iRST | tipRST | RST | Cancel loop | 5.45, 55.0 | 38.324, 108 |
| oEND | partoEND | END | Wrap cue | 5.45, 91.0 | 60.34, 108 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLEN / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.3 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.45 / 0.05 |
| column | iCLK / oEND · 18.0 / 13.68 | — |
| drape | iIN / sOVER · 3.3 / 0.1 | kMIX / oEND · 20.256999 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sOVER OVER / iRST RST · 4.7788 / 0.05 | iPUNCH PUNCH / iCLK CLK · 3.9052 / 0.05 |
| legend | iPUNCH PUNCH / iPUNCH · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kLEN / sOVER · 5.4 / 0.1 | kLEN / sOVER · 15.744878 / 0.1 |
| plug | iIN / sOVER · 2.45 / 0.1 | iCLK / iPUNCH · 1.008 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kLEN / sOVER · 0.25 / 0.1 | iCLK / iPUNCH · 1.008 / 0.1 |
| screw | kLEN / M3-1 · 5.0 / 0.05 | iIN / M3-2 · 9.5 / 0.05 |
| span | sOVER / kMIX · 26.354434 / 0 | sOVER / kMIX · 52.219768 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 55.04 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kLEN / sOVER · -9.0466 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kLEN / sOVER · -7.1799 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kLEN / sOVER · -5.3498 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kLEN / sOVER · -3.5199 / 0.1 | column · iCLK / iPUNCH · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kLEN / sOVER · -1.6312 / 0.1 | column · iCLK / iPUNCH · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iPUNCH · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iPUNCH · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iPUNCH · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iPUNCH · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kLEN / neighbour · -0.4141 / 0.05 |
