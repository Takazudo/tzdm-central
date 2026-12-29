# 909 Snare Snap · P134-Core

**Proposal on physical hold. Paper, fit, real hands, listening and hardware NOT RUN.**

Strike alternating accents. Sweep SNAP upward with DEC short, then move TONE to isolate the shorter bright wire.

Choose Compact at 6 HP. It saves 4 HP with the leads below the stroke. The tightest grip gap is 0.4 mm between kTONE and sSNAP. Play at 10 HP leaves 2.52755 mm at its tightest pair and moves the cables left for a low approach.

## Image assessment

D27 author review at 4 px/mm against [D16 P077-Core](../../D16/P077-Core/README.md) and [D19 P095-Core](../../D19/P095-Core/README.md). Wire Drag separates the snare output and Afterimage separates early and late energy. Here one stroke raises both wire bands while a dial changes their relative weight.

Both bare views and sheets retain the same names and contours. The single rounded slot in each cut matches the three overlaid lever positions. Each sheet shows the 50 mm bar. Check it on paper before trying the reach.

### Compact · 6 HP · 30.0 × 128.5 mm

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print](Compact-print.svg)

architecture/dimensions.mdx · project panel table

TUNE and BEND lead down to TONE. The low SNAP throw passes TONE toward DEC, so the decay mark is the one to watch.

Try SNAP and TONE up to 22.79 mm centre to centre with one hand. Repeat fully patched.

Patch from left to right across the staggered foot. TRIG → ACC → OUT. Drop leads straight down.

Straight leads cross the title. All control names clear those leads. Each grip can hide its own name. Read after release. The model leaves neighbouring names visible.

### Play · 10 HP · 50.5 × 128.5 mm

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print](Play-print.svg)

architecture/dimensions.mdx · project panel table

The upper triangle groups both oscillators’ pitch and decay. TONE and SNAP face each other below it, separating wire brightness from shell length.

Try SNAP and TONE up to 24.36 mm centre to centre with one hand. Repeat fully patched.

Patch down the left column. TRIG → ACC → OUT. Drop leads straight down.

Straight leads leave the title visible. All control names clear those leads. Each grip can hide its own name. Read after release. The model leaves neighbouring names visible.

## Reject on a mock-up

Mark DEC short. Alternate accents, ride SNAP and turn TONE toward bright. Reject if DEC moves or the hand stops short of zero SNAP.

## Separate C27 experiment · NOT RUN

Use two edges within one qualification window, then two with a full 1 ms low. Compare oscillator start indices and the noise counter. Sweep DEC at both SNAP stops. Exactly one then two starts, zero frame skew, uninterrupted noise sequence. Wire decay varies <2% with DEC, no residual wire above −50 dBFS at SNAP zero.

## Shared hardware and printed names

[Circuit and traces](../../C27/P134-Core.md) · [All 184 fitted instances](../../C27/P134-Core.csv) · [Paths and upright track](study.json)

Parsed C27 digest `dbb6c8343fabe0370dd678add80058636c09c9156099c0c05f6ebc7885a8879b`. Positions are x, y in mm from top left. Every rotation is 0°. The red lamp follows manual travel only. Push up for more.

| ID | Instance | Print | Function | Compact | Play |
|---|---|---|---|---|---|
| iTRIG | jackTRIG | TRIG | Strike on qualified rise, release rearms | 5.2, 106 | 5.6, 24 |
| iACC | jackACC | ACC | Sample dynamics on TRIG, no independent strike | 15, 110 | 5.6, 43 |
| kTUNE | partkTUNE | TUNE | Set lower oscillator landing pitch | 9.35, 17 | 21, 18 |
| kBEND | partkBEND | BEND | Increase pitch kick on both modes | 9.35, 37 | 41, 27 |
| sSNAP | track.panel | SNAP | Raise summed wire contribution | 24.25, 63 | 40, 84 |
| kTONE | partkTONE | TONE | Shift wire weight toward the short bright branch | 9.35, 61 | 21, 84 |
| kDEC | partkDEC | DEC | Lengthen shell decay independently | 9.35, 82 | 21, 50 |
| oOUT | partoOUT | OUT | Complete voice after mix and ceiling | 24.8, 106 | 5.6, 108 |

## Limiting pairs · actual / required mm

Span gives unused distance inside 105 mm. Feature is the master’s certified threshold. See the [screen assumptions](../../panel-tools/README.md).

| Check | Compact | Play |
|---|---|---|
| adjacent | iTRIG / neighbour · 0.2 / 0.05 | kBEND / neighbour · 0.5 / 0.05 |
| body | iACC / iTRIG · 0.3 / 0.1 | iACC / support · 0.75 / 0.05 |
| column | — | iACC / iTRIG · 19 / 13.68 |
| drape | iTRIG / kDEC · 13.3562 / 0.1 | iACC / kDEC · 4.4 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | iTRIG TRIG / iACC ACC · 3.9142 / 0.05 | oOUT OUT / kTONE TONE · 7.6976 / 0.05 |
| legend | oOUT OUT / oOUT · 0.6404 / 0.05 | iTRIG TRIG / iTRIG · 0.6572 / 0.05 |
| motion | kTONE / sSNAP · 5.55 / 0.1 | kTONE / sSNAP · 9.65 / 0.1 |
| plug | iACC / iTRIG · 0.584895 / 0.1 | iTRIG / kTUNE · 5.52755 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kTONE / sSNAP · 0.4 / 0.1 | iTRIG / kTUNE · 2.52755 / 0.1 |
| screw | kTUNE / M3-1 · 5.78289 / 0.05 | oOUT / M3-2 · 9.5 / 0.05 |
| span | sSNAP / kTONE · 82.2059 / 0 | sSNAP / kTONE · 80.6369 / 0 |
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
| Play | 3 | 14.9 | reach | kTONE / sSNAP · -8.894 / 0.1 |
| Play | 4 | 20.0 | reach | kTONE / sSNAP · -6.9752 / 0.1 |
| Play | 5 | 25.0 | reach | kTONE / sSNAP · -5.094 / 0.1 |
| Play | 6 | 30.0 | adjacent | kBEND / neighbour · -3.3564 / 0.05 |
| Play | 7 | 35.16 | adjacent | kBEND / neighbour · -2.3857 / 0.05 |
| Play | 8 | 40.3 | adjacent | kBEND / neighbour · -1.4188 / 0.05 |
| Play | 9 | 45.32 | adjacent | kBEND / neighbour · -0.4745 / 0.05 |
