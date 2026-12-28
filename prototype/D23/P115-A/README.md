# Glasshouse · A

**Proposed · physical hold · hand and bench tests unrun.**

Clock at 100 ms per beat with a ramp at IN. Start LAG low, then turn clockwise toward 179 ms. Watch H3 and SCAN as the delay outlasts the beat. Extend one beat to 400 ms to hear the late opening and see SHUT return. The lamp identifies the address even if LAG cancels the opening. Only an actual close should fire SHUT.

Shortening OPEN still admits the start of a ramp. LAG skips the beginning for every cell. A cancelled opening retains the tap and produces no close pulse.

Each red lamp follows the selected lane, independent of level. Set the clock and reset timing before playing. Use 0–5 V sources.

**Curation.** Reserve for late sampling. Check cancellation before judging short windows and reject timing claims inside the ±50 µs interval around the next clock.

## Compare at equal scale

Compact at 9 HP saves 8 HP against Play and 3 HP against the earlier 12 HP sketch. The adjacent SCAN and SHUT sockets keep the audible and visible checks together. Play isolates their cables from the hold bank.

Take H1–4 down in order. Run SHUT outside the tap bundle to the pulse monitor.

**Try on both.** Fit H1–4, SCAN and SHUT. Alternate OPEN2 and OPEN3. Pin three while turning LAG through cancellation. Reject if the pinch nudges a window, a cancelled beat pulses or SCAN skips the retained address.

**Compact.** Follow each OPEN to its H tap. Read the input beside timing above the lower SCAN and SHUT pair. Reach LAG above the two centre tracks.

9 HP · 45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

**Play.** Reach the timing and source stack at left. Follow it down to SCAN and SHUT without crossing the four hold leads. Pinch LAG beside OPEN4 with the free hand.

17 HP · 85.96 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

Slider × 4 · Toggle × 0 · Knob × 1 · Input × 3 · Output × 6.

[Common patch conditions](../README.md)

[Signal diagram and 14 front roles](../../C23/P115-A.md) · [Proposed parts](../../C23/P115-A.csv) · [Paths and paired reaches](study.json) · [Drawing review](../review.md)

Both fronts keep every circuit legend, including the switch states where fitted. No name intersects the modelled vertical leads. Check oblique cords by hand.

## Limiting dimensions

Each value gives actual / required in mm. Span is remaining room inside 105 mm. Feature is the generator threshold. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | iCLK / neighbour · 0.15 / 0.05 | kLAG / neighbour · 1 / 0.05 |
| body | iCLK / oH1 · 0.32 / 0.1 | iCLK / support · 1.65 / 0.05 |
| column | iCLK / oH1 · 14 / 13.68 | iCLK / iRST · 18 / 13.68 |
| drape | oH2 / sOPEN2 · 8.25019 / 0.1 | iCLK / sOPEN1 · 8 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sOPEN2 OPEN2 / oH2 H2 · 1.6524 / 0.05 | sOPEN1 OPEN1 / oSCAN SCAN · 0.9732 / 0.05 |
| legend | oSCAN SCAN / oSCAN · 0.626 / 0.05 | iCLK CLK / iCLK · 0.6716 / 0.05 |
| motion | sOPEN1 / sOPEN2 · 4.573 / 0.1 | kLAG / sOPEN4 · 5.65 / 0.1 |
| pitch | sOPEN1 / sOPEN2 · 11.273 / 9.7 | sOPEN2 / sOPEN3 · 12.986 / 9.7 |
| plug | oH3 / oH4 · 1.2 / 0.1 | oH2 / oH3 · 2.986 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sOPEN1 / sOPEN2 · 0.273 / 0.1 | kLAG / sOPEN4 · 0.5 / 0.1 |
| screw | kLAG / M3-1 · 7.83307 / 0.05 | sOPEN4 / M3-1 · 21.4602 / 0.05 |
| span | kLAG / sOPEN3 · 58.4077 / 0 | sOPEN2 / sOPEN3 · 71.8505 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 40.9945 / 12 | jack shoulders · 92.6871 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Packing rear rectangles without gaps first fits by area at 6 HP. The straight bank alone needs 4 × 11.1 = 44.4 mm including the 0.10 mm gaps and 0.05 mm at each seam. The trials keep y and scale x centres only. Each result rejects one arrangement.

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / iRST fails column. | 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sOPEN1 / sOPEN2 fails reach. | -0.9757 / 0.1 |
