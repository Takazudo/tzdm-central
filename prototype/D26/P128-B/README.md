# Treadle · B

**Proposal · physical hold · hand and hardware trials unrun.**

Patch DRIVE to filter cutoff and CV to a second pitch. Leave CLK patched low. Move FOOT from +2.55 through 0 to −2.55 and −5 V. Expect roughly 2.5, 0, 2.5 and 5 V at DRIVE while the note lamp stays still.

Resume CLK, hold WIDTH and shade V5 as FOOT crosses zero. Use TURN for a short drum. A reversal should sound only on completed travel.

Follow the lit fader through the pause. TURN is a pulse on a completed change of direction. An empty FOOT runs forward at full travel. Insert CLK under reset, since even a stopped source replaces RATE.

**Curation.** Choose B for a timbre that follows speed through a pause. Core exposes only note movement and timing.

## Compare both fronts

Compact saves 6 HP against Play and matches the 12 HP sketch. The short diagonal from WIDTH to V5 keeps both in reach. Play removes the patch bundle from the lower end of the stroke.

Hang DRIVE beside the FOOT and TURN cords. Reject if a fingertip pushes WIDTH while sweeping V5, or if equal speeds brighten the filter differently.

### Compact · 12 HP · 60.6 × 128.5 mm

Set RATE and WIDTH over lanes 2 and 4. FOOT is the rightmost high socket under the row. DRIVE leads the bottom row in Compact and follows FOOT down the left in Play.

Route the upper cords down between lower jacks to protect the edits above. Read rows from the top. CLK · RST · FOOT / DRIVE · TURN · GATE · CV.

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1](Compact-print.svg)

architecture/dimensions.mdx · project panel table

### Play · 18 HP · 91.3 × 128.5 mm

Keep FOOT on the side below RST and bring the other hand straight up under V5. The knobs are farther apart above the notes. DRIVE leads the bottom row in Compact and follows FOOT down the left in Play.

Drop leads along the left edge in this order from the top. CLK / RST / FOOT / DRIVE / TURN / GATE / CV.

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1](Play-print.svg)

https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

Both drawings match [all 14 roles and legends](../../C26/P128-B.md) and the [front population](../../C26/P128-B.csv). [Signal paths and paired gestures](study.json) · [Scale review](../review.md) · [Screen assumptions](../../panel-tools/README.md)

## Clearances in mm

Entries give actual / required. Span is room left inside the 105 mm paired reach. Feature reports the checked threshold. The cable model flags no covered legends.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sV1 / neighbour · 0.3 / 0.05 | iCLK / neighbour · 2 / 0.05 |
| body | sV1 / support · 0.95 / 0.05 | iCLK / iRST · 1.32 / 0.1 |
| column | iCLK / oDRIVE · 19 / 13.68 | iCLK / iRST · 15 / 13.68 |
| drape | iRST / sV3 · 15.25 / 0.1 | iCLK / sV1 · 10.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oTURN TURN / oDRIVE DRIVE · 7.584 / 0.05 | sV1 V1 / oGATE GATE · 6.3228 / 0.05 |
| legend | oCV CV / oCV · 0.6044 / 0.05 | iCLK CLK / iCLK · 0.6716 / 0.05 |
| motion | sV1 / sV2 · 5.55 / 0.1 | sV1 / sV2 · 7.875 / 0.1 |
| pitch | sV1 / sV2 · 12.25 / 9.7 | sV1 / sV2 · 14.575 / 9.7 |
| plug | iCLK / iRST · 5.15 / 0.1 | iCLK / iRST · 5 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sV1 / sV2 · 1.25 / 0.1 | sV1 / sV2 · 3.575 / 0.1 |
| screw | kWIDTH / M3-1 · 6.94659 / 0.05 | oCV / M3-2 · 8.5 / 0.05 |
| span | kWIDTH / sV5 · 55.2192 / 0 | kWIDTH / sV5 · 42.0397 / 0 |
| strip | M3 / rail · 2.495 / 0 | M3 / rail · 2.605 / 0 |
| support | jack shoulders · 45.45 / 12 | jack shoulders · 90 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower layouts

The rear bodies alone require at least 7 HP by area on the assumed support. Below are full-size parts with only horizontal centres compressed. Each trial rejects that arrangement alone.

| HP | Restriction | Actual / required mm |
| --- | --- | --- |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLK / iRST fails column. | iCLK / iRST · 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sV1 / sV2 fails reach. | sV1 / sV2 · -2.8536 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sV1 / sV2 fails reach. | sV1 / sV2 · -1.8388 / 0.1 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). sV2 / sV3 fails reach. | sV2 / sV3 · -0.7917 / 0.1 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sV1 / neighbour fails adjacent. | sV1 / neighbour · -0.19 / 0.05 |
