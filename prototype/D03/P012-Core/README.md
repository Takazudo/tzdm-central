# Clock Flywheel · Core

**Proposal on physical hold. All hand and bench tests unrun.**

Set RATE near centre and hold RESET for a second. Send 4 Hz to REF, LOCAL to a hat and ERROR to a meter. In TRACK, step to 5 Hz and compare both INERT stops. After capture select HOLD before a one-second silence, then restore REF and TRACK.

RATE glows with its setting. The INERT lamp means TRACK even at the foot and goes dark in HOLD. Check capture by comparing the clocks.

**Curation.** Start with Core to hear the return to a single beat without A’s octave choice. Allow up to 15 seconds to settle. The tuning extremes may stall.

## Compare the same patch

Prefer Compact at 7 HP. Compact saves 5 HP against Play and 3 HP against the 10 HP sketch.

**Try on both fronts.** Flip COAST and pull INERT down without moving RATE. Watch ERROR and compare LOCAL against HALF. Reject a tempo touch, a slower catch at minimum inertia or 5% drift through the gap.

### Compact · 7 HP

Follow the right track straight down to COAST. The nearby left column makes it easy to follow LOCAL down to HALF.

Dress the left stack straight down, top to foot in this order — REF, RESET, LOCAL, HALF, ERROR.

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 12 HP

Hold INERT from above and operate COAST from the side with the free hand. The feedback meter plugs in below that hand.

Take the lower leads straight out below the sweep. Read left to right — REF, RESET, LOCAL, HALF, ERROR.

60.6 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Flow and operating limits](../../C03/P012-Core.md) · [Parts](../../C03/P012-Core.csv) · [Paths, fingers and track ends](study.json) · [Review](../review.md)

Both views keep all 8 front parts. Each path includes the relevant circuit blocks. The print uses these circuit names without aliases. Read switch positions from top to bottom.

| Legend | Function | States |
|---|---|---|
| COAST | Follow the drummer or isolate the loop capacitor | TRACK / HOLD |
| RATE | Set reset tuning and ERROR origin | — |
| INERT | Slow correction by adding resistance | — |
| REF | Supply rising phase references | — |
| RESET | Inhibit events and reinitialise while high | — |
| LOCAL | Play the local square wave | — |
| HALF | Play every second local cycle | — |
| ERROR | Read tuning correction relative to the live RATE setting | — |

## Tightest clearances

Actual / required mm. Span gives room left inside a 105 mm reach. Feature gives the thin-print screen threshold. [Model, tolerances and limits](../../panel-tools/README.md).

| Screen | Compact | Play |
|---|---|---|
| adjacent | sINERT / neighbour · 0.16 / 0.05 | iREF / neighbour · 0.8 / 0.05 |
| body | iREF / support · 0.4 / 0.05 | iREF / support · 0.95 / 0.05 |
| column | iREF / iRESET · 23 / 13.68 | — |
| drape | iREF / sRATE · 5.55 / 0.1 | oLOCAL / sINERT · 32.3416 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tCOAST TRACK / tCOAST COAST · 0.6559 / 0.05 | tCOAST TRACK / tCOAST COAST · 0.6559 / 0.05 |
| legend | tCOAST TRACK / tCOAST · 0.1461 / 0.05 | tCOAST TRACK / tCOAST · 0.1461 / 0.05 |
| motion | sINERT / sRATE · 4.5 / 0.1 | sINERT / tCOAST · 12.25 / 0.1 |
| pitch | sINERT / sRATE · 11.2 / 9.7 | sINERT / sRATE · 23 / 9.7 |
| plug | iREF / sRATE · 4.7 / 0.1 | iREF / iRESET · 2.25 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sINERT / sRATE · 0.2 / 0.1 | iREF / iRESET · 2.25 / 0.1 |
| screw | oERROR / M3-2 · 6.5 / 0.05 | iREF / M3-2 · 9.5 / 0.05 |
| span | sINERT / tCOAST · 50.5477 / 0 | sINERT / tCOAST · 77.6303 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 92 / 12 | jack shoulders · 49 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Rear area alone needs at least 3 HP with 109.8 mm available height. Compress the Compact x centres in proportion to width, keeping y, legends and hardware sizes fixed. Each rejection applies only to this trial.

| HP | Limiting check | Actual / required mm |
|---:|---|---|
| 3 | same bank at reduced pitch, 14.9 mm (architecture/dimensions.mdx · project panel table). sINERT / sRATE fails reach. | sINERT / sRATE · -6.2537 / 0.1 |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). sINERT / sRATE fails reach. | sINERT / sRATE · -4.6292 / 0.1 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sINERT / sRATE fails reach. | sINERT / sRATE · -3.0364 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sINERT / sRATE fails reach. | sINERT / sRATE · -1.4437 / 0.1 |
