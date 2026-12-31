# P248-Core · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can the sign and size of an octave error survive swapping a live pair? Patch 440 Hz to IN and 220 Hz to REF. Start SPAN 1500 cents, THR 0.9 and SMOOTH zero. Read CENTS only when LOCK is high. Swap the two inputs then mute one. Vary smoothing while keeping the span reference visible.

Choose Compact at 8 HP. It saves 2 HP. Keep SMOOTH with SPAN between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put SMOOTH with SPAN across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, vary smoothing while keeping the span reference visible. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p248-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep SMOOTH with SPAN between the left cable exits and the setup column. Follow the thumb vertically.

Try SMOOTH with SPAN. Release the grip to read the marks. Closest simultaneous clearance in mm is iREF / sSMOOTH · 0.3 / 0.1.

Patch top to bottom at left. IN → REF → CENTS → LOCK. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put SMOOTH with SPAN across the centre stroke. Approach from the side and let leads fall below both wrists.

Try SMOOTH with SPAN. Release the grip to read the marks. Closest simultaneous clearance in mm is kTHR / sSMOOTH · 1.55 / 0.1.

Patch left to right below the hands. IN → REF → CENTS → LOCK. Drop leads vertically. Vertical leads cover 29.2% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C50 signal trace](../../C50/P248-Core.md) · [All 175 fitted instances](../../C50/P248-Core.csv) · [BOM](../../C50/P248-Core-bom.md)

Parsed circuit digest `ebd0d3e1e9e11b2cf8483e7e0cdceec332d00b9c088c4a75d08242ffb58a717c`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 19.0 | 5.55, 107 |
| iREF | tipREF | REF | Analysis audio | 5.45, 49.0 | 18.683, 107 |
| kSPAN | partkSPAN | SPAN | Select bipolar range | 31.05, 32 | 41.3, 27 |
| sSMOOTH | partsSMOOTH | SMOOTH | Average signed cents | 16.25, 49 | 25.25, 54 |
| kTHR | partkTHR | THR | Require correlation | 31.05, 88 | 9.2, 59 |
| oCENTS | partoCENTS | CENTS | Signed deviation | 5.45, 79.0 | 31.817, 107 |
| oLOCK | partoLOCK | LOCK | Two reliable periods | 5.45, 109.0 | 44.95, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kSPAN / neighbour · 0.25 / 0.05 | kSPAN / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.7 / 0.05 |
| column | iIN / iREF · 30.0 / 13.68 | — |
| drape | iIN / sSMOOTH · 3.3 / 0.1 | iREF / sSMOOTH · 30.816941 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSMOOTH SMOOTH / oCENTS CENTS · 0.6332 / 0.05 | oLOCK LOCK / oCENTS CENTS · 5.3246 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kSPAN / sSMOOTH · 5.553104 / 0.1 | kTHR / sSMOOTH · 6.7 / 0.1 |
| plug | iREF / sSMOOTH · 2.45 / 0.1 | iIN / iREF · 3.133 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iREF / sSMOOTH · 0.3 / 0.1 | kTHR / sSMOOTH · 1.55 / 0.1 |
| screw | oLOCK / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sSMOOTH / kSPAN · 69.516166 / 0 | sSMOOTH / kSPAN · 59.804148 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.4 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSPAN / sSMOOTH · -8.755073 / 0.1 | column · iIN / iREF · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPAN / sSMOOTH · -6.9495 / 0.1 | column · iIN / iREF · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPAN / sSMOOTH · -5.153507 / 0.1 | column · iIN / iREF · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSPAN / sSMOOTH · -3.34458 / 0.1 | column · iIN / iREF · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSPAN / sSMOOTH · -1.469552 / 0.1 | column · iIN / iREF · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kTHR / sSMOOTH · -1.6918 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kSPAN / neighbour · -0.7437 / 0.05 |
