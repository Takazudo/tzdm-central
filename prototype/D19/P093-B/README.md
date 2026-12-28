# Hiss Freeze · P093-B

**Proposal on physical hold. Hand, print and signal tests remain open.**

Catch a short scrape with FIX. Send END to an envelope trigger and monitor LOOP. Halve SPAN at fixed SPEED, then move HEAD. Expect a faster pulse train with one event per forward wrap.

B makes loop length available as rhythm. A jump to a different read address must not create an extra beat.

Set SPEED and FADE before capture. Check the HOLD lever by sight. FIX or a high GRAB stops writing. To start recording again select REC and release GRAB. LOOP remains available with BLEND fully dry.

SPAN, HEAD and BLEND light with manual travel. HEAD cannot show the offset from POS or confirm that recording stopped.

**Curation.** Keep for clocking another voice. Confirm the receiving module accepts the short pulse.

## Compare both fronts

Choose Compact at 9 HP. It saves 5 HP against Play and 1 HP against the 10 HP sketch. END closes the stack beneath LOOP, easy to trace by touch. Play puts them next to one another below the scan bank.

**Reject either front if this fails.** Patch GRAB low, POS and END. Sweep HEAD four times through the upper stop while HOLD stays at FIX. Reject an extra trigger from a seek, a double beat at the seam or a release.

### Compact · 9 HP · 45.32 × 128.5 mm

Find HEAD by the right edge, then drop to HOLD. BLEND buffers the sweep from SPAN. FADE and SPEED form a vertical setup pair below SPAN. Patch left, top to bottom in this order. GRAB → IN → POS → MIX → LOOP → END. Drop leads straight down.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[White print](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 14 HP · 70.8 × 128.5 mm

Latch with the left hand while the right scrubs HEAD beside SPAN. The bottom leads free the upper left for HOLD. BLEND has its own outside lane. Patch bottom, left to right in this order. GRAB → IN → POS → MIX → LOOP → END. Drop leads straight down.

architecture/dimensions.mdx · project panel table

[White print](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Cross-check

Both fronts retain all 12 C19 roles and legends. SPAN, HEAD, BLEND, FADE, SPEED, HOLD (REC up / FIX down), IN, GRAB, POS, MIX, LOOP, END.

[Signal flow](../../C19/P093-B.md) · [Instances](../../C19/P093-B.csv) · [Contour paths, grips and track ends](study.json) · [Review](../review.md)

## Margins in mm

Each cell shows the limiting pair and actual / required allowance. Span reports unused reach inside 105 mm. Feature is the checked threshold. A dash means the screen does not apply. See the [model and limits](../../panel-tools/README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sHEAD / neighbour · 0.07 / 0.05 | iGRAB / neighbour · 0.9 / 0.05 |
| body | iGRAB / support · 0.6 / 0.05 | iGRAB / support · 1.05 / 0.05 |
| column | iGRAB / iIN · 18 / 13.68 | — |
| drape | iGRAB / sSPAN · 4 / 0.1 | kFADE / oMIX · 16.1347 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSPAN SPAN / oMIX MIX · 0.552 / 0.05 | tHOLD REC / tHOLD HOLD · 0.7021 / 0.05 |
| legend | tHOLD REC / tHOLD · 0.1461 / 0.05 | tHOLD REC / tHOLD · 0.1461 / 0.05 |
| motion | sBLEND / sHEAD · 4.7 / 0.1 | sBLEND / sSPAN · 10.3 / 0.1 |
| pitch | sBLEND / sHEAD · 11.4 / 9.7 | sBLEND / sSPAN · 17 / 9.7 |
| plug | iIN / sSPAN · 3.15 / 0.1 | iGRAB / iIN · 1.8 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sBLEND / sHEAD · 0.4 / 0.1 | iGRAB / iIN · 1.8 / 0.1 |
| screw | oEND / M3-2 · 8.5 / 0.05 | iGRAB / M3-2 · 8.5 / 0.05 |
| span | tHOLD / sHEAD · 40.5262 / 0 | sSPAN / kFADE · 49.75 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 90 / 12 | jack shoulders · 59 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear area alone excludes widths below 5 HP. Three adjacent 11 mm grips plus the plug lane and registration need at least 43.4 mm when a plug lies beside the stroke. The lower trim pair uses height instead of a second dial lane.
Each trial keeps full-size controls and y positions while compressing x coordinates. A failure rejects only that arrangement.

| HP | Screen | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). oEND END / kSPEED fails legend. | oEND END / kSPEED · -5.17849 / 0.05 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). oEND END / kSPEED fails legend. | oEND END / kSPEED · -3.50373 / 0.05 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sBLEND / sHEAD fails reach. | sBLEND / sHEAD · -2.1557 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sBLEND / sSPAN fails reach. | sBLEND / sSPAN · -0.8628 / 0.1 |

### Play at reduced pitch

Same compression and width sources as Compact. The wider drawing keeps the reach and cable separation described above. A clear screen here still needs full print review. None beats the selected width.

| HP | Width in mm | First limiting test or screen result |
| --- | --- | --- |
| 5 | 25.0 | column · iGRAB / iIN · 0 / 13.68 |
| 6 | 30.0 | column · iGRAB / iIN · 0 / 13.68 |
| 7 | 35.16 | column · iGRAB / iIN · 0 / 13.68 |
| 8 | 40.3 | column · iGRAB / iIN · 0 / 13.68 |
| 9 | 45.32 | column · iGRAB / iIN · 0 / 13.68 |
| 10 | 50.5 | column · iGRAB / iIN · 0 / 13.68 |
| 11 | 55.48 | column · iGRAB / iIN · 0 / 13.68 |
| 12 | 60.6 | Clear at this screen only |
| 13 | 65.64 | Clear at this screen only |
