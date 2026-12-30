# 808 Snare Pair · P133-A

**Proposal on physical hold. Paper, fit, real hands, listening and hardware NOT RUN.**

Patch SKIN to a separate processor. Hold TONE halfway while opening RATIO, then add wires on OUT.

Choose Compact at 6 HP. It saves 4 HP with the leads below the stroke. The tightest grip gap is 0.4 mm between kRATIO and sTONE. Play at 10 HP leaves 1.911 mm at its tightest pair and moves the cables left for a low approach.

## Image assessment

D27 author review at 4 px/mm against [D16 P077-A](../../D16/P077-A/README.md) and [D19 P092-A](../../D19/P092-A/README.md). Wire Drag puts the shell and wires on tracks. Spring Brake leaves a separate end to the stroke. Here listen for the two shells even with SNAP down.

Both bare views and sheets retain the same names and contours. The single rounded slot in each cut matches the three overlaid lever positions. Each sheet shows the 50 mm bar. Check it on paper before trying the reach.

### Compact · 6 HP · 30.0 × 128.5 mm

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print](Compact-print.svg)

architecture/dimensions.mdx · project panel table

RATIO and SNAP flank the middle of the TONE slot vertically. The two adjacent red sockets put SKIN nearest the right edge.

Try TONE and SNAP up to 27.61 mm, then TONE and RATIO up to 30.18 mm centre to centre with one hand. Repeat fully patched.

Patch the upper row first, then the lower, left to right. OUT → SKIN → TRIG → ACC. Drop leads straight down.

Straight leads cross the title. All control names clear those leads. Each grip can hide its own name. Read after release. The model leaves neighbouring names visible.

### Play · 10 HP · 50.5 × 128.5 mm

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print](Play-print.svg)

architecture/dimensions.mdx · project panel table

The tuning pair occupies the top. SNAP faces TONE and WIRE drops below. The bottom SKIN lead can be traced separately from OUT above it.

Try TONE and SNAP up to 25.15 mm, then TONE and RATIO up to 52.23 mm centre to centre with one hand. Repeat fully patched.

Patch down the left column. TRIG → ACC → OUT → SKIN. Drop leads straight down.

Straight leads leave the title visible. All control names clear those leads. Each grip can hide its own name. Read after release. The model leaves neighbouring names visible.

## Reject on a mock-up

Monitor SKIN, hold TONE midway and reach from RATIO to SNAP. Reject if the change moves TUNE or requires unplugging either output.

## Separate C27 experiment · NOT RUN

Sweep both TUNE endpoints and RATIO stops with otherwise identical hits. Compare SKIN while alternating SNAP and WIRE. Upper/lower ratio within 4% of the command including 306 Hz upper target. Lower drift <1%, wire-dependent SKIN change below 5 mV RMS.

## Shared hardware and printed names

[Circuit and traces](../../C27/P133-A.md) · [All 237 fitted instances](../../C27/P133-A.csv) · [Paths and upright track](study.json)

Parsed C27 digest `e42be6ad3d938821d68bd634d93e9f4983ab247ec39c257652f41fb14f0be55c`. Positions are x, y in mm from top left. Every rotation is 0°. The red lamp follows manual travel only. Push up for more.

| ID | Instance | Print | Function | Compact | Play |
|---|---|---|---|---|---|
| iTRIG | jackTRIG | TRIG | Strike on qualified rise, release rearms | 5.2, 111 | 5.6, 24 |
| iACC | jackACC | ACC | Sample dynamics on TRIG, no independent strike | 24.8, 111 | 5.6, 43 |
| kTUNE | partkTUNE | TUNE | Move both bridged-T poles together | 9.25, 16 | 21, 20 |
| sTONE | track.panel | TONE | Transfer shell weight from lower to upper | 24.15, 46 | 21, 58 |
| kSNAP | partkSNAP | SNAP | Raise wire path without stealing skin level | 9.25, 54 | 41, 58 |
| kWIRE | partkWIRE | WIRE | Lengthen wire decay | 9.25, 73 | 41, 98 |
| oOUT | partoOUT | OUT | Complete voice after mix and ceiling | 9.8, 94 | 5.6, 80 |
| kRATIO | partkRATIO | RATIO | Raise upper mode relative to lower | 9.25, 35 | 41, 25 |
| oSKIN | partoSKIN | SKIN | Balanced shell bus before wires | 20.2, 94 | 5.6, 109 |

## Limiting pairs · actual / required mm

Span gives unused distance inside 105 mm. Feature is the master’s certified threshold. See the [screen assumptions](../../panel-tools/README.md).

| Check | Compact | Play |
|---|---|---|
| adjacent | iACC / neighbour · 0.2 / 0.05 | kRATIO / neighbour · 0.5 / 0.05 |
| body | iACC / support · 0.35 / 0.05 | iACC / support · 0.75 / 0.05 |
| column | iACC / oSKIN · 17 / 13.68 | iACC / iTRIG · 19 / 13.68 |
| drape | kWIRE / oOUT · 10.0072 / 0.1 | iTRIG / kTUNE · 4.911 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oSKIN SKIN / oOUT OUT · 4.4612 / 0.05 | sTONE TONE / oOUT OUT · 3.7664 / 0.05 |
| legend | oSKIN SKIN / oSKIN · 0.626 / 0.05 | iTRIG TRIG / iTRIG · 0.6572 / 0.05 |
| motion | kRATIO / sTONE · 5.55 / 0.1 | kRATIO / kTUNE · 8.61553 / 0.1 |
| plug | oOUT / oSKIN · 0.4 / 0.1 | iTRIG / kTUNE · 4.911 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kRATIO / sTONE · 0.4 / 0.1 | iTRIG / kTUNE · 1.911 / 0.1 |
| screw | kTUNE / M3-1 · 5.07144 / 0.05 | oSKIN / M3-2 · 8.5 / 0.05 |
| span | sTONE / kRATIO · 74.816 / 0 | sTONE / kRATIO · 52.7691 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 22.6716 / 12 | jack shoulders · 85 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

The rear rectangles need 1576.870 mm² before gaps. The first width with (width − 0.2) × 109.8 mm² at least that large is 3 HP. Reduce only x pitch from each accepted layout. Every row rejects just that geometry. The 7 and 9 HP widths use proposed relief. Confirm on a strip.

| Layout | HP | Width mm | Limit | Actual / required mm |
|---|---|---|---|---|
| Compact | 3 | 14.9 | column | oOUT / oSKIN · 0 / 13.68 |
| Compact | 4 | 20.0 | column | oOUT / oSKIN · 0 / 13.68 |
| Compact | 5 | 25.0 | column | oOUT / oSKIN · 0 / 13.68 |
| Play | 3 | 14.9 | reach | kRATIO / kTUNE · -10.2655 / 0.1 |
| Play | 4 | 20.0 | reach | kRATIO / kTUNE · -8.63309 / 0.1 |
| Play | 5 | 25.0 | reach | kRATIO / kTUNE · -6.90812 / 0.1 |
| Play | 6 | 30.0 | reach | kRATIO / kTUNE · -5.10958 / 0.1 |
| Play | 7 | 35.16 | reach | kRATIO / kTUNE · -3.20482 / 0.1 |
| Play | 8 | 40.3 | adjacent | kRATIO / neighbour · -1.4188 / 0.05 |
| Play | 9 | 45.32 | adjacent | kRATIO / neighbour · -0.4745 / 0.05 |
