# 808 Cowbell · P135-A

**Proposal on physical hold. Paper, fit, real hands, listening and hardware NOT RUN.**

Listen to PAIR through an external gate. Sweep RATIOCV with TRIG idle, then strike and compare EDGE on OUT.

Choose Compact at 7 HP. It saves 3 HP with the leads below the stroke. The tightest grip gap is 2 mm between iRATIOCV and oPAIR. Play at 10 HP leaves 4.5 mm at its tightest pair and moves the cables left for a low approach.

## Image assessment

D27 author review at 4 px/mm against [D16 P078-A](../../D16/P078-A/README.md) and [D19 P093-A](../../D19/P093-A/README.md). Grain Spill offsets a third stroke and Hiss Freeze splits the blend from the read position. Here keep a single interval stroke separate from common transposition.

Both bare views and sheets retain the same names and contours. The single rounded slot in each cut matches the three overlaid lever positions. Each sheet shows the 50 mm bar. Check it on paper before trying the reach.

### Compact · 7 HP · 35.16 × 128.5 mm

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print](Compact-print.svg)

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

RATIOCV and PAIR sit above TRIG, ACC and OUT. Both long and short interval names remain visible on different levels, well below and beside EDGE.

Try RATIO and EDGE up to 22.84 mm centre to centre with one hand. Repeat fully patched.

Patch the upper row first, then the lower, left to right. RATIOCV → PAIR → TRIG → ACC → OUT. Drop leads straight down.

Straight leads cross the title. All control names clear those leads. Each grip can hide its own name. Read after release. The model leaves neighbouring names visible.

### Play · 10 HP · 50.5 × 128.5 mm

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print](Play-print.svg)

architecture/dimensions.mdx · project panel table

The full RATIOCV name sits below and left of RATIO. PAIR is the last red socket. The interval finger can leave the low end before tracing the CV lead.

Try RATIO and EDGE up to 27.77 mm centre to centre with one hand. Repeat fully patched.

Patch down the left column. TRIG → ACC → RATIOCV → OUT → PAIR. Drop leads straight down.

Straight leads leave the title visible. All control names clear those leads. Each grip can hide its own name. Read after release. The model leaves neighbouring names visible.

## Reject on a mock-up

Monitor the free PAIR and vary RATIO with EDGE held. Reject a mistaken OUT pull or a CV boot that blocks the lowest interval.

## Separate C27 experiment · NOT RUN

Set BASE 500 Hz and RATIO midpoint. Sweep ±5 V slowly. Compare PAIR amplitude and periods with and without TRIG while varying EDGE. Check coherent and opposite PAIR extrema before the limiter. Upper frequency 625…825 Hz within 1% and lower steady within 0.5%. Absolute interval error ≤0.002. PAIR bounded by 0.70 FS with no limiting. Gate-dependent PAIR level variation <0.5 dB, silent idle OUT below 5 mV RMS.

## Shared hardware and printed names

[Circuit and traces](../../C27/P135-A.md) · [All 198 fitted instances](../../C27/P135-A.csv) · [Paths and upright track](study.json)

Parsed C27 digest `c675e4783a095f99c03ff8cb56cb9f5e711aac91df17cfc1a544d6d5cc4ad830`. Positions are x, y in mm from top left. Every rotation is 0°. The red lamp follows manual travel only. Push up for more.

| ID | Instance | Print | Function | Compact | Play |
|---|---|---|---|---|---|
| iTRIG | jackTRIG | TRIG | Strike on qualified rise, release rearms | 5.35, 111 | 5.6, 24 |
| iACC | jackACC | ACC | Sample dynamics on TRIG, no independent strike | 17.5, 111 | 5.6, 43 |
| kBASE | partkBASE | BASE | Transpose the free-running pair together | 10, 16 | 41, 19 |
| sRATIO | track.panel | RATIO | Detune upper square against lower | 27, 39 | 22, 48 |
| kEDGE | partkEDGE | EDGE | Move the mixed band-pass upward | 10, 39 | 41, 53 |
| kDEC | partkDEC | DEC | Lengthen the slower fall | 10, 70 | 32, 94 |
| oOUT | partoOUT | OUT | Complete voice after mix and ceiling | 29.6, 111 | 5.6, 94 |
| iRATIOCV | jackRATIOCV | RATIOCV | Offset the interval continuously | 11.5, 94 | 5.6, 78 |
| oPAIR | partoPAIR | PAIR | Free-running 0.35 × (lower + upper) before gates and filter | 23.5, 94 | 5.6, 110 |

## Limiting pairs · actual / required mm

Span gives unused distance inside 105 mm. Feature is the master’s certified threshold. See the [screen assumptions](../../panel-tools/README.md).

| Check | Compact | Play |
|---|---|---|
| adjacent | iTRIG / neighbour · 0.35 / 0.05 | kBASE / neighbour · 0.5 / 0.05 |
| body | iTRIG / support · 0.5 / 0.05 | iACC / support · 0.75 / 0.05 |
| column | iACC / iRATIOCV · 17 / 13.68 | iRATIOCV / oOUT · 16 / 13.68 |
| drape | iRATIOCV / kDEC · 13.0468 / 0.1 | iACC / sRATIO · 8.9 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oPAIR PAIR / iRATIOCV RATIOCV · 2.8812 / 0.05 | sRATIO RATIO / iRATIOCV RATIOCV · 0.5616 / 0.05 |
| legend | iRATIOCV RATIOCV / iRATIOCV · 0.6044 / 0.05 | iTRIG TRIG / iTRIG · 0.6572 / 0.05 |
| motion | kEDGE / sRATIO · 7.65 / 0.1 | kEDGE / sRATIO · 9.65 / 0.1 |
| plug | iRATIOCV / oPAIR · 2 / 0.1 | iRATIOCV / oOUT · 6 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iRATIOCV / oPAIR · 2 / 0.1 | kEDGE / sRATIO · 4.5 / 0.1 |
| screw | iTRIG / M3-2 · 6.5 / 0.05 | kBASE / M3-1 · 4 / 0.05 |
| span | sRATIO / kEDGE · 82.1623 / 0 | sRATIO / kEDGE · 77.232 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 24.8681 / 12 | jack shoulders · 86 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

The rear rectangles need 1550.635 mm² before gaps. The first width with (width − 0.2) × 109.8 mm² at least that large is 3 HP. Reduce only x pitch from each accepted layout. Every row rejects just that geometry. The 7 and 9 HP widths use proposed relief. Confirm on a strip.

| Layout | HP | Width mm | Limit | Actual / required mm |
|---|---|---|---|---|
| Compact | 3 | 14.9 | column | iACC / iTRIG · 0 / 13.68 |
| Compact | 4 | 20.0 | column | iACC / iTRIG · 0 / 13.68 |
| Compact | 5 | 25.0 | column | iACC / iTRIG · 0 / 13.68 |
| Compact | 6 | 30.0 | adjacent | kBASE / neighbour · -0.4676 / 0.05 |
| Play | 3 | 14.9 | reach | kEDGE / sRATIO · -8.8941 / 0.1 |
| Play | 4 | 20.0 | reach | kEDGE / sRATIO · -6.9753 / 0.1 |
| Play | 5 | 25.0 | reach | kEDGE / sRATIO · -5.0941 / 0.1 |
| Play | 6 | 30.0 | adjacent | kBASE / neighbour · -3.3564 / 0.05 |
| Play | 7 | 35.16 | adjacent | kBASE / neighbour · -2.3857 / 0.05 |
| Play | 8 | 40.3 | adjacent | kBASE / neighbour · -1.4188 / 0.05 |
| Play | 9 | 45.32 | adjacent | kBASE / neighbour · -0.4745 / 0.05 |
