# Bowline · Core

**Proposal · physical hold · hand and hardware tests NOT RUN.**

Send BOW to oscillator pitch, RAW to a scope and NEAR to a bell. Set an equal low pair at one and four and a high two. Turn GL2 up while speeding the clock until two bends past without a bell.

Unlike SNAP this lets the distance and time decide every attack. Equal neighbours can still give two bells if the voltage is already close.

Red light shows each V setting, dark at zero. Follow RAW to see the selected target and BOW to hear the approach. Clockwise GL slows it. BOW keeps following RAW after the first NEAR pulse. Each visit allows one pulse, even between equal steps. Reset clears the glide and inhibits NEAR.

**Curation.** Keep as the reference glide. Check chatter at the edge of the arrival band.

## Compare the two fronts

Choose Compact at 11 HP. It saves 7 HP against Play and 1 HP against the first sketch. Reach the lower second dial between the first and third grips. Keeping dial and track on one axis requires 2 × 9.05 + 3 × 11.1 = 51.4 mm, even before considering diagonal pinches.

Dress inputs straight down and take RAW, BOW and NEAR away below the last grip on Compact. Keep the left bundle against the seam on Play.

**Try both arrangements.** With all outputs patched, maximise V2 and pinch GL2 across the missing-bell threshold. Reject any movement of V2 or GL1. Slow down and listen for exactly one bell on each equal visit.

### Compact · 11 HP · 55.48 × 128.5 mm

GL1 and GL3 sit one level above GL2 and GL4. Look down the same axis from V before pinching the staggered dial. Reach the lower second dial between the first and third grips.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale sheet](Compact-print.svg)

### Play · 18 HP · 91.3 × 128.5 mm

A straight upper row puts GL above V with 18.7 mm between shafts. Follow the left sockets down from CLK and RST to the three results. Pinch above the high V2 stop from the top edge.

https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale sheet](Play-print.svg)

[Diagram and 13 front roles](../../C24/P118-Core.md) · [Proposed parts](../../C24/P118-Core.csv) · [Signal paths and paired reaches](study.json) · [Review](../review.md)

Both arrangements retain the same legends, functions and switch order. No printed name intersects the vertical 4 mm lead model. Verify angled leads separately. Print without fitting and measure the 50 mm line before trying either reach.

## Clearance ledger

Actual / required in mm. Span reports room left inside the 105 mm reach limit. Feature reports the generator threshold. See the [measurement assumptions](../../panel-tools/README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iCLK / neighbour · 0.1 / 0.05 | iCLK / neighbour · 1.8 / 0.05 |
| body | iCLK / support · 0.25 / 0.05 | iCLK / support · 1.95 / 0.05 |
| column | iCLK / oRAW · 14 / 13.68 | iCLK / iRST · 22 / 13.68 |
| drape | iRST / kGL2 · 5.89394 / 0.1 | iCLK / kGL1 · 6.2 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | kGL2 GL2 / iRST RST · 0.2788 / 0.05 | sV1 V1 / oBOW BOW · 5.7944 / 0.05 |
| legend | oBOW BOW / oBOW · 0.6116 / 0.05 | iCLK CLK / iCLK · 0.6716 / 0.05 |
| motion | sV2 / sV3 · 5.526 / 0.1 | kGL1 / kGL2 · 6.7 / 0.1 |
| pitch | sV2 / sV3 · 12.226 / 9.7 | sV1 / sV2 · 18.7 / 9.7 |
| plug | oBOW / oNEAR · 1.2 / 0.1 | iCLK / kGL1 · 6.45967 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kGL2 / kGL3 · 0.58696 / 0.1 | kGL1 / kGL2 · 0.7 / 0.1 |
| screw | oRAW / M3-2 · 7.6118 / 0.05 | kGL4 / M3-1 · 7.0603 / 0.05 |
| span | sV2 / kGL2 · 45.25 / 0 | sV2 / kGL2 · 53.75 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.605 / 0 |
| support | jack shoulders · 32.8343 / 12 | jack shoulders · 88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Body area alone first fits the support rectangle at 6 HP. Each trial scales x positions only. It retains all bodies and grips at full size. Failure rules out this arrangement at that width. Other groupings remain possible.

| HP | Trial | Pair · actual / required mm |
| --- | --- | --- |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). oBOW / oNEAR fails column. | oBOW / oNEAR · 0 / 13.68 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). kGL1 / neighbour fails adjacent. | kGL1 / neighbour · -0.4438 / 0.05 |
