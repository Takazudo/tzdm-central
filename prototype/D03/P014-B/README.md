# Gate Tailor · B

**Proposal on physical hold. All hand and bench tests unrun.**

Send COPY to a voice and CHANGE to a bipolar accent input. Set CEIL high. With GATE low, pulse RESET to clear both memories before each run. Play 40, 120 and 80 ms gates with attacks 300 ms apart. Read LEN and CHANGE 5 ms after each release. Expect +1, +2 then −1 V on CHANGE. Set CEIL to 100 ms, reset both memories again and repeat the sequence for +1, +1.5 and −0.5 V.

FIRST lights with its setting. SCALE lights with the selected duration times wiper fraction. A short source can make a high setting look dim.

**Curation.** Choose B to accent a jump in length even when Core would play the same final width. The first reading subtracts zero. Ignore the brief transfer through zero at release.

## Compare the same patch

Prefer Compact at 7 HP. Compact saves 7 HP against Play and 3 HP against the 10 HP sketch.

**Try on both fronts.** Ride SCALE while lowering CEIL before the long gate. Trace the signed output separately from CUT and reset both memories. Reject a changed FIRST or an old difference surviving reset.

### Compact · 7 HP

Reach for CEIL above SCALE while CHANGE leaves at the very foot of the stack. Locate its long label below FIRST before inserting the lead.

Dress the left stack straight down, top to foot in this order — GATE, RESET, COPY, LEN, CUT, CHANGE.

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 14 HP

Hold the length multiplier with the left hand and trim capture with the right. Compare LEN and CHANGE across the lower row with CUT between them.

Take the lower leads straight out below the sweep. Read left to right — GATE, RESET, COPY, LEN, CUT, CHANGE.

70.8 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Flow and operating limits](../../C03/P014-B.md) · [Parts](../../C03/P014-B.csv) · [Paths, fingers and track ends](study.json) · [Review](../review.md)

Both views keep all 9 front parts. Each path includes the relevant circuit blocks. The print uses these circuit names without aliases. Read switch positions from top to bottom.

| Legend | Function | States |
|---|---|---|
| CEIL | Cap measured duration | — |
| SCALE | Scale the duration selected at the attack | — |
| FIRST | Set substitute width before first release | — |
| GATE | Time the high interval and start a copy on each rise | — |
| RESET | Inhibit events and reinitialise while high | — |
| COPY | Play the borrowed time | — |
| LEN | Read completed width at 25 mV/ms | — |
| CUT | Indicate premature interruption | — |
| CHANGE | Subtract the preceding width from the latest | — |

## Tightest clearances

Actual / required mm. Span gives room left inside a 105 mm reach. Feature gives the thin-print screen threshold. [Model, tolerances and limits](../../panel-tools/README.md).

| Screen | Compact | Play |
|---|---|---|
| adjacent | iGATE / neighbour · 0.25 / 0.05 | iGATE / neighbour · 0.8 / 0.05 |
| body | iGATE / support · 0.4 / 0.05 | iGATE / support · 0.95 / 0.05 |
| column | iGATE / iRESET · 18 / 13.68 | — |
| drape | iGATE / sFIRST · 5 / 0.1 | oCOPY / sSCALE · 30.2806 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sFIRST FIRST / oCHANGE CHANGE · 2.5116 / 0.05 | oCUT CUT / oCHANGE CHANGE · 2.594 / 0.05 |
| legend | iGATE GATE / iGATE · 0.6572 / 0.05 | oCHANGE CHANGE / oCHANGE · 0.626 / 0.05 |
| motion | sFIRST / sSCALE · 4.55 / 0.1 | kCEIL / sSCALE · 9.65 / 0.1 |
| pitch | sFIRST / sSCALE · 11.25 / 9.7 | sFIRST / sSCALE · 22 / 9.7 |
| plug | oCUT / sFIRST · 4.15 / 0.1 | iGATE / iRESET · 1.84 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sFIRST / sSCALE · 0.25 / 0.1 | iGATE / iRESET · 1.84 / 0.1 |
| screw | kCEIL / M3-1 · 7 / 0.05 | iGATE / M3-2 · 9.5 / 0.05 |
| span | sSCALE / kCEIL · 53.6306 / 0 | sSCALE / kCEIL · 79.9988 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 90 / 12 | jack shoulders · 59.2 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Rear area alone needs at least 4 HP with 109.8 mm available height. Compress the Compact x centres in proportion to width, keeping y, legends and hardware sizes fixed. Each rejection applies only to this trial.

| HP | Limiting check | Actual / required mm |
|---:|---|---|
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). sFIRST / sSCALE fails reach. | sFIRST / sSCALE · -4.6007 / 0.1 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sFIRST / sSCALE fails reach. | sFIRST / sSCALE · -3.0009 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sFIRST / sSCALE fails reach. | sFIRST / sSCALE · -1.4011 / 0.1 |
