# Divider Chords · Core

**Proposal on physical hold. All hand and bench tests unrun.**

Reset, clock CLK and number beats from one. Send BASE to a click, HIT to a drum and ACC to a meter. With all weights full and THRESH at 1.875 V expect hits on 6, 10, 12, 14 and 15. Drop DIV7 and bring it back until beat 14 returns.

The four lamps indicate weights, fading near zero. A bright track can be silent for several beats. Watch ACC to see which terms are contributing.

**Curation.** Pick Core to hear coincidences over a repeating 210-beat cycle. Keep the sum at least 75 mV from the trip point for a clear comparison. A move during settling can land on either decision.

## Compare the same patch

Prefer Compact at 9 HP. Compact saves 7 HP against Play and 3 HP against the 12 HP sketch.

**Try on both fronts.** Turn THRESH while raising DIV7. Keep DIV5 still and count fifteen BASE pulses. Reject an obscured seventh track, a moved fifth weight or an extra HIT between beats even if ACC moves.

### Compact · 9 HP

Pull down from DIV7 to THRESH. Stagger the plugs below the turn so each label can be read past the next cord.

Take the lower leads straight out below the sweep. Read left to right — CLK, RESET, BASE, ACC, HIT.

45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 16 HP

Approach THRESH from beyond DIV7. The left column keeps both outgoing rhythm leads away from the moving hand.

Dress the left stack straight down, top to foot in this order — CLK, RESET, BASE, ACC, HIT.

80.9 × 128.5 mm · https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Flow and operating limits](../../C03/P015-Core.md) · [Parts](../../C03/P015-Core.csv) · [Paths, fingers and track ends](study.json) · [Review](../review.md)

Both views keep all 10 front parts. Each path includes the relevant circuit blocks. The print uses these circuit names without aliases. Read switch positions from top to bottom.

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

## Tightest clearances

Actual / required mm. Span gives room left inside a 105 mm reach. Feature gives the thin-print screen threshold. [Model, tolerances and limits](../../panel-tools/README.md).

| Screen | Compact | Play |
|---|---|---|
| adjacent | sDIV2 / neighbour · 0.2 / 0.05 | iCLK / neighbour · 1 / 0.05 |
| body | iCLK / iRESET · 0.32 / 0.1 | iCLK / support · 1.15 / 0.05 |
| column | iCLK / iRESET · 14 / 13.68 | iCLK / iRESET · 22 / 13.68 |
| drape | kTHRESH / oACC · 9.34119 / 0.1 | iCLK / sDIV2 · 6.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oACC ACC / kTHRESH THRESH · 3.7116 / 0.05 | sDIV2 DIV2 / oACC ACC · 1.4588 / 0.05 |
| legend | iRESET RESET / iRESET · 0.6572 / 0.05 | iCLK CLK / iCLK · 0.6716 / 0.05 |
| motion | sDIV2 / sDIV3 · 4.55 / 0.1 | sDIV2 / sDIV3 · 4.8 / 0.1 |
| pitch | sDIV2 / sDIV3 · 11.25 / 9.7 | sDIV2 / sDIV3 · 11.5 / 9.7 |
| plug | iCLK / iRESET · 6.44618 / 0.1 | iRESET / sDIV2 · 5.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sDIV2 / sDIV3 · 0.25 / 0.1 | sDIV2 / sDIV3 · 0.5 / 0.1 |
| screw | iCLK / M3-2 · 6.5 / 0.05 | oHIT / M3-2 · 10.5 / 0.05 |
| span | sDIV7 / kTHRESH · 49.5711 / 0 | sDIV5 / sDIV7 · 72.404 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 34.52 / 12 | jack shoulders · 88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Rear area alone needs at least 5 HP with 109.8 mm available height. Compress the Compact x centres in proportion to width, keeping y, legends and hardware sizes fixed. Each rejection applies only to this trial.

| HP | Limiting check | Actual / required mm |
|---:|---|---|
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sDIV3 / sDIV5 fails reach. | sDIV3 / sDIV5 · -4.7942 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sDIV2 / sDIV3 fails reach. | sDIV2 / sDIV3 · -3.553 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sDIV2 / sDIV3 fails reach. | sDIV2 / sDIV3 · -2.2721 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sDIV3 / sDIV5 fails reach. | sDIV3 / sDIV5 · -0.9962 / 0.1 |
