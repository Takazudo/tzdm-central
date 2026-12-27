# Wave Splice · Core · Put a short flat spot in a sine

**Proposal on physical hold. Listening, paper and hardware tests have yet to run.**

Feed A a 100 Hz sine. Put a quiet positive DC level on B and watch JOIN against EDGE. Set LEVEL halfway and click SHIFT to centre. Pull SOFT down, open WIDTH to a quarter, then raise SOFT.

Look for a short shelf at each rising crossing. Its nominal length is 2.5 ms, falling to 1.25 ms at 200 Hz after settling. SOFT should round both corners. EDGE marks the arrival even at zero WIDTH.

Read the two red stems as manual positions. Neither shows the W-CV sum, the actual window nor an accepted arrival. Watch EDGE for timing.

**Choose by ear.** Start here for pitch-following edits. A supplies its own clock, saving a timing patch over the independent trigger version. Keep the quarter mark approximate until ramp residue and multiplier offset are measured.

## Compare the same patch

Compact at 6 HP saves 6 HP against Play and 8 HP against the earlier 14 HP sketch. The short lateral reach keeps the held finger close to WIDTH. Choose Play for repeated insert level changes.

**Try on both fronts.** Fit A, B and a stationary zero on W-CV. Hold SOFT at halfway and drive WIDTH between stops. Reject a snag on the left lead or a displaced SOFT. Repeat after a pitch jump and check the next several periods for double cuts.

### Compact · 6 HP · 30.0 × 128.5 mm

WIDTH and SOFT share the high bank. Drop straight down for LEVEL, then the signed detector threshold.

Start with the bottom pair. Patch the left column upwards, then dress its leads left of the dial stack. Read down the column and across the foot. A → B → W-CV → EDGE → JOIN.

[Bare print](Compact-visual_evidence.svg) · [Patched](Compact-plugged.svg) · [Openings](Compact-cut.svg) · [1:1 sheet](Compact-print.svg)

architecture/dimensions.mdx · project panel table

### Play · 12 HP · 60.6 × 128.5 mm

Find SHIFT high on the right and LEVEL below it. The seam pair sits farther left at a 19 mm pitch.

Patch the foot left to right. Drop leads below the bank so neither hand crosses a plug. A → B → W-CV → EDGE → JOIN.

[Bare print](Play-visual_evidence.svg) · [Patched](Play-plugged.svg) · [Openings](Play-cut.svg) · [1:1 sheet](Play-print.svg)

architecture/dimensions.mdx · project panel table

[Signal flow and 9 controls](../../C09/P041-Core.md) · [Parts by instance](../../C09/P041-Core.csv) · [Motion pairs and track ends](study.json) · [Review at equal height](../review.md)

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

## Calculated limits

Actual / required in mm. Span is the room remaining within 105 mm. Feature reports the generator threshold. See the [screen definitions](../../panel-tools/README.md).

| Limit | Compact | Play |
| --- | --- | --- |
| adjacent | bSHIFT / neighbour · 0.1 / 0.05 | bSHIFT / neighbour · 1 / 0.05 |
| body | iA / support · 0.25 / 0.05 | iA / support · 1.15 / 0.05 |
| centre | bSHIFT / label mask · 3 / 0.05 | bSHIFT / label mask · 11.2996 / 0.05 |
| column | iW-CV / oEDGE · 14 / 13.68 | — |
| drape | bSHIFT / iA · 4.8 / 0.1 | kLEVEL / oJOIN · 35.1736 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bSHIFT + / bSHIFT SHIFT · 0.7692 / 0.05 | bSHIFT + / bSHIFT SHIFT · 0.7692 / 0.05 |
| legend | oJOIN JOIN / oJOIN · 0.1364 / 0.05 | oJOIN JOIN / oJOIN · 0.1364 / 0.05 |
| motion | bSHIFT / kLEVEL · 8 / 0.1 | kLEVEL / sSOFT · 8.25 / 0.1 |
| pitch | sSOFT / sWIDTH · 16 / 9.7 | sSOFT / sWIDTH · 19 / 9.7 |
| plug | iW-CV / oEDGE · 4 / 0.1 | iA / iB · 2.15 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iA / kLEVEL · 1.92608 / 0.1 | iA / iB · 2.15 / 0.1 |
| screw | sSOFT / M3-1 · 6.25 / 0.05 | iA / M3-2 · 8.5 / 0.05 |
| span | sWIDTH / sSOFT · 70.558 / 0 | sWIDTH / sSOFT · 69.066 / 0 |
| strip | M3 / rail · 2.435 / 0 | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 49.36 / 12 | jack shoulders · 48.6 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Rejected widths

The body areas first fit the available support area at 4 HP when packed without gaps. Each trial keeps y fixed and scales only x coordinates by the width ratio. It rules out this arrangement at that pitch. Other groupings remain possible.

| HP | Screen | Pair · actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iW-CV W-CV / bSHIFT fails legend. | iW-CV W-CV / bSHIFT · -3.35534 / 0.05 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iW-CV W-CV / bSHIFT fails legend. | iW-CV W-CV / bSHIFT · -1.75094 / 0.05 |
