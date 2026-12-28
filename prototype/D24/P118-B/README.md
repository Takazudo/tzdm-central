# Bowline · B

**Proposal · physical hold · hand and hardware tests NOT RUN.**

Patch BOW to pitch and NEAR to a woodblock. Compare RAW and BOW on a scope. At a missed target hold GL2 and open BAND clockwise until the woodblock speaks. The pitch curve should stay the same.

Unlike SNAP the wider test can count a near miss. Closing and reopening it during an already counted visit cannot add another attack.

Red light shows each V setting, dark at zero. Follow RAW to see the selected target and BOW to hear the approach. Clockwise GL slows it. BOW keeps following RAW after the first NEAR pulse. Each visit allows one pulse, even between equal steps. Reset clears the glide and inhibits NEAR.

**Curation.** Retain as a second attack pattern if the band can be ridden without steering pitch.

## Compare the two fronts

Choose Compact at 11 HP. It saves 7 HP against Play and 1 HP against the first sketch. The single dial at the top controls all four arrivals. All five leads leave at the bottom. Keeping dial and track on one axis requires 2 × 9.05 + 3 × 11.1 = 51.4 mm, even before considering diagonal pinches.

Dress inputs straight down and take RAW, BOW and NEAR away below the last grip on Compact. Keep the left bundle against the seam on Play.

**Try both arrangements.** Cable all outputs. Raise V2 fully, trim GL2 through a miss and widen BAND with the other hand. Reject a shifted target or changed BOW trace for the same GL2 setting.

### Compact · 11 HP · 55.48 × 128.5 mm

GL1 and GL3 sit one level above GL2 and GL4. Look down the same axis from V before pinching the staggered dial. The single dial at the top controls all four arrivals. All five leads leave at the bottom.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale sheet](Compact-print.svg)

### Play · 18 HP · 91.3 × 128.5 mm

A straight upper row puts GL above V with 18.7 mm between shafts. Follow the left sockets down from CLK and RST to the three results. Find BAND below the bank, away from the four glide dials.

https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale sheet](Play-print.svg)

[Diagram and 14 front roles](../../C24/P118-B.md) · [Proposed parts](../../C24/P118-B.csv) · [Signal paths and paired reaches](study.json) · [Review](../review.md)

Both arrangements retain the same legends, functions and switch order. No printed name intersects the vertical 4 mm lead model. Verify angled leads separately. Print without fitting and measure the 50 mm line before trying either reach.

## Clearance ledger

Actual / required in mm. Span reports room left inside the 105 mm reach limit. Feature reports the generator threshold. See the [measurement assumptions](../../panel-tools/README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | kGL1 / neighbour · 0.4 / 0.05 | iCLK / neighbour · 1.8 / 0.05 |
| body | kBAND / sV2 · 0.4 / 0.1 | iCLK / support · 1.95 / 0.05 |
| column | — | iCLK / iRST · 22 / 13.68 |
| drape | kGL4 / oNEAR · 7.40088 / 0.1 | iCLK / kGL1 · 6.2 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oNEAR NEAR / kGL4 GL4 · 1.7116 / 0.05 | sV1 V1 / oBOW BOW · 5.7944 / 0.05 |
| legend | oBOW BOW / oBOW · 0.6116 / 0.05 | iCLK CLK / iCLK · 0.6716 / 0.05 |
| motion | kGL1 / sV1 · 5.4 / 0.1 | kGL1 / kGL2 · 6.7 / 0.1 |
| pitch | sV2 / sV3 · 12.226 / 9.7 | sV1 / sV2 · 18.7 / 9.7 |
| plug | iCLK / iRST · 1.1 / 0.1 | iCLK / kGL1 · 6.45967 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kGL1 / sV1 · 0.25 / 0.1 | kGL1 / kGL2 · 0.7 / 0.1 |
| screw | iCLK / M3-2 · 7.5 / 0.05 | kGL4 / M3-1 · 7.0603 / 0.05 |
| span | kGL2 / kBAND · 29.7513 / 0 | kGL2 / kBAND · 24.8359 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.605 / 0 |
| support | jack shoulders · 44.4 / 12 | jack shoulders · 88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Body area alone first fits the support rectangle at 6 HP. Each trial scales x positions only. It retains all bodies and grips at full size. Failure rules out this arrangement at that width. Other groupings remain possible.

| HP | Trial | Pair · actual / required mm |
| --- | --- | --- |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). kGL1 / neighbour fails adjacent. | kGL1 / neighbour · -0.4438 / 0.05 |
