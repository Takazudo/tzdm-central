# Wave Splice · A · Cut two waves on a third rhythm

**Proposal on physical hold. Listening, paper and hardware tests have yet to run.**

Keep a 200 Hz triangle on A and a quiet drone on B. Centre SHIFT, set LEVEL once and bring WIDTH to half. Insert a clean 100 Hz sine at TRIG. Raise SOFT with the other finger still on WIDTH.

Expect two A cycles per EDGE. Pull TRIG and the switched tip should restore one arrival per A cycle. A stopped plugged source should time out to dry A, even with W-CV high. Check the first three returning arrivals.

Read the two red stems as manual positions. Neither shows the W-CV sum, the actual window nor an accepted arrival. Watch EDGE for timing.

**Choose by ear.** Choose A over Core when accents must stay put through a pitch bend. Avoid noisy timing sources until extra crossings and recovery have been checked.

## Compare the same patch

Compact at 7 HP saves 6 HP against Play and 3 HP against the earlier 10 HP sketch. The short lateral reach keeps the held finger close to WIDTH. Choose Play for repeated insert level changes.

**Try on both fronts.** Patch A, B, W-CV and TRIG. Pin SOFT halfway and sweep WIDTH rapidly both ways. Trace the timing lead by name without disturbing W-CV. Reject a lost label or an edit still audible after the 19 ms timeout ceiling.

### Compact · 7 HP · 35.16 × 128.5 mm

WIDTH and SOFT share the high bank. Drop straight down for LEVEL, then the signed detector threshold. TRIG separates W-CV from EDGE.

Patch down the left from the top. Dress the bundle left before playing. A → B → W-CV → TRIG → EDGE → JOIN.

[Bare print](Compact-visual_evidence.svg) · [Patched](Compact-plugged.svg) · [Openings](Compact-cut.svg) · [1:1 sheet](Compact-print.svg)

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

### Play · 13 HP · 65.64 × 128.5 mm

Find SHIFT high on the right and LEVEL below it. The seam pair sits farther left at a 19 mm pitch. TRIG starts the timing pair after W-CV.

Patch the foot left to right. Drop leads below the bank so neither hand crosses a plug. A → B → W-CV → TRIG → EDGE → JOIN.

[Bare print](Play-visual_evidence.svg) · [Patched](Play-plugged.svg) · [Openings](Play-cut.svg) · [1:1 sheet](Play-print.svg)

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Signal flow and 10 controls](../../C09/P041-A.md) · [Parts by instance](../../C09/P041-A.csv) · [Motion pairs and track ends](study.json) · [Review at equal height](../review.md)

## Read the controls

Both drawings retain the same printed names. Positions below run from up to down. The contours pick out paths from the linked diagram. Block names in the study trace internal steps.

| Name | Role | Function |
| --- | --- | --- |
| WIDTH | unipolar fader | Increase B time from none to a full stored period |
| SOFT | unipolar fader | Lengthen both seam transitions |
| LEVEL | continuous | Raise insert gain from silence to unity |
| SHIFT | centre click | Move the rising threshold through zero |
| A | input | Listen between windows. Also time the edits unless TRIG replaces that duty |
| B | input | Supply the insert before LEVEL |
| W-CV | input | Add to WIDTH before the period product |
| JOIN | output | Emit the splice |
| EDGE | output | Pulse at the accepted arrival, even at zero width |
| TRIG | input | Take timing from a third waveform |

## Calculated limits

Actual / required in mm. Span is the room remaining within 105 mm. Feature reports the generator threshold. See the [screen definitions](../../panel-tools/README.md).

| Limit | Compact | Play |
| --- | --- | --- |
| adjacent | sSOFT / neighbour · 0.2 / 0.05 | bSHIFT / neighbour · 1 / 0.05 |
| body | sSOFT / support · 0.85 / 0.05 | iA / support · 1.15 / 0.05 |
| centre | bSHIFT / label mask · 6.27357 / 0.05 | bSHIFT / label mask · 11.2996 / 0.05 |
| column | iA / iB · 18.2 / 13.68 | — |
| drape | iA / sWIDTH · 4.7 / 0.1 | kLEVEL / oJOIN · 35.1736 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bSHIFT + / bSHIFT SHIFT · 0.7692 / 0.05 | bSHIFT + / bSHIFT SHIFT · 0.7692 / 0.05 |
| legend | iA A / iA · 0.71 / 0.05 | oJOIN JOIN / oJOIN · 0.1364 / 0.05 |
| motion | sSOFT / sWIDTH · 4.56 / 0.1 | sSOFT / sWIDTH · 12.3 / 0.1 |
| pitch | sSOFT / sWIDTH · 11.26 / 9.7 | sSOFT / sWIDTH · 19 / 9.7 |
| plug | iA / sWIDTH · 3.85 / 0.1 | iA / iB · 0.728 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sSOFT / sWIDTH · 0.26 / 0.1 | iA / iB · 0.728 / 0.1 |
| screw | sSOFT / M3-1 · 6.25 / 0.05 | iA / M3-2 · 8.5 / 0.05 |
| span | sWIDTH / sSOFT · 72.4879 / 0 | sWIDTH / sSOFT · 69.066 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 91 / 12 | jack shoulders · 53.64 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Rejected widths

The body areas first fit the available support area at 4 HP when packed without gaps. Each trial keeps y fixed and scales only x coordinates by the width ratio. It rules out this arrangement at that pitch. Other groupings remain possible.

| HP | Screen | Pair · actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). sSOFT / sWIDTH fails reach. | sSOFT / sWIDTH · -4.595 / 0.1 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sSOFT / sWIDTH fails reach. | sSOFT / sWIDTH · -2.9937 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sSOFT / sWIDTH fails reach. | sSOFT / sWIDTH · -1.3925 / 0.1 |
