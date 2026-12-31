# P249-Core · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can one transient interrupt a bright sustained gate without threshold chatter? Alternate 500 Hz and 6 kHz bursts at IN. Set RATE one, EDGE 0.45 and HYST 0.05. Patch the three gates to separate envelopes. Move EDGE over a bright attack. Trim hysteresis while moving the flux boundary.

Choose Compact at 8 HP. It saves 3 HP. Keep EDGE with HYST between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put EDGE with HYST across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, trim hysteresis while moving the flux boundary. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p249-core) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep EDGE with HYST between the left cable exits and the setup column. Follow the thumb vertically.

Try EDGE with HYST. Release the grip to read the marks. Closest simultaneous clearance in mm is iSYNC / sEDGE · 0.3 / 0.1.

Patch top to bottom at left. IN → SYNC → AIR → BODY → HIT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Put EDGE with HYST across the centre stroke. Approach from the side and let leads fall below both wrists.

Try EDGE with HYST. Release the grip to read the marks. Closest simultaneous clearance in mm is iIN / iSYNC · 1.095 / 0.1.

Patch left to right below the hands. IN → SYNC → AIR → BODY → HIT. Drop leads vertically. Vertical leads cover 31.2% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C50 signal trace](../../C50/P249-Core.md) · [All 179 fitted instances](../../C50/P249-Core.csv) · [BOM](../../C50/P249-Core-bom.md)

Parsed circuit digest `a83e0fc68d514830a4cbdf242160704bdcec22aca7f28d7880d9bf9665a26077`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iIN | tipIN | IN | Analysis audio | 5.45, 19.0 | 5.55, 107 |
| iSYNC | tipSYNC | SYNC | Sample latest decision | 5.45, 41.5 | 16.645, 107 |
| kRATE | partkRATE | RATE | Set free interval | 31.05, 88 | 46.28, 59 |
| sEDGE | partsEDGE | EDGE | Set flux threshold | 16.25, 55 | 27.74, 54 |
| kHYST | partkHYST | HYST | Set switching margin | 31.05, 32 | 9.2, 29 |
| oAIR | partoAIR | AIR | Bright window | 5.45, 64.0 | 27.74, 107 |
| oBODY | partoBODY | BODY | Sustained window | 5.45, 86.5 | 38.835, 107 |
| oHIT | partoHIT | HIT | Rising window | 5.45, 109.0 | 49.93, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kHYST / neighbour · 0.25 / 0.05 | kHYST / neighbour · 0.2 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 0.7 / 0.05 |
| column | iIN / iSYNC · 22.5 / 13.68 | — |
| drape | iIN / sEDGE · 3.3 / 0.1 | oAIR / sEDGE · 30.25 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sEDGE EDGE / oBODY BODY · 2.1788 / 0.05 | oBODY BODY / oAIR AIR · 5.1862 / 0.05 |
| legend | iSYNC SYNC / sEDGE · 0.585252 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | kHYST / sEDGE · 7.356361 / 0.1 | kRATE / sEDGE · 9.19 / 0.1 |
| plug | iSYNC / sEDGE · 2.45 / 0.1 | iIN / iSYNC · 1.095 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iSYNC / sEDGE · 0.3 / 0.1 | iIN / iSYNC · 1.095 / 0.1 |
| screw | oHIT / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 10.5 / 0.05 |
| span | sEDGE / kHYST · 63.986557 / 0 | sEDGE / kHYST · 60.685283 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.38 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · iSYNC / sEDGE · -6.5069 / 0.1 | column · iIN / iSYNC · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · iSYNC / sEDGE · -5.1402 / 0.1 | column · iIN / iSYNC · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · iSYNC / sEDGE · -3.8003 / 0.1 | column · iIN / iSYNC · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · iSYNC / sEDGE · -2.4603 / 0.1 | column · iIN / iSYNC · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · iSYNC / sEDGE · -1.0775 / 0.1 | column · iIN / iSYNC · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iIN / iSYNC · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iIN / iSYNC · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kHYST / neighbour · -0.6258 / 0.05 |
