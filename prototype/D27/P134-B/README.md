# 909 Snare Snap · P134-B

**Proposal on physical hold. Paper, fit, real hands, listening and hardware NOT RUN.**

Feed ACC high. Insert a grounded lead at ACC2, then a separate accent pattern. Move GRAIN slowly through its range.

Choose Compact at 7 HP. It saves 3 HP with the leads below the stroke. The tightest grip gap is 0.427154 mm between kDEC and kTUNE. Play at 10 HP leaves 1.4 mm at its tightest pair and moves the cables left for a low approach.

## Image assessment

D27 author review at 4 px/mm against [D16 P077-B](../../D16/P077-B/README.md) and [D19 P095-B](../../D19/P095-B/README.md). Wire Drag separates the snare output and Afterimage separates early and late energy. Here one stroke raises both wire bands while a dial changes their relative weight.

Both bare views and sheets retain the same names and contours. The single rounded slot in each cut matches the three overlaid lever positions. Each sheet shows the 50 mm bar. Check it on paper before trying the reach.

### Compact · 7 HP · 35.16 × 128.5 mm

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print](Compact-print.svg)

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

ACC2 occupies the lower left away from ACC. GRAIN is the last dial before the trigger row, where a stiff patch boot could interfere.

Try SNAP and TONE up to 24.08 mm, then SNAP and GRAIN up to 36.36 mm centre to centre with one hand. Repeat fully patched.

Patch the upper row first, then the lower, left to right. TRIG → ACC → ACC2 → OUT. Drop leads straight down.

Straight leads cross the title. All control names clear those leads. Each grip can hide its own name. Read after release. The model leaves neighbouring names visible.

### Play · 10 HP · 50.5 × 128.5 mm

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print](Play-print.svg)

architecture/dimensions.mdx · project panel table

ACC2 sits below the TONE name on the left. The line break between them is visible. GRAIN is separated from DEC by the wire controls.

Try SNAP and TONE up to 30.67 mm, then SNAP and GRAIN up to 43.16 mm centre to centre with one hand. Repeat fully patched.

Patch down the left column. TRIG → ACC → ACC2 → OUT. Drop leads straight down.

Straight leads leave the title visible. All control names clear those leads. Each grip can hide its own name. Read after release. Also watch for DEC over ACC and GRAIN over OUT.

## Reject on a mock-up

Break the ACC normal at ACC2 while holding SNAP. Reject if the wrong accent is pulled, or a turn of GRAIN moves TONE.

## Separate C27 experiment · NOT RUN

Test empty, grounded and +5 V ACC2 including a coincident TRIG. Compare shell and wire peak ratios at 6, 18 and 30 ksteps/s. Inspect the noise bus over 10 seconds. Empty and high match within 2%, grounded wire gain 0.55 ±0.03 of high, shell change <1%. No extra hit or narrow spur >15 dB above the local 200 Hz median.

## Shared hardware and printed names

[Circuit and traces](../../C27/P134-B.md) · [All 200 fitted instances](../../C27/P134-B.csv) · [Paths and upright track](study.json)

Parsed C27 digest `d71be3f981b8114187e6976d9384a82bb4c029a8d07cc3a04b77d3b9a36cf67a`. Positions are x, y in mm from top left. Every rotation is 0°. The red lamp follows manual travel only. Push up for more.

| ID | Instance | Print | Function | Compact | Play |
|---|---|---|---|---|---|
| iTRIG | jackTRIG | TRIG | Strike on qualified rise, release rearms | 13, 94 | 5.6, 24 |
| iACC | jackACC | ACC | Sample dynamics on TRIG, no independent strike | 23.5, 94 | 5.6, 43 |
| kTUNE | partkTUNE | TUNE | Set lower oscillator landing pitch | 9.2, 18 | 21, 20 |
| kBEND | partkBEND | BEND | Increase pitch kick on both modes | 9.2, 37 | 41, 20 |
| sSNAP | track.panel | SNAP | Raise summed wire contribution | 26, 58 | 41, 74 |
| kTONE | partkTONE | TONE | Shift wire weight toward the short bright branch | 9.2, 56 | 21, 66 |
| kDEC | partkDEC | DEC | Lengthen shell decay independently | 25.8, 26 | 21, 43 |
| oOUT | partoOUT | OUT | Complete voice after mix and ceiling | 29.6, 111 | 5.6, 109 |
| iACC2 | jackACC2 | ACC2 | Replace ACC for both wire contours only | 5.35, 111 | 5.6, 85 |
| kGRAIN | partkGRAIN | GRAIN | Increase local shift rate | 9.2, 75 | 21, 97 |

## Limiting pairs · actual / required mm

Span gives unused distance inside 105 mm. Feature is the master’s certified threshold. See the [screen assumptions](../../panel-tools/README.md).

| Check | Compact | Play |
|---|---|---|
| adjacent | kBEND / neighbour · 0.2 / 0.05 | kBEND / neighbour · 0.5 / 0.05 |
| body | iACC2 / support · 0.5 / 0.05 | iACC / support · 0.75 / 0.05 |
| column | iACC / oOUT · 17 / 13.68 | iACC / iTRIG · 19 / 13.68 |
| drape | iTRIG / kGRAIN · 8.37627 / 0.1 | iACC / kDEC · 4.4 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | kGRAIN GRAIN / iTRIG TRIG · 2.7476 / 0.05 | oOUT OUT / kGRAIN GRAIN · 1.6972 / 0.05 |
| legend | oOUT OUT / oOUT · 0.6404 / 0.05 | iTRIG TRIG / iTRIG · 0.6572 / 0.05 |
| motion | kDEC / kTUNE · 6.42715 / 0.1 | kBEND / kTUNE · 8 / 0.1 |
| plug | iACC / iTRIG · 0.5 / 0.1 | iACC / kDEC · 4.4 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kDEC / kTUNE · 0.427154 / 0.1 | iACC / kDEC · 1.4 / 0.1 |
| screw | iACC2 / M3-2 · 6.5 / 0.05 | kBEND / M3-1 · 5 / 0.05 |
| span | sSNAP / kGRAIN · 68.6365 / 0 | sSNAP / kGRAIN · 61.8368 / 0 |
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
