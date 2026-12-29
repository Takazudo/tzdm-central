# 808 Snare Pair · P133-Core

**Proposal on physical hold. Paper, fit, real hands, listening and hardware NOT RUN.**

Trigger a slow roll. Pull SNAP down and sweep TONE between the two shells. Raise SNAP again while shortening WIRE.

Choose Compact at 6 HP. It saves 3 HP with the leads below the stroke. The tightest grip gap is 0.3 mm between kSNAP and sTONE. Play at 9 HP leaves 0.5 mm at its tightest pair and moves the cables left for a low approach.

## Image assessment

D27 author review at 4 px/mm against [D16 P077-Core](../../D16/P077-Core/README.md) and [D19 P092-Core](../../D19/P092-Core/README.md). Wire Drag puts the shell and wires on tracks. Spring Brake leaves a separate end to the stroke. Here listen for the two shells even with SNAP down.

Both bare views and sheets retain the same names and contours. The single rounded slot in each cut matches the three overlaid lever positions. Each sheet shows the 50 mm bar. Check it on paper before trying the reach.

### Compact · 6 HP · 30.0 × 128.5 mm

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print](Compact-print.svg)

architecture/dimensions.mdx · project panel table

The middle SNAP pointer aligns with TONE. TUNE is up out of the way and WIRE lies between the live grip and TRIG.

Try TONE and SNAP up to 21.25 mm centre to centre with one hand. Repeat fully patched.

Patch from left to right across the staggered foot. TRIG → ACC → OUT. Drop leads straight down.

Straight leads cross the title. All control names clear those leads. Each grip can hide its own name. Read after release. The model leaves neighbouring names visible.

### Play · 9 HP · 45.32 × 128.5 mm

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print](Play-print.svg)

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

TONE is on the cable side of SNAP. WIRE is a separate low target, leaving more room to lift away from the blend before changing decay.

Try TONE and SNAP up to 25.20 mm centre to centre with one hand. Repeat fully patched.

Patch down the left column. TRIG → ACC → OUT. Drop leads straight down.

Straight leads leave the title visible. All control names clear those leads. Each grip can hide its own name. Read after release. The model leaves neighbouring names visible.

## Reject on a mock-up

Move TONE stop to stop at zero SNAP, then bring SNAP back while shortening WIRE. Reject if TUNE drifts or the WIRE grip catches TRIG.

## Separate C27 experiment · NOT RUN

Set TUNE 160 Hz. Test TONE 0 and 1 at SNAP zero. Then enable wires at both ends. Compare wire energy above 2 kHz with shell terms muted in service observation. Peaks near 160 and 240 Hz within 3%, each >0.25 V peak at OUT, and wire level changes by <1 dB with TONE for identical noise state.

## Shared hardware and printed names

[Circuit and traces](../../C27/P133-Core.md) · [All 223 fitted instances](../../C27/P133-Core.csv) · [Paths and upright track](study.json)

Parsed C27 digest `46cb07f38941fa20ae35cd80005eda576ab397060238ad1b92551f7a7d2e330a`. Positions are x, y in mm from top left. Every rotation is 0°. The red lamp follows manual travel only. Push up for more.

| ID | Instance | Print | Function | Compact | Play |
|---|---|---|---|---|---|
| iTRIG | jackTRIG | TRIG | Strike on qualified rise, release rearms | 5.2, 106 | 5.6, 24 |
| iACC | jackACC | ACC | Sample dynamics on TRIG, no independent strike | 15, 110 | 5.6, 43 |
| kTUNE | partkTUNE | TUNE | Move both bridged-T poles together | 9.2, 19 | 35, 19 |
| sTONE | track.panel | TONE | Transfer shell weight from lower to upper | 24, 53 | 21, 47 |
| kSNAP | partkSNAP | SNAP | Raise wire path without stealing skin level | 9.2, 53 | 36, 52 |
| kWIRE | partkWIRE | WIRE | Lengthen wire decay | 9.2, 79 | 31, 91 |
| oOUT | partoOUT | OUT | Complete voice after mix and ceiling | 24.8, 106 | 5.6, 108 |

## Limiting pairs · actual / required mm

Span gives unused distance inside 105 mm. Feature is the master’s certified threshold. See the [screen assumptions](../../panel-tools/README.md).

| Check | Compact | Play |
|---|---|---|
| adjacent | iTRIG / neighbour · 0.2 / 0.05 | kSNAP / neighbour · 0.32 / 0.05 |
| body | iACC / iTRIG · 0.3 / 0.1 | iACC / support · 0.75 / 0.05 |
| column | — | iACC / iTRIG · 19 / 13.68 |
| drape | iTRIG / kWIRE · 16.2947 / 0.1 | iACC / sTONE · 7.9 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | iTRIG TRIG / iACC ACC · 3.9142 / 0.05 | sTONE TONE / kSNAP SNAP · 7.8456 / 0.05 |
| legend | oOUT OUT / oOUT · 0.6404 / 0.05 | iTRIG TRIG / iTRIG · 0.6572 / 0.05 |
| motion | kSNAP / sTONE · 5.45 / 0.1 | kSNAP / sTONE · 5.65 / 0.1 |
| plug | iACC / iTRIG · 0.584895 / 0.1 | iACC / sTONE · 7.05 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kSNAP / sTONE · 0.3 / 0.1 | kSNAP / sTONE · 0.5 / 0.1 |
| screw | kTUNE / M3-1 · 7.48187 / 0.05 | kTUNE / M3-1 · 4.0126 / 0.05 |
| span | sTONE / kSNAP · 83.7491 / 0 | sTONE / kSNAP · 79.7996 / 0 |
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
| Play | 3 | 14.9 | reach | kSNAP / sTONE · -9.5684 / 0.1 |
| Play | 4 | 20.0 | reach | kSNAP / sTONE · -7.8804 / 0.1 |
| Play | 5 | 25.0 | reach | kSNAP / sTONE · -6.2255 / 0.1 |
| Play | 6 | 30.0 | reach | kSNAP / sTONE · -4.5706 / 0.1 |
| Play | 7 | 35.16 | reach | kSNAP / sTONE · -2.8627 / 0.1 |
| Play | 8 | 40.3 | reach | kSNAP / sTONE · -1.1615 / 0.1 |
