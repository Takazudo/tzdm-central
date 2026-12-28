# Accumulating Accent · A

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Patch ENV to cutoff and watch LIMIT. Set STEP halfway and LEAK low. Build a bright phrase on TRIG, then send a separate rhythm to SUB to take steps out. Keep rising edges on each input at least 10 ms apart.

A can undo one increment where Core needs decay or a full clear. Overlap cancels only the shared part of two packets.

Red STEP and CAP lamps track settings. LEAK shows the fraction of the stored level sent to the bleed and can go dark at silence. Turning KNEE up widens the soft approach.

**Curation.** Hold back. Opposite ±15% shot errors predict 98.175 mV of residue, above the proposed 80 mV limit. Recheck matching and floor undershoot before shortlisting.

Compact cable clearance and insertion remain unverified. In front view the Ø4 mm leads from TRIG, SUB and CLEAR overlap the Ø10 mm plug outlines at ENV and LIMIT by 0.86 mm. Try the lower row first, then bow the upper leads outward from the face, clear of the boots. Reverse the insertion order and try removing each plug with the others connected. Reject the arrangement if a lead bears on a boot, hides a name or blocks a grip.

## Compare at equal scale

Choose Compact at 7 HP. It saves 6 HP against Play and 7 HP against the earlier 14 HP sketch. One vertical reach links CAP to KNEE while STEP stays at the opposite edge. Play gives the ceiling hand more side room.

**Try both.** Alternate TRIG and SUB while tuning KNEE and lowering CAP. Reject contact with STEP or CLEAR. Then align the inputs and inspect the residue. Clear with both inputs low before playing again.

[Signal path and 9 controls](../../C11/P052-A.md) · [Parts](../../C11/P052-A-bom.md) · [Scale and inspection](../review.md)

### Compact · 7 HP

Move from STEP across LEAK to CAP. Reach straight down the right edge for KNEE. SUB splits TRIG and CLEAR. See the cable hold above.

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Patched](Compact-plugged.svg) · [1:1 print](Compact-print.svg)

Calculated limits in mm. Each entry gives the closest witness and actual / required.

| Screen | Limiting pair · mm |
| --- | --- |
| adjacent | kKNEE / neighbour · 0.26 / 0.05 |
| body | iCLEAR / support · 0.45 / 0.05 |
| column | iCLEAR / oLIMIT · 18 / 13.68 |
| drape | iCLEAR / kKNEE · 11.3536 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | sSTEP STEP / sLEAK LEAK · 5.0668 / 0.05 |
| legend | oENV ENV / oENV · 0.6044 / 0.05 |
| motion | sLEAK / sSTEP · 4.8 / 0.1 |
| pitch | sLEAK / sSTEP · 11.5 / 9.7 |
| plug | iCLEAR / iSUB · 2.28 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | sLEAK / sSTEP · 0.5 / 0.1 |
| screw | sCAP / M3-1 · 7.25 / 0.05 |
| span | sCAP / kKNEE · 54.6418 / 0 |
| strip | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 25.7545 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

### Play · 13 HP

The wider break and lower CAP slot separate the ceiling from the STEP and LEAK pair. Pinch KNEE below CAP. SUB sits on the left below TRIG. CLEAR starts the foot row. Hang TRIG and SUB down the left. Take the foot row straight down.

65.64 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Patched](Play-plugged.svg) · [1:1 print](Play-print.svg)

Calculated limits in mm. Each entry gives the closest witness and actual / required.

| Screen | Limiting pair · mm |
| --- | --- |
| adjacent | kKNEE / neighbour · 0.64 / 0.05 |
| body | iSUB / sSTEP · 1.5 / 0.1 |
| column | iSUB / iTRIG · 24 / 13.68 |
| drape | iSUB / sSTEP · 3.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | sSTEP STEP / sLEAK LEAK · 7.5668 / 0.05 |
| legend | oENV ENV / oENV · 0.6044 / 0.05 |
| motion | sLEAK / sSTEP · 7.3 / 0.1 |
| pitch | sLEAK / sSTEP · 14 / 9.7 |
| plug | iSUB / sSTEP · 2.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | iSUB / sSTEP · 0.5 / 0.1 |
| screw | sCAP / M3-1 · 12.25 / 0.05 |
| span | sCAP / kKNEE · 52.6639 / 0 |
| strip | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 97.49 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

The body area bound starts at 4 HP. These are failed groupings, without scaling the hardware. [Coordinates and wiring witnesses](study.json).

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iCLEAR / iSUB fails column. | iCLEAR / iSUB · 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iCLEAR / iSUB fails column. | iCLEAR / iSUB · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sLEAK / sSTEP fails reach. | sLEAK / sSTEP · -1.1877 / 0.1 |
