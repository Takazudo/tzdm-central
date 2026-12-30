# P137-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Skip the initial transient with START. Pull END back on a short CH, then kill a long OH early. Pin the start with one finger and shorten END with the other. Early exhaustion can truncate a long OHD setting. CH and OH take adjacent jacks. CH must win coincident strikes and close an open tail. Read CHD and OHD as decay controls. ACC latches strength.

Choose Compact at 8 HP. It saves 3 HP. Start at the stacked decays. Drop to RATE and move START independently of TONE. Play changes the grip sequence. Reserve the left lane for START. Read pitch and tone across the top, both decays across the bottom.

## Try to reject the choice

At maximum START and minimum END, retrigger CH then assert CHOKE. Reject if the hand turns RATE or the head crosses its clamp.

[Image assessment](../review.md#p137-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Start at the stacked decays. Drop to RATE and move START independently of TONE.

Try RATE with START, CHD with OHD, START with OHD, END with START. Release the grip to read the marks. Closest simultaneous clearance in mm is kOHD / sSTART · 0.25 / 0.1.

Patch top to bottom at left. CH → OH → ACC → CHOKE → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 11 HP · 55.48 × 128.5 mm

Reserve the left lane for START. Read pitch and tone across the top, both decays across the bottom.

Try RATE with START, CHD with OHD, START with OHD, END with START. Release the grip to read the marks. Closest simultaneous clearance in mm is kCHD / kOHD · 0.74 / 0.1.

Patch left to right below the hands. CH → OH → ACC → CHOKE → OUT. Drop leads vertically. Vertical leads cover 43.1% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C28 signal trace](../../C28/P137-B.md) · [All 201 fitted instances](../../C28/P137-B.csv) · [BOM](../../C28/P137-B-bom.md)

Parsed circuit digest `f418893b27bcf1229bf25b2fa3dce5b09aff2569789a258b2c0c21c88f998480`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iCH | tipCH | CH | Start short articulation and retire open | 5.45, 19.0 | 5.4, 108 |
| iOH | tipOH | OH | Start long articulation | 5.45, 36 | 16.57, 108 |
| iACC | tipACC | ACC | Latch strike strength | 5.45, 64.0 | 27.74, 108 |
| kRATE | partkRATE | RATE | Increase read increment | 31, 60 | 26.74, 24 |
| sSTART | partsSTART | START | Skip the leading edge of either window | 16.25, 54 | 7, 53 |
| kCHD | partkCHD | CHD | Lengthen closed decay | 31, 19 | 26.74, 70 |
| kOHD | partkOHD | OHD | Lengthen open decay | 31, 39 | 45.48, 70 |
| kTONE | partkTONE | TONE | Open the reconstruction low-pass | 31, 101 | 45.48, 20 |
| oOUT | partoOUT | OUT | Main mono audio | 5.45, 109.0 | 50.08, 108 |
| iCHOKE | tipCHOKE | CHOKE | Kill and inhibit while high | 5.45, 86.5 | 38.91, 108 |
| kEND | partkEND | END | Extend the selected window | 31, 81 | 26.74, 47 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kCHD / neighbour · 0.3 / 0.05 | iCH / neighbour · 0.4 / 0.05 |
| body | iACC / support · 0.6 / 0.05 | iCH / support · 0.55 / 0.05 |
| column | iCH / iOH · 17.0 / 13.68 | — |
| drape | iACC / sSTART · 3.3 / 0.1 | iACC / kCHD · 27.013156 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSTART START / iCHOKE CHOKE · 3.1788 / 0.05 | iCHOKE CHOKE / iACC ACC · 3.7888 / 0.05 |
| legend | iCH CH / iCH · 0.6716 / 0.05 | oOUT OUT / oOUT · 0.6404 / 0.05 |
| motion | kOHD / sSTART · 5.4 / 0.1 | kCHD / kOHD · 6.74 / 0.1 |
| plug | iACC / sSTART · 2.45 / 0.1 | iACC / iCHOKE · 1.17 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kOHD / sSTART · 0.25 / 0.1 | kCHD / kOHD · 0.74 / 0.1 |
| screw | kCHD / M3-1 · 4.0 / 0.05 | kTONE / M3-1 · 5.002918 / 0.05 |
| span | kEND / sSTART · 60.249302 / 0 | sSTART / kOHD · 54.792701 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 44.68 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 4 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kOHD / sSTART · -7.1799 / 0.1 | column · iACC / iCH · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kOHD / sSTART · -5.3498 / 0.1 | column · iACC / iCHOKE · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kOHD / sSTART · -3.5199 / 0.1 | column · iACC / iCHOKE · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kOHD / sSTART · -1.6312 / 0.1 | column · iACC / iCHOKE · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iACC / iCHOKE · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iACC / iCHOKE · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kCHD / kOHD · -0.9422 / 0.1 |
