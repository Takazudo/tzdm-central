# 909 Snare Snap · P134-A

**Proposal on physical hold. Paper, fit, real hands, listening and hardware NOT RUN.**

Patch WIRE alone and sweep SPLIT. Compare TONE endpoints before opening the shell level downstream.

Choose Compact at 7 HP. It saves 3 HP with the leads below the stroke. The tightest grip gap is 0.427154 mm between kDEC and kTUNE. Play at 10 HP leaves 1.4 mm at its tightest pair and moves the cables left for a low approach.

## Image assessment

D27 author review at 4 px/mm against [D16 P077-A](../../D16/P077-A/README.md) and [D19 P095-A](../../D19/P095-A/README.md). Wire Drag separates the snare output and Afterimage separates early and late energy. Here one stroke raises both wire bands while a dial changes their relative weight.

Both bare views and sheets retain the same names and contours. The single rounded slot in each cut matches the three overlaid lever positions. Each sheet shows the 50 mm bar. Check it on paper before trying the reach.

### Compact · 7 HP · 35.16 × 128.5 mm

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print](Compact-print.svg)

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

DEC sits above SNAP. TONE and SPLIT follow one another beside the slot, leaving WIRE at the lower right for isolated monitoring.

Try SNAP and TONE up to 24.08 mm, then TONE and SPLIT up to 20.00 mm centre to centre with one hand. Repeat fully patched.

Patch the upper row first, then the lower, left to right. TRIG → ACC → OUT → WIRE. Drop leads straight down.

Straight leads cross the title. All control names clear those leads. Each grip can hide its own name. Read after release. The model leaves neighbouring names visible.

### Play · 10 HP · 50.5 × 128.5 mm

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print](Play-print.svg)

architecture/dimensions.mdx · project panel table

The pitch pair shares a row. TONE and SPLIT are to the right of SNAP. The WIRE legend sits just left of the track name near its lower stop.

Try SNAP and TONE up to 29.92 mm, then TONE and SPLIT up to 26.00 mm centre to centre with one hand. Repeat fully patched.

Patch down the left column. TRIG → ACC → OUT → WIRE. Drop leads straight down.

Straight leads leave the title visible. All control names clear those leads. Each grip can hide its own name. Read after release. Also watch for DEC over ACC.

## Reject on a mock-up

Listen to WIRE separately. Sweep TONE against SPLIT, then close SNAP. Reject if the hand reaches DEC by mistake or confuses WIRE and OUT.

## Separate C27 experiment · NOT RUN

Use repeated noise state for transfer estimates. Compare branch coefficients and −3 dB crossings at both SPLIT limits. Sweep TUNE with ACC held. Measured cutoffs within 10% of commanded 2400/3000 and 900/6500 Hz pairs. No coherent shell line above −50 dBFS on WIRE.

## Shared hardware and printed names

[Circuit and traces](../../C27/P134-A.md) · [All 200 fitted instances](../../C27/P134-A.csv) · [Paths and upright track](study.json)

Parsed C27 digest `6bafde262df080764118b533298cc45aa84c8a09288283558a348f30ca26a309`. Positions are x, y in mm from top left. Every rotation is 0°. The red lamp follows manual travel only. Push up for more.

| ID | Instance | Print | Function | Compact | Play |
|---|---|---|---|---|---|
| iTRIG | jackTRIG | TRIG | Strike on qualified rise, release rearms | 13, 94 | 5.6, 24 |
| iACC | jackACC | ACC | Sample dynamics on TRIG, no independent strike | 23.5, 94 | 5.6, 43 |
| kTUNE | partkTUNE | TUNE | Set lower oscillator landing pitch | 9.2, 16 | 21, 17 |
| kBEND | partkBEND | BEND | Increase pitch kick on both modes | 9.2, 35 | 41, 17 |
| sSNAP | track.panel | SNAP | Raise summed wire contribution | 26, 56 | 21, 80 |
| kTONE | partkTONE | TONE | Shift wire weight toward the short bright branch | 9.2, 54 | 41, 73 |
| kDEC | partkDEC | DEC | Lengthen shell decay independently | 25.8, 24 | 21, 43 |
| oOUT | partoOUT | OUT | Complete voice after mix and ceiling | 5.35, 111 | 5.6, 80 |
| kSPLIT | partkSPLIT | SPLIT | Lower dark cutoff and raise bright cutoff | 9.2, 74 | 41, 99 |
| oWIRE | partoWIRE | WIRE | Both wire branches after SNAP | 29.6, 111 | 5.6, 109 |

## Limiting pairs · actual / required mm

Span gives unused distance inside 105 mm. Feature is the master’s certified threshold. See the [screen assumptions](../../panel-tools/README.md).

| Check | Compact | Play |
|---|---|---|
| adjacent | kBEND / neighbour · 0.2 / 0.05 | kBEND / neighbour · 0.5 / 0.05 |
| body | oOUT / support · 0.5 / 0.05 | iACC / support · 0.75 / 0.05 |
| column | iACC / oWIRE · 17 / 13.68 | iACC / iTRIG · 19 / 13.68 |
| drape | iTRIG / kSPLIT · 9.3578 / 0.1 | iACC / kDEC · 4.4 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | kSPLIT SPLIT / iTRIG TRIG · 3.7788 / 0.05 | sSNAP SNAP / oWIRE WIRE · 1.8184 / 0.05 |
| legend | oWIRE WIRE / oWIRE · 0.6116 / 0.05 | iTRIG TRIG / iTRIG · 0.6572 / 0.05 |
| motion | kDEC / kTUNE · 6.42715 / 0.1 | kBEND / kTUNE · 8 / 0.1 |
| plug | iACC / iTRIG · 0.5 / 0.1 | iACC / kDEC · 4.4 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDEC / kTUNE · 0.427154 / 0.1 | iACC / kDEC · 1.4 / 0.1 |
| screw | oOUT / M3-2 · 6.5 / 0.05 | kBEND / M3-1 · 2 / 0.05 |
| span | sSNAP / kTONE · 80.9209 / 0 | sSNAP / kTONE · 75.0824 / 0 |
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
| Play | 4 | 20.0 | reach | kBEND / kTUNE · -10.0792 / 0.1 |
| Play | 5 | 25.0 | reach | kBEND / kTUNE · -8.099 / 0.1 |
| Play | 6 | 30.0 | reach | kBEND / kTUNE · -6.1188 / 0.1 |
| Play | 7 | 35.16 | reach | kBEND / kTUNE · -4.0753 / 0.1 |
| Play | 8 | 40.3 | reach | kBEND / kTUNE · -2.0396 / 0.1 |
| Play | 9 | 45.32 | adjacent | kBEND / neighbour · -0.4745 / 0.05 |
