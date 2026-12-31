# P250-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Will a hit just before the downbeat retain its push when a loop repeats? Feed taps into IN, beat pulses at 2 Hz into CLK, DIV two and LOOP eight. Raise REC for one turn. Monitor GATE at zero FIT. Switch EARLY to LATE at full AMT. Hold division steady as the groove tightens.

Choose Compact at 8 HP. It saves 3 HP. Keep FIT with DIV between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put FIT with DIV across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, hold division steady as the groove tightens. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p250-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep FIT with DIV between the left cable exits and the setup column. Follow the thumb vertically.

Try FIT with DIV. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / sFIT · 0.3 / 0.1.

Patch top to bottom at left. IN → CLK → REC → GATE → TIME. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put FIT with DIV across the centre stroke. Approach from the side and let leads fall below both wrists.

Try FIT with DIV. Release the grip to read the marks. Closest simultaneous clearance in mm is iCLK / iIN · 1.095 / 0.1.

Patch left to right below the hands. IN → CLK → REC → GATE → TIME. Drop leads vertically. Vertical leads cover 41.9% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C50 signal trace](../../C50/P250-B.md) · [All 191 fitted instances](../../C50/P250-B.csv) · [BOM](../../C50/P250-B-bom.md)

Parsed circuit digest `4f9da60a0c2530268a1a2e53669234ff0f27f6a839d2b45a84936286d0746252`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 19.0 | 5.55, 107 |
| iCLK | tipCLK | CLK | Define beat | 5.45, 41.5 | 16.645, 107 |
| iREC | tipREC | REC | Capture one loop | 5.45, 64.0 | 27.74, 107 |
| kDIV | partkDIV | DIV | Divide beat | 31.05, 21 | 46.28, 28 |
| sFIT | partsFIT | FIT | Tighten residuals | 16.25, 52 | 27.74, 42 |
| kLOOP | partkLOOP | LOOP | Set step count | 31.05, 47 | 9.2, 59 |
| oGATE | partoGATE | GATE | Timed replay | 5.45, 86.5 | 38.835, 107 |
| oTIME | partoTIME | TIME | Signed residual | 5.45, 109.0 | 49.93, 107 |
| tPUSH | swPUSH.panel | PUSH · EARLY · LATE | Select bias | 31.05, 73 | 46.28, 78 |
| kAMT | partkAMT | AMT | Apply bias | 31.05, 99 | 9.2, 24 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kAMT / neighbour · 0.25 / 0.05 | kAMT / neighbour · 0.2 / 0.05 |
| body | iCLK / support · 0.6 / 0.05 | iIN / support · 0.7 / 0.05 |
| column | iCLK / iIN · 22.5 / 13.68 | — |
| drape | iCLK / sFIT · 3.3 / 0.1 | oTIME / tPUSH · 19.556909 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tPUSH EARLY / tPUSH PUSH · 0.6419 / 0.05 | tPUSH EARLY / tPUSH PUSH · 0.6419 / 0.05 |
| legend | tPUSH LATE / tPUSH · 0.1499 / 0.05 | tPUSH LATE / tPUSH · 0.1499 / 0.05 |
| motion | kLOOP / sFIT · 5.45 / 0.1 | kDIV / sFIT · 9.19 / 0.1 |
| plug | iCLK / sFIT · 2.45 / 0.1 | iCLK / iIN · 1.095 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iCLK / sFIT · 0.3 / 0.1 | iCLK / iIN · 1.095 / 0.1 |
| screw | kDIV / M3-1 · 6.0 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sFIT / kDIV · 56.439702 / 0 | sFIT / kDIV · 70.369174 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.38 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kLOOP / sFIT · -9.0281 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOOP / sFIT · -7.1551 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOOP / sFIT · -5.3188 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOOP / sFIT · -3.4827 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kLOOP / sFIT · -1.5876 / 0.1 | column · iCLK / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iCLK / iIN · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iCLK / iIN · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kAMT / neighbour · -0.6258 / 0.05 |
