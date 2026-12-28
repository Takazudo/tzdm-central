# Contact Split · Core

**Physical hold · hand and bench tests NOT RUN.**

Put a contact pickup on a desk. Route HIT through a short delay, RUB through a low filter and GATE to an envelope. Alternate a tap with a dragged coin. Hold GAIN low while trying PAD, set SPLIT for a woody scrape, then trade KNOCK against SCRAPE.

Pull KNOCK down on the next tap. The envelope should still fire. This gives a percussion cue independent of the audible impact without A’s recording path.

Watch GAIN for pickup activity, then compare KNOCK and SCRAPE. The red lamps follow positive wiper peaks. Darkness during a negative swing cannot rule out sound. GUARD sets a threshold on the high band before KNOCK.

Bring PIEZO in with slack below the panel. Start at low GAIN. A harder strike may overload the pickup follower even with PAD engaged.

**Risk.** A small pickup and long cable can thin the scrape before the split.

**Curation.** Start here for a tabletop duet. Check low-frequency loss on two pickup capacitances before choosing a cable.

## Compare at the same height

Compact saves 3 HP against Play and 4 HP against the 12 HP sketch. Keep the two band strokes together. Play gives the input hand a separate starting height.

**Try both.** Fit PIEZO and all three outputs. Hold GAIN near its foot and change PAD, then ride SCRAPE alone. Reject if the lead blocks PAD, KNOCK moves or a single knock produces two gates.

### Compact · 8 HP · 40.3 × 128.5 mm

PAD sits under GAIN. The two lower sockets read HIT then RUB, following the order of the playing pair. Fit the lower row first. Drop upper leads between the lower names.

Pair GAIN with PAD, KNOCK with SCRAPE. Test both ends of travel.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print at 100%](Compact-print.svg)

### Play · 11 HP · 55.48 × 128.5 mm

GAIN starts lower than the adjoining pair. Follow it down to PAD while the pickup cable falls outside the hand. Drop the left stack vertically. Read each socket at its right shoulder.

Pair GAIN with PAD, KNOCK with SCRAPE. Test both ends of travel.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print at 100%](Play-print.svg)

[Signal diagram](../../C20/P096-Core.md) · [Expanded parts](../../C20/P096-Core.csv) · [Signal paths and fader directions](study.json) · [Scale review](../review.md)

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

## Limits in mm

Each entry gives actual / required. Span is space remaining inside 105 mm. Feature reports a checked threshold. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | kGUARD / neighbour · 0.3 / 0.05 | iPIEZO / neighbour · 0.8 / 0.05 |
| body | oHIT / support · 0.77 / 0.05 | iPIEZO / support · 0.95 / 0.05 |
| column | iPIEZO / oHIT · 15 / 13.68 | iPIEZO / oHIT · 19 / 13.68 |
| drape | kSPLIT / oGATE · 10.5407 / 0.1 | iPIEZO / sGAIN · 8.7 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tPAD DIR / tPAD PAD · 0.7725 / 0.05 | tPAD DIR / tPAD PAD · 0.7725 / 0.05 |
| legend | tPAD PAD / tPAD · 0.1499 / 0.05 | tPAD PAD / tPAD · 0.1499 / 0.05 |
| motion | kGUARD / sSCRAPE · 5.53498 / 0.1 | sKNOCK / sSCRAPE · 6.3 / 0.1 |
| pitch | sGAIN / sKNOCK · 13 / 9.7 | sKNOCK / sSCRAPE · 13 / 9.7 |
| plug | iPIEZO / oHIT · 6.55295 / 0.1 | iPIEZO / sGAIN · 7.85 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kGUARD / sSCRAPE · 0.384976 / 0.1 | sKNOCK / sSCRAPE · 2 / 0.1 |
| screw | sSCRAPE / M3-1 · 7.25 / 0.05 | sSCRAPE / M3-1 · 7.25 / 0.05 |
| span | sGAIN / tPAD · 55.55 / 0 | sGAIN / tPAD · 51.55 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 28.3019 / 12 | jack shoulders · 57 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear area alone requires at least 5 HP. Each trial reduces horizontal pitch at fixed height without scaling parts, fingers or letters. A failed row rules out that arrangement only.

### Compact

| HP | Failure | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). kGUARD / kSPLIT fails reach. | kGUARD / kSPLIT · -3.18691 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). kGUARD / kSPLIT fails reach. | kGUARD / kSPLIT · -2.10617 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kGUARD / kSPLIT fails reach. | kGUARD / kSPLIT · -0.877162 / 0.1 |

### Play

| HP | Failure | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sKNOCK / sSCRAPE fails reach. | sKNOCK / sSCRAPE · -5.1421 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sKNOCK / sSCRAPE fails reach. | sKNOCK / sSCRAPE · -3.9705 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sKNOCK / sSCRAPE fails reach. | sKNOCK / sSCRAPE · -2.7613 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sSCRAPE SCRAPE / sKNOCK KNOCK fails label. | sSCRAPE SCRAPE / sKNOCK KNOCK · -1.8168 / 0.05 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). tPAD PAD / oRUB RUB fails label. | tPAD PAD / oRUB RUB · -0.64 / 0.05 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). iPIEZO PIEZO / sGAIN fails legend. | iPIEZO PIEZO / sGAIN · 0 / 0.05 |
