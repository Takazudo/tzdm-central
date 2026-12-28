# Stencil · A

**Proposed · physical hold · hand and bench tests unrun.**

Set V4 to zero and V5 to 1 V. Prime, feed 3 V to PEN, then arm four and five. Raise WIPE 2 ms before four and keep it high through five. Compare COPY with LIVE. Four should return to zero while five records 3 V. Follow the travelling lamp to anticipate four. Read the lever itself for INK above and HOLD below.

Reset would re-prime the whole row. WIPE wins once over INK on the next visit. Further edges coalesce while the request is pending.

Each red lamp follows the selected lane, independent of level. Set the clock and reset timing before playing. Use 0–5 V sources.

**Curation.** Prefer for live correction when a player can cue the next address. Check near-edge timing before using it for a single missed note.

## Compare at equal scale

Compact at 12 HP saves 5 HP against Play and retains the sketch width. The lever row sits between the marks and their destinations. Play is preferable for a player who reaches the levers from above.

Let PEN hang below the switches in Compact or against the left edge in Play. Route LIVE and COPY together.

**Try on both.** With all sockets filled, pin V4 low and switch INK4 beside the raised INK5. Trace WIPE separately from RST. Reject if five also clears or the next armed four fails to record after WIPE is low.

**Compact.** Set the values from above. Drop to each matching INK lever, then past PEN to the monitor pair. WIPE lies to the right of PEN.

12 HP · 60.6 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

**Play.** Reach INK from above without crossing a value. Follow the left stack down from timing to recording and monitoring. Find WIPE under PEN before reaching LIVE.

17 HP · 85.96 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

Slider × 5 · Toggle × 5 · Knob × 0 · Input × 4 · Output × 2. Lever up/down reads INK/HOLD.

[Common patch conditions](../README.md)

[Signal diagram and 16 front roles](../../C23/P112-A.md) · [Proposed parts](../../C23/P112-A.csv) · [Paths and paired reaches](study.json) · [Drawing review](../review.md)

Both fronts keep every circuit legend, including the switch states where fitted. No name intersects the modelled vertical leads. Check oblique cords by hand.

## Limiting dimensions

Each value gives actual / required in mm. Span is remaining room inside 105 mm. Feature is the generator threshold. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sV1 / neighbour · 0.5 / 0.05 | iCLK / neighbour · 1.5 / 0.05 |
| body | sV1 / support · 1.15 / 0.05 | iCLK / support · 1.65 / 0.05 |
| column | iCLK / oLIVE · 17 / 13.68 | iCLK / iRST · 18 / 13.68 |
| drape | iRST / tINK2 · 11.3203 / 0.1 | iCLK / sV1 · 10 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tINK1 INK / tINK1 INK1 · 0.64475 / 0.05 | tINK1 INK / tINK1 INK1 · 0.64475 / 0.05 |
| legend | tINK1 INK / tINK1 · 0.11475 / 0.05 | tINK1 INK / tINK1 · 0.11475 / 0.05 |
| motion | sV1 / sV2 · 5.45 / 0.1 | sV1 / sV2 · 6.79 / 0.1 |
| pitch | sV1 / sV2 · 12.15 / 9.7 | sV1 / sV2 · 13.49 / 9.7 |
| plug | iCLK / iRST · 2 / 0.1 | iCLK / iRST · 8 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sV1 / sV2 · 1.15 / 0.1 | sV1 / sV2 · 2.49 / 0.1 |
| screw | oLIVE / M3-2 · 8.82971 / 0.05 | oCOPY / M3-2 · 8.5 / 0.05 |
| span | sV4 / tINK4 · 52.55 / 0 | sV4 / tINK4 · 46.55 / 0 |
| strip | M3 / rail · 2.495 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 42 / 12 | jack shoulders · 90 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Packing rear rectangles without gaps first fits by area at 6 HP. The straight bank alone needs 5 × 11.1 = 55.5 mm including the 0.10 mm gaps and 0.05 mm at each seam. The trials keep y and scale x centres only. Each result rejects one arrangement.

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / iRST fails column. | 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). iCLK / iRST fails column. | 0 / 13.68 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / iRST fails column. | 0 / 13.68 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). sV1 / sV2 fails reach. | -0.875 / 0.1 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sV1 / neighbour fails adjacent. | -0.0069 / 0.05 |
