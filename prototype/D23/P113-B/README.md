# Patina · B

**Proposed · physical hold · hand and bench tests unrun.**

Connect MEAN to the level of a drone and READ to its filter. From reset, load only one cell near 4 V and lower LOAD. Start with slow loss and raise LOSS4 on a later four-cell pass. Compare the smoother loudness fall with the stepped filter. Glance at the lit LOSS slider for the READ address. All four memories keep leaking between visits.

READ alone depends on address. MEAN includes the three empty cells too, so a lone 4 V tap should give about 1 V immediately after charging.

Each red lamp follows the selected lane, independent of level. Set the clock and reset timing before playing. Use 0–5 V sources.

**Curation.** Shortlist for linked dynamics. Check the average against four simultaneous tap readings with the clock parked.

## Compare at equal scale

Compact at 9 HP saves 7 HP against Play and 1 HP against the earlier 10 HP sketch. The lower LOAD patch is reachable across the four taps. Choose Play for repeated repatching without crossing those leads.

Take the CELL cords down first. Bring the common LOAD cord out in front so it can be pulled without lifting a tap.

**Try on both.** Plug all four taps and both mixes. Trace MEAN, reinsert LOAD and pull LOSS4 to the bottom beside LOSS3. Reject if the patch disturbs three or if MEAN steps with CLK while the four measured voltages stay steady.

**Compact.** Trace LOSS to CELL and reach below the clock pair to find IN, LOAD and READ in that order. MEAN is directly above the READ area.

9 HP · 45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

**Play.** Approach LOAD from the left. The four CELL leads drop straight below the wider loss bank. Trace MEAN below RST and above IN.

16 HP · 80.9 × 128.5 mm · https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

Slider × 4 · Toggle × 0 · Knob × 0 · Input × 4 · Output × 6.

[Common patch conditions](../README.md)

[Signal diagram and 14 front roles](../../C23/P113-B.md) · [Proposed parts](../../C23/P113-B.csv) · [Paths and paired reaches](study.json) · [Drawing review](../review.md)

Both fronts keep every circuit legend, including the switch states where fitted. No name intersects the modelled vertical leads. Check oblique cords by hand.

## Limiting dimensions

Each value gives actual / required in mm. Span is remaining room inside 105 mm. Feature is the generator threshold. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | iCLK / neighbour · 0.15 / 0.05 | iCLK / neighbour · 1.5 / 0.05 |
| body | iCLK / support · 0.3 / 0.05 | iCLK / support · 1.65 / 0.05 |
| column | iCLK / iIN · 17 / 13.68 | iCLK / iRST · 18 / 13.68 |
| drape | oCELL3 / sLOSS3 · 12.2551 / 0.1 | iCLK / sLOSS1 · 10 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sLOSS4 LOSS4 / sLOSS3 LOSS3 · 2.7422 / 0.05 | oCELL1 CELL1 / iLOAD LOAD · 3.5 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iCLK CLK / iCLK · 0.6716 / 0.05 |
| motion | sLOSS1 / sLOSS2 · 4.573 / 0.1 | sLOSS1 / sLOSS2 · 9.6 / 0.1 |
| pitch | sLOSS1 / sLOSS2 · 11.273 / 9.7 | sLOSS1 / sLOSS2 · 16.3 / 9.7 |
| plug | iCLK / iRST · 0.9 / 0.1 | oCELL1 / oCELL2 · 6.3 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sLOSS1 / sLOSS2 · 0.273 / 0.1 | sLOSS1 / sLOSS2 · 5.3 / 0.1 |
| screw | iIN / M3-2 · 8.52535 / 0.05 | oREAD / M3-2 · 8.5 / 0.05 |
| span | iLOAD / sLOSS4 · 16.9686 / 0 | iLOAD / sLOSS4 · 14.6644 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 46.543 / 12 | jack shoulders · 99.4231 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Packing rear rectangles without gaps first fits by area at 6 HP. The straight bank alone needs 4 × 11.1 = 44.4 mm including the 0.10 mm gaps and 0.05 mm at each seam. The trials keep y and scale x centres only. Each result rejects one arrangement.

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / iRST fails column. | 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sLOSS1 / sLOSS2 fails reach. | -0.9757 / 0.1 |
