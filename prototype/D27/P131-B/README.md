# 808 Kick Bloom · P131-B

**Proposal on physical hold. Paper, fit, real hands, listening and hardware NOT RUN.**

Send ENV to a high impedance CV input. Strike at maximum TAIL, then raise DAMP while the tank still rings.

Choose Compact at 7 HP. It saves 2 HP with the leads below the stroke. The tightest grip gap is 2 mm between iDAMP and oENV. Play at 9 HP leaves 0.5 mm at its tightest pair and moves the cables left for a low approach.

## Image assessment

D27 author review at 4 px/mm against [D16 P076-B](../../D16/P076-B/README.md) and [D19 P091-B](../../D19/P091-B/README.md). Heel & Toe spreads the opening over a bank. Echo Relay puts a stop beside the return. Here PUNCH has to stay reachable during the whole TAIL stroke.

Both bare views and sheets retain the same names and contours. The single rounded slot in each cut matches the three overlaid lever positions. Each sheet shows the 50 mm bar. Check it on paper before trying the reach.

### Compact · 7 HP · 35.16 × 128.5 mm

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print](Compact-print.svg)

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

DAMP and ENV sit above the three regular ports. Their opposite nut colours separate a stop command from the follower. PUNCH is level with TAIL.

Try TAIL and PUNCH up to 22.84 mm centre to centre with one hand. Repeat fully patched.

Patch the upper row first, then the lower, left to right. DAMP → ENV → TRIG → ACC → OUT. Drop leads straight down.

Straight leads cross the title. All control names clear those leads. Each grip can hide its own name. Read after release. The model leaves neighbouring names visible.

### Play · 9 HP · 45.32 × 128.5 mm

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print](Play-print.svg)

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

DAMP is third down. TAIL is inside the right hand’s three-dial arc. The DAMP legend sits close to the moving finger, so read it before the stroke.

Try TAIL and PUNCH up to 26.83 mm centre to centre with one hand. Repeat fully patched.

Patch down the left column. TRIG → ACC → DAMP → OUT → ENV. Drop leads straight down.

Straight leads leave the title visible. All control names clear those leads. Each grip can hide its own name. Read after release. Also watch for TAIL over DAMP.

## Reject on a mock-up

Hold PUNCH, raise TAIL and assert DAMP from the patch. Reject if finding ENV disturbs OUT or a DAMP lead pulls the finger off the lower stop.

## Separate C27 experiment · NOT RUN

Probe Y, ENV and OUT at 50 Hz, then assert DAMP for 100 ms, first after the peak and then with TRIG. Release it under a held trigger and strike again after a new low. Y envelope falls below 5% in 15 ms, ENV below 5% in 85 ms, no strike while high or on bare release. Next isolated peak within 10%.

## Shared hardware and printed names

[Circuit and traces](../../C27/P131-B.md) · [All 231 fitted instances](../../C27/P131-B.csv) · [Paths and upright track](study.json)

Parsed C27 digest `8f58ffae4550469a8bacbf3c4f50be5846bb0d2fdee41c0048108867db9e951d`. Positions are x, y in mm from top left. Every rotation is 0°. The red lamp follows manual travel only. Push up for more.

| ID | Instance | Print | Function | Compact | Play |
|---|---|---|---|---|---|
| iTRIG | jackTRIG | TRIG | Strike on qualified rise, release rearms | 5.35, 111 | 5.6, 24 |
| iACC | jackACC | ACC | Sample dynamics on TRIG, no independent strike | 17.5, 111 | 5.6, 43 |
| kBASE | partkBASE | BASE | Resting tank frequency | 10, 17 | 34, 19 |
| sTAIL | track.panel | TAIL | Increase regenerative feedback after and during onset | 27, 43 | 21, 68 |
| kTONE | partkTONE | TONE | Brighten the parallel strike | 10, 71 | 36, 42 |
| kPUNCH | partkPUNCH | PUNCH | Shorten the initial tank time constant | 10, 43 | 36, 75 |
| oOUT | partoOUT | OUT | Complete voice after mix and ceiling | 29.6, 111 | 5.6, 89 |
| iDAMP | jackDAMP | DAMP | High loads the bridge and blocks new strikes | 11.5, 94 | 5.6, 67 |
| oENV | partoENV | ENV | Rectified tank follower before strike mix | 23.5, 94 | 5.6, 110 |

## Limiting pairs · actual / required mm

Span gives unused distance inside 105 mm. Feature is the master’s certified threshold. See the [screen assumptions](../../panel-tools/README.md).

| Check | Compact | Play |
|---|---|---|
| adjacent | iTRIG / neighbour · 0.35 / 0.05 | kPUNCH / neighbour · 0.32 / 0.05 |
| body | iTRIG / support · 0.5 / 0.05 | iACC / support · 0.75 / 0.05 |
| column | iACC / iDAMP · 17 / 13.68 | iACC / iTRIG · 19 / 13.68 |
| drape | iDAMP / kTONE · 12.0489 / 0.1 | iACC / sTAIL · 7.9 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oENV ENV / iDAMP DAMP · 5.5224 / 0.05 | sTAIL TAIL / oOUT OUT · 4.7448 / 0.05 |
| legend | oENV ENV / oENV · 0.6044 / 0.05 | iTRIG TRIG / iTRIG · 0.6572 / 0.05 |
| motion | kPUNCH / sTAIL · 7.65 / 0.1 | kPUNCH / sTAIL · 5.65 / 0.1 |
| plug | iDAMP / oENV · 2 / 0.1 | iDAMP / sTAIL · 7.05 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iDAMP / oENV · 2 / 0.1 | kPUNCH / sTAIL · 0.5 / 0.1 |
| screw | iTRIG / M3-2 · 6.5 / 0.05 | kBASE / M3-1 · 4.08332 / 0.05 |
| span | sTAIL / kPUNCH · 82.1623 / 0 | sTAIL / kPUNCH · 78.166 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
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
| Play | 3 | 14.9 | reach | kPUNCH / sTAIL · -9.5684 / 0.1 |
| Play | 4 | 20.0 | reach | kPUNCH / sTAIL · -7.8804 / 0.1 |
| Play | 5 | 25.0 | reach | kPUNCH / sTAIL · -6.2255 / 0.1 |
| Play | 6 | 30.0 | reach | kPUNCH / sTAIL · -4.5706 / 0.1 |
| Play | 7 | 35.16 | reach | kPUNCH / sTAIL · -2.8627 / 0.1 |
| Play | 8 | 40.3 | reach | kPUNCH / sTAIL · -1.1615 / 0.1 |
