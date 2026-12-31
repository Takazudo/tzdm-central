# P237-A · 8 HP choice

**Proposal on hold. Paper, fitting, real hands, hearing and hardware tests NOT RUN.**

Can two drifting loops meet for exactly five steps in thirteen? Feed unlike attacks to A and B. Set LEN 64, WEAVE five and SEAM eight. Pulse STEP. Drive RST at the phrase head and read BSEL. Increase the B quota while lengthening the seam.

Choose Compact at 8 HP. It saves 5 HP. Keep WEAVE with SEAM between the left cable exits and the setup column. Follow the thumb vertically. Play changes the grip sequence. Put WEAVE with SEAM across the centre stroke. Approach from the side and let leads fall below both wrists.

## Try to reject the choice

With every jack occupied, increase the B quota while lengthening the seam. Reject if a lead hides a required mark, the setup control moves or the paired grip cannot reach both stops.

[Image assessment](../review.md#p237-a) · [Hand model](../README.md) · [Paths, grips and track ends](study.json)

## Compact · 8 HP · 40.3 × 128.5 mm

Keep WEAVE with SEAM between the left cable exits and the setup column. Follow the thumb vertically.

Try WEAVE with SEAM. Release the grip to read the marks. Closest simultaneous clearance in mm is iRST / sWEAVE · 0.3 / 0.1.

Patch top to bottom at left. A → B → STEP → RST → OUT → BSEL. Drop leads vertically. Vertical leads cover 0.0% of the bottom title ink and no control legend. Read the version before patching.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cuts](Compact-cut.svg) · [Full patch](Compact-plugged.svg) · [50 mm reference sheet](Compact-print.svg)

## Play · 13 HP · 65.64 × 128.5 mm

Put WEAVE with SEAM across the centre stroke. Approach from the side and let leads fall below both wrists.

Try WEAVE with SEAM. Release the grip to read the marks. Closest simultaneous clearance in mm is iA / iB · 0.908 / 0.1.

Patch left to right below the hands. A → B → STEP → RST → OUT → BSEL. Drop leads vertically. Vertical leads cover 43.8% of the bottom title ink and no control legend. Read the version before patching.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cuts](Play-cut.svg) · [Full patch](Play-plugged.svg) · [50 mm reference sheet](Play-print.svg)

## Same fitted population

[C48 signal trace](../../C48/P237-A.md) · [All 190 fitted instances](../../C48/P237-A.csv) · [BOM](../../C48/P237-A-bom.md)

Parsed circuit digest `d70884879403feaabed8d662b521d14b9d5a8113d2631f8f3d569846a8de27e3`. No aliases. Positions are x, y in mm. Every part is upright. States read up then down.

| ID | Instance | Print and states | Function | Compact | Play |
| --- | --- | --- | --- | --- | --- |
| iA | tipA | A | Analysis audio | 5.45, 19.0 | 5.55, 107 |
| iB | tipB | B | Analysis audio | 5.45, 37.0 | 16.458, 107 |
| iSTEP | tipSTEP | STEP | Advance mask | 5.45, 55.0 | 27.366, 107 |
| kLEN | partkLEN | LEN | Slice length | 31.05, 88 | 9.2, 59 |
| sWEAVE | partsWEAVE | WEAVE | Set B quota | 16.25, 70 | 32.82, 49 |
| kSEAM | partkSEAM | SEAM | Crossfade at switch | 31.05, 32 | 56.44, 33 |
| oOUT | partoOUT | OUT | Resynthesized voice | 5.45, 91.0 | 49.182, 107 |
| iRST | tipRST | RST | Home both cursors | 5.45, 73.0 | 38.274, 107 |
| oBSEL | partoBSEL | BSEL | Indicate B selected | 5.45, 109.0 | 60.09, 107 |

## Limiting distances

Actual / required mm. Span is unused reach inside 105 mm. Feature reports the certified threshold. See records.json for each basis.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kLEN / neighbour · 0.25 / 0.05 | kLEN / neighbour · 0.2 / 0.05 |
| body | iA / support · 0.6 / 0.05 | iA / support · 0.7 / 0.05 |
| column | iA / iB · 18.0 / 13.68 | — |
| drape | iA / sWEAVE · 3.3 / 0.1 | iRST / sWEAVE · 35.596504 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sWEAVE WEAVE / oOUT OUT · 4.6948 / 0.05 | oOUT OUT / oBSEL BSEL · 5.0892 / 0.05 |
| legend | iA A / iA · 0.71 / 0.05 | oOUT OUT / oOUT · 0.6404 / 0.05 |
| motion | kLEN / sWEAVE · 5.703322 / 0.1 | kLEN / sWEAVE · 14.27 / 0.1 |
| plug | iRST / sWEAVE · 2.45 / 0.1 | iA / iB · 0.908 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iRST / sWEAVE · 0.3 / 0.1 | iA / iB · 0.908 / 0.1 |
| screw | oBSEL / M3-2 · 8.5 / 0.05 | iA / M3-2 · 10.5 / 0.05 |
| span | sWEAVE / kSEAM · 49.731542 / 0 | sWEAVE / kSEAM · 65.827728 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 90.0 / 12 | jack shoulders · 54.54 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Smaller widths

The optimistic rear-area bound is 3 HP. Both arrangements were compressed separately along x only. A failure excludes that placement. Odd proposed widths require a strip trial. Each cell gives the limiting failed check in mm.

| HP | Width and source | Compact | Play |
| --- | --- | --- | --- |
| 3 | 14.9 mm · architecture/dimensions.mdx · project panel table | reach · kLEN / sWEAVE · -8.375934 / 0.1 | column · iA / iB · 0.0 / 13.68 |
| 4 | 20.0 mm · architecture/dimensions.mdx · project panel table | reach · kLEN / sWEAVE · -6.657165 / 0.1 | column · iA / iB · 0.0 / 13.68 |
| 5 | 25.0 mm · architecture/dimensions.mdx · project panel table | reach · kLEN / sWEAVE · -4.915798 / 0.1 | column · iA / iB · 0.0 / 13.68 |
| 6 | 30.0 mm · architecture/dimensions.mdx · project panel table | reach · kLEN / sWEAVE · -3.144675 / 0.1 | column · iA / iB · 0.0 / 13.68 |
| 7 | 35.16 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | reach · kLEN / sWEAVE · -1.298009 / 0.1 | column · iA / iB · 0.0 / 13.68 |
| 8 | 40.3 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iA / iB · 0.0 / 13.68 |
| 9 | 45.32 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iA / iB · 0.0 / 13.68 |
| 10 | 50.5 mm · architecture/dimensions.mdx · project panel table | See chosen front above | column · iA / iB · 0.0 / 13.68 |
| 11 | 55.48 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip | See chosen front above | column · iA / iB · 0.0 / 13.68 |
| 12 | 60.6 mm · architecture/dimensions.mdx · project panel table | See chosen front above | adjacent · kLEN / neighbour · -0.5064 / 0.05 |
