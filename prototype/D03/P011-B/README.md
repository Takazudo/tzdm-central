# Elastic Offbeat · B

**Proposal on physical hold. All hand and bench tests unrun.**

Clock SYNC at 400 ms, send DOWN and UP to separate drums and RAMP to a filter. Set LATE to three quarters and centre DEPTH. Lengthen one cycle to 500 ms. Listen for UP about 301 ms into it as RAMP crosses 3.75 V. Shorten the next cycle to 200 ms to cancel its pending hit.

Read the red faders as settings. They dim near the foot. Listen to the drums for the actual offset after modulation and limiting.

**Curation.** Choose B over the free pair to borrow a drummer’s preceding interval. A connected silent clock can leave the ramp at maximum. RATE only sets the unpatched speed.

## Compare the same patch

Prefer Compact at 7 HP. Compact saves 9 HP against Play and 5 HP against the 12 HP sketch.

**Try on both fronts.** Hold the SYNC lead down, turn DEPTH as LATE travels and check that RATE is undisturbed. Unpatch SYNC to check free speed. Reject a second hit or a fresh period learned from a long timeout.

### Compact · 7 HP

Enter SYNC just below RESET. Follow LATE down to the modulation dial and return to the distinct upper RATE lane after unplugging.

Dress the left stack straight down, top to foot in this order — RESET, SYNC, MOVE, DOWN, UP, PAIR, RAMP.

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 16 HP

Gather the three incoming leads at lower left. Keep one hand on the remote DEPTH knob while the other follows LATE through a tempo jump.

Take the lower leads straight out below the sweep. Read left to right — RESET, SYNC, MOVE, DOWN, UP, PAIR, RAMP.

80.9 × 128.5 mm · https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Flow and operating limits](../../C03/P011-B.md) · [Parts](../../C03/P011-B.csv) · [Paths, fingers and track ends](study.json) · [Review](../review.md)

Both views keep all 10 front parts. Each path includes the relevant circuit blocks. The print uses these circuit names without aliases. Read switch positions from top to bottom.

| Legend | Function | States |
|---|---|---|
| RATE | Set the internal clock only, disconnected by SYNC | — |
| LATE | Move the second attack later | — |
| DEPTH | Scale MOVE at the centre click, null at zero | — |
| MOVE | Apply signed displacement through DEPTH | — |
| RESET | Inhibit events and reinitialise while high | — |
| DOWN | Mark the start | — |
| UP | Trigger the displaced voice | — |
| PAIR | Combine both attacks | — |
| RAMP | Follow the rising beat phase | — |
| SYNC | Replace the internal boundary with incoming rises | — |

## Tightest clearances

Actual / required mm. Span gives room left inside a 105 mm reach. Feature gives the thin-print screen threshold. [Model, tolerances and limits](../../panel-tools/README.md).

| Screen | Compact | Play |
|---|---|---|
| adjacent | bDEPTH / neighbour · 0.16 / 0.05 | iRESET / neighbour · 0.8 / 0.05 |
| body | iMOVE / support · 0.4 / 0.05 | iRESET / support · 0.95 / 0.05 |
| centre | bDEPTH / label mask · 7.9 / 0.05 | bDEPTH / label mask · 11.2996 / 0.05 |
| column | iMOVE / iSYNC · 15 / 13.68 | — |
| drape | iMOVE / sRATE · 5.55 / 0.1 | iMOVE / sLATE · 27.2674 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bDEPTH + / bDEPTH DEPTH · 0.706 / 0.05 | bDEPTH + / bDEPTH DEPTH · 0.706 / 0.05 |
| legend | iRESET RESET / iRESET · 0.6572 / 0.05 | iMOVE MOVE / iMOVE · 0.6044 / 0.05 |
| motion | sLATE / sRATE · 4.5 / 0.1 | sLATE / sRATE · 13.3 / 0.1 |
| pitch | sLATE / sRATE · 11.2 / 9.7 | sLATE / sRATE · 20 / 9.7 |
| plug | iMOVE / sRATE · 4.7 / 0.1 | iMOVE / iSYNC · 1.55 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sLATE / sRATE · 0.2 / 0.1 | iMOVE / iSYNC · 1.55 / 0.1 |
| screw | oRAMP / M3-2 · 8.5 / 0.05 | iRESET / M3-2 · 9.5 / 0.05 |
| span | sLATE / bDEPTH · 51.6351 / 0 | sLATE / bDEPTH · 61.9178 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 90 / 12 | jack shoulders · 69.3 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Rear area alone needs at least 4 HP with 109.8 mm available height. Compress the Compact x centres in proportion to width, keeping y, legends and hardware sizes fixed. Each rejection applies only to this trial.

| HP | Limiting check | Actual / required mm |
|---:|---|---|
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). sLATE / sRATE fails reach. | sLATE / sRATE · -4.6292 / 0.1 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sLATE / sRATE fails reach. | sLATE / sRATE · -3.0364 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sLATE / sRATE fails reach. | sLATE / sRATE · -1.4437 / 0.1 |
