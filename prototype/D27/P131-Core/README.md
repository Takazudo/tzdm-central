# 808 Kick Bloom · P131-Core

**Proposal on physical hold. Paper, fit, real hands, listening and hardware NOT RUN.**

Drive TRIG from a gate sequencer. Alternate low and high ACC while raising TAIL and keeping BASE at 55 Hz.

Choose Compact at 6 HP. It saves 3 HP with the leads below the stroke. The tightest grip gap is 0.35 mm between kPUNCH and sTAIL. Play at 9 HP leaves 1.5 mm at its tightest pair and moves the cables left for a low approach.

## Image assessment

D27 author review at 4 px/mm against [D16 P076-Core](../../D16/P076-Core/README.md) and [D19 P091-Core](../../D19/P091-Core/README.md). Heel & Toe spreads the opening over a bank. Echo Relay puts a stop beside the return. Here PUNCH has to stay reachable during the whole TAIL stroke.

Both bare views and sheets retain the same names and contours. The single rounded slot in each cut matches the three overlaid lever positions. Each sheet shows the 50 mm bar. Check it on paper before trying the reach.

### Compact · 6 HP · 30.0 × 128.5 mm

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print](Compact-print.svg)

architecture/dimensions.mdx · project panel table

BASE and TONE bracket PUNCH. Its pointer meets the middle of TAIL across a narrow gap, so a thumb can stay level while the index finger changes the onset.

Try TAIL and PUNCH up to 21.29 mm centre to centre with one hand. Repeat fully patched.

Patch from left to right across the staggered foot. TRIG → ACC → OUT. Drop leads straight down.

Straight leads cross the title. All control names clear those leads. Each grip can hide its own name. Read after release. The model leaves neighbouring names visible.

### Play · 9 HP · 45.32 × 128.5 mm

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print](Play-print.svg)

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

The upper diagonal holds tuning and colour. The empty space below TONE separates that setup from the low PUNCH and TAIL pair.

Try TAIL and PUNCH up to 22.10 mm centre to centre with one hand. Repeat fully patched.

Patch down the left column. TRIG → ACC → OUT. Drop leads straight down.

Straight leads leave the title visible. All control names clear those leads. Each grip can hide its own name. Read after release. The model leaves neighbouring names visible.

## Reject on a mock-up

Mark BASE at 55 Hz. Alternate short and long TAIL with PUNCH held, then release for a second hit. Reject if BASE or TONE moves, or the OUT boot catches the return.

## Separate C27 experiment · NOT RUN

Sweep TAIL at both BASE limits, compare 0 and 5 V ACC, then inject a second hit 2 ms (near the initial peak) and separately 4.5 ms after the first at 55 Hz with PUNCH zero. Inspect tank and OUT independently. At full TAIL require 80…170 ms fitted time constant, no growth after the pair, full accent first peak ≥1.4× low, both injection pulses present and |Y| below 5 V.

## Shared hardware and printed names

[Circuit and traces](../../C27/P131-Core.md) · [All 209 fitted instances](../../C27/P131-Core.csv) · [Paths and upright track](study.json)

Parsed C27 digest `aa868a6b1c51e8f4532ad10fe9edccdcc4323ede7f11b160511c1a72321b1f1a`. Positions are x, y in mm from top left. Every rotation is 0°. The red lamp follows manual travel only. Push up for more.

| ID | Instance | Print | Function | Compact | Play |
|---|---|---|---|---|---|
| iTRIG | jackTRIG | TRIG | Strike on qualified rise, release rearms | 5.2, 106 | 5.6, 24 |
| iACC | jackACC | ACC | Sample dynamics on TRIG, no independent strike | 15, 110 | 5.6, 43 |
| kBASE | partkBASE | BASE | Resting tank frequency | 9.25, 18 | 21, 20 |
| sTAIL | track.panel | TAIL | Increase regenerative feedback after and during onset | 24.1, 47 | 36, 74 |
| kTONE | partkTONE | TONE | Brighten the parallel strike | 9.25, 78 | 35, 37 |
| kPUNCH | partkPUNCH | PUNCH | Shorten the initial tank time constant | 9.25, 47 | 20, 74 |
| oOUT | partoOUT | OUT | Complete voice after mix and ceiling | 24.8, 106 | 5.6, 108 |

## Limiting pairs · actual / required mm

Span gives unused distance inside 105 mm. Feature is the master’s certified threshold. See the [screen assumptions](../../panel-tools/README.md).

| Check | Compact | Play |
|---|---|---|
| adjacent | iTRIG / neighbour · 0.2 / 0.05 | iACC / neighbour · 0.6 / 0.05 |
| body | iACC / iTRIG · 0.3 / 0.1 | iACC / support · 0.75 / 0.05 |
| column | — | iACC / iTRIG · 19 / 13.68 |
| drape | iTRIG / kTONE · 17.2914 / 0.1 | iACC / kPUNCH · 3.4 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | iTRIG TRIG / iACC ACC · 3.9142 / 0.05 | kBASE BASE / iACC ACC · 6.6616 / 0.05 |
| legend | oOUT OUT / oOUT · 0.6404 / 0.05 | iTRIG TRIG / iTRIG · 0.6572 / 0.05 |
| motion | kPUNCH / sTAIL · 5.5 / 0.1 | kPUNCH / sTAIL · 6.65 / 0.1 |
| plug | iACC / iTRIG · 0.584895 / 0.1 | iTRIG / kBASE · 4.911 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kPUNCH / sTAIL · 0.35 / 0.1 | kPUNCH / sTAIL · 1.5 / 0.1 |
| screw | kBASE / M3-1 · 6.63959 / 0.05 | oOUT / M3-2 · 9.5 / 0.05 |
| span | sTAIL / kPUNCH · 83.7142 / 0 | sTAIL / kPUNCH · 82.8966 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 19.6 / 12 | jack shoulders · 84 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

The rear rectangles need 1290.715 mm² before gaps. The first width with (width − 0.2) × 109.8 mm² at least that large is 3 HP. Reduce only x pitch from each accepted layout. Every row rejects just that geometry. The 7 and 9 HP widths use proposed relief. Confirm on a strip.

| Layout | HP | Width mm | Limit | Actual / required mm |
|---|---|---|---|---|
| Compact | 3 | 14.9 | column | iACC / iTRIG · 4 / 13.68 |
| Compact | 4 | 20.0 | column | iACC / iTRIG · 4 / 13.68 |
| Compact | 5 | 25.0 | column | iACC / iTRIG · 4 / 13.68 |
| Play | 3 | 14.9 | reach | kPUNCH / sTAIL · -9.2397 / 0.1 |
| Play | 4 | 20.0 | reach | kPUNCH / sTAIL · -7.4391 / 0.1 |
| Play | 5 | 25.0 | reach | kPUNCH / sTAIL · -5.6739 / 0.1 |
| Play | 6 | 30.0 | reach | kPUNCH / sTAIL · -3.9087 / 0.1 |
| Play | 7 | 35.16 | reach | kPUNCH / sTAIL · -2.0869 / 0.1 |
| Play | 8 | 40.3 | reach | kPUNCH / sTAIL · -0.2722 / 0.1 |
