# P033-B · Crackle Field

**Proposed instrument · physical hold · listening, hand and bench tests unrun.**

Keep WIDTH short, turn PAIR up until two cracks separate and raise REST to isolate each pair. Listen to GRAIN and count the two gates at TICKS.

PAIR sets the gap after the first close. REST starts only after the second close. Reject a third gate or a busy peak stealing the second opening.

**Red sliders** · SPARKS, REST, WIDTH. Brightness follows the physical setting (0–2.3 mA target). An external command leaves that indication alone. Glance at REST for the quiet setting and WIDTH for the open time. SPARKS shows a threshold command. Count events at TICKS.

**For the collection** · Choose B over Core for a double attack with a single colour. Count groups separately from gates when comparing density.

[Signal flow and 9 front roles](../../C07/P033-B.md) · [Proposed parts](../../C07/P033-B-bom.md) · [Instance list](../../C07/P033-B.csv) · [Electrical limits](../../C07/engineering.md#p033)

## Compare at equal height

Prefer Compact at 8 HP. PAIR sits on the left below the detector. COLOR stays on the right below WIDTH. It saves 4 HP against Play and 4 HP against the 12 HP sketch. Play offers a different reach. The low PAIR dial is under the timing pair. COLOR is at the top of the opposite column.

**Try on both** · Feed both CVs. Extend REST and turn COLOR with WIDTH fixed. Then vary PAIR alone and check that the inter-group silence still has the same minimum.

### Compact · 8 HP

40.3 × 128.5 mm · architecture/dimensions.mdx · project panel table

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
| adjacent | sSPARKS / neighbour · 0.4000 / 0.05 | kCOLOR / neighbour · 0.6000 / 0.05 |
| body | sSPARKS / support · 1.0500 / 0.05 | iR-CV / support · 1.6500 / 0.05 |
| column | iR-CV / oGRAIN · 19.0000 / 13.68 | iR-CV / oTICKS · 30.6660 / 13.68 |
| drape | iS-CV / kPAIR · 9.3961 / 0.1 | iR-CV / sSPARKS · 9.0000 / 0.1 |
| feature | white / thin · 0.1500 / 0.15 | white / thin · 0.1500 / 0.15 |
| label | sSPARKS SPARKS / sREST REST · 2.9984 / 0.05 | sSPARKS SPARKS / oTICKS TICKS · 4.0118 / 0.05 |
| legend | iR-CV R-CV / iR-CV · 0.6044 / 0.05 | iS-CV S-CV / iS-CV · 0.6044 / 0.05 |
| motion | sREST / sSPARKS · 4.8000 / 0.1 | kCOLOR / sREST · 5.6500 / 0.1 |
| pitch | sREST / sSPARKS · 11.5000 / 9.7 | sREST / sSPARKS · 13.0000 / 9.7 |
| plug | oGRAIN / oTICKS · 6.5000 / 0.1 | iR-CV / sSPARKS · 8.1500 / 0.1 |
| print | white / edge · 0.6000 / 0.6 | white / edge · 0.6000 / 0.6 |
| reach | sREST / sSPARKS · 0.5000 / 0.1 | kCOLOR / sREST · 0.5000 / 0.1 |
| screw | oTICKS / M3-2 · 7.9626 / 0.05 | oGRAIN / M3-2 · 7.5000 / 0.05 |
| span | sREST / kCOLOR · 51.2522 / 0 | sREST / kCOLOR · 72.1281 / 0 |
| strip | M3 / rail · 2.5050 / 0 | M3 / rail · 2.4950 / 0 |
| support | jack shoulders · 30.6105 / 12 | jack shoulders · 92.0000 / 12 |
| web | M3-1 / edge · 0.9050 / 0.8 | M3-1 / edge · 0.9050 / 0.8 |

## Narrower faces

At 4 HP the rectangles first fit by total area, ignoring gaps. Three side-by-side fingers and seam allowances need 33.3 mm. The 30 mm face at 6 HP cannot take the row. Each trial below changes x centres in proportion to the face and keeps y, bodies, hands and print fixed. It rules out that arrangement alone.

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iR-CV / iS-CV fails column. | 0.0000 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). kCOLOR / kPAIR fails reach. | -5.5931 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). kCOLOR / kPAIR fails reach. | -3.1117 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sREST / sSPARKS fails reach. | -0.9668 / 0.1 |
