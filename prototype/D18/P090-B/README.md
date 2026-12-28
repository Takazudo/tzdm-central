# Cycle Evidence · B

**Proposed. Physical hold. Hand and bench tests NOT RUN.**

Patch an uneven square wave to IN. Compare CLEAN against a reference pulse. Silence IN, wait for ACTIVE low and switch FALL from RISE to FALL. Restore the wave and listen for the kick to move to the other edge. Monitor EXTRA for close echoes.

Core reads rising events only. This choice shifts phase on a lopsided waveform without changing the timeout.

BLANK lights with the manual setting. HYST responds to the positive feedback tap. Read level qualification on ACTIVE. An accepted crossing starts blanking and an extra crossing leaves its expiry alone. Keep clear of the proposed ±30 µs decision aperture. There is no pitch guarantee.

**Curation.** Keep if phase selection matters. Never depend on a quiet transition while a live crossing is present.

## Compare the fronts

Compact at 8 HP saves 2 HP against the 10 HP sketch and saves 7 HP against Play. The switch sits in a wider channel between the slots. Start on the left edge to shorten BLANK without crossing the lever. Play gives the timing hand more room.

**Try both.** With all returns plugged, verify both state words at rest. Set the lever in silence, hold HYST halfway and lower BLANK fully. Reject lever contact or a pulse caused by changing direction while inactive.

### Compact · 8 HP · 40.3 × 128.5 mm

architecture/dimensions.mdx · project panel table

Read left to right below the moving bank. IN → CLEAN → EXTRA → ACTIVE. Let leads hang down so no return climbs over a cap.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 15 HP · 75.8 × 128.5 mm

Select direction low under FLOOR, then move to the far right edge for timing. All three output leads stay on the opposite side.

Read down the left edge from IN → CLEAN → EXTRA → ACTIVE. Fit the lowest plug first. Bring upper cords forward of the plugs, then down the left seam.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Diagram and 9 front roles](../../C18/P090-B.md) · [163 proposed parts](../../C18/P090-B.csv) · [Contour paths and grip pairs](study.json) · [Review](../review.md)

Each socket and moving control keeps its circuit legend. Both drawings use the same signal paths. The vertical cord model leaves all names exposed. Check diagonal leads on a mock-up.

## Clearance ledger

Actual / required in mm. The span entry is unused reach within 105 mm. Feature reports the tested print threshold. See the [screen definitions](../../panel-tools/README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | iIN / neighbour · 0.45 / 0.05 | iIN / neighbour · 2 / 0.05 |
| body | iIN / oCLEAN · 0.3 / 0.1 | iIN / support · 2.15 / 0.05 |
| column | — | oCLEAN / oEXTRA · 28.66 / 13.68 |
| drape | iIN / sBLANK · 18.2559 / 0.1 | iIN / kFLOOR · 15 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tFALL RISE / tFALL FALL · 0.7461 / 0.05 | tFALL RISE / tFALL FALL · 0.7461 / 0.05 |
| legend | tFALL RISE / tFALL · 0.1362 / 0.05 | tFALL RISE / tFALL · 0.1362 / 0.05 |
| motion | kFLOOR / kLOWCUT · 8 / 0.1 | kFLOOR / sHYST · 9.26619 / 0.1 |
| pitch | sBLANK / sHYST · 28 / 9.7 | sBLANK / sHYST · 17 / 9.7 |
| plug | iIN / oCLEAN · 0.248902 / 0.1 | kFLOOR / oCLEAN · 15.034 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iIN / oCLEAN · 0.248902 / 0.1 | kFLOOR / sHYST · 4.11619 / 0.1 |
| screw | kFLOOR / M3-1 · 6.0105 / 0.05 | oACTIVE / M3-2 · 11.5 / 0.05 |
| span | sBLANK / sHYST · 63.5965 / 0 | sBLANK / sHYST · 70.0822 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 29.5527 / 12 | jack shoulders · 86 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Rear rectangle area first fits at 4 HP on a 109.8 mm support inset 0.1 mm per side. The 4 low jacks alone need at least 38.9 mm across with this shallow stagger. Even putting the outer plugs at the seam allowance exceeds 35.16 mm at 7 HP. Each trial contracts only x centres. Other bank shapes remain possible.

| HP | First limiting measurement by deficit | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iIN / oCLEAN fails column. | 3 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iIN / oCLEAN fails column. | 3 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iIN / oCLEAN fails column. | 3 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iIN / oCLEAN fails column. | 3 / 13.68 |
