# 909 Kick Drop · P132-Core

**Proposal on physical hold. Paper, fit, real hands, listening and hardware NOT RUN.**

Monitor OUT. Set BASE to 52 Hz and BEND to two octaves. Alternate short and long FALL while holding DEC high and ATT down.

Choose Compact at 6 HP. It saves 4 HP with the leads below the stroke. The tightest grip gap is 0.3 mm between kBEND and sFALL. Play at 10 HP leaves 1.68949 mm at its tightest pair and moves the cables left for a low approach.

## Image assessment

D27 author review at 4 px/mm against [D16 P079-Core](../../D16/P079-Core/README.md) and [D19 P094-Core](../../D19/P094-Core/README.md). Rim Distance separates hit order from timbre. Moving Null keeps the anchor apart from its moving controls. Look for a fixed landing pitch outside the bend gesture.

Both bare views and sheets retain the same names and contours. The single rounded slot in each cut matches the three overlaid lever positions. Each sheet shows the 50 mm bar. Check it on paper before trying the reach.

### Compact · 6 HP · 30.0 × 128.5 mm

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print](Compact-print.svg)

architecture/dimensions.mdx · project panel table

BEND sits beside FALL near the top. BASE is the displaced bottom dial, below DEC, so the resting pitch is set before reaching up.

Try FALL and BEND up to 22.73 mm centre to centre with one hand. Repeat fully patched.

Patch from left to right across the staggered foot. TRIG → ACC → OUT. Drop leads straight down.

Straight leads cross the title. All control names clear those leads. Each grip can hide its own name. Read after release. The model leaves neighbouring names visible.

### Play · 10 HP · 50.5 × 128.5 mm

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print](Play-print.svg)

architecture/dimensions.mdx · project panel table

BASE stands alone at the top right. BEND faces the low slot and DEC is below the pair near OUT, giving pitch and level different end points.

Try FALL and BEND up to 25.00 mm centre to centre with one hand. Repeat fully patched.

Patch down the left column. TRIG → ACC → OUT. Drop leads straight down.

Straight leads leave the title visible. All control names clear those leads. Each grip can hide its own name. Read after release. Also watch for ATT over ACC and DEC over OUT.

## Reject on a mock-up

Mark BASE at 52 Hz and DEC high. Alternate both FALL stops with BEND at two octaves. Reject a moved mark or a hand that mistakes DEC for BEND.

## Separate C27 experiment · NOT RUN

Capture phase increments and zero crossings on 8 and 90 ms FALL. Compare 900 ms after the same hit, then shorten DEC without changing FALL. Initial target 208 Hz. Both terminal frequencies within 1 cent of 52 Hz and of each other in phase telemetry, fitted loudness time changes less than 2% between FALL settings.

## Shared hardware and printed names

[Circuit and traces](../../C27/P132-Core.md) · [All 184 fitted instances](../../C27/P132-Core.csv) · [Paths and upright track](study.json)

Parsed C27 digest `7c6262fb925c248933aaab09eefa0240f1a415c322cb2ac5f539c468fb7335f0`. Positions are x, y in mm from top left. Every rotation is 0°. The red lamp follows manual travel only. Push up for more.

| ID | Instance | Print | Function | Compact | Play |
|---|---|---|---|---|---|
| iTRIG | jackTRIG | TRIG | Strike on qualified rise, release rearms | 5.2, 106 | 5.6, 24 |
| iACC | jackACC | ACC | Sample dynamics on TRIG, no independent strike | 15, 110 | 5.6, 43 |
| kBASE | partkBASE | BASE | Set VCO landing frequency | 12, 83 | 39, 18 |
| kBEND | partkBEND | BEND | Increase initial pitch offset | 9.4, 37 | 21, 77 |
| sFALL | track.panel | FALL | Lengthen pitch envelope | 24.2, 39 | 40, 76 |
| kATT | partkATT | ATT | Raise pulse and noise together | 9.4, 17 | 21, 31 |
| kDEC | partkDEC | DEC | Lengthen body loudness decay | 9.4, 59 | 21, 105 |
| oOUT | partoOUT | OUT | Complete voice after mix and ceiling | 24.8, 106 | 5.6, 108 |

## Limiting pairs · actual / required mm

Span gives unused distance inside 105 mm. Feature is the master’s certified threshold. See the [screen assumptions](../../panel-tools/README.md).

| Check | Compact | Play |
|---|---|---|
| adjacent | iTRIG / neighbour · 0.2 / 0.05 | iACC / neighbour · 0.6 / 0.05 |
| body | iACC / iTRIG · 0.3 / 0.1 | iACC / support · 0.75 / 0.05 |
| column | — | iACC / iTRIG · 19 / 13.68 |
| drape | iTRIG / kBASE · 12.9842 / 0.1 | iACC / kBEND · 4.4 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | iTRIG TRIG / iACC ACC · 3.9142 / 0.05 | kATT ATT / iACC ACC · 3.6784 / 0.05 |
| legend | oOUT OUT / oOUT · 0.6404 / 0.05 | oOUT OUT / kDEC · 0.63732 / 0.05 |
| motion | kBEND / sFALL · 5.45 / 0.1 | kBEND / sFALL · 9.65 / 0.1 |
| plug | iACC / iTRIG · 0.584895 / 0.1 | kDEC / oOUT · 4.68949 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kBEND / sFALL · 0.3 / 0.1 | kDEC / oOUT · 1.68949 / 0.1 |
| screw | kATT / M3-1 · 5.75211 / 0.05 | kBASE / M3-1 · 3.10941 / 0.05 |
| span | sFALL / kBEND · 82.2711 / 0 | sFALL / kBEND · 79.9988 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 84 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

The rear rectangles need 1446.910 mm² before gaps. The first width with (width − 0.2) × 109.8 mm² at least that large is 3 HP. Reduce only x pitch from each accepted layout. Every row rejects just that geometry. The 7 and 9 HP widths use proposed relief. Confirm on a strip.

| Layout | HP | Width mm | Limit | Actual / required mm |
|---|---|---|---|---|
| Compact | 3 | 14.9 | column | iACC / iTRIG · 4 / 13.68 |
| Compact | 4 | 20.0 | column | iACC / iTRIG · 4 / 13.68 |
| Compact | 5 | 25.0 | column | iACC / iTRIG · 4 / 13.68 |
| Play | 3 | 14.9 | reach | kBEND / sFALL · -8.894 / 0.1 |
| Play | 4 | 20.0 | reach | kDEC / oOUT · -7.2031 / 0.1 |
| Play | 5 | 25.0 | reach | kDEC / oOUT · -5.80727 / 0.1 |
| Play | 6 | 30.0 | reach | kDEC / oOUT · -4.37217 / 0.1 |
| Play | 7 | 35.16 | legend | oOUT OUT / kDEC · -2.97188 / 0.05 |
| Play | 8 | 40.3 | legend | oOUT OUT / kDEC · -2.00216 / 0.05 |
| Play | 9 | 45.32 | legend | oOUT OUT / kDEC · -0.767458 / 0.05 |
