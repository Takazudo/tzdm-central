# 909 Kick Drop · P132-A

**Proposal on physical hold. Paper, fit, real hands, listening and hardware NOT RUN.**

Patch BODY and OUT to separate channels. Turn DRIVE from minimum to maximum, then alternate ATT extremes.

Choose Compact at 7 HP. It saves 3 HP with the leads below the stroke. The tightest grip gap is 0.427154 mm between kATT and kBASE. Play at 10 HP leaves 1.23538 mm at its tightest pair and moves the cables left for a low approach.

## Image assessment

D27 author review at 4 px/mm against [D16 P079-A](../../D16/P079-A/README.md) and [D19 P094-A](../../D19/P094-A/README.md). Rim Distance separates hit order from timbre. Moving Null keeps the anchor apart from its moving controls. Look for a fixed landing pitch outside the bend gesture.

Both bare views and sheets retain the same names and contours. The single rounded slot in each cut matches the three overlaid lever positions. Each sheet shows the 50 mm bar. Check it on paper before trying the reach.

### Compact · 7 HP · 35.16 × 128.5 mm

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print](Compact-print.svg)

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

BASE caps the slot. BEND is across from its upper end. DRIVE and DEC follow down the left, above TRIG and ACC. The low red sockets flank that pair.

Try FALL and BEND up to 39.95 mm, then DEC and DRIVE up to 19.00 mm centre to centre with one hand. Repeat fully patched.

Patch the upper row first, then the lower, left to right. TRIG → ACC → OUT → BODY. Drop leads straight down.

Straight leads cross the title. All control names clear those leads. Each grip can hide its own name. Read after release. The model leaves neighbouring names visible.

### Play · 10 HP · 50.5 × 128.5 mm

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print](Play-print.svg)

architecture/dimensions.mdx · project panel table

The lower DEC and DRIVE pointers sit across from each other. BODY reads just left of DEC. BEND faces the middle of FALL with BASE well above.

Try FALL and BEND up to 25.15 mm, then DEC and DRIVE up to 19.24 mm centre to centre with one hand. Repeat fully patched.

Patch down the left column. TRIG → ACC → OUT → BODY. Drop leads straight down.

Straight leads leave the title visible. All control names clear those leads. Each grip can hide its own name. Read after release. Also watch for ATT over ACC.

## Reject on a mock-up

Sweep FALL with BEND held, then trade DEC against DRIVE while comparing BODY and OUT. Reject a bumped BASE on the upstroke or a displaced BODY plug.

## Separate C27 experiment · NOT RUN

Hold BEND zero and BASE 80 Hz. Compare BODY third harmonic at both drive stops, then subtract synchronized BODY takes with ATT changed. Repeat the maximum bend sweep. Third to fundamental rises by ≥3 dB. ATT-dependent BODY residual below −50 dB relative to peak, no DAC clip and folded lines below −45 dBFS.

## Shared hardware and printed names

[Circuit and traces](../../C27/P132-A.md) · [All 200 fitted instances](../../C27/P132-A.csv) · [Paths and upright track](study.json)

Parsed C27 digest `8f64c082d3662620051baaaba1405fec51b786eec807ce8c9684c23657266142`. Positions are x, y in mm from top left. Every rotation is 0°. The red lamp follows manual travel only. Push up for more.

| ID | Instance | Print | Function | Compact | Play |
|---|---|---|---|---|---|
| iTRIG | jackTRIG | TRIG | Strike on qualified rise, release rearms | 13, 94 | 5.6, 24 |
| iACC | jackACC | ACC | Sample dynamics on TRIG, no independent strike | 23.5, 94 | 5.6, 43 |
| kBASE | partkBASE | BASE | Set VCO landing frequency | 25.8, 25 | 41, 17 |
| kBEND | partkBEND | BEND | Increase initial pitch offset | 9.2, 36 | 21, 65 |
| sFALL | track.panel | FALL | Lengthen pitch envelope | 26, 57 | 41, 65 |
| kATT | partkATT | ATT | Raise pulse and noise together | 9.2, 17 | 21, 30 |
| kDEC | partkDEC | DEC | Lengthen body loudness decay | 9.2, 74 | 22, 93 |
| oOUT | partoOUT | OUT | Complete voice after mix and ceiling | 5.35, 111 | 5.6, 80 |
| kDRIVE | partkDRIVE | DRIVE | Increase gain into body shaper | 9.2, 55 | 41, 96 |
| oBODY | partoBODY | BODY | Shaped body after loudness, before attack | 29.6, 111 | 5.6, 109 |

## Limiting pairs · actual / required mm

Span gives unused distance inside 105 mm. Feature is the master’s certified threshold. See the [screen assumptions](../../panel-tools/README.md).

| Check | Compact | Play |
|---|---|---|
| adjacent | kATT / neighbour · 0.2 / 0.05 | kBASE / neighbour · 0.5 / 0.05 |
| body | oOUT / support · 0.5 / 0.05 | iACC / support · 0.75 / 0.05 |
| column | iACC / oBODY · 17 / 13.68 | iACC / iTRIG · 19 / 13.68 |
| drape | iTRIG / kDEC · 9.3578 / 0.1 | iACC / kBEND · 4.4 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | kDEC DEC / iTRIG TRIG · 3.7932 / 0.05 | oOUT OUT / kBEND BEND · 2.5324 / 0.05 |
| legend | oOUT OUT / oOUT · 0.6404 / 0.05 | iTRIG TRIG / iTRIG · 0.6572 / 0.05 |
| motion | kATT / kBASE · 6.42715 / 0.1 | kDRIVE / sFALL · 6.4 / 0.1 |
| plug | iACC / iTRIG · 0.5 / 0.1 | iTRIG / kATT · 5.52755 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kATT / kBASE · 0.427154 / 0.1 | kDEC / kDRIVE · 1.23538 / 0.1 |
| screw | oOUT / M3-2 · 6.5 / 0.05 | kBASE / M3-1 · 2 / 0.05 |
| span | sFALL / kBEND · 65.0462 / 0 | sFALL / kBEND · 79.8492 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 24.8681 / 12 | jack shoulders · 85 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

The rear rectangles need 1733.065 mm² before gaps. The first width with (width − 0.2) × 109.8 mm² at least that large is 4 HP. Reduce only x pitch from each accepted layout. Every row rejects just that geometry. The 7 and 9 HP widths use proposed relief. Confirm on a strip.

| Layout | HP | Width mm | Limit | Actual / required mm |
|---|---|---|---|---|
| Compact | 4 | 20.0 | column | iACC / iTRIG · 0 / 13.68 |
| Compact | 5 | 25.0 | column | iACC / iTRIG · 0 / 13.68 |
| Compact | 6 | 30.0 | column | iACC / iTRIG · 0 / 13.68 |
| Play | 4 | 20.0 | reach | kDEC / kDRIVE · -9.89931 / 0.1 |
| Play | 5 | 25.0 | reach | kDEC / kDRIVE · -8.12726 / 0.1 |
| Play | 6 | 30.0 | reach | kDEC / kDRIVE · -6.32102 / 0.1 |
| Play | 7 | 35.16 | reach | kDEC / kDRIVE · -4.43559 / 0.1 |
| Play | 8 | 40.3 | reach | kDEC / kDRIVE · -2.54366 / 0.1 |
| Play | 9 | 45.32 | reach | kDEC / kDRIVE · -0.686999 / 0.1 |
