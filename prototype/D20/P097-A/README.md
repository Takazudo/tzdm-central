# Pedal Compass · A

**Physical hold · hand and bench tests NOT RUN.**

Feed a delay pedal, park THROW at dry, then flick TAIL to CUT just after a chord. Keep playing. The old repeats should reach MAIN with no new notes sent. Return to RUN and sweep back.

CUT both closes PED and forces the wet return to MAIN. A dry throw on Core alone would hide the repeats.

SEND and BACK light on positive signal peaks. THROW shows the local setting even if another source controls the exchange. An empty MOVE follows THROW. A plugged 0–5 V source averages with it, so unplug MOVE to check both endpoints.

Mark the two pedal levels after matching. Keep the pedal pair together and the two buses separately identifiable. Start BACK low, especially on a hot return. Set HPF before the sweep. PHASE up (NOR) keeps the return polarity. Down (INV) reverses it.

**Risk.** Contact bounce can inject a new click or briefly feed the delay again.

**Curation.** Pick for delay endings. Listen specifically for a switch transient at the tail boundary.

## Compare at the same height

Compact saves 3 HP against Play and 4 HP against the 12 HP sketch. The wider step to THROW marks the playing lane. Play also shifts its stroke down for a sideways approach.

**Try both.** With both leads and buses patched, sweep THROW three times in RUN. Keep a finger at the bottom stop and engage CUT. Reject moved level marks, fresh repeats or a return that follows MOVE in CUT.

### Compact · 8 HP · 40.3 × 128.5 mm

TAIL lives just below THROW, with PHASE across the panel under SEND. Fit the lower row first. Drop upper leads between the lower names.

Pair SEND with BACK, BACK with THROW, TAIL with THROW. Test both ends of travel.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print at 100%](Compact-print.svg)

### Play · 11 HP · 55.48 × 128.5 mm

The lower right corner holds TAIL after the long sweep. The level pair stays up by itself. Drop the left stack vertically. Read each socket at its right shoulder.

Pair SEND with BACK, BACK with THROW, TAIL with THROW. Test both ends of travel.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print at 100%](Play-print.svg)

[Signal diagram](../../C20/P097-A.md) · [Expanded parts](../../C20/P097-A.csv) · [Signal paths and fader directions](study.json) · [Scale review](../review.md)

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
| tTAIL | TAIL | RUN / CUT | Cut pedal excitation and force return to MAIN | 2MS1T1B1M2QES-5 |

## Limits in mm

Each entry gives actual / required. Span is space remaining inside 105 mm. Feature reports a checked threshold. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | iIN / neighbour · 0.3 / 0.05 | iIN / neighbour · 0.8 / 0.05 |
| body | iIN / support · 0.45 / 0.05 | sBACK / support · 0.9 / 0.05 |
| column | iIN / oPED · 15 / 13.68 | iIN / oPED · 18.4 / 13.68 |
| drape | iRET / kHPF · 17.0713 / 0.1 | iIN / sSEND · 8.7 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tPHASE NOR / tPHASE PHASE · 0.67075 / 0.05 | tPHASE NOR / tPHASE PHASE · 0.67075 / 0.05 |
| legend | tPHASE NOR / tPHASE · 0.11475 / 0.05 | tPHASE NOR / tPHASE · 0.11475 / 0.05 |
| motion | sBACK / sSEND · 5.3 / 0.1 | sBACK / sSEND · 5.3 / 0.1 |
| pitch | sBACK / sSEND · 12 / 9.7 | sBACK / sSEND · 12 / 9.7 |
| plug | iIN / iRET · 1.7 / 0.1 | oPED / sSEND · 7.85 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kHPF / tPHASE · 0.5 / 0.1 | sBACK / sSEND · 1 / 0.1 |
| screw | sTHROW / M3-1 · 6.25 / 0.05 | oCUE / M3-2 · 7.5 / 0.05 |
| span | tTAIL / sTHROW · 50.55 / 0 | sBACK / sTHROW · 37.8044 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 33.1837 / 12 | jack shoulders · 92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear area alone requires at least 5 HP. Each trial reduces horizontal pitch at fixed height without scaling parts, fingers or letters. A failed row rules out that arrangement only.

### Compact

| HP | Failure | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iIN / iRET fails column. | iIN / iRET · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iIN / iRET fails column. | iIN / iRET · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kHPF / tPHASE fails reach. | kHPF / tPHASE · -1.2856 / 0.1 |

### Play

| HP | Failure | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sBACK / sSEND fails reach. | sBACK / sSEND · -5.5927 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sBACK / sSEND fails reach. | sBACK / sSEND · -4.5112 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iMOVE MOVE / kHPF fails legend. | iMOVE MOVE / kHPF · -3.68865 / 0.05 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). iMOVE MOVE / kHPF fails legend. | iMOVE MOVE / kHPF · -2.64898 / 0.05 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sBACK / sSEND fails reach. | sBACK / sSEND · -1.1976 / 0.1 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). sBACK / sSEND fails reach. | sBACK / sSEND · -0.0771 / 0.1 |
