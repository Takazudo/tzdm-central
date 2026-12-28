# Clock Flywheel · A

**Proposal on physical hold. All hand and bench tests unrun.**

With RATE central and RESET held for one second, set DOUBLE to TWO and let the switch settle for at least 50 ms before release. Feed REF at 4 Hz and send LOCAL to hats and HALF to a drum. In TRACK allow 15 seconds. Count 16 hats and eight drum beats over eight reference periods.

RATE glows with its setting. The INERT lamp means TRACK even at the foot and goes dark in HOLD. Check capture by comparing the clocks.

**Curation.** Choose A for double-time with the original beat still available. A live ratio change risks a false edge. Verify the higher tuning range before depending on it.

## Compare the same patch

Prefer Compact at 7 HP. Compact saves 5 HP against Play and 3 HP against the 10 HP sketch.

**Try on both fronts.** Move COAST through a short gap, then pull down INERT. Reject accidental DOUBLE movement. Repeat in ONE under reset and count eight LOCAL edges in eight periods. Watch for a stray HALF on reset.

### Compact · 7 HP

Set DOUBLE below RATE first. Return only to the right lever under INERT during the phrase. Check the two switch names before a blind return.

Dress the left stack straight down, top to foot in this order — REF, RESET, LOCAL, HALF, ERROR.

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 12 HP

Leave DOUBLE on the far left under its setup fader. Operate COAST beside INERT without passing over the ratio lever.

Take the lower leads straight out below the sweep. Read left to right — REF, RESET, LOCAL, HALF, ERROR.

60.6 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Flow and operating limits](../../C03/P012-A.md) · [Parts](../../C03/P012-A.csv) · [Paths, fingers and track ends](study.json) · [Review](../review.md)

Both views keep all 9 front parts. Each path includes the relevant circuit blocks. The print uses these circuit names without aliases. Read switch positions from top to bottom.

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
| DOUBLE | Feed back LOCAL or HALF for two local cycles | ONE / TWO |

## Tightest clearances

Actual / required mm. Span gives room left inside a 105 mm reach. Feature gives the thin-print screen threshold. [Model, tolerances and limits](../../panel-tools/README.md).

| Screen | Compact | Play |
|---|---|---|
| adjacent | sINERT / neighbour · 0.16 / 0.05 | iREF / neighbour · 0.8 / 0.05 |
| body | iREF / support · 0.4 / 0.05 | iREF / support · 0.95 / 0.05 |
| column | iREF / iRESET · 23 / 13.68 | — |
| drape | iREF / tDOUBLE · 5.25 / 0.1 | iREF / tDOUBLE · 15.7009 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tCOAST TRACK / tCOAST COAST · 0.6559 / 0.05 | tCOAST TRACK / tCOAST COAST · 0.6559 / 0.05 |
| legend | tDOUBLE ONE / tDOUBLE · 0.11475 / 0.05 | tDOUBLE ONE / tDOUBLE · 0.11475 / 0.05 |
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

Rear area alone needs at least 4 HP with 109.8 mm available height. Compress the Compact x centres in proportion to width, keeping y, legends and hardware sizes fixed. Each rejection applies only to this trial.

| HP | Limiting check | Actual / required mm |
|---:|---|---|
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). sINERT / sRATE fails reach. | sINERT / sRATE · -4.6292 / 0.1 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sINERT / sRATE fails reach. | sINERT / sRATE · -3.0364 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sINERT / sRATE fails reach. | sINERT / sRATE · -1.4437 / 0.1 |
