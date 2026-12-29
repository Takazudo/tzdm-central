# Trigger Fan · A

**Proposal on physical hold. All hand and bench tests unrun.**

Drive four drums and patch VALUE to filter cutoff. Set RANGE near 100 ms and delays to 10, 40, 20 and 60 ms. Set CV3 to 3 V and CV4 to 4 V. Strike and listen for the filter to follow THREE and then reach FOUR after TWO. Read each winning voltage after 2 ms.

The four red lamps follow slider positions and dim near zero. Use the drum strikes to judge order. No lamp confirms that a voice has fired.

**Curation.** Consider A for a melody shaped by strike order. Defer timing-critical use. FOUR should win an exact tie with THREE. At 50 ns spacing the circuit model still selects an earlier voice in 26 of 60 orders. Every distinct last event remains required.

## Compare the same patch

Prefer Compact at 12 HP. Compact saves 9 HP against Play and 6 HP against the 18 HP sketch.

**Try on both fronts.** Trade DLY2 and DLY3 without touching CV2 or CV3. Trace each knob to the correct drum with all eight leads fitted. Tie THREE and FOUR, then separate them. Reject a missing selection or an earlier winner. KILL should return VALUE to zero.

### Compact · 12 HP

Set the staggered CV knobs from above before playing. Follow the common vertical axes through the tight bank to the drums. Check the longer reach up to CV2 and CV4.

Let STRIKE, KILL, END, VALUE fall down the left. Drop ONE through FOUR below their own tracks so the wire never crosses the scale.

60.6 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 21 HP

Reach down from each delay to a straight line of four CV knobs before the plugs. This supports retuning during a repeated roll. RANGE is separate at far right.

Let STRIKE, KILL, END, VALUE fall down the left. Drop ONE through FOUR below their own tracks so the wire never crosses the scale.

106.3 × 128.5 mm · https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Flow and operating limits](../../C03/P013-A.md) · [Parts](../../C03/P013-A.csv) · [Paths, fingers and track ends](study.json) · [Review](../review.md)

Both views keep all 17 front parts. Each path includes the relevant circuit blocks. The print uses these circuit names without aliases. Read switch positions from top to bottom.

| Legend | Function | States |
|---|---|---|
| DLY1 | Delay ONE | — |
| DLY2 | Delay TWO | — |
| DLY3 | Delay THREE | — |
| DLY4 | Delay FOUR | — |
| RANGE | Lengthen the full sweep | — |
| STRIKE | Start four new delays on a rise | — |
| KILL | Clear pending events and pulses while high | — |
| ONE | Trigger after DLY1 | — |
| TWO | Trigger after DLY2 | — |
| THREE | Trigger after DLY3 | — |
| FOUR | Trigger after DLY4 | — |
| END | Mark the last of four crossings | — |
| CV1 | Choose VALUE for ONE | — |
| CV2 | Choose VALUE for TWO | — |
| CV3 | Choose VALUE for THREE | — |
| CV4 | Choose VALUE for FOUR | — |
| VALUE | Follow the selected voice knob until another wins | — |

## Tightest clearances

Actual / required mm. Span gives room left inside a 105 mm reach. Feature gives the thin-print screen threshold. [Model, tolerances and limits](../../panel-tools/README.md).

| Screen | Compact | Play |
|---|---|---|
| adjacent | kCV4 / neighbour · 0.61 / 0.05 | iKILL / neighbour · 1 / 0.05 |
| body | iSTRIKE / kCV1 · 0.4 / 0.1 | iKILL / support · 1.15 / 0.05 |
| column | iKILL / iSTRIKE · 17 / 13.68 | iKILL / iSTRIKE · 20 / 13.68 |
| drape | iKILL / sDLY1 · 3.5 / 0.1 | iKILL / kCV1 · 4 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sDLY1 DLY1 / oVALUE VALUE · 2.5644 / 0.05 | sDLY1 DLY1 / oVALUE VALUE · 7.5644 / 0.05 |
| legend | oTWO TWO / oTWO · 0.6116 / 0.05 | oTWO TWO / oTWO · 0.6116 / 0.05 |
| motion | sDLY1 / sDLY2 · 4.63 / 0.1 | kCV1 / kCV2 · 7 / 0.1 |
| pitch | sDLY1 / sDLY2 · 11.33 / 9.7 | sDLY1 / sDLY2 · 19 / 9.7 |
| plug | oFOUR / oTHREE · 1.33 / 0.1 | kCV1 / oVALUE · 4.13275 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sDLY1 / sDLY2 · 0.33 / 0.1 | kCV1 / kCV2 · 1 / 0.1 |
| screw | kCV4 / M3-1 · 4 / 0.05 | oONE / M3-2 · 12.8394 / 0.05 |
| span | sDLY2 / kCV2 · 40.75 / 0 | sDLY1 / sDLY4 · 40.3529 / 0 |
| strip | M3 / rail · 2.495 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 74.1964 / 12 | jack shoulders · 114.477 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Rear area alone needs at least 7 HP with 109.8 mm available height. Compress the Compact x centres in proportion to width, keeping y, legends and hardware sizes fixed. Each rejection applies only to this trial.

| HP | Limiting check | Actual / required mm |
|---:|---|---|
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). oFOUR / oTHREE fails column. | oFOUR / oTHREE · 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). oFOUR / oTHREE fails column. | oFOUR / oTHREE · 0 / 13.68 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). oFOUR / oTHREE fails column. | oFOUR / oTHREE · 0 / 13.68 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). oFOUR / oTHREE fails column. | oFOUR / oTHREE · 0 / 13.68 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kCV2 / kRANGE fails reach. | kCV2 / kRANGE · -1.18893 / 0.1 |
