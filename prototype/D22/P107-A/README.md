# Tollgate · A

**Proposed · physical hold · hand and bench tests unrun.**

Use a slow CV at IN with 80 ms clocks. Feed OUT1 and OUT5 to two modulation inputs. Set unequal levels. Flip TAIL up to HOLD and lower LV1 and LV8 together after eight. Listen for the first value to refresh only when its address returns.

Held lanes keep their own values between visits. DRY still subtracts only the live taps. The other versions clear idle sends.

Reset with CLK low. One is already live and the first rise advances to two. IN splits at the selected level. DRY subtracts only the live sends from the filtered input. Read POS after 1 ms, from 0 V through 4.375 V in nominal 0.625 V steps. Ignore the brief changeover gap.

Watch the red lamp in the active fader. Its position shows the setting and its light identifies the current lane regardless of level.

**Curation.** Keep for CV. Test drift over seven idle steps at 100 ms each. Above that interval retention is unspecified. Check high-frequency loss even in CLEAR.

## Compare at equal scale

Compact at 18 HP saves 5 HP against Play and retains the sketch width. The continuous row shortens the outside reach. Choose the split row to locate five by touch.

Route OUT1–8 down below their strips. Keep the outside cords inside the seams and dress DRY away from the OUT row. In Play take the shared bundle left before reaching across.

**Try on both.** With neighbours, OUT1–8 and DRY fitted, try both outside stops together. Switch TAIL down to CLEAR and back up without brushing a middle cap. Reject a retained idle value in CLEAR or a held value leaking into the dry sum.

**Compact.** Eight uninterrupted strips let both hands fall straight from LV1 and LV8 to their own sockets. The lower row puts timing on the left and separates IN from DRY. TAIL sits above the middle pair, clear of the lower plugs.

18 HP · 91.3 × 128.5 mm · https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

**Play.** A wider break divides the destinations into two groups of four. The left stack collects IN and DRY with the clock and position connections. The break in the bank leads up to TAIL.

23 HP · 116.44 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Signal diagram and 22 front roles](../../C22/P107-A.md) · [Proposed parts](../../C22/P107-A.csv) · [Paths and paired reaches](study.json) · [Drawing review](../review.md)

Both fronts keep every circuit legend, including the switch states where fitted. No name intersects the modelled vertical leads. Check oblique cords by hand.

## Limiting dimensions

Each value gives actual / required in mm. Span is remaining room inside 105 mm. Feature is the generator threshold. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sLV1 / neighbour · 0.4 / 0.05 | iCLK / neighbour · 2 / 0.05 |
| body | oOUT1 / support · 1.05 / 0.05 | oOUT1 / oOUT2 · 2.15 / 0.1 |
| column | iCLK / oOUT1 · 24 / 13.68 | iCLK / iRST · 22 / 13.68 |
| drape | oOUT1 / sLV1 · 12.25 / 0.1 | iCLK / sLV1 · 6.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tTAIL HOLD / tTAIL TAIL · 0.7461 / 0.05 | tTAIL HOLD / tTAIL TAIL · 0.7461 / 0.05 |
| legend | tTAIL HOLD / tTAIL · 0.1362 / 0.05 | tTAIL HOLD / tTAIL · 0.1362 / 0.05 |
| motion | sLV1 / sLV2 · 4.657 / 0.1 | sLV1 / sLV2 · 4.95 / 0.1 |
| pitch | sLV1 / sLV2 · 11.357 / 9.7 | sLV1 / sLV2 · 11.65 / 9.7 |
| plug | iCLK / iRST · 1.3 / 0.1 | oOUT1 / oOUT2 · 1.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sLV1 / sLV2 · 0.357 / 0.1 | sLV1 / sLV2 · 0.65 / 0.1 |
| screw | iCLK / M3-2 · 8.61076 / 0.05 | oPOS / M3-2 · 10.5 / 0.05 |
| span | sLV1 / sLV8 · 19.8501 / 0 | sLV1 / sLV8 · 12.2894 / 0 |
| strip | M3 / rail · 2.605 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 79.5 / 12 | jack shoulders · 127.442 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Packing rear rectangles without gaps first fits by area at 10 HP. The straight bank alone needs 8 × 11.1 = 88.8 mm for touching grip reserves and both seams. The trials keep y and scale x centres only. Each result rejects one arrangement.

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | 0 / 13.68 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / iRST fails column. | 0 / 13.68 |
| 12 | same bank at reduced pitch, 60.6 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | 0 / 13.68 |
| 13 | same bank at reduced pitch, 65.64 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / iRST fails column. | 0 / 13.68 |
| 14 | same bank at reduced pitch, 70.8 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | 0 / 13.68 |
| 15 | same bank at reduced pitch, 75.8 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / iRST fails column. | 0 / 13.68 |
| 16 | same bank at reduced pitch, 80.9 mm (https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width). sLV2 / sLV3 fails reach. | -0.9367 / 0.1 |
| 17 | same bank at reduced pitch, 85.96 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sLV2 / sLV3 fails reach. | -0.3073 / 0.1 |
