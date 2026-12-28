# Heelprint · B

**Proposal · physical hold · hand and hardware tests NOT RUN.**

Patch DEFER low before reset. Play two complete gates with answers near 2 and 3 V. Set the second on REL3 while holding three after a lead-in press. Pulse DEFER twice well after the last fall. Expect just the newer answer on the first pulse.

MUTE forgets a release. DEFER keeps the newest completed one until delivery. Leave the cable fixed, allow at least 5 ms between pulses and stay clear of the storage changeover. Unpatched releases play directly.

Red light shows the V setting, dark at the foot. It does not follow the held A or B. Give CLK at least 6 ms high and low, keep REL steady through 2 ms after the fall and listen before storage drift matters. Reset clears both notes and the permission to answer.

**Curation.** Hold for the queue experiment. Check presence sensing with a real patched zero before relying on it.

## Compare the two fronts

Choose Compact at 11 HP. It saves 7 HP against Play and 1 HP against the first sketch. DEFER is third across above the voice pairs. The four tuning axes need 2 × 9.05 + 3 × 11.1 = 51.4 mm even with staggered grips.

Drop both pairs of voice leads below the tuning hand on Compact. Take the timing pair down the left of Play. Keep the V3 to REL3 axis clear.

**Try both arrangements.** Monitor A and B with DOWN and UP. Touch V3 while retuning REL3. Reject a bumped press setting. With waits under half a second, check for premature UP, a stale 2 V answer or another UP on the empty pulse.

### Compact · 11 HP · 55.48 × 128.5 mm

Read V down to the matching REL. The odd answers sit higher. The two output pairs read DOWN with A, then UP with B. DEFER is third across above the voice pairs.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale sheet](Compact-print.svg)

### Play · 18 HP · 91.3 × 128.5 mm

Pinch REL above the matching V. The dials share one line at 18.7 mm pitch. Trace press and release separately from the left. DEFER follows reset. UP and B leave below the first two tracks, apart from DOWN and A.

https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale sheet](Play-print.svg)

[Diagram and 15 front roles](../../C24/P120-B.md) · [Proposed parts](../../C24/P120-B.csv) · [Signal paths and paired reaches](study.json) · [Review](../review.md)

Both arrangements retain the same legends, functions and switch order. No printed name intersects the vertical 4 mm lead model. Verify angled leads separately. Print without fitting and measure the 50 mm line before trying either reach.

## Clearance ledger

Actual / required in mm. Span reports room left inside the 105 mm reach limit. Feature reports the generator threshold. See the [measurement assumptions](../../panel-tools/README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iCLK / neighbour · 0.1 / 0.05 | iCLK / neighbour · 1.8 / 0.05 |
| body | iCLK / support · 0.25 / 0.05 | iCLK / support · 1.95 / 0.05 |
| column | iCLK / oDOWN · 14 / 13.68 | iCLK / iRST · 22 / 13.68 |
| drape | iRST / kREL2 · 5.89394 / 0.1 | iCLK / kREL1 · 6.2 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | kREL2 REL2 / iRST RST · 0.3316 / 0.05 | sV1 V1 / oDOWN DOWN · 4.8068 / 0.05 |
| legend | oDOWN DOWN / oDOWN · 0.6116 / 0.05 | oUP UP / oUP · 0.6404 / 0.05 |
| motion | sV2 / sV3 · 5.526 / 0.1 | kREL1 / kREL2 · 6.7 / 0.1 |
| pitch | sV2 / sV3 · 12.226 / 9.7 | sV1 / sV2 · 18.7 / 9.7 |
| plug | iDEFER / iRST · 1 / 0.1 | iCLK / kREL1 · 6.45967 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kREL2 / kREL3 · 0.58696 / 0.1 | kREL1 / kREL2 · 0.7 / 0.1 |
| screw | oDOWN / M3-2 · 7.6118 / 0.05 | kREL4 / M3-1 · 7.0603 / 0.05 |
| span | sV3 / kREL3 · 59.25 / 0 | sV3 / kREL3 · 53.75 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.605 / 0 |
| support | jack shoulders · 43.2297 / 12 | jack shoulders · 96.8959 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Body area alone first fits the support rectangle at 6 HP. Each trial scales x positions only. It retains all bodies and grips at full size. Failure rules out this arrangement at that width. Other groupings remain possible.

| HP | Trial | Pair · actual / required mm |
| --- | --- | --- |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iDEFER / iRST fails column. | iDEFER / iRST · 0 / 13.68 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). kREL1 / neighbour fails adjacent. | kREL1 / neighbour · -0.4438 / 0.05 |
