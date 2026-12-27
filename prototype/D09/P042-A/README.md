# Sideband Pair · A · Turn a rise into a fall without retuning

**Proposal on physical hold. Listening, paper and hardware tests have yet to run.**

Begin with the internal carrier and a 1 kHz sine at IN. Park RANGE high, lower DEPTH and find the two shifts with RATE. At reduced level replace I with a 100 Hz cosine and Q with its lagging sine partner at equal amplitude. Reverse Q externally.

The stronger peaks should exchange outputs on polarity reversal. Each socket breaks one normal. With both patched the internal controls still tune the disconnected oscillator.

BLEND lights on positive excursions of the crossfade. DEPTH needs a positive scaled R-CV. A dark stem can mean a negative input. DEPTH can light while the internal carrier is disconnected.

**Choose by ear.** Choose A when another instrument owns the shift. Core cannot reverse handedness this way. A single replaced phase or a drifting pair may destroy rejection.

## Compare the same patch

Compact at 8 HP saves 8 HP against Play and 4 HP against the earlier 12 HP sketch. The vertical gap separates the dial grips while keeping the sweep above the blend. Play separates the hands horizontally.

**Try on both fronts.** Keep UP and DOWN full. Turn RATE end to end against a stationary RANGE, centre BLEND and trace I and Q independently. Reject accidental coarse tuning, obscured phase labels or a pitch change from RATE with both external phases fitted.

### Compact · 8 HP · 40.3 × 128.5 mm

RATE sits at the top of the stack, RANGE below. Drop to BLEND on the left and DEPTH on the right of that pair. I sits above Q between R-CV and UP.

Patch down the left from the top. Dress the bundle left before playing. IN → R-CV → I → Q → UP → DOWN → BOTH.

[Bare print](Compact-visual_evidence.svg) · [Patched](Compact-plugged.svg) · [Openings](Compact-cut.svg) · [1:1 sheet](Compact-print.svg)

architecture/dimensions.mdx · project panel table

### Play · 16 HP · 80.9 × 128.5 mm

Coarse RANGE and live RATE occupy opposite corners. Reach down from RATE to DEPTH and across to BLEND. Read I then Q before the three outputs.

Patch the foot left to right. Drop leads below the bank so neither hand crosses a plug. IN → R-CV → I → Q → UP → DOWN → BOTH.

[Bare print](Play-visual_evidence.svg) · [Patched](Play-plugged.svg) · [Openings](Play-cut.svg) · [1:1 sheet](Play-print.svg)

https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[Signal flow and 11 controls](../../C09/P042-A.md) · [Parts by instance](../../C09/P042-A.csv) · [Motion pairs and track ends](study.json) · [Review at equal height](../review.md)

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
| I | input | Replace the cosine carrier |
| Q | input | Replace its lagging sine partner |

## Calculated limits

Actual / required in mm. Span is the room remaining within 105 mm. Feature reports the generator threshold. See the [screen definitions](../../panel-tools/README.md).

| Limit | Compact | Play |
| --- | --- | --- |
| adjacent | sDEPTH / neighbour · 0.8 / 0.05 | iIN / neighbour · 1 / 0.05 |
| body | iI / support · 1.15 / 0.05 | iIN / support · 1.15 / 0.05 |
| column | iI / iR-CV · 15.166 / 13.68 | — |
| drape | iI / sBLEND · 7.5 / 0.1 | iR-CV / sBLEND · 23.5751 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sBLEND BLEND / oBOTH BOTH · 3.6476 / 0.05 | oDOWN DOWN / oBOTH BOTH · 3.6242 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iR-CV R-CV / iR-CV · 0.6044 / 0.05 |
| motion | sBLEND / sDEPTH · 6.3 / 0.1 | kRATE / sDEPTH · 17.4 / 0.1 |
| pitch | sBLEND / sDEPTH · 13 / 9.7 | sBLEND / sDEPTH · 54.9 / 9.7 |
| plug | iI / iR-CV · 5.166 / 0.1 | iI / iQ · 1.483 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sBLEND / sDEPTH · 2 / 0.1 | iI / iQ · 1.483 / 0.1 |
| screw | kRATE / M3-1 · 5.05078 / 0.05 | kRATE / M3-1 · 6.30271 / 0.05 |
| span | kRATE / sBLEND · 33.2682 / 0 | kRATE / sBLEND · 25.6806 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 91 / 12 | jack shoulders · 68.9 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Rejected widths

The body areas first fit the available support area at 4 HP when packed without gaps. Each trial keeps y fixed and scales only x coordinates by the width ratio. It rules out this arrangement at that pitch. Other groupings remain possible.

| HP | Screen | Pair · actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). sBLEND / sDEPTH fails reach. | sBLEND / sDEPTH · -4.5484 / 0.1 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sBLEND / sDEPTH fails reach. | sBLEND / sDEPTH · -2.9355 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sBLEND / sDEPTH fails reach. | sBLEND / sDEPTH · -1.3226 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sDEPTH / neighbour fails adjacent. | sDEPTH / neighbour · -0.0035 / 0.05 |
