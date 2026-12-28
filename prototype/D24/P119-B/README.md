# Letterpress · B

**Proposal · physical hold · hand and hardware tests NOT RUN.**

Open W4 fully. Feed a long strike to TEXT with SWAP low and raise SWAP while it sounds. Release TEXT and strike again inside the same window. Listen for PASS then GAP while GATE stays high.

This changes the destination at the next leading edge. BACK would change the window itself. Keep each SWAP level stable for at least 200 µs.

W1 through W5 shorten WIDTH to keep each digit visible. Red light follows the setting, dark at the foot. GATE shows the actual predicted opening. Set widths before CLK. The first prediction is 500 ms, then each uses the last complete period. Reset clears the route and waits for TEXT low.

**Curation.** Use for call and response when one external gate should exchange voices mid-pattern.

## Compare the two fronts

Choose Compact at 12 HP. It saves 6 HP against Play and keeps the sketch width. SWAP sits to the right of TEXT above the output pair. Five simultaneous sweep corridors require 55.50 mm. Proposed 11 HP misses by 0.02 mm.

Drop TEXT between the output labels on Compact. Take the timing leads down the outside of Play. Trace PASS and GAP as a pair before closing a beat.

**Try both arrangements.** Patch all four inputs and both destinations. Close W4 without brushing W3, then raise SWAP and send a new hit. Reject a split held hit, a lifted GATE or a displaced SWAP cord.

### Compact · 12 HP · 60.6 × 128.5 mm

Read W1 to W5 across the uninterrupted top bank. Set timing at lower left. TEXT feeds the staggered row of GATE, PASS and GAP. SWAP sits to the right of TEXT above the output pair.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Scale sheet](Compact-print.svg)

### Play · 18 HP · 91.3 × 128.5 mm

The gap before W4 separates the last two beats by touch. Read down the left side from timing through TEXT to GATE. SWAP follows TEXT in the column. PASS and GAP sit together below W1 and W2.

https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Scale sheet](Play-print.svg)

[Diagram and 12 front roles](../../C24/P119-B.md) · [Proposed parts](../../C24/P119-B.csv) · [Signal paths and paired reaches](study.json) · [Review](../review.md)

Both arrangements retain the same legends, functions and switch order. No printed name intersects the vertical 4 mm lead model. Verify angled leads separately. Print without fitting and measure the 50 mm line before trying either reach.

## Clearance ledger

Actual / required in mm. Span reports room left inside the 105 mm reach limit. Feature reports the generator threshold. See the [measurement assumptions](../../panel-tools/README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sWIDTH1 / neighbour · 0.8 / 0.05 | iCLK / neighbour · 1.8 / 0.05 |
| body | iCLK / support · 1.15 / 0.05 | iCLK / support · 1.95 / 0.05 |
| column | iCLK / oGATE · 17 / 13.68 | iCLK / iRST · 22 / 13.68 |
| drape | iCLK / sWIDTH1 · 33.2511 / 0.1 | iCLK / sWIDTH1 · 6.7 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | iTEXT TEXT / iSWAP SWAP · 4.8156 / 0.05 | sWIDTH1 W1 / iSWAP SWAP · 1.7648 / 0.05 |
| legend | iSWAP SWAP / iSWAP · 0.6116 / 0.05 | oGAP GAP / oGAP · 0.6572 / 0.05 |
| motion | sWIDTH1 / sWIDTH2 · 5.3 / 0.1 | sWIDTH1 / sWIDTH2 · 7.3 / 0.1 |
| pitch | sWIDTH1 / sWIDTH2 · 12 / 9.7 | sWIDTH1 / sWIDTH2 · 14 / 9.7 |
| plug | iCLK / iRST · 2 / 0.1 | oGAP / oPASS · 4 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sWIDTH1 / sWIDTH2 · 1 / 0.1 | sWIDTH1 / sWIDTH2 · 3 / 0.1 |
| screw | oGATE / M3-2 · 7.67192 / 0.05 | oGATE / M3-2 · 10.5 / 0.05 |
| span | sWIDTH3 / sWIDTH4 · 72.2242 / 0 | sWIDTH3 / sWIDTH4 · 70.0822 / 0 |
| strip | M3 / rail · 2.495 / 0 | M3 / rail · 2.605 / 0 |
| support | jack shoulders · 42 / 12 | jack shoulders · 95.2546 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Body area alone first fits the support rectangle at 6 HP. Each trial scales x positions only. It retains all bodies and grips at full size. Failure rules out this arrangement at that width. Other groupings remain possible.

| HP | Trial | Pair · actual / required mm |
| --- | --- | --- |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). sWIDTH1 / sWIDTH2 fails reach. | sWIDTH1 / sWIDTH2 · -1 / 0.1 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sWIDTH2 / sWIDTH3 fails reach. | sWIDTH2 / sWIDTH3 · -0.0139 / 0.1 |
