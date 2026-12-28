# Gate Tailor · A

**Proposal on physical hold. All hand and bench tests unrun.**

Send COPY to a rim and CUT to a contrasting tick. Set CEIL high, raise SCALE fully and select END on REST. Start each run by recording a 120 ms note at GATE. Wait 300 ms after its release. Send a 20 ms gate and time the rest from its rising edge. In the first run leave GATE low after that pulse and listen for the rim at about 181 ms. In a separate run follow the 20 ms gate with 70 ms low and attack again at 90 ms. Expect CUT alone at that attack and no rim from the interrupted rest.

FIRST lights with its setting. SCALE lights with the selected duration times wiper fraction. A short source can make a high setting look dim.

**Curation.** Choose A to play the silence left by the preceding note. Core sustains the borrowed gate instead. Leave REST settled across loading to avoid an ambiguous mode.

## Compare the same patch

Prefer Compact at 7 HP. Compact saves 5 HP against Play and 3 HP against the 10 HP sketch.

**Try on both fronts.** Hold SCALE, switch REST between phrases and lower CEIL for the next recording. Return to GATE mode and reset. Reject a shifted FIRST, a marker on an interrupted rest or a double strike.

### Compact · 7 HP

Reach from CEIL through SCALE to REST below it. Leave FIRST on the other side and verify the lower throw with CUT patched.

Dress the left stack straight down, top to foot in this order — GATE, RESET, COPY, LEN, CUT.

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 12 HP

Set REST above CEIL before playing. The lever is clear of the bottom leads, useful for alternating full gates and delayed ticks.

Take the lower leads straight out below the sweep. Read left to right — GATE, RESET, COPY, LEN, CUT.

60.6 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Flow and operating limits](../../C03/P014-A.md) · [Parts](../../C03/P014-A.csv) · [Paths, fingers and track ends](study.json) · [Review](../review.md)

Both views keep all 9 front parts. Each path includes the relevant circuit blocks. The print uses these circuit names without aliases. Read switch positions from top to bottom.

| Legend | Function | States |
|---|---|---|
| CEIL | Cap measured duration | — |
| SCALE | Scale the duration selected at the attack | — |
| FIRST | Set substitute width before first release | — |
| GATE | Time the high interval and start a copy on each rise | — |
| RESET | Inhibit events and reinitialise while high | — |
| COPY | Play the borrowed time or emit its end pulse | — |
| LEN | Read completed width at 25 mV/ms | — |
| CUT | Indicate premature interruption | — |
| REST | Open the copied gate or mark only its natural end | GATE / END |

## Tightest clearances

Actual / required mm. Span gives room left inside a 105 mm reach. Feature gives the thin-print screen threshold. [Model, tolerances and limits](../../panel-tools/README.md).

| Screen | Compact | Play |
|---|---|---|
| adjacent | iGATE / neighbour · 0.25 / 0.05 | iGATE / neighbour · 0.8 / 0.05 |
| body | iGATE / support · 0.4 / 0.05 | iGATE / support · 0.95 / 0.05 |
| column | iGATE / iRESET · 23 / 13.68 | — |
| drape | iGATE / sFIRST · 5 / 0.1 | oCOPY / sSCALE · 30.2565 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tREST GATE / tREST REST · 0.6559 / 0.05 | tREST GATE / tREST REST · 0.6559 / 0.05 |
| legend | tREST GATE / tREST · 0.1362 / 0.05 | tREST GATE / tREST · 0.1362 / 0.05 |
| motion | sFIRST / sSCALE · 4.55 / 0.1 | kCEIL / sSCALE · 9.65 / 0.1 |
| pitch | sFIRST / sSCALE · 11.25 / 9.7 | sFIRST / sSCALE · 22 / 9.7 |
| plug | oCOPY / sFIRST · 4.15 / 0.1 | iGATE / iRESET · 2.25 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sFIRST / sSCALE · 0.25 / 0.1 | iGATE / iRESET · 2.25 / 0.1 |
| screw | oCUT / M3-2 · 6.5 / 0.05 | iGATE / M3-2 · 9.5 / 0.05 |
| span | sSCALE / tREST · 42.55 / 0 | sSCALE / tREST · 53.8874 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 92 / 12 | jack shoulders · 49 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Rear area alone needs at least 4 HP with 109.8 mm available height. Compress the Compact x centres in proportion to width, keeping y, legends and hardware sizes fixed. Each rejection applies only to this trial.

| HP | Limiting check | Actual / required mm |
|---:|---|---|
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). sFIRST / sSCALE fails reach. | sFIRST / sSCALE · -4.6007 / 0.1 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sFIRST / sSCALE fails reach. | sFIRST / sSCALE · -3.0009 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sFIRST / sSCALE fails reach. | sFIRST / sSCALE · -1.4011 / 0.1 |
