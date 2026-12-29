# Divider Chords · A

**Proposal on physical hold. All hand and bench tests unrun.**

Use equal full weights with THRESH at 1.875 V. Patch BASE to a click and HIT to a low drum. Reset and count the next CLK rise as beat one. Send both SHIFT pulses between beats three and four, with a low gap between them. Expect one queued move. Beat four combines 2 and 5. Beat six combines 2, 3 and 7. Listen for the earlier accent.

The four lamps indicate weights, fading near zero. A bright track can be silent for several beats. Watch ACC to see which terms are contributing.

**Curation.** Choose A to roll the slow accents over an unchanged two and three. The skipped phase does not make an intermediate strike. Leave time to distinguish a queued request from the clock edge.

## Compare the same patch

Prefer Compact at 9 HP. Compact saves 7 HP against Play and 3 HP against the 12 HP sketch.

**Try on both fronts.** Raise DIV7 while turning THRESH and watch ACC. Verify DIV5 stays put. Queue another move then reset before CLK. Reject a carried shift or an extra BASE pulse.

### Compact · 9 HP

Find SHIFT as the third jack from the left on the lower zigzag. Keep the two slow faders visible while turning the dial underneath.

Take the lower leads straight out below the sweep. Read left to right — CLK, RESET, SHIFT, BASE, ACC, HIT.

45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 16 HP

Follow the third socket down from CLK for SHIFT. Leave the cable hand there while fading the long divisions towards the right-side threshold.

Dress the left stack straight down, top to foot in this order — CLK, RESET, SHIFT, BASE, ACC, HIT.

80.9 × 128.5 mm · https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Flow and operating limits](../../C03/P015-A.md) · [Parts](../../C03/P015-A.csv) · [Paths, fingers and track ends](study.json) · [Review](../review.md)

Both views keep all 11 front parts. Each path includes the relevant circuit blocks. The print uses these circuit names without aliases. Read switch positions from top to bottom.

| Legend | Function | States |
|---|---|---|
| DIV2 | Add weight on multiples of 2 | — |
| DIV3 | Add weight on multiples of 3 | — |
| DIV5 | Add weight on multiples of 5 | — |
| DIV7 | Add weight on multiples of 7 | — |
| THRESH | Raise the hard accent trip | — |
| CLK | Advance all phases on a rise | — |
| RESET | Inhibit events and reinitialise while high | — |
| ACC | Follow the mean of enabled weights with inactive terms zero | — |
| HIT | Strike above THRESH | — |
| BASE | Mark every accepted clock | — |
| SHIFT | Queue one extra advance of 5 and 7 on a rise | — |

## Tightest clearances

Actual / required mm. Span gives room left inside a 105 mm reach. Feature gives the thin-print screen threshold. [Model, tolerances and limits](../../panel-tools/README.md).

| Screen | Compact | Play |
|---|---|---|
| adjacent | sDIV2 / neighbour · 0.2 / 0.05 | iCLK / neighbour · 1 / 0.05 |
| body | iCLK / iRESET · 0.32 / 0.1 | iCLK / support · 1.15 / 0.05 |
| column | iCLK / iRESET · 14 / 13.68 | iCLK / iRESET · 18 / 13.68 |
| drape | kTHRESH / oHIT · 9.59627 / 0.1 | iCLK / sDIV2 · 6.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oBASE BASE / kTHRESH THRESH · 3.7116 / 0.05 | sDIV5 DIV5 / sDIV3 DIV3 · 5.2192 / 0.05 |
| legend | iRESET RESET / iRESET · 0.6572 / 0.05 | iCLK CLK / iCLK · 0.6716 / 0.05 |
| motion | sDIV2 / sDIV3 · 4.55 / 0.1 | sDIV2 / sDIV3 · 4.8 / 0.1 |
| pitch | sDIV2 / sDIV3 · 11.25 / 9.7 | sDIV2 / sDIV3 · 11.5 / 9.7 |
| plug | iCLK / iSHIFT · 3.808 / 0.1 | iSHIFT / sDIV2 · 5.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sDIV2 / sDIV3 · 0.25 / 0.1 | sDIV2 / sDIV3 · 0.5 / 0.1 |
| screw | iCLK / M3-2 · 6.5 / 0.05 | oHIT / M3-2 · 8.5 / 0.05 |
| span | sDIV7 / kTHRESH · 49.5711 / 0 | sDIV5 / sDIV7 · 72.404 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 37.2509 / 12 | jack shoulders · 90 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Rear area alone needs at least 5 HP with 109.8 mm available height. Compress the Compact x centres in proportion to width, keeping y, legends and hardware sizes fixed. Each rejection applies only to this trial.

| HP | Limiting check | Actual / required mm |
|---:|---|---|
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iCLK / iSHIFT fails column. | iCLK / iSHIFT · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iCLK / iSHIFT fails column. | iCLK / iSHIFT · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sDIV2 / sDIV3 fails reach. | sDIV2 / sDIV3 · -2.2721 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sDIV3 / sDIV5 fails reach. | sDIV3 / sDIV5 · -0.9962 / 0.1 |
