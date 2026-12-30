# 808 Snare Pair · P133-B

**Proposal on physical hold. Paper, fit, real hands, listening and hardware NOT RUN.**

Patch an external noise source, then a grounded lead, into NOISE. Sweep HP with WIRE long and TONE halfway.

Choose Compact at 6 HP. It saves 4 HP with the leads below the stroke. The tightest grip gap is 0.4 mm between iNOISE and oOUT. Play at 10 HP leaves 1.911 mm at its tightest pair and moves the cables left for a low approach.

## Image assessment

D27 author review at 4 px/mm against [D16 P077-B](../../D16/P077-B/README.md) and [D19 P092-B](../../D19/P092-B/README.md). Wire Drag puts the shell and wires on tracks. Spring Brake leaves a separate end to the stroke. Here listen for the two shells even with SNAP down.

Both bare views and sheets retain the same names and contours. The single rounded slot in each cut matches the three overlaid lever positions. Each sheet shows the 50 mm bar. Check it on paper before trying the reach.

### Compact · 6 HP · 30.0 × 128.5 mm

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print](Compact-print.svg)

architecture/dimensions.mdx · project panel table

WIRE leads directly down to HP and the black NOISE socket. SNAP meets TONE high up, away from the source change.

Try TONE and SNAP up to 22.05 mm, then WIRE and HP up to 19.00 mm centre to centre with one hand. Repeat fully patched.

Patch the upper row first, then the lower, left to right. NOISE → OUT → TRIG → ACC. Drop leads straight down.

Straight leads cross the title. All control names clear those leads. Each grip can hide its own name. Read after release. The model leaves neighbouring names visible.

### Play · 10 HP · 50.5 × 128.5 mm

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print](Play-print.svg)

architecture/dimensions.mdx · project panel table

WIRE and HP are side by side below the blend. NOISE is the third port on the left, above the return path to OUT.

Try TONE and SNAP up to 28.51 mm, then WIRE and HP up to 20.00 mm centre to centre with one hand. Repeat fully patched.

Patch down the left column. TRIG → ACC → NOISE → OUT. Drop leads straight down.

Straight leads leave the title visible. All control names clear those leads. Each grip can hide its own name. Read after release. The model leaves neighbouring names visible.

## Reject on a mock-up

Swap a grounded NOISE lead for a source with all other ports occupied. Reject if HP turns during insertion or the hand cannot return to the same SNAP setting.

## Separate C27 experiment · NOT RUN

Compare empty jack, grounded plug and ±1 V alternating 200 Hz and 4 kHz test tones. Sweep HP. At SNAP zero inspect both shells again. Sweep 45…100 kHz at reduced level for folds. Grounded wire residual below −45 dB relative to normal, skin changes <1 dB. At 4500 Hz HP require ≥18 dB less 200 Hz than 4 kHz, aliases below −40 dBFS.

## Shared hardware and printed names

[Circuit and traces](../../C27/P133-B.md) · [All 258 fitted instances](../../C27/P133-B.csv) · [Paths and upright track](study.json)

Parsed C27 digest `14dde38538e85e8d69b9822d335d0960dc72bb19b9cafb2f0761041d872b1303`. Positions are x, y in mm from top left. Every rotation is 0°. The red lamp follows manual travel only. Push up for more.

| ID | Instance | Print | Function | Compact | Play |
|---|---|---|---|---|---|
| iTRIG | jackTRIG | TRIG | Strike on qualified rise, release rearms | 5.2, 111 | 5.6, 24 |
| iACC | jackACC | ACC | Sample dynamics on TRIG, no independent strike | 24.8, 111 | 5.6, 43 |
| kTUNE | partkTUNE | TUNE | Move both bridged-T poles together | 9.25, 17 | 21, 18 |
| sTONE | track.panel | TONE | Transfer shell weight from lower to upper | 24.15, 37 | 40, 41 |
| kSNAP | partkSNAP | SNAP | Raise wire path without stealing skin level | 9.25, 36 | 21, 47 |
| kWIRE | partkWIRE | WIRE | Lengthen wire decay | 9.25, 55 | 21, 88 |
| oOUT | partoOUT | OUT | Complete voice after mix and ceiling | 20.2, 94 | 5.6, 109 |
| iNOISE | jackNOISE | NOISE | Replace the internal noise before the wire filter | 9.8, 94 | 5.6, 80 |
| kHP | partkHP | HP | Remove low frequencies from the selected noise | 9.25, 74 | 41, 88 |

## Limiting pairs · actual / required mm

Span gives unused distance inside 105 mm. Feature is the master’s certified threshold. See the [screen assumptions](../../panel-tools/README.md).

| Check | Compact | Play |
|---|---|---|
| adjacent | iACC / neighbour · 0.2 / 0.05 | kHP / neighbour · 0.5 / 0.05 |
| body | iACC / support · 0.35 / 0.05 | iACC / support · 0.75 / 0.05 |
| column | iACC / oOUT · 17 / 13.68 | iACC / iTRIG · 19 / 13.68 |
| drape | iNOISE / kHP · 9.00756 / 0.1 | iACC / kSNAP · 4.4 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oOUT OUT / iNOISE NOISE · 3.62 / 0.05 | oOUT OUT / kWIRE WIRE · 4.6832 / 0.05 |
| legend | iNOISE NOISE / iNOISE · 0.626 / 0.05 | iTRIG TRIG / iTRIG · 0.6572 / 0.05 |
| motion | kSNAP / sTONE · 5.55 / 0.1 | kHP / kWIRE · 8 / 0.1 |
| plug | iNOISE / oOUT · 0.4 / 0.1 | iACC / kSNAP · 4.911 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iNOISE / oOUT · 0.4 / 0.1 | iACC / kSNAP · 1.911 / 0.1 |
| screw | kTUNE / M3-1 · 5.84473 / 0.05 | oOUT / M3-2 · 8.5 / 0.05 |
| span | sTONE / kSNAP · 82.9529 / 0 | sTONE / kSNAP · 76.4945 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 22.6716 / 12 | jack shoulders · 85 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width history

The rear rectangles need 1576.870 mm² before gaps. The first width with (width − 0.2) × 109.8 mm² at least that large is 3 HP. Reduce only x pitch from each accepted layout. Every row rejects just that geometry. The 7 and 9 HP widths use proposed relief. Confirm on a strip.

| Layout | HP | Width mm | Limit | Actual / required mm |
|---|---|---|---|---|
| Compact | 3 | 14.9 | column | iNOISE / oOUT · 0 / 13.68 |
| Compact | 4 | 20.0 | column | iNOISE / oOUT · 0 / 13.68 |
| Compact | 5 | 25.0 | column | iNOISE / oOUT · 0 / 13.68 |
| Play | 3 | 14.9 | reach | kHP / kWIRE · -12.099 / 0.1 |
| Play | 4 | 20.0 | reach | kHP / kWIRE · -10.0792 / 0.1 |
| Play | 5 | 25.0 | reach | kHP / kWIRE · -8.099 / 0.1 |
| Play | 6 | 30.0 | reach | kHP / kWIRE · -6.1188 / 0.1 |
| Play | 7 | 35.16 | reach | kHP / kWIRE · -4.0753 / 0.1 |
| Play | 8 | 40.3 | reach | kHP / kWIRE · -2.0396 / 0.1 |
| Play | 9 | 45.32 | adjacent | kHP / neighbour · -0.4745 / 0.05 |
