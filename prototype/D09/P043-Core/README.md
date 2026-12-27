# Phase Ladder · Core · Sweep a notch through a chord

**Proposal on physical hold. Listening, paper and hardware tests have yet to run.**

Leave SPREAD down. Raise TAP4 alone into WET and compare a slow sine sweep with IN. Lower it, sustain a chord, match TAP2 to DRY on MIX and move SWEEP. Add TAP4 and TAP6 one by one.

TAP4 by itself should stay roughly level. Equal DRY and TAP2 should lose a moving band around the first pair’s corner. WET excludes DRY.

DRY and the numbered lamps show positive contributions. SWEEP alone displays its manual setting. It cannot show F-CV or SPREAD.

**Choose by ear.** Choose Core for a single continuous source through six stages. SPLIT adds no new gesture here. Check offsets and cumulative gain error before trusting a deep cancellation.

## Compare the same patch

Compact at 12 HP saves 5 HP against Play and 2 HP against the earlier 14 HP sketch. The drop distinguishes frequency by touch without splitting the four returns. Play favours a wider two-hand sweep.

**Try on both fronts.** Fit F-CV and MIX. Watch TAP4, raise TAP6 and move SWEEP in the opposite direction. Reject a changed TAP4 or mistaking SWEEP for a return. Pause 50 ms after a step before comparing notch depths.

### Compact · 12 HP · 60.6 × 128.5 mm

Follow DRY through TAP6 across the top. The offset SWEEP starts 18 mm lower on the right. SPREAD sits below the returns.

Patch the foot left to right. Drop leads below the bank so neither hand crosses a plug. IN → F-CV → WET → MIX.

[Bare print](Compact-visual_evidence.svg) · [Patched](Compact-plugged.svg) · [Openings](Compact-cut.svg) · [1:1 sheet](Compact-print.svg)

architecture/dimensions.mdx · project panel table

### Play · 17 HP · 85.96 × 128.5 mm

The left hand gets SWEEP above SPREAD. The right hand has four level tracks on a common line.

Patch down the left from the top. Dress the bundle left before playing. IN → F-CV → WET → MIX.

[Bare print](Play-visual_evidence.svg) · [Patched](Play-plugged.svg) · [Openings](Play-cut.svg) · [1:1 sheet](Play-print.svg)

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Signal flow and 10 controls](../../C09/P043-Core.md) · [Parts by instance](../../C09/P043-Core.csv) · [Motion pairs and track ends](study.json) · [Review at equal height](../review.md)

## Read the controls

Both drawings retain the same printed names. Positions below run from up to down. The contours pick out paths from the linked diagram. Block names in the study trace internal steps.

| Name | Role | Function |
| --- | --- | --- |
| DRY | unipolar fader | Bring the original into MIX |
| TAP2 | unipolar fader | Raise the buffered stage 2 return |
| TAP4 | unipolar fader | Raise the buffered stage 4 return |
| TAP6 | unipolar fader | Raise the buffered stage 6 return |
| SWEEP | unipolar fader | Raise all six corners together |
| SPREAD | continuous | Lower the last four corners in two steps |
| IN | input | Excite all six sections unless split |
| F-CV | input | Raise the common corner |
| MIX | output | Sum dry and active taps |
| WET | output | Sum the three numbered returns alone |

## Calculated limits

Actual / required in mm. Span is the room remaining within 105 mm. Feature reports the generator threshold. See the [screen definitions](../../panel-tools/README.md).

| Limit | Compact | Play |
| --- | --- | --- |
| adjacent | sDRY / neighbour · 0.4 / 0.05 | sTAP6 / neighbour · 0.46 / 0.05 |
| body | sDRY / support · 1.05 / 0.05 | sTAP6 / support · 1.11 / 0.05 |
| column | — | iF-CV / iIN · 30.333 / 13.68 |
| drape | kSPREAD / oWET · 21.8445 / 0.1 | iF-CV / kSPREAD · 7 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sTAP6 TAP6 / sTAP4 TAP4 · 4.4444 / 0.05 | sTAP6 TAP6 / sTAP4 TAP4 · 6.1444 / 0.05 |
| legend | iF-CV F-CV / iF-CV · 0.6044 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | sDRY / sTAP2 · 4.6 / 0.1 | sDRY / sTAP2 · 6.3 / 0.1 |
| pitch | sDRY / sTAP2 · 11.3 / 9.7 | sDRY / sTAP2 · 13 / 9.7 |
| plug | iF-CV / iIN · 6.2 / 0.1 | kSPREAD / oWET · 7.51418 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sDRY / sTAP2 · 0.3 / 0.1 | sDRY / sTAP2 · 2 / 0.1 |
| screw | iIN / M3-2 · 8.5 / 0.05 | oMIX / M3-2 · 8.5 / 0.05 |
| span | sTAP6 / sSWEEP · 54.464 / 0 | sTAP6 / sSWEEP · 33.472 / 0 |
| strip | M3 / rail · 2.495 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 48.6 / 12 | jack shoulders · 91 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Rejected widths

The body areas first fit the available support area at 6 HP when packed without gaps. Each trial keeps y fixed and scales only x coordinates by the width ratio. It rules out this arrangement at that pitch. Other groupings remain possible.

| HP | Screen | Pair · actual / required mm |
| --- | --- | --- |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iF-CV / iIN fails column. | iF-CV / iIN · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iF-CV / iIN fails column. | iF-CV / iIN · 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sDRY / sTAP2 fails reach. | sDRY / sTAP2 · -3.4853 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sTAP4 / sTAP6 fails reach. | sTAP4 / sTAP6 · -2.5493 / 0.1 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). sDRY / sTAP2 fails reach. | sDRY / sTAP2 · -1.5834 / 0.1 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sDRY / sTAP2 fails reach. | sDRY / sTAP2 · -0.6547 / 0.1 |
