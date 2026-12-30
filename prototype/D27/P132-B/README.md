# 909 Kick Drop · P132-B

**Proposal on physical hold. Paper, fit, real hands, listening and hardware NOT RUN.**

Route a bipolar envelope to BENDCV and monitor CLICK separately. Keep BEND halfway and strike at opposite modulation peaks.

Choose Compact at 7 HP. It saves 3 HP with the leads below the stroke. The tightest grip gap is 1 mm between kATT and kBEND. Play at 10 HP leaves 3 mm at its tightest pair and moves the cables left for a low approach.

## Image assessment

D27 author review at 4 px/mm against [D16 P079-B](../../D16/P079-B/README.md) and [D19 P094-B](../../D19/P094-B/README.md). Rim Distance separates hit order from timbre. Moving Null keeps the anchor apart from its moving controls. Look for a fixed landing pitch outside the bend gesture.

Both bare views and sheets retain the same names and contours. The single rounded slot in each cut matches the three overlaid lever positions. Each sheet shows the 50 mm bar. Check it on paper before trying the reach.

### Compact · 7 HP · 35.16 × 128.5 mm

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print](Compact-print.svg)

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

BENDCV and CLICK share the upper patch row. The long CV name clears the three leads below. BASE is below DEC, away from BEND.

Try FALL and BEND up to 24.93 mm centre to centre with one hand. Repeat fully patched.

Patch the upper row first, then the lower, left to right. BENDCV → CLICK → TRIG → ACC → OUT. Drop leads straight down.

Straight leads cross the title. All control names clear those leads. Each grip can hide its own name. Read after release. The model leaves neighbouring names visible.

### Play · 10 HP · 50.5 × 128.5 mm

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print](Play-print.svg)

architecture/dimensions.mdx · project panel table

BEND faces a central FALL slot. The gap left of the cut keeps the final V of BENDCV visible. The two red outputs stack below it.

Try FALL and BEND up to 23.21 mm centre to centre with one hand. Repeat fully patched.

Patch down the left column. TRIG → ACC → BENDCV → OUT → CLICK. Drop leads straight down.

Straight leads leave the title visible. All control names clear those leads. Each grip can hide its own name. Read after release. Also watch for ATT over ACC and FALL over BENDCV.

## Reject on a mock-up

Insert BENDCV with both outputs occupied. Hold BEND halfway and vary FALL. Reject if the hand masks which lead is CLICK after release or brushes BASE.

## Separate C27 experiment · NOT RUN

Apply −5 and +5 V at BASE 50 Hz. Compare the first increment and the 900 ms landing. Sweep DEC at identical noise state, then close ATT. Initial targets 50 and 200 Hz within 1%, both settle within 1 cent of 50 Hz, CLICK changes by <0.5 dB with DEC and is below 5 mV RMS at closed ATT.

## Shared hardware and printed names

[Circuit and traces](../../C27/P132-B.md) · [All 205 fitted instances](../../C27/P132-B.csv) · [Paths and upright track](study.json)

Parsed C27 digest `c1e5e2b4e232b791331c16560752b46b5c4833f8eec08f0f57c05fad6e7293a0`. Positions are x, y in mm from top left. Every rotation is 0°. The red lamp follows manual travel only. Push up for more.

| ID | Instance | Print | Function | Compact | Play |
|---|---|---|---|---|---|
| iTRIG | jackTRIG | TRIG | Strike on qualified rise, release rearms | 5.35, 111 | 5.6, 24 |
| iACC | jackACC | ACC | Sample dynamics on TRIG, no independent strike | 17.5, 111 | 5.6, 43 |
| kBASE | partkBASE | BASE | Set VCO landing frequency | 10, 74 | 41, 18 |
| kBEND | partkBEND | BEND | Increase initial pitch offset | 10, 36 | 41, 71 |
| sFALL | track.panel | FALL | Lengthen pitch envelope | 28, 38 | 23.5, 71 |
| kATT | partkATT | ATT | Raise pulse and noise together | 10, 17 | 21, 33 |
| kDEC | partkDEC | DEC | Lengthen body loudness decay | 10, 55 | 40, 101 |
| oOUT | partoOUT | OUT | Complete voice after mix and ceiling | 29.6, 111 | 5.6, 89 |
| iBENDCV | jackBENDCV | BENDCV | Offset bend depth at strike | 11.5, 94 | 5.6, 67 |
| oCLICK | partoCLICK | CLICK | Pulse and noise after ATT alone | 23.5, 94 | 5.6, 110 |

## Limiting pairs · actual / required mm

Span gives unused distance inside 105 mm. Feature is the master’s certified threshold. See the [screen assumptions](../../panel-tools/README.md).

| Check | Compact | Play |
|---|---|---|
| adjacent | iTRIG / neighbour · 0.35 / 0.05 | kBASE / neighbour · 0.5 / 0.05 |
| body | iTRIG / support · 0.5 / 0.05 | iACC / support · 0.75 / 0.05 |
| column | iACC / iBENDCV · 17 / 13.68 | iACC / iTRIG · 19 / 13.68 |
| drape | iBENDCV / kBASE · 9.05617 / 0.1 | iTRIG / kATT · 4.4 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oCLICK CLICK / iBENDCV BENDCV · 2.3844 / 0.05 | kATT ATT / iACC ACC · 3.6784 / 0.05 |
| legend | iBENDCV BENDCV / iBENDCV · 0.6044 / 0.05 | iACC ACC / kATT · 0.620932 / 0.05 |
| motion | kATT / kBEND · 7 / 0.1 | kBEND / sFALL · 8.15 / 0.1 |
| plug | iBENDCV / oCLICK · 2 / 0.1 | iTRIG / kATT · 6.83704 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kATT / kBEND · 1 / 0.1 | kBEND / sFALL · 3 / 0.1 |
| screw | iTRIG / M3-2 · 6.5 / 0.05 | kBASE / M3-1 · 3 / 0.05 |
| span | sFALL / kBEND · 80.0688 / 0 | sFALL / kBEND · 81.7877 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 24.8681 / 12 | jack shoulders · 86 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

The rear rectangles need 1706.830 mm² before gaps. The first width with (width − 0.2) × 109.8 mm² at least that large is 4 HP. Reduce only x pitch from each accepted layout. Every row rejects just that geometry. The 7 and 9 HP widths use proposed relief. Confirm on a strip.

| Layout | HP | Width mm | Limit | Actual / required mm |
|---|---|---|---|---|
| Compact | 4 | 20.0 | column | iACC / iTRIG · 0 / 13.68 |
| Compact | 5 | 25.0 | column | iACC / iTRIG · 0 / 13.68 |
| Compact | 6 | 30.0 | adjacent | kATT / neighbour · -0.4676 / 0.05 |
| Play | 4 | 20.0 | reach | kBEND / sFALL · -7.5693 / 0.1 |
| Play | 5 | 25.0 | reach | kBEND / sFALL · -5.8367 / 0.1 |
| Play | 6 | 30.0 | reach | kBEND / sFALL · -4.104 / 0.1 |
| Play | 7 | 35.16 | legend | iACC ACC / kATT · -3.13839 / 0.05 |
| Play | 8 | 40.3 | legend | iACC ACC / kATT · -2.09388 / 0.05 |
| Play | 9 | 45.32 | legend | iACC ACC / kATT · -0.813054 / 0.05 |
