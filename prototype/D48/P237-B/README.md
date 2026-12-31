# P237-B · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can two drifting loops meet for exactly five steps in thirteen? Feed unlike attacks to A and B. Set LEN 64, WEAVE five and SEAM eight. Pulse STEP. Set REV and SLIP 127. Increase the B quota while lengthening the seam.

Choose Compact at 8 HP. It saves 2 HP. Keep WEAVE with SEAM between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put WEAVE with SEAM across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, increase the B quota while lengthening the seam. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p237-b) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep WEAVE with SEAM between the left cable exits and the setup column. Follow the thumb vertically.

Try WEAVE with SEAM. Release the grip to read the marks. Closest simultaneous clearance in mm is iSTEP / sWEAVE · 0.3 / 0.1.

Patch top to bottom at left. A → B → STEP → OUT. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 10 HP · 50.5 × 128.5 mm

Put WEAVE with SEAM across the centre stroke. Approach from the side and let leads fall below both wrists.

Try WEAVE with SEAM. Release the grip to read the marks. Closest simultaneous clearance in mm is kLEN / sWEAVE · 1.55 / 0.1.

Patch left to right below the hands. A → B → STEP → OUT. Drop leads vertically. Vertical leads cover 40.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C48 signal trace](../../C48/P237-B.md) · [All 186 fitted instances](../../C48/P237-B.csv) · [BOM](../../C48/P237-B-bom.md)

Parsed circuit digest `9b480d5176d5b647371acb484a9761c83fde027739df57f118a97a5b51a792f2`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iA | tipA | A | Analysis audio | 5.45, 19.0 | 5.55, 107 |
| iB | tipB | B | Analysis audio | 5.45, 49.0 | 18.683, 107 |
| iSTEP | tipSTEP | STEP | Advance mask | 5.45, 79.0 | 31.817, 107 |
| kLEN | partkLEN | LEN | Slice length | 31.05, 47 | 9.2, 59 |
| sWEAVE | partsWEAVE | WEAVE | Set B quota | 16.25, 70 | 25.25, 49 |
| kSEAM | partkSEAM | SEAM | Crossfade at switch | 31.05, 21 | 41.3, 33 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 109.0 | 44.95, 107 |
| kSLIP | partkSLIP | SLIP | Offset B start | 31.05, 73 | 41.3, 78 |
| tREV | swREV.panel | REV · FWD · REV | Reverse B reads | 31.05, 99 | 9.2, 24 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLEN / neighbour · 0.25 / 0.05 | kLEN / neighbour · 0.2 / 0.05 |
| body | iA / support · 0.6 / 0.05 | iA / support · 0.7 / 0.05 |
| column | iA / iB · 30.0 / 13.68 | — |
| drape | iA / sWEAVE · 3.3 / 0.1 | kSLIP / oOUT · 18.228796 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tREV FWD / tREV REV · 0.62675 / 0.05 | tREV FWD / tREV REV · 0.62675 / 0.05 |
| legend | tREV FWD / tREV · 0.10485 / 0.05 | tREV FWD / tREV · 0.10485 / 0.05 |
| motion | kSLIP / sWEAVE · 5.45 / 0.1 | kLEN / sWEAVE · 6.7 / 0.1 |
| plug | iSTEP / sWEAVE · 2.45 / 0.1 | iA / iB · 3.133 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iSTEP / sWEAVE · 0.3 / 0.1 | kLEN / sWEAVE · 1.55 / 0.1 |
| screw | kSEAM / M3-1 · 6.0 / 0.05 | iA / M3-2 · 10.5 / 0.05 |
| span | sWEAVE / kSEAM · 39.06744 / 0 | sWEAVE / kSEAM · 69.869315 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 39.4 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kSLIP / sWEAVE · -9.0281 / 0.1 | column · iA / iB · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kSLIP / sWEAVE · -7.1551 / 0.1 | column · iA / iB · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kSLIP / sWEAVE · -5.3188 / 0.1 | column · iA / iB · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kSLIP / sWEAVE · -3.4827 / 0.1 | column · iA / iB · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kSLIP / sWEAVE · -1.5876 / 0.1 | column · iA / iB · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | reach · kLEN / sWEAVE · -1.6918 / 0.1 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | adjacent · kLEN / neighbour · -0.7437 / 0.05 |
