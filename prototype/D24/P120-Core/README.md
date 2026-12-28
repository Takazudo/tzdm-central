# Heelprint · Core

**Proposal · physical hold · hand and hardware tests NOT RUN.**

Take A and DOWN to a bass voice and B and UP to a high ping. Play CLK by hand. Hold the third press, tune REL3, then let go. The bass should keep its original note as the answer changes.

Unlike a second sequencer, both voices use the same address. Changing the hold length places the ping without advancing the row.

Red light shows the V setting, dark at the foot. It does not follow the held A or B. Give CLK at least 6 ms high and low, keep REL steady through 2 ms after the fall and listen before storage drift matters. Reset clears both notes and the permission to answer.

**Curation.** Keep first for a player controlling phrasing with gate length. Listen for drift on the slowest answer.

## Compare the two fronts

Choose Compact at 11 HP. It saves 7 HP against Play and 1 HP against the first sketch. Find REL3 above and left of REL4, on the V3 line. The four tuning axes need 2 × 9.05 + 3 × 11.1 = 51.4 mm even with staggered grips.

Drop both pairs of voice leads below the tuning hand on Compact. Take the timing pair down the left of Play. Keep the V3 to REL3 axis clear.

**Try both arrangements.** With both pairs fitted, hold three and touch V3 while turning REL3. Reject any moved press setting. Repeat with RST during the hold. Expect no orphan UP and then a complete first pair.

### Compact · 11 HP · 55.48 × 128.5 mm

Read V down to the matching REL. The odd answers sit higher. The two output pairs read DOWN with A, then UP with B. Find REL3 above and left of REL4, on the V3 line.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale sheet](Compact-print.svg)

### Play · 18 HP · 91.3 × 128.5 mm

Pinch REL above the matching V. The dials share one line at 18.7 mm pitch. Trace press and release separately from the left. Trace DOWN, A, UP and B down the left edge.

https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale sheet](Play-print.svg)

[Diagram and 14 front roles](../../C24/P120-Core.md) · [Proposed parts](../../C24/P120-Core.csv) · [Signal paths and paired reaches](study.json) · [Review](../review.md)

Both arrangements retain the same legends, functions and switch order. No printed name intersects the vertical 4 mm lead model. Verify angled leads separately. Print without fitting and measure the 50 mm line before trying either reach.

## Clearance ledger

Actual / required in mm. Span reports room left inside the 105 mm reach limit. Feature reports the generator threshold. See the [measurement assumptions](../../panel-tools/README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iCLK / neighbour · 0.1 / 0.05 | iCLK / neighbour · 1.8 / 0.05 |
| body | iCLK / support · 0.25 / 0.05 | iCLK / support · 1.95 / 0.05 |
| column | iCLK / oDOWN · 14 / 13.68 | iCLK / iRST · 18 / 13.68 |
| drape | iRST / kREL2 · 5.89394 / 0.1 | iCLK / kREL1 · 6.2 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | kREL2 REL2 / iRST RST · 0.3316 / 0.05 | kREL1 REL1 / iRST RST · 5.3408 / 0.05 |
| legend | oDOWN DOWN / oDOWN · 0.6116 / 0.05 | iCLK CLK / iCLK · 0.6716 / 0.05 |
| motion | sV2 / sV3 · 5.526 / 0.1 | kREL1 / kREL2 · 6.7 / 0.1 |
| pitch | sV2 / sV3 · 12.226 / 9.7 | sV1 / sV2 · 18.7 / 9.7 |
| plug | oA / oUP · 1.2 / 0.1 | iCLK / kREL1 · 6.45967 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kREL2 / kREL3 · 0.58696 / 0.1 | kREL1 / kREL2 · 0.7 / 0.1 |
| screw | oDOWN / M3-2 · 7.6118 / 0.05 | kREL4 / M3-1 · 7.0603 / 0.05 |
| span | sV3 / kREL3 · 59.25 / 0 | sV3 / kREL3 · 53.75 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.605 / 0 |
| support | jack shoulders · 43.2297 / 12 | jack shoulders · 90 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Body area alone first fits the support rectangle at 6 HP. Each trial scales x positions only. It retains all bodies and grips at full size. Failure rules out this arrangement at that width. Other groupings remain possible.

| HP | Trial | Pair · actual / required mm |
| --- | --- | --- |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). oA / oUP fails column. | oA / oUP · 0 / 13.68 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). kREL1 / neighbour fails adjacent. | kREL1 / neighbour · -0.4438 / 0.05 |
