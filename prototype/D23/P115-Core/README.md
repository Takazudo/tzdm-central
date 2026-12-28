# Glasshouse · Core

**Proposed · physical hold · hand and bench tests unrun.**

Patch a rising 0–4 V ramp to IN and SHUT to a trigger monitor. Make OPEN2 short and OPEN3 long, then swap them. Compare where H2 and H3 freeze with SCAN. Set OPEN4 long and shorten the beat to 100 ms so the next clock cuts it off. Follow the lit OPEN for the current cell. Use SHUT to locate closure since the lamp stays on for the beat.

Patina decays after release. Here the end of a moving window chooses the point to keep. A forced close should still mark that moment once.

Each red lamp follows the selected lane, independent of level. Set the clock and reset timing before playing. Use 0–5 V sources.

**Curation.** Keep as the timing reference. Examine closes near the clock edge and allow for hold droop.

## Compare at equal scale

Compact at 9 HP saves 6 HP against Play and 1 HP against the earlier 10 HP sketch. The adjacent SCAN and SHUT sockets keep the audible and visible checks together. Play isolates their cables from the hold bank.

Take H1–4 down in order. Run SHUT outside the tap bundle to the pulse monitor.

**Try on both.** Fit all four holds and both common outputs. Trade the lengths of two and three while watching SHUT. Reject a covered number, two pulses on the cut or H4 still moving after H1 starts.

**Compact.** Follow each OPEN to its H tap. Read the input beside timing above the lower SCAN and SHUT pair.

9 HP · 45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

**Play.** Reach the timing and source stack at left. Follow it down to SCAN and SHUT without crossing the four hold leads.

15 HP · 75.8 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

Slider × 4 · Toggle × 0 · Knob × 0 · Input × 3 · Output × 6.

[Common patch conditions](../README.md)

[Signal diagram and 13 front roles](../../C23/P115-Core.md) · [Proposed parts](../../C23/P115-Core.csv) · [Paths and paired reaches](study.json) · [Drawing review](../review.md)

Both fronts keep every circuit legend, including the switch states where fitted. No name intersects the modelled vertical leads. Check oblique cords by hand.

## Limiting dimensions

Each value gives actual / required in mm. Span is remaining room inside 105 mm. Feature is the generator threshold. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | iCLK / neighbour · 0.15 / 0.05 | iCLK / neighbour · 1.5 / 0.05 |
| body | iCLK / support · 0.3 / 0.05 | iCLK / support · 1.65 / 0.05 |
| column | iCLK / oSCAN · 17 / 13.68 | iCLK / iRST · 18 / 13.68 |
| drape | oH2 / sOPEN2 · 11.2502 / 0.1 | iCLK / sOPEN1 · 8 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sOPEN4 OPEN4 / sOPEN3 OPEN3 · 2.0654 / 0.05 | sOPEN1 OPEN1 / oSCAN SCAN · 0.9732 / 0.05 |
| legend | oSCAN SCAN / oSCAN · 0.626 / 0.05 | iCLK CLK / iCLK · 0.6716 / 0.05 |
| motion | sOPEN1 / sOPEN2 · 4.573 / 0.1 | sOPEN2 / sOPEN3 · 8.566 / 0.1 |
| pitch | sOPEN1 / sOPEN2 · 11.273 / 9.7 | sOPEN2 / sOPEN3 · 15.266 / 9.7 |
| plug | oH3 / oH4 · 1.2 / 0.1 | oH2 / oH3 · 5.266 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sOPEN1 / sOPEN2 · 0.273 / 0.1 | sOPEN2 / sOPEN3 · 4.266 / 0.1 |
| screw | oSCAN / M3-2 · 8.56272 / 0.05 | sOPEN4 / M3-1 · 17.25 / 0.05 |
| span | sOPEN2 / sOPEN3 · 72.483 / 0 | sOPEN2 / sOPEN3 · 70.8928 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 47.7865 / 12 | jack shoulders · 96.8643 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Packing rear rectangles without gaps first fits by area at 6 HP. The straight bank alone needs 4 × 11.1 = 44.4 mm including the 0.10 mm gaps and 0.05 mm at each seam. The trials keep y and scale x centres only. Each result rejects one arrangement.

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / iRST fails column. | 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sOPEN1 / sOPEN2 fails reach. | -0.9757 / 0.1 |
