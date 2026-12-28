# Palimpsest · A

**Proposed · physical hold · hand and bench tests unrun.**

Write a 1 V row at full weight. On the next lap overwrite with 4 V and pulse UNDO during beat three. Leave the weights high. At the next one, both OLD and LOOP should return to 1 V for all five beats. Expect writing to resume the lap after. The lit weight shows the visited slot. Read the cap height for the overdub fraction. Listen to the monitors to check for a write.

HOLD alone freezes mistakes. UNDO recalls the complete pre-lap snapshot before reading OLD, consumes it and protects that restored lap from new writes.

Each red lamp follows the selected lane, independent of level. Set the clock and reset timing before playing. Use 0–5 V sources.

**Curation.** Keep for rehearsing risky passes. Check the boundary case under HOLD and make sure a spent snapshot cannot be recalled twice.

## Compare at equal scale

Compact at 12 HP saves 5 HP against Play and retains the sketch width. The short three-finger span preserves the centre anchor. Play leaves more room if a finger overhangs that lane.

Dress the monitor leads together below OLD and LOOP. Keep HOLD separate from the clock lead on the way out.

**Try on both.** Connect UNDO and both monitors. On a second trial hold DUB3 at zero, oppose two and four and request recall with HOLD high. Reject a moved centre or a mixed row after the boundary. A request without history should do nothing.

**Compact.** Rest on the third track above the divide between timing and recording. Compare OLD and LOOP side by side under IN and HOLD. Find UNDO alone under the clocks.

12 HP · 60.6 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

**Play.** Trace timing, source and hold down the left side to the two monitors. Approach the middle weight from below. Reach UNDO between HOLD and OLD.

17 HP · 85.96 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

Slider × 5 · Toggle × 0 · Knob × 0 · Input × 5 · Output × 2.

[Common patch conditions](../README.md)

[Signal diagram and 12 front roles](../../C23/P114-A.md) · [Proposed parts](../../C23/P114-A.csv) · [Paths and paired reaches](study.json) · [Drawing review](../review.md)

Both fronts keep every circuit legend, including the switch states where fitted. No name intersects the modelled vertical leads. Check oblique cords by hand.

## Limiting dimensions

Each value gives actual / required in mm. Span is remaining room inside 105 mm. Feature is the generator threshold. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sDUB1 / neighbour · 0.5 / 0.05 | iCLK / neighbour · 1.5 / 0.05 |
| body | iCLK / support · 1.15 / 0.05 | iCLK / iRST · 1.32 / 0.1 |
| column | iCLK / iUNDO · 17 / 13.68 | iCLK / iRST · 15 / 13.68 |
| drape | iCLK / sDUB1 · 24.25 / 0.1 | iCLK / sDUB1 · 8 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sDUB4 DUB4 / sDUB3 DUB3 · 5.0616 / 0.05 | sDUB1 DUB1 / iUNDO UNDO · 1.752 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iCLK CLK / iCLK · 0.6716 / 0.05 |
| motion | sDUB1 / sDUB2 · 5.45 / 0.1 | sDUB1 / sDUB2 · 7.29 / 0.1 |
| pitch | sDUB1 / sDUB2 · 12.15 / 9.7 | sDUB1 / sDUB2 · 13.99 / 9.7 |
| plug | iHOLD / iIN · 2 / 0.1 | iCLK / iRST · 5 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sDUB1 / sDUB2 · 1.15 / 0.1 | sDUB1 / sDUB2 · 2.99 / 0.1 |
| screw | iUNDO / M3-2 · 8.82971 / 0.05 | oLOOP / M3-2 · 8.5 / 0.05 |
| span | sDUB2 / sDUB4 · 66.0033 / 0 | sDUB2 / sDUB4 · 63.61 / 0 |
| strip | M3 / rail · 2.495 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 43 / 12 | jack shoulders · 90 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Packing rear rectangles without gaps first fits by area at 6 HP. The straight bank alone needs 5 × 11.1 = 55.5 mm including the 0.10 mm gaps and 0.05 mm at each seam. The trials keep y and scale x centres only. Each result rejects one arrangement.

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / iRST fails column. | 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | 0 / 13.68 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iHOLD / iIN fails column. | 0 / 13.68 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). sDUB1 / sDUB2 fails reach. | -0.875 / 0.1 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sDUB1 / neighbour fails adjacent. | -0.0069 / 0.05 |
