# Leak Finder · A

**Physical hold · hand and bench tests NOT RUN.**

Put the slower reference on A and faster copy on B. At 1 kHz trim LEVEL, then work PHASE against FINE while listening on NULL. Test the same settings an octave up.

PHASE adds a small lag on B before both gain terms. It can remove a residue Core cannot trim by gain alone. It cannot advance an already late B.

RESID and REF show positive wiper peaks only. Use a recorder or your ears for small errors. The FINE click means zero correction, with about 2% adjustment either way. REF changes MATCH alone.

Keep the reference in A and the test leg in B. Run MATCH and NULL to separate monitor channels. Pull RESID down before changing polarity or plugs. FLIP up (NOR) keeps the adjusted B signal. Down (INV) reverses it before subtraction.

**Risk.** Stray capacitance can use up much of the few microseconds available.

**Curation.** Reserve for small, repeatable skew. Swap the two paths to challenge the assumed delay direction.

## Compare at the same height

Compact saves 3 HP against Play and 2 HP against the 10 HP sketch. Reach straight across the match pair. Play exchanges the side of the polarity lever for a left-hand change.

**Try both.** Centre FINE with both cables fitted. Toggle FLIP while holding LEVEL fixed. Sweep PHASE below the pair. Reject if either dial shifts or the improvement vanishes when the leads are dressed.

### Compact · 8 HP · 40.3 × 128.5 mm

PHASE forms a third point under LEVEL and FINE. Approach from below after setting polarity. Fit the lower row first. Drop upper leads between the lower names.

Pair LEVEL with FLIP, FINE with RESID, FINE with PHASE. Test both ends of travel.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print at 100%](Compact-print.svg)

### Play · 11 HP · 55.48 × 128.5 mm

PHASE drops under LEVEL with its own entry from the bottom. FINE stays to the right for the second hand. Drop the left stack vertically. Read each socket at its right shoulder.

Pair LEVEL with FLIP, FINE with RESID, FINE with PHASE. Test both ends of travel.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print at 100%](Play-print.svg)

[Signal diagram](../../C20/P098-A.md) · [Expanded parts](../../C20/P098-A.csv) · [Signal paths and fader directions](study.json) · [Scale review](../review.md)

## Check the front

Both layouts use each listed part once. Switch states read top to bottom. No control name intersects the modeled straight leads. Check oblique bends separately.

| ID | Ink | States | Role | Part |
| --- | --- | --- | --- | --- |
| kLEVEL | LEVEL | — | Match test B against A | PTV09A-4025F-B104 |
| bFINE | FINE | — | Trim B around a real zero correction at the click | PTV09A-4225F-B103 |
| tFLIP | FLIP | NOR / INV | Keep or invert scaled B | 2MS1T1B1M2QES-5 |
| sRESID | RESID | — | Raise monitored error, trim down before patching | PTL30-10R0-103B2 |
| sREF | REF | — | Scale A independently at MATCH | PTL30-10R0-103B2 |
| iA | A | — | Reference path | HYCW-PJ301CM-146B |
| iB | B | — | Path under test | HYCW-PJ301CM-146B |
| oNULL | NULL | — | Limited monitor of A minus adjusted B | HYCW-PJ301CM-146B |
| oMATCH | MATCH | — | Reference monitor from A via REF | HYCW-PJ301CM-146B |
| kPHASE | PHASE | — | Delay B with a unity all-pass | PTV09A-4025F-B104 |

## Limits in mm

Each entry gives actual / required. Span is space remaining inside 105 mm. Feature reports a checked threshold. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sRESID / neighbour · 0.5 / 0.05 | iA / neighbour · 0.8 / 0.05 |
| body | oMATCH / support · 0.77 / 0.05 | iA / support · 0.95 / 0.05 |
| centre | bFINE / label mask · 7.5464 / 0.05 | bFINE / label mask · 10.9001 / 0.05 |
| column | iA / oNULL · 15 / 13.68 | iA / iB · 19 / 13.68 |
| drape | iB / kPHASE · 6.33667 / 0.1 | iA / tFLIP · 9.70278 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | kPHASE PHASE / iB B · 0.4172 / 0.05 | tFLIP NOR / tFLIP FLIP · 0.71475 / 0.05 |
| legend | tFLIP NOR / tFLIP · 0.11475 / 0.05 | tFLIP NOR / tFLIP · 0.11475 / 0.05 |
| motion | kLEVEL / sRESID · 5.93275 / 0.1 | bFINE / kLEVEL · 6.74167 / 0.1 |
| pitch | sREF / sRESID · 13 / 9.7 | sREF / sRESID · 14 / 9.7 |
| plug | iB / kPHASE · 6.33667 / 0.1 | iA / iB · 9 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | bFINE / kPHASE · 0.361917 / 0.1 | bFINE / kLEVEL · 0.741665 / 0.1 |
| screw | oNULL / M3-2 · 7.44342 / 0.05 | sREF / M3-1 · 7.25 / 0.05 |
| span | bFINE / sRESID · 53.7793 / 0 | bFINE / sRESID · 47.7784 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 28.3019 / 12 | jack shoulders · 57 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear area alone requires at least 4 HP. Each trial reduces horizontal pitch at fixed height without scaling parts, fingers or letters. A failed row rules out that arrangement only.

### Compact

| HP | Failure | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iA / iB fails column. | iA / iB · 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). bFINE / kLEVEL fails reach. | bFINE / kLEVEL · -5.5931 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). bFINE / kLEVEL fails reach. | bFINE / kLEVEL · -3.1117 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). bFINE / kLEVEL fails reach. | bFINE / kLEVEL · -0.5509 / 0.1 |

### Play

| HP | Failure | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). bFINE / kLEVEL fails reach. | bFINE / kLEVEL · -10.6872 / 0.1 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). bFINE / kLEVEL fails reach. | bFINE / kLEVEL · -9.14023 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). bFINE / kLEVEL fails reach. | bFINE / kLEVEL · -7.55624 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). bFINE / kLEVEL fails reach. | bFINE / kLEVEL · -5.89797 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). bFINE / kLEVEL fails reach. | bFINE / kLEVEL · -4.2311 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). bFINE / kLEVEL fails reach. | bFINE / kLEVEL · -2.593 / 0.1 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). bFINE / kLEVEL fails reach. | bFINE / kLEVEL · -0.895457 / 0.1 |
