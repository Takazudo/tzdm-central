# Elastic Offbeat · A

**Proposal on physical hold. All hand and bench tests unrun.**

Patch DOWN to a low drum and UP to a snare. At 2 Hz put LATE and EVEN halfway, feed +1 V to MOVE and turn DEPTH fully positive. Expect the snare at 70% then 30% of successive cycles. Reset to hear the late stroke first. Reverse DEPTH to exchange the two pushes.

Read the red faders as settings. They dim near the foot. Listen to the drums for the actual offset after modulation and limiting.

**Curation.** Pick A when two consecutive bars need opposite answers to the same modulation. Core moves both alike. Check the handoff between sampling and the parity change.

## Compare the same patch

Prefer Compact at 9 HP. Compact saves 5 HP against Play and 1 HP against the 10 HP sketch.

**Try on both fronts.** Spread two fingers over LATE and EVEN. Trade heights while watching RATE. Return to equal heights and reset after an even beat. Reject a tempo nudge, wrong first side or repeated UP.

### Compact · 9 HP

Keep the two lower tracks level above a shared DEPTH. Find PAIR above DOWN so the two individual drums remain neighbours.

Dress the left stack straight down, top to foot in this order — RESET, MOVE, PAIR, DOWN, UP, RAMP.

45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 14 HP

Pin EVEN with the right finger and slide LATE with the left. DEPTH sits beyond the pair so a turn can continue straight into an EVEN edit.

Take the lower leads straight out below the sweep. Read left to right — RESET, MOVE, DOWN, UP, PAIR, RAMP.

70.8 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Flow and operating limits](../../C03/P011-A.md) · [Parts](../../C03/P011-A.csv) · [Paths, fingers and track ends](study.json) · [Review](../review.md)

Both views keep all 10 front parts. Each path includes the relevant circuit blocks. The print uses these circuit names without aliases. Read switch positions from top to bottom.

| Legend | Function | States |
|---|---|---|
| RATE | Increase ramp slope | — |
| LATE | Move the second attack later | — |
| DEPTH | Scale MOVE at the centre click, null at zero | — |
| MOVE | Apply signed displacement through DEPTH | — |
| RESET | Inhibit events and reinitialise while high | — |
| DOWN | Mark the start | — |
| UP | Trigger the displaced voice | — |
| PAIR | Combine both attacks | — |
| RAMP | Follow the rising beat phase | — |
| EVEN | Set even-cycle delay with reversed modulation | — |

## Tightest clearances

Actual / required mm. Span gives room left inside a 105 mm reach. Feature gives the thin-print screen threshold. [Model, tolerances and limits](../../panel-tools/README.md).

| Screen | Compact | Play |
|---|---|---|
| adjacent | sEVEN / neighbour · 0.12 / 0.05 | iRESET / neighbour · 0.8 / 0.05 |
| body | iMOVE / support · 0.4 / 0.05 | iRESET / support · 0.95 / 0.05 |
| centre | bDEPTH / label mask · 7.9 / 0.05 | bDEPTH / label mask · 11.2996 / 0.05 |
| column | iMOVE / iRESET · 18 / 13.68 | — |
| drape | iMOVE / sRATE · 4.65 / 0.1 | oDOWN / sLATE · 27.2539 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bDEPTH + / bDEPTH DEPTH · 0.706 / 0.05 | bDEPTH + / bDEPTH DEPTH · 0.706 / 0.05 |
| legend | iRESET RESET / iRESET · 0.6572 / 0.05 | iMOVE MOVE / iMOVE · 0.6044 / 0.05 |
| motion | sEVEN / sLATE · 4.45 / 0.1 | bDEPTH / sEVEN · 5.45 / 0.1 |
| pitch | sEVEN / sLATE · 11.15 / 9.7 | sEVEN / sLATE · 15 / 9.7 |
| plug | iMOVE / sRATE · 3.8 / 0.1 | iMOVE / iRESET · 1.84 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sEVEN / sLATE · 0.15 / 0.1 | bDEPTH / sEVEN · 0.3 / 0.1 |
| screw | oRAMP / M3-2 · 8.5 / 0.05 | iRESET / M3-2 · 9.5 / 0.05 |
| span | sEVEN / bDEPTH · 51.1962 / 0 | sLATE / sEVEN · 71.011 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 90 / 12 | jack shoulders · 59.2 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Rear area alone needs at least 5 HP with 109.8 mm available height. Compress the Compact x centres in proportion to width, keeping y, legends and hardware sizes fixed. Each rejection applies only to this trial.

| HP | Limiting check | Actual / required mm |
|---:|---|---|
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sEVEN / sLATE fails reach. | sEVEN / sLATE · -4.8493 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sLATE / sRATE fails reach. | sLATE / sRATE · -3.6192 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sEVEN / sLATE fails reach. | sEVEN / sLATE · -2.3497 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sEVEN / sLATE fails reach. | sEVEN / sLATE · -1.0851 / 0.1 |
