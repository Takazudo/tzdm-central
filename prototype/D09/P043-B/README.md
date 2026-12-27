# Phase Ladder · B · Pass the back half to another player

**Proposal on physical hold. Listening, paper and hardware tests have yet to run.**

Set SPREAD halfway. Hold 600 Hz at IN, bring up TAP2 and TAP6, then feed SPLIT a 1.5 kHz note. Sweep both while alternating the two returns on WET. Remove the second lead.

TAP2 keeps the first player. TAP4 and TAP6 now hear one and three sections of the newcomer. Unplugging restores the stage-three feed. DRY remains tied to IN.

DRY and the numbered lamps show positive contributions. SWEEP alone displays its manual setting. It cannot show F-CV or SPREAD.

**Choose by ear.** Choose B for independent material under a shared sweep. Core keeps the longer phase history. Check for a transient when the switched normal opens.

## Compare the same patch

Compact at 12 HP saves 5 HP against Play and 2 HP against the earlier 14 HP sketch. The drop distinguishes frequency by touch without splitting the four returns. Play favours a wider two-hand sweep.

**Try on both fronts.** Populate SPLIT, F-CV and MIX. Raise TAP6 against a descending SWEEP without touching TAP4. Reject any lead in the stroke. Try a plugged silent SPLIT and check that only the later returns disappear.

### Compact · 12 HP · 60.6 × 128.5 mm

Follow DRY through TAP6 across the top. The offset SWEEP starts 18 mm lower on the right. SPREAD sits below the returns. SPLIT divides the two source-side jacks from the sends.

Patch the foot left to right. Drop leads below the bank so neither hand crosses a plug. IN → F-CV → SPLIT → WET → MIX.

[Bare print](Compact-visual_evidence.svg) · [Patched](Compact-plugged.svg) · [Openings](Compact-cut.svg) · [1:1 sheet](Compact-print.svg)

architecture/dimensions.mdx · project panel table

### Play · 17 HP · 85.96 × 128.5 mm

The left hand gets SWEEP above SPREAD. The right hand has four level tracks on a common line. Find SPLIT immediately above WET.

Patch down the left from the top. Dress the bundle left before playing. IN → F-CV → SPLIT → WET → MIX.

[Bare print](Play-visual_evidence.svg) · [Patched](Play-plugged.svg) · [Openings](Play-cut.svg) · [1:1 sheet](Play-print.svg)

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Signal flow and 11 controls](../../C09/P043-B.md) · [Parts by instance](../../C09/P043-B.csv) · [Motion pairs and track ends](study.json) · [Review at equal height](../review.md)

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
| SPLIT | input | Replace the signal entering stage four |

## Calculated limits

Actual / required in mm. Span is the room remaining within 105 mm. Feature reports the generator threshold. See the [screen definitions](../../panel-tools/README.md).

| Limit | Compact | Play |
| --- | --- | --- |
| adjacent | sDRY / neighbour · 0.4 / 0.05 | sTAP6 / neighbour · 0.46 / 0.05 |
| body | sDRY / support · 1.05 / 0.05 | sTAP6 / support · 1.11 / 0.05 |
| column | — | iF-CV / iIN · 22.75 / 13.68 |
| drape | iSPLIT / kSPREAD · 21.0077 / 0.1 | iF-CV / kSPREAD · 7 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sTAP6 TAP6 / sTAP4 TAP4 · 4.4444 / 0.05 | sSWEEP SWEEP / iSPLIT SPLIT · 3.1152 / 0.05 |
| legend | iF-CV F-CV / iF-CV · 0.6044 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | sDRY / sTAP2 · 4.6 / 0.1 | sDRY / sTAP2 · 6.3 / 0.1 |
| pitch | sDRY / sTAP2 · 11.3 / 9.7 | sDRY / sTAP2 · 13 / 9.7 |
| plug | iF-CV / iIN · 2.15 / 0.1 | kSPREAD / oWET · 7.29105 / 0.1 |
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
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). iF-CV / iIN fails column. | iF-CV / iIN · 0 / 13.68 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iF-CV / iIN fails column. | iF-CV / iIN · 0 / 13.68 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). sDRY / sTAP2 fails reach. | sDRY / sTAP2 · -1.5834 / 0.1 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sDRY / sTAP2 fails reach. | sDRY / sTAP2 · -0.6547 / 0.1 |
