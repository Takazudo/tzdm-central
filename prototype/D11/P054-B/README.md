# Breathing Sustain · B

**Proposal on physical hold. Hand and hardware tests NOT RUN.**

Patch ENV to cutoff, LOW to a gate monitor and BEND to slow CV with AMT near zero. Select WAIT, hold GATE, and send a fresh LIFT after LOW goes high. Listen for the filter to reopen on cue.

B gives a second hand control of the low pause. AUTO recovers freely like Core.

Red DIP light follows the amount subtracted from REST and goes dark at REST zero. The other four lamps show settings. FALL lengthens the descent. Positive BEND with positive AMT stretches the slews.

**Curation.** Keep for cued phrases if held and late edges cannot bypass the pause.

## Compare at equal scale

Choose Compact at 12 HP. It saves 8 HP against Play and 2 HP against the earlier 14 HP sketch. The centre two stay close enough for opposite sweeps in one hand. Play offers a clearer visual break before REST.

**Try both.** Sweep DIP against RETURN with REST marked. Keep LIFT high before LOW and reject an early escape or a touched REST. Release the key while waiting and confirm TAIL wins over the cue.

[Signal path and 13 controls](../../C11/P054-B.md) · [Parts](../../C11/P054-B-bom.md) · [Scale and inspection](../review.md)

### Compact · 12 HP

Follow the five phases across one line. The wider spaces on both sides of RETURN frame the recovery. FALL is under DIP and AMT under REST. LIFT sits between GATE and BEND under WAIT. Let GATE / LIFT / BEND drop between or outside the red nuts. Keep all leads below the dials.

60.6 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Patched](Compact-plugged.svg) · [1:1 print](Compact-print.svg)

Calculated limits in mm. Each entry gives the closest witness and actual / required.

| Screen | Limiting pair · mm |
| --- | --- |
| adjacent | iBEND / neighbour · 0.3 / 0.05 |
| body | iBEND / support · 0.45 / 0.05 |
| centre | bAMT / label mask · 4.9 / 0.05 |
| drape | iLIFT / tWAIT · 12.3024 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | tWAIT AUTO / tWAIT WAIT · 0.6179 / 0.05 |
| legend | tWAIT AUTO / tWAIT · 0.12465 / 0.05 |
| motion | sDIP / sRISE · 4.7 / 0.1 |
| pitch | sDIP / sRISE · 11.4 / 9.7 |
| plug | iBEND / oLOW · 11.9146 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | sDIP / sRISE · 0.4 / 0.1 |
| screw | sTAIL / M3-1 · 7.25 / 0.05 |
| span | sDIP / sRETURN · 71.923 / 0 |
| strip | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 50 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

### Play · 20 HP

DIP and RETURN hang below the other three. Pinch across the central gap while keeping REST high on the right. Reach out to FALL and AMT at the wings. LIFT occupies the second side socket. BEND returns to the bottom beside ENV. Hang GATE and LIFT down the left. Take the foot row straight down.

101.3 × 128.5 mm · https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Patched](Play-plugged.svg) · [1:1 print](Play-print.svg)

Calculated limits in mm. Each entry gives the closest witness and actual / required.

| Screen | Limiting pair · mm |
| --- | --- |
| adjacent | sTAIL / neighbour · 0.8 / 0.05 |
| body | sTAIL / support · 1.45 / 0.05 |
| centre | bAMT / label mask · 11.2996 / 0.05 |
| column | iGATE / iLIFT · 24 / 13.68 |
| drape | iLIFT / sRISE · 4.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 |
| label | tWAIT AUTO / tWAIT WAIT · 0.6179 / 0.05 |
| legend | tWAIT AUTO / tWAIT · 0.12465 / 0.05 |
| motion | sREST / sTAIL · 8.3 / 0.1 |
| pitch | sREST / sTAIL · 15 / 9.7 |
| plug | iLIFT / sRISE · 3.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 |
| reach | iLIFT / sRISE · 1.5 / 0.1 |
| screw | sTAIL / M3-1 · 7.25 / 0.05 |
| span | sDIP / sRETURN · 67.9696 / 0 |
| strip | M3 / rail · 2.525 / 0 |
| support | jack shoulders · 120.097 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

The body area bound starts at 6 HP. These are failed groupings, without scaling the hardware. [Coordinates and wiring witnesses](study.json).

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). bAMT / tWAIT fails reach. | bAMT / tWAIT · -6.5693 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kFALL / tWAIT fails reach. | kFALL / tWAIT · -5.3773 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). bAMT / tWAIT fails reach. | bAMT / tWAIT · -4.1898 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kFALL / tWAIT fails reach. | kFALL / tWAIT · -3.0301 / 0.1 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). bAMT / tWAIT fails reach. | bAMT / tWAIT · -1.8333 / 0.1 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kFALL / tWAIT fails reach. | kFALL / tWAIT · -0.6829 / 0.1 |
