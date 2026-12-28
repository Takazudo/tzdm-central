# Afterimage Reverb · P095-Core

**Proposal on physical hold. Hand, print and signal tests remain open.**

Feed two closely spaced notes to IN. Put a bass-heavy rhythm into KEY. Raise DUCK and turn KEYHP until low hits stop pulling down the early reflections. Compare ENV and both stereo returns while the first tail hangs on.

The key selects which attacks clear space. It leaves the previous late wash available even on a strong second strike.

Set SIZE and MIX first. With KEY empty, IN feeds the detector. A plug in KEY changes only the detector source. Watch ENV on a scope while trimming KEYHP and compare the attacks in LEFT and RIGHT.

EARLY, LATE and DUCK light with manual travel. ENV follows the filtered key before DUCK. A strong envelope can coexist with an unchanged tail.

**Curation.** Try first for busy arrangements. Verify early and late responses separately on a double strike.

## Compare both fronts

Choose Compact at 9 HP. It saves 5 HP against Play and 1 HP against the 10 HP sketch. DUCK and KEYHP approach from the same side, opposite LATE. Play places the detector pair directly in line.

**Reject either front if this fails.** Patch KEY, LEFT and RIGHT. Mark LATE and SIZE. Raise DUCK and trim KEYHP together. Reject a wandering mark, a hidden detector dial or a late tail that pumps with ENV.

### Compact · 9 HP · 45.32 × 128.5 mm

Move from LATE through EARLY to DUCK. SIZE sits under the late side. KEYHP is lower and to the right so the detector hand can approach from the edge. Patch left, top to bottom in this order. IN → KEY → LEFT → RIGHT → ENV. Drop leads straight down.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[White print](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 14 HP · 70.8 × 128.5 mm

Place EARLY and LATE side by side, with SIZE below LATE. A separate right column couples DUCK to KEYHP. The bottom rail gets both stereo leads out of that pinch. Patch bottom, left to right in this order. IN → KEY → LEFT → RIGHT → ENV. Drop leads straight down.

architecture/dimensions.mdx · project panel table

[White print](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Cross-check

Both fronts retain all 11 C19 roles and legends. EARLY, LATE, DUCK, SIZE, KEYHP, MIX, IN, KEY, LEFT, RIGHT, ENV.

[Signal flow](../../C19/P095-Core.md) · [Instances](../../C19/P095-Core.csv) · [Contour paths, grips and track ends](study.json) · [Review](../review.md)

## Margins in mm

Each cell shows the limiting pair and actual / required allowance. Span reports unused reach inside 105 mm. Feature is the checked threshold. A dash means the screen does not apply. See the [model and limits](../../panel-tools/README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sDUCK / neighbour · 0.07 / 0.05 | iIN / neighbour · 0.9 / 0.05 |
| body | iIN / support · 0.6 / 0.05 | iIN / support · 1.05 / 0.05 |
| column | iIN / iKEY · 22.5 / 13.68 | — |
| drape | iIN / sLATE · 4 / 0.1 | kSIZE / oLEFT · 17.3436 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | oRIGHT RIGHT / kSIZE SIZE · 2.9412 / 0.05 | oRIGHT RIGHT / oLEFT LEFT · 7.6472 / 0.05 |
| legend | iIN IN / iIN · 0.626 / 0.05 | oENV ENV / oENV · 0.6044 / 0.05 |
| motion | sDUCK / sEARLY · 4.7 / 0.1 | kMIX / kSIZE · 8 / 0.1 |
| pitch | sDUCK / sEARLY · 11.4 / 9.7 | sEARLY / sLATE · 20 / 9.7 |
| plug | iKEY / sLATE · 3.15 / 0.1 | iIN / iKEY · 4.75 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sDUCK / sEARLY · 0.4 / 0.1 | kMIX / kSIZE · 2 / 0.1 |
| screw | oENV / M3-2 · 8.5 / 0.05 | iIN / M3-2 · 8.5 / 0.05 |
| span | sDUCK / kKEYHP · 43.6228 / 0 | sDUCK / kKEYHP · 50.75 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 90 / 12 | jack shoulders · 59 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear area alone excludes widths below 5 HP. A left plug beside three live fingers needs 43.4 mm including edge and registration reserves. Three 18 mm dial grips cannot share a row here. MIX steps below the room and detector pair.
Each trial keeps full-size controls and y positions while compressing x coordinates. A failure rejects only that arrangement.

| HP | Screen | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). oENV ENV / kMIX fails legend. | oENV ENV / kMIX · -5.24307 / 0.05 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). oENV ENV / kMIX fails legend. | oENV ENV / kMIX · -3.59274 / 0.05 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sDUCK / sEARLY fails reach. | sDUCK / sEARLY · -2.1557 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sEARLY / sLATE fails reach. | sEARLY / sLATE · -0.8628 / 0.1 |

### Play at reduced pitch

Same compression and width sources as Compact. The wider drawing keeps the reach and cable separation described above. A clear screen here still needs full print review. None beats the selected width.

| HP | Width in mm | First limiting test or screen result |
| --- | --- | --- |
| 5 | 25.0 | column · iIN / iKEY · 0 / 13.68 |
| 6 | 30.0 | column · iIN / iKEY · 0 / 13.68 |
| 7 | 35.16 | column · iIN / iKEY · 0 / 13.68 |
| 8 | 40.3 | column · iIN / iKEY · 0 / 13.68 |
| 9 | 45.32 | column · iIN / iKEY · 0 / 13.68 |
| 10 | 50.5 | reach · kMIX / kSIZE · -3.7344 / 0.1 |
| 11 | 55.48 | reach · kMIX / kSIZE · -2.3277 / 0.1 |
| 12 | 60.6 | reach · kMIX / kSIZE · -0.8814 / 0.1 |
| 13 | 65.64 | Clear at this screen only |
