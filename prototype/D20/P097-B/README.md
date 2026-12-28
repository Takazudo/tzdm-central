# Pedal Compass · B

**Physical hold · hand and bench tests NOT RUN.**

Play a bass line at IN and a counterline at CLEAN. Raise THROW until MAIN carries the pedal and CUE carries the counterline. Unplug CLEAN to compare against the original bass without changing MAIN.

CLEAN replaces just the comparison branch. Changing Core’s input would also change the pedal drive.

SEND and BACK light on positive signal peaks. THROW shows the local setting even if another source controls the exchange. An empty MOVE follows THROW. A plugged 0–5 V source averages with it, so unplug MOVE to check both endpoints.

Mark the two pedal levels after matching. Keep the pedal pair together and the two buses separately identifiable. Start BACK low, especially on a hot return. Set HPF before the sweep. PHASE up (NOR) keeps the return polarity. Down (INV) reverses it.

**Risk.** A partially seated plug can break the dry normal and silence the comparison.

**Curation.** Keep for alternate takes or a cue mix. Check the normal with a silent plug as well as an open jack.

## Compare at the same height

Compact saves 3 HP against Play and 5 HP against the 14 HP sketch. The wider step to THROW marks the playing lane. Play also shifts its stroke down for a sideways approach.

**Try both.** Fit the pedal and bus plugs and insert CLEAN between passes. Sweep THROW quickly three times. Reject any change to SEND or BACK marks or a counterline heard on MAIN or PED.

### Compact · 9 HP · 45.32 × 128.5 mm

The black CLEAN nut separates PED from MAIN and CUE below the levels. Route that lead first. Fit the lower row first. Drop upper leads between the lower names.

Pair SEND with BACK, BACK with THROW. Test both ends of travel.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print at 100%](Compact-print.svg)

### Play · 12 HP · 60.6 × 128.5 mm

CLEAN sits directly above MAIN and CUE. PHASE sits under HPF, clear of MAIN. Reach from the left to replace it while the right hand rides THROW. Drop the left stack vertically. Read each socket at its right shoulder.

Pair SEND with BACK, BACK with THROW. Test both ends of travel.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print at 100%](Play-print.svg)

[Signal diagram](../../C20/P097-B.md) · [Expanded parts](../../C20/P097-B.csv) · [Signal paths and fader directions](study.json) · [Scale review](../review.md)

## Check the front

Both layouts use each listed part once. Switch states read top to bottom. No control name intersects the modeled straight leads. Check oblique bends separately.

| ID | Ink | States | Role | Part |
| --- | --- | --- | --- | --- |
| iIN | IN | — | Dry source and pedal feed | HYCW-PJ301CM-146B |
| iRET | RET | — | AC-couple pedal output | HYCW-PJ301CM-146B |
| iMOVE | MOVE | — | Average external position with THROW | HYCW-PJ301CM-146B |
| oPED | PED | — | AC send to high impedance pedal | HYCW-PJ301CM-146B |
| oMAIN | MAIN | — | Dry to return bus | HYCW-PJ301CM-146B |
| oCUE | CUE | — | Return to comparison bus | HYCW-PJ301CM-146B |
| sSEND | SEND | — | Raise pedal excitation | PTL30-10R0-103B2 |
| sBACK | BACK | — | Bring filtered return to rack level | PTL30-10R0-103B2 |
| sTHROW | THROW | — | Move MAIN toward wet and CUE toward comparison | PTL30-10R0-103B2 |
| kHPF | HPF | — | Raise return bass cutoff | PTV09A-4025F-B104 |
| tPHASE | PHASE | NOR / INV | Keep or invert return | 2MS1T1B1M2QES-5 |
| iCLEAN | CLEAN | — | Replace only the comparison branch of CUE | HYCW-PJ301CM-146B |

## Limits in mm

Each entry gives actual / required. Span is space remaining inside 105 mm. Feature reports a checked threshold. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | oPED / neighbour · 0.2 / 0.05 | iCLEAN / neighbour · 0.8 / 0.05 |
| body | oPED / support · 0.35 / 0.05 | sBACK / support · 0.9 / 0.05 |
| column | iCLEAN / iIN · 15 / 13.68 | iCLEAN / iMOVE · 15.33 / 13.68 |
| drape | iRET / kHPF · 17.4255 / 0.1 | iIN / sSEND · 8.7 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tPHASE NOR / tPHASE PHASE · 0.67075 / 0.05 | tPHASE NOR / tPHASE PHASE · 0.67075 / 0.05 |
| legend | tPHASE NOR / tPHASE · 0.11475 / 0.05 | tPHASE NOR / tPHASE · 0.11475 / 0.05 |
| motion | sBACK / sSEND · 5.3 / 0.1 | sBACK / sSEND · 5.3 / 0.1 |
| pitch | sBACK / sSEND · 12 / 9.7 | sBACK / sSEND · 12 / 9.7 |
| plug | oCUE / oMAIN · 0.3 / 0.1 | iCLEAN / iMOVE · 5.33 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | oCUE / oMAIN · 0.3 / 0.1 | sBACK / sSEND · 1 / 0.1 |
| screw | sTHROW / M3-1 · 6.34034 / 0.05 | oCUE / M3-2 · 7.5 / 0.05 |
| span | sBACK / sTHROW · 70.558 / 0 | sBACK / sTHROW · 37.8044 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 34.9 / 12 | jack shoulders · 92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear area alone requires at least 5 HP. Each trial reduces horizontal pitch at fixed height without scaling parts, fingers or letters. A failed row rules out that arrangement only.

### Compact

| HP | Failure | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iCLEAN / oMAIN fails column. | iCLEAN / oMAIN · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iCLEAN / oMAIN fails column. | iCLEAN / oMAIN · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLEAN / oPED fails column. | iCLEAN / oPED · 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). oCUE / oMAIN fails column. | oCUE / oMAIN · 0 / 13.68 |

### Play

| HP | Failure | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sBACK / sSEND fails reach. | sBACK / sSEND · -6.0495 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sBACK / sSEND fails reach. | sBACK / sSEND · -5.0594 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sBACK / sSEND fails reach. | sBACK / sSEND · -4.0377 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sBACK / sSEND fails reach. | sBACK / sSEND · -3.0198 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sBACK / sSEND fails reach. | sBACK / sSEND · -2.0257 / 0.1 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). sBACK / sSEND fails reach. | sBACK / sSEND · -1 / 0.1 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sBACK / sSEND fails reach. | sBACK / sSEND · -0.0139 / 0.1 |
