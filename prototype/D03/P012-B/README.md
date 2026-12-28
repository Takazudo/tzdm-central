# Clock Flywheel · B

**Proposal on physical hold. All hand and bench tests unrun.**

Centre RATE and TOL, reset for a second, then send a 4 Hz pulse to REF. Clock a drum from LOCAL and enable an accent with LOCK. In TRACK compare two small phase errors, a large one and three small ones. At the detector try 2, 2, 8, 2, 2, 2 ms. Expect the accent only on the last return.

RATE glows with its setting. The INERT lamp means TRACK even at the foot and goes dark in HOLD. Check capture by comparing the clocks.

**Curation.** Pick B for a visible entrance cue instead of judging Core by ear. Zero tolerance is unreliable and loss of both clocks can leave history stale. Reset before counting again.

## Compare the same patch

Prefer Compact at 8 HP. Compact saves 6 HP against Play and 2 HP against the 10 HP sketch.

**Try on both fronts.** Monitor ERROR. Move COAST to HOLD while touching TOL and verify LOCK clears after debounce. Return to TRACK and lower INERT without brushing RATE. Reject a cue before three fresh good comparisons.

### Compact · 8 HP

Set TOL below RATE, then reach right for COAST. The final LOCK plug sits below ERROR so the qualification cue has its own lead.

Dress the left stack straight down, top to foot in this order — REF, RESET, LOCAL, HALF, ERROR, LOCK.

40.3 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 14 HP

Set the high right TOL before starting. Reach down to COAST while keeping a finger on INERT. Trace ERROR and LOCK at the right end of the row.

Take the lower leads straight out below the sweep. Read left to right — REF, RESET, LOCAL, HALF, ERROR, LOCK.

70.8 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Flow and operating limits](../../C03/P012-B.md) · [Parts](../../C03/P012-B.csv) · [Paths, fingers and track ends](study.json) · [Review](../review.md)

Both views keep all 10 front parts. Each path includes the relevant circuit blocks. The print uses these circuit names without aliases. Read switch positions from top to bottom.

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
| TOL | Permit more time between phase edges | — |
| LOCK | Indicate three consecutive good comparisons | — |

## Tightest clearances

Actual / required mm. Span gives room left inside a 105 mm reach. Feature gives the thin-print screen threshold. [Model, tolerances and limits](../../panel-tools/README.md).

| Screen | Compact | Play |
|---|---|---|
| adjacent | iREF / neighbour · 0.25 / 0.05 | iREF / neighbour · 0.8 / 0.05 |
| body | iREF / support · 0.4 / 0.05 | iREF / support · 0.95 / 0.05 |
| column | iREF / iRESET · 18 / 13.68 | — |
| drape | iREF / kTOL · 3.75 / 0.1 | oLOCAL / sINERT · 32.4055 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tCOAST TRACK / tCOAST COAST · 0.6559 / 0.05 | tCOAST TRACK / tCOAST COAST · 0.6559 / 0.05 |
| legend | tCOAST TRACK / tCOAST · 0.1461 / 0.05 | tCOAST TRACK / tCOAST · 0.1461 / 0.05 |
| motion | kTOL / tCOAST · 7.8591 / 0.1 | sINERT / tCOAST · 12.25 / 0.1 |
| pitch | sINERT / sRATE · 15.7 / 9.7 | sINERT / sRATE · 23 / 9.7 |
| plug | kTOL / oERROR · 3.88498 / 0.1 | iREF / iRESET · 1.84 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kTOL / oERROR · 0.884976 / 0.1 | iREF / iRESET · 1.84 / 0.1 |
| screw | oLOCK / M3-2 · 8.5 / 0.05 | iREF / M3-2 · 9.5 / 0.05 |
| span | sINERT / tCOAST · 50.5408 / 0 | kTOL / tCOAST · 70.6017 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 90 / 12 | jack shoulders · 59.2 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Rear area alone needs at least 4 HP with 109.8 mm available height. Compress the Compact x centres in proportion to width, keeping y, legends and hardware sizes fixed. Each rejection applies only to this trial.

| HP | Limiting check | Actual / required mm |
|---:|---|---|
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). kTOL / oERROR fails reach. | kTOL / oERROR · -6.4116 / 0.1 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). kTOL / oERROR fails reach. | kTOL / oERROR · -4.63387 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). kTOL / oERROR fails reach. | kTOL / oERROR · -2.83924 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kTOL / oERROR fails reach. | kTOL / oERROR · -0.976811 / 0.1 |
