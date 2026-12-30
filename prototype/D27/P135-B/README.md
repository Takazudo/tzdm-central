# 808 Cowbell · P135-B

**Proposal on physical hold. Paper, fit, real hands, listening and hardware NOT RUN.**

Hold DEC high. Use CHOKE between hits, then open ATT to stretch the first drop and repeat.

Choose Compact at 6 HP. It saves 4 HP with the leads below the stroke. The tightest grip gap is 0.4 mm between iCHOKE and oOUT. Play at 10 HP leaves 1.68949 mm at its tightest pair and moves the cables left for a low approach.

## Image assessment

D27 author review at 4 px/mm against [D16 P078-B](../../D16/P078-B/README.md) and [D19 P093-B](../../D19/P093-B/README.md). Grain Spill offsets a third stroke and Hiss Freeze splits the blend from the read position. Here keep a single interval stroke separate from common transposition.

Both bare views and sheets retain the same names and contours. The single rounded slot in each cut matches the three overlaid lever positions. Each sheet shows the 50 mm bar. Check it on paper before trying the reach.

### Compact · 6 HP · 30.0 × 128.5 mm

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print](Compact-print.svg)

architecture/dimensions.mdx · project panel table

ATT and DEC follow EDGE down toward CHOKE. The interval slot starts high, clear of that jack, with CHOKE and OUT inside the two strike leads.

Try RATIO and EDGE up to 22.05 mm, then ATT and DEC up to 19.00 mm centre to centre with one hand. Repeat fully patched.

Patch the upper row first, then the lower, left to right. CHOKE → OUT → TRIG → ACC. Drop leads straight down.

Straight leads cross the title. All control names clear those leads. Each grip can hide its own name. Read after release. The model leaves neighbouring names visible.

### Play · 10 HP · 50.5 × 128.5 mm

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print](Play-print.svg)

architecture/dimensions.mdx · project panel table

The lower ATT and DEC pair reads across the face. The CHOKE label clears the hanging leads and RATIO ends above both decay controls.

Try RATIO and EDGE up to 26.41 mm, then ATT and DEC up to 20.00 mm centre to centre with one hand. Repeat fully patched.

Patch down the left column. TRIG → ACC → CHOKE → OUT. Drop leads straight down.

Straight leads leave the title visible. All control names clear those leads. Each grip can hide its own name. Read after release. The model leaves neighbouring names visible.

## Reject on a mock-up

Hold DEC long, change ATT and assert CHOKE during the tail. Reject if DEC shifts, the CHOKE cable fouls ATT or the next interval stroke hits BASE.

## Separate C27 experiment · NOT RUN

Assert CHOKE during the first 2 ms, during the tail and coincident with TRIG. Release under held TRIG. Re-arm and check both ATT limits against equal-phase trials. OUT below 5 mV RMS after 5 ms, no release strike. First rearmed hit within 1 dB of reference. First-drop constants 2/3 and 24/36 ms within 5%.

## Shared hardware and printed names

[Circuit and traces](../../C27/P135-B.md) · [All 192 fitted instances](../../C27/P135-B.csv) · [Paths and upright track](study.json)

Parsed C27 digest `6c701e01cec8ed9b3dbfb279a953a254a6d7b7a71f9ca3741e65126886ea3a17`. Positions are x, y in mm from top left. Every rotation is 0°. The red lamp follows manual travel only. Push up for more.

| ID | Instance | Print | Function | Compact | Play |
|---|---|---|---|---|---|
| iTRIG | jackTRIG | TRIG | Strike on qualified rise, release rearms | 5.2, 111 | 5.6, 24 |
| iACC | jackACC | ACC | Sample dynamics on TRIG, no independent strike | 24.8, 111 | 5.6, 43 |
| kBASE | partkBASE | BASE | Transpose the free-running pair together | 9.25, 16 | 21, 18 |
| sRATIO | track.panel | RATIO | Detune upper square against lower | 24.15, 34 | 41, 44 |
| kEDGE | partkEDGE | EDGE | Move the mixed band-pass upward | 9.25, 35 | 21, 46 |
| kDEC | partkDEC | DEC | Lengthen the slower fall | 9.25, 73 | 41, 90 |
| oOUT | partoOUT | OUT | Complete voice after mix and ceiling | 20.2, 94 | 5.6, 109 |
| iCHOKE | jackCHOKE | CHOKE | High closes both gates and blocks hits | 9.8, 94 | 5.6, 80 |
| kATT | partkATT | ATT | Lengthen the first drop of each square | 9.25, 54 | 21, 90 |

## Limiting pairs · actual / required mm

Span gives unused distance inside 105 mm. Feature is the master’s certified threshold. See the [screen assumptions](../../panel-tools/README.md).

| Check | Compact | Play |
|---|---|---|
| adjacent | iACC / neighbour · 0.2 / 0.05 | kDEC / neighbour · 0.5 / 0.05 |
| body | iACC / support · 0.35 / 0.05 | iACC / support · 0.75 / 0.05 |
| column | iACC / oOUT · 17 / 13.68 | iACC / iTRIG · 19 / 13.68 |
| drape | iCHOKE / kDEC · 10.0072 / 0.1 | iACC / kATT · 4.4 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iCHOKE CHOKE · 3.0836 / 0.05 | oOUT OUT / kATT ATT · 3.5968 / 0.05 |
| legend | oOUT OUT / oOUT · 0.6404 / 0.05 | iTRIG TRIG / iTRIG · 0.6572 / 0.05 |
| motion | kEDGE / sRATIO · 5.55 / 0.1 | kATT / kDEC · 8 / 0.1 |
| plug | iCHOKE / oOUT · 0.4 / 0.1 | iACC / kEDGE · 4.68949 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iCHOKE / oOUT · 0.4 / 0.1 | iACC / kEDGE · 1.68949 / 0.1 |
| screw | kBASE / M3-1 · 5.07144 / 0.05 | oOUT / M3-2 · 8.5 / 0.05 |
| span | sRATIO / kEDGE · 82.9529 / 0 | sRATIO / kEDGE · 78.5886 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 22.6716 / 12 | jack shoulders · 85 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

The rear rectangles need 1576.870 mm² before gaps. The first width with (width − 0.2) × 109.8 mm² at least that large is 3 HP. Reduce only x pitch from each accepted layout. Every row rejects just that geometry. The 7 and 9 HP widths use proposed relief. Confirm on a strip.

| Layout | HP | Width mm | Limit | Actual / required mm |
|---|---|---|---|---|
| Compact | 3 | 14.9 | column | iCHOKE / oOUT · 0 / 13.68 |
| Compact | 4 | 20.0 | column | iCHOKE / oOUT · 0 / 13.68 |
| Compact | 5 | 25.0 | column | iCHOKE / oOUT · 0 / 13.68 |
| Play | 3 | 14.9 | reach | kATT / kDEC · -12.099 / 0.1 |
| Play | 4 | 20.0 | reach | kATT / kDEC · -10.0792 / 0.1 |
| Play | 5 | 25.0 | reach | kATT / kDEC · -8.099 / 0.1 |
| Play | 6 | 30.0 | reach | kATT / kDEC · -6.1188 / 0.1 |
| Play | 7 | 35.16 | reach | kATT / kDEC · -4.0753 / 0.1 |
| Play | 8 | 40.3 | reach | kATT / kDEC · -2.0396 / 0.1 |
| Play | 9 | 45.32 | adjacent | kDEC / neighbour · -0.4745 / 0.05 |
