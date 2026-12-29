# Elastic Offbeat · Core

**Proposal on physical hold. All hand and bench tests unrun.**

Send DOWN to a kick and UP to a rim. Set RATE to two beats a second. Leave MOVE empty and step LATE from a quarter through halfway to three quarters. Listen for one rim about 125, 250 then 375 ms after the next kick. Push almost to the next kick, then bring DEPTH to its click before adding MOVE.

Read the red faders as settings. They dim near the foot. Listen to the drums for the actual offset after modulation and limiting.

**Curation.** Choose Core to rehearse a repeatable two-hit feel before introducing A’s alternation. A late edit can miss the sampling window. Listen through the next cycle before correcting.

## Compare the same patch

Prefer Compact at 7 HP. Compact saves 7 HP against Play and 3 HP against the 10 HP sketch.

**Try on both fronts.** Ride LATE and turn DEPTH with another finger. Check both extremes with RAMP and PAIR patched too. Reject a brushed RATE or a calibrated DOWN interval that shifts by 1 ms or more.

### Compact · 7 HP

Slide down the right lane from LATE to DEPTH. The high left RATE stop keeps the short return stroke away from tempo.

Dress the left stack straight down, top to foot in this order — RESET, MOVE, DOWN, UP, PAIR, RAMP.

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 14 HP

Approach DEPTH from the right while holding LATE halfway. The lower sockets free the space between the hands for a long sweep.

Take the lower leads straight out below the sweep. Read left to right — RESET, MOVE, DOWN, UP, PAIR, RAMP.

70.8 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Flow and operating limits](../../C03/P011-Core.md) · [Parts](../../C03/P011-Core.csv) · [Paths, fingers and track ends](study.json) · [Review](../review.md)

Both views keep all 9 front parts. Each path includes the relevant circuit blocks. The print uses these circuit names without aliases. Read switch positions from top to bottom.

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

## Tightest clearances

Actual / required mm. Span gives room left inside a 105 mm reach. Feature gives the thin-print screen threshold. [Model, tolerances and limits](../../panel-tools/README.md).

| Screen | Compact | Play |
|---|---|---|
| adjacent | bDEPTH / neighbour · 0.16 / 0.05 | iRESET / neighbour · 0.8 / 0.05 |
| body | iMOVE / support · 0.4 / 0.05 | iRESET / support · 0.95 / 0.05 |
| centre | bDEPTH / label mask · 7.9 / 0.05 | bDEPTH / label mask · 11.2996 / 0.05 |
| column | iMOVE / iRESET · 18 / 13.68 | — |
| drape | iMOVE / sRATE · 5.55 / 0.1 | oDOWN / sLATE · 27.2539 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bDEPTH + / bDEPTH DEPTH · 0.706 / 0.05 | bDEPTH + / bDEPTH DEPTH · 0.706 / 0.05 |
| legend | iRESET RESET / iRESET · 0.6572 / 0.05 | iMOVE MOVE / iMOVE · 0.6044 / 0.05 |
| motion | sLATE / sRATE · 4.5 / 0.1 | sLATE / sRATE · 13.3 / 0.1 |
| pitch | sLATE / sRATE · 11.2 / 9.7 | sLATE / sRATE · 20 / 9.7 |
| plug | iMOVE / sRATE · 4.7 / 0.1 | iMOVE / iRESET · 1.84 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sLATE / sRATE · 0.2 / 0.1 | iMOVE / iRESET · 1.84 / 0.1 |
| screw | oRAMP / M3-2 · 8.5 / 0.05 | iRESET / M3-2 · 9.5 / 0.05 |
| span | sLATE / bDEPTH · 51.6351 / 0 | sLATE / bDEPTH · 71.0574 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 90 / 12 | jack shoulders · 59.2 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Rear area alone needs at least 4 HP with 109.8 mm available height. Compress the Compact x centres in proportion to width, keeping y, legends and hardware sizes fixed. Each rejection applies only to this trial.

| HP | Limiting check | Actual / required mm |
|---:|---|---|
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). sLATE / sRATE fails reach. | sLATE / sRATE · -4.6292 / 0.1 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sLATE / sRATE fails reach. | sLATE / sRATE · -3.0364 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sLATE / sRATE fails reach. | sLATE / sRATE · -1.4437 / 0.1 |
