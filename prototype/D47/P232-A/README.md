# P232-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Will a noisy consonant unseat a held vowel? Feed voiced syllables into IN with VOCT grounded and ROOT 110 Hz. Start VOWEL at 25% and SMOOTH at 80 ms. Drive LOCK from a rest gate and CONF into a depth input. Lengthen the vowel transition while the other hand changes the blend.

Choose Compact at 8 HP. It saves 3 HP. Keep VOWEL with SMOOTH between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put VOWEL with SMOOTH across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, lengthen the vowel transition while the other hand changes the blend. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p232-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep VOWEL with SMOOTH between the left cable exits and the setup column. Follow the thumb vertically.

Try VOWEL with SMOOTH. Release the grip to read the marks. Closest simultaneous clearance in mm is iLOCK / sVOWEL · 0.3 / 0.1.

Patch top to bottom at left. IN → VOCT → LOCK → OUT → CONF. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put VOWEL with SMOOTH across the centre stroke. Approach from the side and let leads fall below both wrists.

Try VOWEL with SMOOTH. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iVOCT · 1.07 / 0.1.

Patch left to right below the hands. IN → VOCT → LOCK → OUT → CONF. Drop leads vertically. Vertical leads cover 44.6% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C47 signal trace](../../C47/P232-A.md) · [All 188 fitted instances](../../C47/P232-A.csv) · [BOM](../../C47/P232-A-bom.md)

Parsed circuit digest `db7267a79eec31823649232e2c651f045a3ee118229429560d1fb6b9dc9db581`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 19.0 | 5.6, 107 |
| iVOCT | tipVOCT | VOCT | Set fundamental | 5.45, 41.5 | 16.67, 107 |
| kROOT | partkROOT | ROOT | Tune base pitch | 31.05, 88 | 9.2, 60 |
| sVOWEL | partsVOWEL | VOWEL | Blend learned centres with open vowel | 16.25, 79 | 27.74, 54 |
| kSMOOTH | partkSMOOTH | SMOOTH | Set pole time | 31.05, 32 | 46.28, 32 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 86.5 | 38.81, 107 |
| iLOCK | tipLOCK | LOCK | Freeze centres while high | 5.45, 64.0 | 27.74, 107 |
| oCONF | partoCONF | CONF | Live concentration | 5.45, 109.0 | 49.88, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kROOT / neighbour · 0.25 / 0.05 | kROOT / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.75 / 0.05 |
| column | iIN / iVOCT · 22.5 / 13.68 | — |
| drape | iIN / sVOWEL · 3.3 / 0.1 | iLOCK / sVOWEL · 30.25 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sVOWEL VOWEL / oCONF CONF · 0.5804 / 0.05 | iVOCT VOCT / iLOCK LOCK · 3.8544 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iVOCT VOCT / iVOCT · 0.6044 / 0.05 |
| motion | kROOT / sVOWEL · 5.45 / 0.1 | kROOT / sVOWEL · 9.19 / 0.1 |
| plug | iLOCK / sVOWEL · 2.45 / 0.1 | iIN / iVOCT · 1.07 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iLOCK / sVOWEL · 0.3 / 0.1 | iIN / iVOCT · 1.07 / 0.1 |
| screw | oCONF / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sVOWEL / kSMOOTH · 41.014826 / 0 | sVOWEL / kSMOOTH · 63.391178 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.28 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sVOWEL · -9.0281 / 0.1 | column · iIN / iLOCK · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sVOWEL · -7.1551 / 0.1 | column · iIN / iLOCK · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sVOWEL · -5.3188 / 0.1 | column · iIN / iVOCT · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sVOWEL · -3.4827 / 0.1 | column · iIN / iVOCT · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kROOT / sVOWEL · -1.5876 / 0.1 | column · iIN / iVOCT · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iIN / iVOCT · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iVOCT · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kROOT / neighbour · -0.6258 / 0.05 |
