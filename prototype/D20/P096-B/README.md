# Contact Split · B

**Physical hold · hand and bench tests NOT RUN.**

Key MUTE high from a loudspeaker cue. Patch GATE to a struck voice and blend HIT and RUB into a separate return. Tap during the cue, release the key, then tap again. Only the fresh tap should start the voice.

Blanking acts on the trigger alone. Lowering Core’s GAIN would also erase the friction sound.

Watch GAIN for pickup activity, then compare KNOCK and SCRAPE. The red lamps follow positive wiper peaks. Darkness during a negative swing cannot rule out sound. GUARD sets a threshold on the high band before KNOCK.

Bring PIEZO in with slack below the panel. Start at low GAIN. A harder strike may overload the pickup follower even with PAD engaged.

**Risk.** A key arriving mid-pulse can shorten the pulse. Releasing it must never restore an old tail.

**Curation.** Use for a keyed stage monitor after checking the coincidence interval. Control acoustic feedback separately.

## Compare at the same height

Compact saves 3 HP against Play and 6 HP against the 14 HP sketch. Keep the two band strokes together. Play gives the input hand a separate starting height.

**Try both.** Fit MUTE with PIEZO and all outputs. Hold GAIN down to change PAD and ride SCRAPE during the key. Reject accidental lever contact, interrupted RUB or a gate on release.

### Compact · 8 HP · 40.3 × 128.5 mm

MUTE leads the lower row to the left of HIT and RUB, away from the SCRAPE hand. Fit the lower row first. Drop upper leads between the lower names.

Pair GAIN with PAD, KNOCK with SCRAPE. Test both ends of travel.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print at 100%](Compact-print.svg)

### Play · 11 HP · 55.48 × 128.5 mm

PIEZO and its key form the upper black pair. Trace GATE at the foot without crossing the band faders. Drop the left stack vertically. Read each socket at its right shoulder.

Pair GAIN with PAD, KNOCK with SCRAPE. Test both ends of travel.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print at 100%](Play-print.svg)

[Signal diagram](../../C20/P096-B.md) · [Expanded parts](../../C20/P096-B.csv) · [Signal paths and fader directions](study.json) · [Scale review](../review.md)

## Check the front

Both layouts use each listed part once. Switch states read top to bottom. No control name intersects the modeled straight leads. Check oblique bends separately.

| ID | Ink | States | Role | Part |
| --- | --- | --- | --- | --- |
| sGAIN | GAIN | — | Raise pickup drive before both filters | PTL30-10R0-103B2 |
| sKNOCK | KNOCK | — | Fade high band into HIT without changing the detector | PTL30-10R0-103B2 |
| sSCRAPE | SCRAPE | — | Fade low band into RUB | PTL30-10R0-103B2 |
| kSPLIT | SPLIT | — | Raise crossover clockwise | PTV09A-4025F-B104 |
| kGUARD | GUARD | — | Reject lighter positive hits | PTV09A-4025F-B104 |
| tPAD | PAD | DIR / PAD | Select direct pickup or attenuate before GAIN | 2MS1T1B1M2QES-5 |
| iPIEZO | PIEZO | — | Passive contact pickup | HYCW-PJ301CM-146B |
| oHIT | HIT | — | High band after KNOCK | HYCW-PJ301CM-146B |
| oRUB | RUB | — | Low band after SCRAPE | HYCW-PJ301CM-146B |
| oGATE | GATE | — | One positive pulse per accepted hit | HYCW-PJ301CM-146B |
| iMUTE | MUTE | — | Blank GATE high, leave both audio bands live | HYCW-PJ301CM-146B |

## Limits in mm

Each entry gives actual / required. Span is space remaining inside 105 mm. Feature reports a checked threshold. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kGUARD / neighbour · 0.3 / 0.05 | iMUTE / neighbour · 0.8 / 0.05 |
| body | iMUTE / support · 0.77 / 0.05 | iMUTE / support · 0.95 / 0.05 |
| column | iMUTE / iPIEZO · 15 / 13.68 | iMUTE / iPIEZO · 19 / 13.68 |
| drape | iPIEZO / kSPLIT · 9.39608 / 0.1 | iMUTE / sGAIN · 8.7 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tPAD DIR / tPAD PAD · 0.7725 / 0.05 | sGAIN GAIN / oHIT HIT · 0.6928 / 0.05 |
| legend | tPAD PAD / tPAD · 0.1499 / 0.05 | tPAD PAD / tPAD · 0.1499 / 0.05 |
| motion | kGUARD / sSCRAPE · 5.53498 / 0.1 | sKNOCK / sSCRAPE · 6.3 / 0.1 |
| pitch | sGAIN / sKNOCK · 13 / 9.7 | sKNOCK / sSCRAPE · 13 / 9.7 |
| plug | iPIEZO / oGATE · 4.3 / 0.1 | iMUTE / sGAIN · 7.85 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kGUARD / sSCRAPE · 0.384976 / 0.1 | sKNOCK / sSCRAPE · 2 / 0.1 |
| screw | iMUTE / M3-2 · 6.5 / 0.05 | sSCRAPE / M3-1 · 7.25 / 0.05 |
| span | sGAIN / tPAD · 55.55 / 0 | sGAIN / tPAD · 51.55 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 28.7 / 12 | jack shoulders · 76 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear area alone requires at least 5 HP. Each trial reduces horizontal pitch at fixed height without scaling parts, fingers or letters. A failed row rules out that arrangement only.

### Compact

| HP | Failure | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iMUTE / oHIT fails column. | iMUTE / oHIT · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). kGUARD / kSPLIT fails reach. | kGUARD / kSPLIT · -2.10617 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kGUARD / kSPLIT fails reach. | kGUARD / kSPLIT · -0.877162 / 0.1 |

### Play

| HP | Failure | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sKNOCK / sSCRAPE fails reach. | sKNOCK / sSCRAPE · -5.1421 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). oGATE GATE / kSPLIT fails legend. | oGATE GATE / kSPLIT · -4.8928 / 0.05 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). oGATE GATE / kSPLIT fails legend. | oGATE GATE / kSPLIT · -4.62985 / 0.05 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). oGATE GATE / kSPLIT fails legend. | oGATE GATE / kSPLIT · -2.92952 / 0.05 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). oGATE GATE / kSPLIT fails legend. | oGATE GATE / kSPLIT · -1.00329 / 0.05 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). iPIEZO PIEZO / sGAIN fails legend. | iPIEZO PIEZO / sGAIN · 0 / 0.05 |
