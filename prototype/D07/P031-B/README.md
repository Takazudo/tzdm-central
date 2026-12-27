# P031-B · Undertone Organ

**Proposed instrument · physical hold · listening, hand and bench tests unrun.**

Drive EXT at 420 Hz. Listen to DIV5 and DIV7 at LOW, then add DRY at MIX. Set CHOP halfway and apply 5 V accents to CV. Keep DIV2 down.

The DIV2 clock still cuts the deep pair on its low half. Expect roughly a quarter of their amplitude then and full return on the high half. A zero plug replaces the CHOP normal. Check for unwanted loss on both halves.

**Red sliders** · DIV2, DIV3, DIV5, DIV7, DRY, CHOP. Brightness follows the physical setting (0–2.3 mA target). An external command leaves that indication alone. Read the relative heights of DIV2, DIV3, DIV5 and DIV7 against DRY. A lit bar can still be silent during clear or a missing clock.

**For the collection** · Keep B for rhythmic subtraction below a steady high note. A would restart the whole low chord. Use Play if the stacked controls invite a wrong pull.

[Signal flow and 13 front roles](../../C07/P031-B.md) · [Proposed parts](../../C07/P031-B-bom.md) · [Instance list](../../C07/P031-B.csv) · [Electrical limits](../../C07/engineering.md#p031)

## Compare at equal height

Prefer Compact at 12 HP. DRY starts 5 mm lower than the four registers and sits directly over CHOP. CV moves up between EXT and MIX to leave LOW left of the CHOP stroke. It saves 7 HP against Play and 6 HP against the 18 HP sketch. Play offers a different reach. CHOP drops below and to the right of DRY. The CV lead joins the left stack instead of emerging below the gate.

**Try on both** · With CV, EXT, MIX and LOW patched, move DIV3 with DIV5. Next hold DIV7 while taking CHOP to its low stop. Reject grazing LOW or moving DRY.

### Compact · 12 HP

60.6 × 128.5 mm · architecture/dimensions.mdx · project panel table

Four divisors run left to right above the pitch dials. Approach the EXT and MIX sockets from below so neither lead returns over the middle two strokes.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 19 HP

96.12 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

Bring leads down the left edge. Follow the pitch pair up to the four wider drawbars. The far right is reserved for the source and any cut.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Paths and finger pairs](study.json) · [Drawing review](../review.md) · [Comparison index](../README.md)

Both layouts retain every C07 label and circuit role. Check the 50 mm bar at 100% before judging reach. The straight leads miss the control names. Recheck with bent leads and the lower title in view.

## Limiting pairs

Values show actual / required mm under the [screen assumptions](../../panel-tools/README.md). Span is room left inside the 105 mm reach. Feature records the generator threshold.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sCHOP / neighbour · 0.5000 / 0.05 | iCV / neighbour · 1.5000 / 0.05 |
| body | iPITCH / support · 1.1500 / 0.05 | iCV / support · 1.6500 / 0.05 |
| centre | bTUNE / label mask · 8.9833 / 0.05 | bTUNE / label mask · 11.2996 / 0.05 |
| column | iCV / iEXT · 17.0000 / 13.68 | iCV / iEXT · 23.0000 / 13.68 |
| drape | oLOW / sCHOP · 4.9086 / 0.1 | iEXT / sDIV2 · 9.0000 / 0.1 |
| feature | white / thin · 0.1500 / 0.15 | white / thin · 0.1500 / 0.15 |
| label | bTUNE − / bTUNE TUNE · 1.1798 / 0.05 | bTUNE − / bTUNE TUNE · 1.1798 / 0.05 |
| legend | iCV CV / iCV · 0.6044 / 0.05 | iPITCH PITCH / iPITCH · 0.6716 / 0.05 |
| motion | sDIV2 / sDIV3 · 4.8000 / 0.1 | sDIV2 / sDIV3 · 6.3000 / 0.1 |
| pitch | sDIV2 / sDIV3 · 11.5000 / 9.7 | sDIV2 / sDIV3 · 13.0000 / 9.7 |
| plug | iEXT / iPITCH · 1.0000 / 0.1 | iEXT / sDIV2 · 8.1500 / 0.1 |
| print | white / edge · 0.6000 / 0.6 | white / edge · 0.6000 / 0.6 |
| reach | sDIV2 / sDIV3 · 0.5000 / 0.1 | sDIV2 / sDIV3 · 2.0000 / 0.1 |
| screw | iPITCH / M3-2 · 9.5000 / 0.05 | oLOW / M3-2 · 7.5000 / 0.05 |
| span | sCHOP / sDIV7 · 18.3452 / 0 | sCHOP / sDIV7 · 26.4172 / 0 |
| strip | M3 / rail · 2.4950 / 0 | M3 / rail · 2.4750 / 0 |
| support | jack shoulders · 36.5000 / 12 | jack shoulders · 92.0000 / 12 |
| web | M3-1 / edge · 0.9050 / 0.8 | M3-1 / edge · 0.9050 / 0.8 |

## Narrower faces

At 7 HP the rectangles first fit by total area, ignoring gaps. Four touching grip lanes plus DRY need at least 4 × 11.1 + 2 × 5.55 = 55.5 mm in one bank. Even 11 HP gives only 55.48 mm. Each trial below changes x centres in proportion to the face and keeps y, bodies, hands and print fixed. It rules out that arrangement alone.

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iEXT / iPITCH fails column. | 0.0000 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). iEXT / iPITCH fails column. | 0.0000 / 13.68 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iEXT / iPITCH fails column. | 0.0000 / 13.68 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). iEXT / iPITCH fails column. | 0.0000 / 13.68 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sDIV3 / sDIV5 fails reach. | -0.4717 / 0.1 |
