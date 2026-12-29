# 808 Kick Bloom · P131-A

**Proposal on physical hold. Paper, fit, real hands, listening and hardware NOT RUN.**

Set BASE to 48 Hz. Step PITCH from zero to +5 V between triggers and push SPAN to half travel.

Choose Compact at 6 HP. It saves 4 HP with the leads below the stroke. The tightest grip gap is 0.4 mm between iPITCH and oOUT. Play at 10 HP leaves 2 mm at its tightest pair and moves the cables left for a low approach.

## Image assessment

D27 author review at 4 px/mm against [D16 P076-A](../../D16/P076-A/README.md) and [D19 P091-A](../../D19/P091-A/README.md). Heel & Toe spreads the opening over a bank. Echo Relay puts a stop beside the return. Here PUNCH has to stay reachable during the whole TAIL stroke.

Both bare views and sheets retain the same names and contours. The single rounded slot in each cut matches the three overlaid lever positions. Each sheet shows the 50 mm bar. Check it on paper before trying the reach.

### Compact · 6 HP · 30.0 × 128.5 mm

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print](Compact-print.svg)

architecture/dimensions.mdx · project panel table

SPAN sits directly below BASE for setting the pitch response before dropping to PUNCH. The PITCH and OUT boots nearly meet above the two strike inputs.

Try TAIL and PUNCH up to 23.56 mm, then BASE and SPAN up to 19.00 mm centre to centre with one hand. Repeat fully patched.

Patch the upper row first, then the lower, left to right. PITCH → OUT → TRIG → ACC. Drop leads straight down.

Straight leads cross the title. All control names clear those leads. Each grip can hide its own name. Read after release. The model leaves neighbouring names visible.

### Play · 10 HP · 50.5 × 128.5 mm

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print](Play-print.svg)

architecture/dimensions.mdx · project panel table

BASE and SPAN share the top row. PITCH reads to the right of the third plug, leaving the low PUNCH grip beside the lit slot.

Try TAIL and PUNCH up to 26.35 mm, then BASE and SPAN up to 20.00 mm centre to centre with one hand. Repeat fully patched.

Patch down the left column. TRIG → ACC → PITCH → OUT. Drop leads straight down.

Straight leads leave the title visible. All control names clear those leads. Each grip can hide its own name. Read after release. Also watch for PUNCH over PITCH.

## Reject on a mock-up

Patch PITCH last. Set half SPAN, sweep TAIL while turning PUNCH and return to SPAN. Reject a disturbed BASE mark or a mistaken ACC pull.

## Separate C27 experiment · NOT RUN

Step −5, 0 and +5 V at zero and half SPAN. Repeat at full SPAN and both BASE limits. Change CV halfway through the tail. Calibrated settled pitch within 3% of the clamped law, including 57.08 Hz at half span and +5 V. No change above 1% during the same tail.

## Shared hardware and printed names

[Circuit and traces](../../C27/P131-A.md) · [All 226 fitted instances](../../C27/P131-A.csv) · [Paths and upright track](study.json)

Parsed C27 digest `80e152d010dce47c6a35befd3e6189771c3df6283cc7f2c37f8746e5fcc4b1a8`. Positions are x, y in mm from top left. Every rotation is 0°. The red lamp follows manual travel only. Push up for more.

| ID | Instance | Print | Function | Compact | Play |
|---|---|---|---|---|---|
| iTRIG | jackTRIG | TRIG | Strike on qualified rise, release rearms | 5.2, 111 | 5.6, 24 |
| iACC | jackACC | ACC | Sample dynamics on TRIG, no independent strike | 24.8, 111 | 5.6, 43 |
| kBASE | partkBASE | BASE | Resting tank frequency | 9.25, 16 | 21, 19 |
| sTAIL | track.panel | TAIL | Increase regenerative feedback after and during onset | 24.15, 51 | 41, 78 |
| kTONE | partkTONE | TONE | Brighten the parallel strike | 9.25, 74 | 24, 46 |
| kPUNCH | partkPUNCH | PUNCH | Shorten the initial tank time constant | 9.25, 54 | 22, 81 |
| oOUT | partoOUT | OUT | Complete voice after mix and ceiling | 20.2, 94 | 5.6, 109 |
| iPITCH | jackPITCH | PITCH | Transpose BASE at the next hit | 9.8, 94 | 5.6, 80 |
| kSPAN | partkSPAN | SPAN | Increase pitch response | 9.25, 35 | 41, 19 |

## Limiting pairs · actual / required mm

Span gives unused distance inside 105 mm. Feature is the master’s certified threshold. See the [screen assumptions](../../panel-tools/README.md).

| Check | Compact | Play |
|---|---|---|
| adjacent | iACC / neighbour · 0.2 / 0.05 | kSPAN / neighbour · 0.5 / 0.05 |
| body | iACC / support · 0.35 / 0.05 | iACC / support · 0.75 / 0.05 |
| column | iACC / oOUT · 17 / 13.68 | iACC / iTRIG · 19 / 13.68 |
| drape | iPITCH / kTONE · 9.00756 / 0.1 | iTRIG / kBASE · 5.19136 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | kTONE TONE / iPITCH PITCH · 3.7476 / 0.05 | kBASE BASE / iACC ACC · 7.6616 / 0.05 |
| legend | oOUT OUT / oOUT · 0.6404 / 0.05 | iTRIG TRIG / iTRIG · 0.6572 / 0.05 |
| motion | kPUNCH / sTAIL · 5.55 / 0.1 | kBASE / kSPAN · 8 / 0.1 |
| plug | iPITCH / oOUT · 0.4 / 0.1 | iTRIG / kBASE · 5.19136 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iPITCH / oOUT · 0.4 / 0.1 | kBASE / kSPAN · 2 / 0.1 |
| screw | kBASE / M3-1 · 5.07144 / 0.05 | kSPAN / M3-1 · 4 / 0.05 |
| span | sTAIL / kPUNCH · 81.44 / 0 | sTAIL / kPUNCH · 78.6549 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 22.6716 / 12 | jack shoulders · 85 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

The rear rectangles need 1576.870 mm² before gaps. The first width with (width − 0.2) × 109.8 mm² at least that large is 3 HP. Reduce only x pitch from each accepted layout. Every row rejects just that geometry. The 7 and 9 HP widths use proposed relief. Confirm on a strip.

| Layout | HP | Width mm | Limit | Actual / required mm |
|---|---|---|---|---|
| Compact | 3 | 14.9 | column | iPITCH / oOUT · 0 / 13.68 |
| Compact | 4 | 20.0 | column | iPITCH / oOUT · 0 / 13.68 |
| Compact | 5 | 25.0 | column | iPITCH / oOUT · 0 / 13.68 |
| Play | 3 | 14.9 | reach | kBASE / kSPAN · -12.099 / 0.1 |
| Play | 4 | 20.0 | reach | kBASE / kSPAN · -10.0792 / 0.1 |
| Play | 5 | 25.0 | reach | kBASE / kSPAN · -8.099 / 0.1 |
| Play | 6 | 30.0 | reach | kBASE / kSPAN · -6.1188 / 0.1 |
| Play | 7 | 35.16 | reach | kBASE / kSPAN · -4.0753 / 0.1 |
| Play | 8 | 40.3 | reach | kBASE / kSPAN · -2.0396 / 0.1 |
| Play | 9 | 45.32 | adjacent | kSPAN / neighbour · -0.4745 / 0.05 |
