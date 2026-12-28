# Pitch Mirror · A

**Proposed · physical hold · hand and bench tests NOT RUN**

Route both outputs to tuned voices. Lower AXIS, click FINE and hold ROOT at zero. Settle NOTE at 1 V before raising SET to 5 V. Keep NOTE steady for at least 15 ms after the rising edge. Capture occurs at the close of the nominal 7 ms window. Give SET at least 20 ms high and 20 ms low, with rising edges at least 40 ms apart. Play above and below that pitch, then add a small manual correction.

The stored note adds to the manual pivot. Core has no held reference. The AXIS lamp excludes the sample. Keep the total pivot between −0.05 and 2.05 V to avoid spoiling the reflection.

The red AXIS lamp reads the manual contribution set by RANGE. Use the two voices to locate the actual pivot.

**Curation.** Defer long sustained intervals until droop and capture timing are measured.

## Compare at equal height

Compact preserves the full gesture at 6 HP in the screen. It saves 2 HP against the 8 HP sketch and saves 4 HP against Play. Set RANGE high on the panel, sweep AXIS, then reach below its stop to FINE. Play offers another reach. Reach straight down the right side for AXIS. Keep FINE under the left hand and RANGE above it.

**Try both.** Fit five cords. Before sampling, sweep AXIS and reset FINE without disturbing RANGE. Lower AXIS before SET. Reject a snag or continuing tracking while SET stays high. Log loaded sum error in cents during the hold.

### Compact · 6 HP

Set RANGE high on the panel, sweep AXIS, then reach below its stop to FINE. Find SET between ROOT and UP.

Keep the vertical patch stack left. Trace NOTE and ROOT above the two red outputs.

30.0 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 10 HP

Reach straight down the right side for AXIS. Keep FINE under the left hand and RANGE above it. Insert SET in the middle of the bottom row.

Bring the keyboard and transpose leads up from below. Take UP and DOWN from the right end of that row.

50.5 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Follow the signal

[Circuit and playing states](../../C13/P065-A.md) · [Population](../../C13/P065-A.csv) · [Paths and polarity](study.json) · [Review](../review.md)

Both drawings keep each legend and all switch positions. Arrows list upper then lower states. No label ink lies beneath the modelled vertical leads. Test oblique drape separately.

| Control | Legend | Function |
| --- | --- | --- |
| sAXIS | AXIS | Set the manual pivot contribution within RANGE. |
| kRANGE | RANGE | Supply the upper end of AXIS. |
| bFINE | FINE | Offset the pivot by about ±59 cents, click targets zero. |
| iNOTE | NOTE | Direct pitch and source of reflected motion. |
| iROOT | ROOT | Add equally to both outputs after determining the pivot. |
| oUP | UP | NOTE plus ROOT. |
| oDOWN | DOWN | Twice the pivot minus NOTE plus ROOT. |
| iSET | SET | Sample NOTE once on a rising edge. Keep NOTE stable until the aperture closes. |

## Limiting dimensions

Actual / required in mm. Span shows room remaining within 105 mm. Feature is a checked threshold. See [screen assumptions](../../panel-tools/README.md) for the proposed envelopes.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | bFINE / neighbour · 0.5 / 0.05 | iNOTE / neighbour · 0.4 / 0.05 |
| body | iNOTE / support · 0.65 / 0.05 | iNOTE / iROOT · 0.4 / 0.1 |
| centre | bFINE / label mask · 2.8944 / 0.05 | bFINE / label mask · 11.2996 / 0.05 |
| column | iNOTE / iROOT · 22 / 13.68 | — |
| drape | bFINE / iNOTE · 4 / 0.1 | oUP / sAXIS · 29.4564 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bFINE + / bFINE FINE · 1.7256 / 0.05 | bFINE + / bFINE FINE · 1.7256 / 0.05 |
| legend | iNOTE NOTE / iNOTE · 0.626 / 0.05 | oDOWN DOWN / oDOWN · 0.6116 / 0.05 |
| motion | kRANGE / sAXIS · 16.4 / 0.1 | bFINE / sAXIS · 17.65 / 0.1 |
| plug | bFINE / oDOWN · 4 / 0.1 | iNOTE / iROOT · 0.344564 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | bFINE / oDOWN · 1 / 0.1 | iNOTE / iROOT · 0.344564 / 0.1 |
| screw | kRANGE / M3-1 · 5 / 0.05 | iNOTE / M3-2 · 9.5 / 0.05 |
| span | sAXIS / bFINE · 42.75 / 0 | sAXIS / bFINE · 72.96 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 88 / 12 | jack shoulders · 39.6 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

At 3 HP the sum of the rear rectangles first fits by area on a support inset 0.1 mm each side and 109.8 mm high. Hold y, part sizes, type and hand reserves fixed. Reduce only the x coordinates in proportion to width. Each failure rejects that arrangement alone.

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 3 | same bank at reduced pitch, 14.9 mm (architecture/dimensions.mdx · project panel table). bFINE / oDOWN fails reach. | -6.55 / 0.1 |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). bFINE / oDOWN fails reach. | -4 / 0.1 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). bFINE / oDOWN fails reach. | -1.5 / 0.1 |
