# Sideband Pair · Core · Pull one pitch into two

**Proposal on physical hold. Listening, paper and hardware tests have yet to run.**

Allow a second for startup. Feed IN a 1 kHz sine. Set RANGE near its upper end with DEPTH down. Listen to UP and DOWN separately while sweeping RATE. Bring BLEND from the bottom through centre and monitor BOTH.

At a measured 100 Hz shift, seek 1100 and 900 Hz. BLEND should take BOTH from DOWN through the shared product to UP, leaving the separate outputs steady.

BLEND lights on positive excursions of the crossfade. DEPTH needs a positive scaled R-CV. A dark stem can mean a negative input.

**Choose by ear.** Use Core for two independent destinations without an external carrier pair. Defer precise interval work if the oscillator falls short of 100 Hz or the opposite image leaks.

## Compare the same patch

Compact at 6 HP saves 7 HP against Play and 8 HP against the earlier 14 HP sketch. The vertical gap separates the two dial grips. Play separates the hands horizontally.

**Try on both fronts.** With both outputs patched, turn RATE through its full arc while the other hand centres BLEND. Reject contact with RANGE. Then sweep IN from 350 to 2500 Hz and record the unwanted image at each output.

### Compact · 6 HP · 30.0 × 128.5 mm

RATE sits over RANGE on the right. Reach up to the faders for BLEND on the left and DEPTH beside it.

Start with the bottom pair. Patch the left column upwards, then dress its leads left of the dial stack. Read down the column and across the foot. IN → R-CV → UP → DOWN → BOTH.

[Bare print](Compact-visual_evidence.svg) · [Patched](Compact-plugged.svg) · [Openings](Compact-cut.svg) · [1:1 sheet](Compact-print.svg)

architecture/dimensions.mdx · project panel table

### Play · 13 HP · 65.64 × 128.5 mm

Coarse RANGE and live RATE occupy opposite corners. Reach down from RATE to DEPTH and across to BLEND.

Patch the foot left to right. Drop leads below the bank so neither hand crosses a plug. IN → R-CV → UP → DOWN → BOTH.

[Bare print](Play-visual_evidence.svg) · [Patched](Play-plugged.svg) · [Openings](Play-cut.svg) · [1:1 sheet](Play-print.svg)

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Signal flow and 9 controls](../../C09/P042-Core.md) · [Parts by instance](../../C09/P042-Core.csv) · [Motion pairs and track ends](study.json) · [Review at equal height](../review.md)

## Read the controls

Both drawings retain the same printed names. Positions below run from up to down. The contours pick out paths from the linked diagram. Block names in the study trace internal steps.

| Name | Role | Function |
| --- | --- | --- |
| BLEND | unipolar fader | Crossfade DOWN to UP. Centre retains their common product |
| DEPTH | unipolar fader | Scale external rate modulation |
| RATE | continuous | Move both carrier biases together |
| RANGE | continuous | Lift the continuous coarse bias |
| IN | input | Supply the spectrum to shift |
| R-CV | input | Bend the common carrier rate through DEPTH |
| UP | output | Difference of quadrature products |
| DOWN | output | Sum of quadrature products |
| BOTH | output | Listen to the BLEND wiper |

## Calculated limits

Actual / required in mm. Span is the room remaining within 105 mm. Feature reports the generator threshold. See the [screen definitions](../../panel-tools/README.md).

| Limit | Compact | Play |
| --- | --- | --- |
| adjacent | iIN / neighbour · 0.1 / 0.05 | iIN / neighbour · 1 / 0.05 |
| body | iIN / support · 0.25 / 0.05 | iIN / support · 1.15 / 0.05 |
| column | iIN / iR-CV · 15 / 13.68 | — |
| drape | iIN / kRANGE · 4.8 / 0.1 | iR-CV / sBLEND · 23.911 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sBLEND BLEND / iIN IN · 1.602 / 0.05 | oDOWN DOWN / oBOTH BOTH · 5.5512 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iR-CV R-CV / iR-CV · 0.6044 / 0.05 |
| motion | kRANGE / kRATE · 8 / 0.1 | kRATE / sDEPTH · 17.4 / 0.1 |
| pitch | sBLEND / sDEPTH · 16 / 9.7 | sBLEND / sDEPTH · 39.64 / 9.7 |
| plug | iIN / kRATE · 4.92608 / 0.1 | iIN / iR-CV · 3.41 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iIN / kRATE · 1.92608 / 0.1 | iIN / iR-CV · 3.41 / 0.1 |
| screw | sDEPTH / M3-1 · 6.25 / 0.05 | kRATE / M3-1 · 6.30271 / 0.05 |
| span | kRATE / sBLEND · 54.7877 / 0 | kRATE / sBLEND · 35.366 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 49.36 / 12 | jack shoulders · 53.64 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Rejected widths

The body areas first fit the available support area at 4 HP when packed without gaps. Each trial keeps y fixed and scales only x coordinates by the width ratio. It rules out this arrangement at that pitch. Other groupings remain possible.

| HP | Screen | Pair · actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iIN / kRATE fails reach. | iIN / kRATE · -3.27851 / 0.1 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). kRANGE / neighbour fails adjacent. | kRANGE / neighbour · -1.4167 / 0.05 |
