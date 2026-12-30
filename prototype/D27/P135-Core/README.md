# 808 Cowbell · P135-Core

**Proposal on physical hold. Paper, fit, real hands, listening and hardware NOT RUN.**

Pulse TRIG slowly. Raise BASE with RATIO halfway. Hear the first drop before moving EDGE across the pair.

Choose Compact at 6 HP. It saves 3 HP with the leads below the stroke. The tightest grip gap is 0.4 mm between kEDGE and sRATIO. Play at 9 HP leaves 0.5 mm at its tightest pair and moves the cables left for a low approach.

## Image assessment

D27 author review at 4 px/mm against [D16 P078-Core](../../D16/P078-Core/README.md) and [D19 P093-Core](../../D19/P093-Core/README.md). Grain Spill offsets a third stroke and Hiss Freeze splits the blend from the read position. Here keep a single interval stroke separate from common transposition.

Both bare views and sheets retain the same names and contours. The single rounded slot in each cut matches the three overlaid lever positions. Each sheet shows the 50 mm bar. Check it on paper before trying the reach.

### Compact · 6 HP · 30.0 × 128.5 mm

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print](Compact-print.svg)

architecture/dimensions.mdx · project panel table

EDGE meets RATIO high on the panel, with BASE above and DEC far below. The short return leaves the finger clear of the staggered strike sockets.

Try RATIO and EDGE up to 21.32 mm centre to centre with one hand. Repeat fully patched.

Patch from left to right across the staggered foot. TRIG → ACC → OUT. Drop leads straight down.

Straight leads cross the title. All control names clear those leads. Each grip can hide its own name. Read after release. The model leaves neighbouring names visible.

### Play · 9 HP · 45.32 × 128.5 mm

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print](Play-print.svg)

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

BASE sits above the interval track and DEC below it. EDGE is on the right at mid travel, leaving a straight stroke beside the patch column.

Try RATIO and EDGE up to 21.39 mm centre to centre with one hand. Repeat fully patched.

Patch down the left column. TRIG → ACC → OUT. Drop leads straight down.

Straight leads leave the title visible. All control names clear those leads. Each grip can hide its own name. Read after release. The model leaves neighbouring names visible.

## Reject on a mock-up

Set BASE once. Sweep RATIO against EDGE and return to the centre by sight. Reject if BASE shifts or the ACC cable has to be held aside.

## Separate C27 experiment · NOT RUN

Measure both periods in service observation at three BASE positions and both ratio stops. Verify individual envelopes and capture idle OUT after ten slow time constants. Interval error <5 cents after calibration, early drops 8 and 12 ms within 5%, idle below 5 mV RMS into 100 kΩ.

## Shared hardware and printed names

[Circuit and traces](../../C27/P135-Core.md) · [All 179 fitted instances](../../C27/P135-Core.csv) · [Paths and upright track](study.json)

Parsed C27 digest `cc9a6f8b5c0a4efb209ad520f752e74e09e0de33c8eece5f755cf36109a95871`. Positions are x, y in mm from top left. Every rotation is 0°. The red lamp follows manual travel only. Push up for more.

| ID | Instance | Print | Function | Compact | Play |
|---|---|---|---|---|---|
| iTRIG | jackTRIG | TRIG | Strike on qualified rise, release rearms | 5.2, 106 | 5.6, 24 |
| iACC | jackACC | ACC | Sample dynamics on TRIG, no independent strike | 15, 110 | 5.6, 43 |
| kBASE | partkBASE | BASE | Transpose the free-running pair together | 9.25, 17 | 26, 20 |
| sRATIO | track.panel | RATIO | Detune upper square against lower | 24.15, 41 | 21, 57 |
| kEDGE | partkEDGE | EDGE | Move the mixed band-pass upward | 9.25, 41 | 36, 57 |
| kDEC | partkDEC | DEC | Lengthen the slower fall | 9.25, 75 | 33, 99 |
| oOUT | partoOUT | OUT | Complete voice after mix and ceiling | 24.8, 106 | 5.6, 108 |

## Limiting pairs · actual / required mm

Span gives unused distance inside 105 mm. Feature is the master’s certified threshold. See the [screen assumptions](../../panel-tools/README.md).

| Check | Compact | Play |
|---|---|---|
| adjacent | iTRIG / neighbour · 0.2 / 0.05 | kEDGE / neighbour · 0.32 / 0.05 |
| body | iACC / iTRIG · 0.3 / 0.1 | iACC / support · 0.75 / 0.05 |
| column | — | iACC / iTRIG · 19 / 13.68 |
| drape | iTRIG / kDEC · 20.2634 / 0.1 | iACC / sRATIO · 7.9 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | iTRIG TRIG / iACC ACC · 3.9142 / 0.05 | kBASE BASE / iACC ACC · 7.8144 / 0.05 |
| legend | oOUT OUT / oOUT · 0.6404 / 0.05 | iTRIG TRIG / iTRIG · 0.6572 / 0.05 |
| motion | kEDGE / sRATIO · 5.55 / 0.1 | kEDGE / sRATIO · 5.65 / 0.1 |
| plug | iACC / iTRIG · 0.584895 / 0.1 | iACC / sRATIO · 7.05 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kEDGE / sRATIO · 0.4 / 0.1 | kEDGE / sRATIO · 0.5 / 0.1 |
| screw | kBASE / M3-1 · 5.84473 / 0.05 | kBASE / M3-1 · 7.54055 / 0.05 |
| span | sRATIO / kEDGE · 83.6793 / 0 | sRATIO / kEDGE · 83.6093 / 0 |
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
| Play | 3 | 14.9 | reach | kEDGE / sRATIO · -9.5684 / 0.1 |
| Play | 4 | 20.0 | reach | kEDGE / sRATIO · -7.8804 / 0.1 |
| Play | 5 | 25.0 | reach | kEDGE / sRATIO · -6.2255 / 0.1 |
| Play | 6 | 30.0 | reach | kEDGE / sRATIO · -4.5706 / 0.1 |
| Play | 7 | 35.16 | reach | kEDGE / sRATIO · -2.8627 / 0.1 |
| Play | 8 | 40.3 | reach | kEDGE / sRATIO · -1.1615 / 0.1 |
