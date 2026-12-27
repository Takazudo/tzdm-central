# P033-A · Crackle Field

**Proposed instrument · physical hold · listening, hand and bench tests unrun.**

Set WIDTH once. Patch a field recording into SOURCE and listen to GRAIN while watching TICKS. Raise SPARKS until footfalls open the noise. Extend REST past the scuffs between steps.

Expect internal noise with the timing of the peaks. A sustained high level should open once and need a fresh rise. Reject repeated starts or audible recording bleed.

**Red sliders** · SPARKS, REST, WIDTH. Brightness follows the physical setting (0–2.3 mA target). An external command leaves that indication alone. Glance at REST for the quiet setting and WIDTH for the open time. SPARKS shows a threshold command. Count events at TICKS.

**For the collection** · Prefer A to Core for following footsteps. Return to internal detection by unplugging SOURCE when peaks are too small.

[Signal flow and 9 front roles](../../C07/P033-A.md) · [Proposed parts](../../C07/P033-A-bom.md) · [Instance list](../../C07/P033-A.csv) · [Electrical limits](../../C07/engineering.md#p033)

## Compare at equal height

Prefer Compact at 7 HP. SOURCE ends the upper socket row. Its rightward spacing leaves a window for GRAIN between two leads. It saves 5 HP against Play and 7 HP against the 14 HP sketch. Play offers a different reach. The long SOURCE name steps farther right than the other labels. It sits between the CVs and the two outputs.

**Try on both** · Fill both CVs, SOURCE and the outputs. Hold REST up as the other hand turns COLOR. Reject a hidden GRAIN name, a change of WIDTH or a mistaken pull on SOURCE.

### Compact · 7 HP

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

Enter S-CV and R-CV below the tracks and dress both down through the output row. Follow REST across to the slightly lower WIDTH, then down to COLOR.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 12 HP

60.6 × 128.5 mm · architecture/dimensions.mdx · project panel table

Dress detector and quiet leads down the left. Pair SPARKS with REST above the centre. Reach over to the right for WIDTH with COLOR above it.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Paths and finger pairs](study.json) · [Drawing review](../review.md) · [Comparison index](../README.md)

Both layouts retain every C07 label and circuit role. Check the 50 mm bar at 100% before judging reach. The straight leads miss the control names. Recheck with bent leads and the lower title in view.

## Limiting pairs

Values show actual / required mm under the [screen assumptions](../../panel-tools/README.md). Span is room left inside the 105 mm reach. Feature records the generator threshold.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iS-CV / neighbour · 0.0800 / 0.05 | kCOLOR / neighbour · 0.6000 / 0.05 |
| body | iS-CV / support · 0.2300 / 0.05 | iR-CV / support · 1.6500 / 0.05 |
| column | iR-CV / oGRAIN · 19.0000 / 13.68 | iR-CV / iS-CV · 23.0000 / 13.68 |
| drape | iR-CV / kCOLOR · 9.7425 / 0.1 | iR-CV / sSPARKS · 9.0000 / 0.1 |
| feature | white / thin · 0.1500 / 0.15 | white / thin · 0.1500 / 0.15 |
| label | sSPARKS SPARKS / sREST REST · 2.9984 / 0.05 | sSPARKS SPARKS / sREST REST · 4.6432 / 0.05 |
| legend | iR-CV R-CV / iR-CV · 0.6044 / 0.05 | iS-CV S-CV / iS-CV · 0.6044 / 0.05 |
| motion | sREST / sSPARKS · 4.8000 / 0.1 | kCOLOR / sREST · 5.6500 / 0.1 |
| pitch | sREST / sSPARKS · 11.5000 / 9.7 | sREST / sSPARKS · 13.0000 / 9.7 |
| plug | iR-CV / iS-CV · 2.0800 / 0.1 | iR-CV / sSPARKS · 8.1500 / 0.1 |
| print | white / edge · 0.6000 / 0.6 | white / edge · 0.6000 / 0.6 |
| reach | sREST / sSPARKS · 0.5000 / 0.1 | kCOLOR / sREST · 0.5000 / 0.1 |
| screw | oTICKS / M3-2 · 7.5663 / 0.05 | oGRAIN / M3-2 · 7.5000 / 0.05 |
| span | sREST / kCOLOR · 52.4859 / 0 | sREST / kCOLOR · 72.1281 / 0 |
| strip | M3 / rail · 2.4750 / 0 | M3 / rail · 2.4950 / 0 |
| support | jack shoulders · 26.8418 / 12 | jack shoulders · 92.0000 / 12 |
| web | M3-1 / edge · 0.9050 / 0.8 | M3-1 / edge · 0.9050 / 0.8 |

## Narrower faces

At 4 HP the rectangles first fit by total area, ignoring gaps. Three side-by-side fingers and seam allowances need 33.3 mm. The 30 mm face at 6 HP cannot take the row. Each trial below changes x centres in proportion to the face and keeps y, bodies, hands and print fixed. It rules out that arrangement alone.

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iR-CV / iS-CV fails column. | 0.0000 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iR-CV / iS-CV fails column. | 0.0000 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sREST / sSPARKS fails reach. | -1.1877 / 0.1 |
