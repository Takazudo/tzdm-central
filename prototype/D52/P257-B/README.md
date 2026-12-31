# P257-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can I keep a syllable’s resonance while moving its excitation from a pulse to breath? Feed sustained vowels into IN, leave VOCT grounded, set ORDER six and ROOT 110 Hz. Start at 20% BREATH. Apply an impulse to EXC at full BLEND. Keep the model order readable while opening breath.

Choose Compact at 8 HP. It saves 2 HP. Keep BREATH with ORDER between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put BREATH with ORDER across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, keep the model order readable while opening breath. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p257-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep BREATH with ORDER between the left cable exits and the setup column. Follow the thumb vertically.

Try BREATH with ORDER. Release the grip to read the marks. Closest simultaneous clearance in mm is iEXC / sBREATH · 0.3 / 0.1.

Patch top to bottom at left. IN → VOCT → EXC → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put BREATH with ORDER across the centre stroke. Approach from the side and let leads fall below both wrists.

Try BREATH with ORDER. Release the grip to read the marks. Closest simultaneous clearance in mm is kORDER / sBREATH · 1.55 / 0.1.

Patch left to right below the hands. IN → VOCT → EXC → OUT. Drop leads vertically. Vertical leads cover 40.6% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C52 signal trace](../../C52/P257-B.md) · [All 183 fitted instances](../../C52/P257-B.csv) · [BOM](../../C52/P257-B-bom.md)

Parsed circuit digest `e1e96b54298c5b43b45e7206f75f166c508cdad4a5ea58ae36cdc932201b1c13`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 19.0 | 5.55, 107 |
| iVOCT | tipVOCT | VOCT | Tune excitation | 5.45, 49.0 | 18.683, 107 |
| kORDER | partkORDER | ORDER | Choose predictor length | 31.05, 24 | 9.2, 35 |
| sBREATH | partsBREATH | BREATH | Replace pitch with noise | 16.25, 64 | 25.25, 42 |
| kROOT | partkROOT | ROOT | Set pulse frequency | 31.05, 60 | 41.3, 59 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 109.0 | 44.95, 107 |
| iEXC | tipEXC | EXC | External excitation | 5.45, 79.0 | 31.817, 107 |
| kBLEND | partkBLEND | BLEND | Replace local drive | 31.05, 96 | 9.2, 78 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kBLEND / neighbour · 0.25 / 0.05 | kBLEND / neighbour · 0.2 / 0.05 |
| body | iEXC / support · 0.6 / 0.05 | iIN / support · 0.7 / 0.05 |
| column | iEXC / iVOCT · 30.0 / 13.68 | — |
| drape | iEXC / sBREATH · 3.3 / 0.1 | iIN / kBLEND · 18.228796 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sBREATH BREATH / iEXC EXC · 10.726 / 0.05 | iVOCT VOCT / iEXC EXC · 6.9492 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iVOCT VOCT / iVOCT · 0.6044 / 0.05 |
| motion | kROOT / sBREATH · 5.45 / 0.1 | kORDER / sBREATH · 6.7 / 0.1 |
| plug | iEXC / sBREATH · 2.45 / 0.1 | iEXC / oOUT · 3.133 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iEXC / sBREATH · 0.3 / 0.1 | kORDER / sBREATH · 1.55 / 0.1 |
| screw | oOUT / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sBREATH / kORDER · 47.802076 / 0 | sBREATH / kORDER · 77.565259 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.4 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sBREATH · -9.0281 / 0.1 | column · iEXC / iIN · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sBREATH · -7.1551 / 0.1 | column · iEXC / iVOCT · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sBREATH · -5.3188 / 0.1 | column · iEXC / iVOCT · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kROOT / sBREATH · -3.4827 / 0.1 | column · iEXC / iVOCT · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kROOT / sBREATH · -1.5876 / 0.1 | column · iEXC / iVOCT · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kORDER / sBREATH · -1.6918 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kBLEND / neighbour · -0.7437 / 0.05 |
