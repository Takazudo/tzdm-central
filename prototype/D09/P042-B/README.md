# Sideband Pair · B · Grow one more rung above the note

**Proposal on physical hold. Listening, paper and hardware tests have yet to run.**

Start with LOOP down. Use a steady 1 kHz input, DEPTH low and a high RANGE. Tune RATE for about 100 Hz of shift. Raise LOOP slowly while bringing BLEND toward UP. Leave DOWN patched for comparison.

Look beyond the first 1100 Hz peak for a weaker 1200 Hz return. Pull LOOP to remove the repeat. The return comes from UP before its output resistor, so turning BLEND alone should leave the ladder intact.

BLEND lights on positive excursions of the crossfade. DEPTH needs a positive scaled R-CV. A dark stem can mean a negative input. LOOP responds to the positive part of the scaled UP return.

**Choose by ear.** Keep B for a faint climbing echo in frequency. Prefer Core for clean separation. The bounded return still needs a transient stability check.

## Compare the same patch

Compact at 10 HP saves 3 HP against Play and 4 HP against the earlier 14 HP sketch. The vertical gap separates the dial grips while keeping the sweep above the blend. Play separates the hands horizontally.

**Try on both fronts.** Monitor UP and DOWN. Sweep RATE with RANGE untouched, then hold BLEND halfway and pull LOOP to zero without nudging DEPTH. Reject a missed stop, a self-sustaining tone after input removal or a repeat indistinguishable from carrier leakage.

### Compact · 10 HP · 50.5 × 128.5 mm

RATE sits at the top of the stack, RANGE below. Drop to BLEND on the left and DEPTH on the right of that pair. LOOP is the third track after DEPTH.

Patch down the left from the top. Dress the bundle left before playing. IN → R-CV → UP → DOWN → BOTH.

[Bare print](Compact-visual_evidence.svg) · [Patched](Compact-plugged.svg) · [Openings](Compact-cut.svg) · [1:1 sheet](Compact-print.svg)

architecture/dimensions.mdx · project panel table

### Play · 13 HP · 65.64 × 128.5 mm

Coarse RANGE and live RATE occupy opposite corners. Reach down from RATE to DEPTH and across to BLEND. LOOP rises between balance and modulation.

Patch the foot left to right. Drop leads below the bank so neither hand crosses a plug. IN → R-CV → UP → DOWN → BOTH.

[Bare print](Play-visual_evidence.svg) · [Patched](Play-plugged.svg) · [Openings](Play-cut.svg) · [1:1 sheet](Play-print.svg)

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Signal flow and 10 controls](../../C09/P042-B.md) · [Parts by instance](../../C09/P042-B.csv) · [Motion pairs and track ends](study.json) · [Review at equal height](../review.md)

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
| LOOP | unipolar fader | Send more UP into the next shift |

## Calculated limits

Actual / required in mm. Span is the room remaining within 105 mm. Feature reports the generator threshold. See the [screen definitions](../../panel-tools/README.md).

| Limit | Compact | Play |
| --- | --- | --- |
| adjacent | sLOOP / neighbour · 0.8 / 0.05 | iIN / neighbour · 1 / 0.05 |
| body | iIN / support · 1.15 / 0.05 | iIN / support · 1.15 / 0.05 |
| column | iIN / iR-CV · 22.75 / 13.68 | — |
| drape | iIN / sBLEND · 7.5 / 0.1 | iR-CV / sBLEND · 23.911 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sDEPTH DEPTH / sBLEND BLEND · 2.9456 / 0.05 | oDOWN DOWN / oBOTH BOTH · 5.5512 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | iR-CV R-CV / iR-CV · 0.6044 / 0.05 |
| motion | sBLEND / sDEPTH · 4.9 / 0.1 | sBLEND / sLOOP · 13.12 / 0.1 |
| pitch | sBLEND / sDEPTH · 11.6 / 9.7 | sBLEND / sLOOP · 19.82 / 9.7 |
| plug | oDOWN / sBLEND · 6.65 / 0.1 | iIN / iR-CV · 3.41 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sBLEND / sDEPTH · 0.6 / 0.1 | iIN / iR-CV · 3.41 / 0.1 |
| screw | kRATE / M3-1 · 5.05078 / 0.05 | kRATE / M3-1 · 6.30271 / 0.05 |
| span | kRATE / sBLEND · 31.3874 / 0 | kRATE / sBLEND · 35.366 / 0 |
| strip | M3 / rail · 2.525 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 91 / 12 | jack shoulders · 53.64 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Rejected widths

The body areas first fit the available support area at 5 HP when packed without gaps. Each trial keeps y fixed and scales only x coordinates by the width ratio. It rules out this arrangement at that pitch. Other groupings remain possible.

| HP | Screen | Pair · actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sBLEND / sDEPTH fails reach. | sBLEND / sDEPTH · -5.2574 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sBLEND / sDEPTH fails reach. | sBLEND / sDEPTH · -4.1089 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sBLEND / sDEPTH fails reach. | sBLEND / sDEPTH · -2.9237 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sBLEND / sDEPTH fails reach. | sBLEND / sDEPTH · -1.743 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sDEPTH / sLOOP fails reach. | sDEPTH / sLOOP · -0.5899 / 0.1 |
