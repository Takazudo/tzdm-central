# Gate Tailor · Core

**Proposal on physical hold. All hand and bench tests unrun.**

Patch GATE from a sequence of 40, 120 and 80 ms notes 300 ms apart. Set FIRST to 60 ms, SCALE halfway and CEIL high. Reset. Send COPY to a voice and LEN to a meter. Expect 60, 40 then 120 ms after loading. Lower CEIL before the next long note.

FIRST lights with its setting. SCALE lights with the selected duration times wiper fraction. A short source can make a high setting look dim.

**Curation.** Choose Core for articulation one note behind the fingers. Raising CEIL after recording has stopped cannot lengthen that note. Leave at least 5 ms high and 5 ms low for the handoff.

## Compare the same patch

Prefer Compact at 7 HP. Compact saves 5 HP against Play and 3 HP against the 10 HP sketch.

**Try on both fronts.** Turn CEIL while holding SCALE and reset without touching FIRST. Reject a changed opening note. On another run interrupt a long copy with a new rise after a valid gap. Expect exactly one CUT.

### Compact · 7 HP

Set FIRST in the lower of the two lanes and lift the right finger from SCALE to CEIL. Read COPY, LEN and CUT down the left.

Dress the left stack straight down, top to foot in this order — GATE, RESET, COPY, LEN, CUT.

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 12 HP

Park FIRST high on the left. Turn CEIL from the right while riding SCALE in the centre. The full record and playback group sits over the output row.

Take the lower leads straight out below the sweep. Read left to right — GATE, RESET, COPY, LEN, CUT.

60.6 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Flow and operating limits](../../C03/P014-Core.md) · [Parts](../../C03/P014-Core.csv) · [Paths, fingers and track ends](study.json) · [Review](../review.md)

Both views keep all 8 front parts. Each path includes the relevant circuit blocks. The print uses these circuit names without aliases. Read switch positions from top to bottom.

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

## Tightest clearances

Actual / required mm. Span gives room left inside a 105 mm reach. Feature gives the thin-print screen threshold. [Model, tolerances and limits](../../panel-tools/README.md).

| Screen | Compact | Play |
|---|---|---|
| adjacent | iGATE / neighbour · 0.25 / 0.05 | iGATE / neighbour · 0.8 / 0.05 |
| body | iGATE / support · 0.4 / 0.05 | iGATE / support · 0.95 / 0.05 |
| column | iGATE / iRESET · 23 / 13.68 | — |
| drape | iGATE / sFIRST · 5 / 0.1 | oCOPY / sSCALE · 30.2565 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sFIRST FIRST / oCUT CUT · 4.5788 / 0.05 | oCOPY COPY / iRESET RESET · 4.486 / 0.05 |
| legend | iGATE GATE / iGATE · 0.6572 / 0.05 | oLEN LEN / oLEN · 0.626 / 0.05 |
| motion | sFIRST / sSCALE · 4.55 / 0.1 | kCEIL / sSCALE · 9.65 / 0.1 |
| pitch | sFIRST / sSCALE · 11.25 / 9.7 | sFIRST / sSCALE · 22 / 9.7 |
| plug | oCOPY / sFIRST · 4.15 / 0.1 | iGATE / iRESET · 2.25 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sFIRST / sSCALE · 0.25 / 0.1 | iGATE / iRESET · 2.25 / 0.1 |
| screw | oCUT / M3-2 · 6.5 / 0.05 | iGATE / M3-2 · 9.5 / 0.05 |
| span | sSCALE / kCEIL · 53.6306 / 0 | sSCALE / kCEIL · 79.9988 / 0 |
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
