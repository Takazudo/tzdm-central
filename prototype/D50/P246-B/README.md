# P246-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can a missing kick leave a clock running without a single ghost doubling the tempo? Use a two hertz kick at IN, ARM high, LOW 0.08, TRUST 0.55 and RANGE 75 bpm. Patch CLK to a sequencer. Select HALF and apply maximum SWING. Hold the rate window while changing confidence.

Choose Compact at 8 HP. It saves 2 HP. Keep TRUST with RANGE between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put TRUST with RANGE across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, hold the rate window while changing confidence. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p246-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep TRUST with RANGE between the left cable exits and the setup column. Follow the thumb vertically.

Try TRUST with RANGE. Release the grip to read the marks. Closest simultaneous clearance in mm is iARM / sTRUST · 0.3 / 0.1.

Patch top to bottom at left. IN → ARM → CLK → CONF. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put TRUST with RANGE across the centre stroke. Approach from the side and let leads fall below both wrists.

Try TRUST with RANGE. Release the grip to read the marks. Closest simultaneous clearance in mm is kRANGE / sTRUST · 1.55 / 0.1.

Patch left to right below the hands. IN → ARM → CLK → CONF. Drop leads vertically. Vertical leads cover 42.8% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C50 signal trace](../../C50/P246-B.md) · [All 185 fitted instances](../../C50/P246-B.csv) · [BOM](../../C50/P246-B-bom.md)

Parsed circuit digest `f282c6e0f70a2cdf84423ddf6b6237e69ab628b082f2bc6ff2de91bc22f0b5da`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 19.0 | 5.55, 107 |
| iARM | tipARM | ARM | Enable prediction | 5.45, 49.0 | 18.683, 107 |
| kLOW | partkLOW | LOW | Reject small rises | 31.05, 47 | 9.2, 59 |
| sTRUST | partsTRUST | TRUST | Set minimum support | 16.25, 43 | 25.25, 42 |
| kRANGE | partkRANGE | RANGE | Set slow edge | 31.05, 21 | 41.3, 33 |
| oCLK | partoCLK | CLK | Forecast beat | 5.45, 79.0 | 31.817, 107 |
| oCONF | partoCONF | CONF | Current support fraction | 5.45, 109.0 | 44.95, 107 |
| tHALF | swHALF.panel | HALF · FULL · HALF | Retain alternate beats | 31.05, 73 | 41.3, 78 |
| kSWING | partkSWING | SWING | Delay odd retained beats | 31.05, 99 | 9.2, 24 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLOW / neighbour · 0.25 / 0.05 | kLOW / neighbour · 0.2 / 0.05 |
| body | iARM / support · 0.6 / 0.05 | iIN / support · 0.7 / 0.05 |
| column | iARM / iIN · 30.0 / 13.68 | — |
| drape | iARM / sTRUST · 3.3 / 0.1 | oCONF / tHALF · 19.556909 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tHALF FULL / tHALF HALF · 0.7725 / 0.05 | tHALF FULL / tHALF HALF · 0.7725 / 0.05 |
| legend | tHALF FULL / tHALF · 0.12465 / 0.05 | tHALF FULL / tHALF · 0.12465 / 0.05 |
| motion | kLOW / sTRUST · 5.45 / 0.1 | kRANGE / sTRUST · 6.7 / 0.1 |
| plug | iARM / sTRUST · 2.45 / 0.1 | iARM / iIN · 3.133 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iARM / sTRUST · 0.3 / 0.1 | kRANGE / sTRUST · 1.55 / 0.1 |
| screw | kRANGE / M3-1 · 6.0 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sTRUST / kRANGE · 64.917554 / 0 | sTRUST / kRANGE · 75.91968 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.4 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kLOW / sTRUST · -9.0281 / 0.1 | column · iARM / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOW / sTRUST · -7.1551 / 0.1 | column · iARM / iIN · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOW / sTRUST · -5.3188 / 0.1 | column · iARM / iIN · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kLOW / sTRUST · -3.4827 / 0.1 | column · iARM / iIN · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kLOW / sTRUST · -1.5876 / 0.1 | column · iARM / iIN · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kRANGE / sTRUST · -1.6918 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kLOW / neighbour · -0.7437 / 0.05 |
