# Charge Beats · A

**Proposed · physical hold · hand and hardware tests NOT RUN**

Take a syncopated clock to B and a steady pulse to A. Monitor LEVEL with FIRE sounding a click. With LEAK down, LINE at 2.5 V and A and B calibrated to 0.75 and 1.25 V per hit, start from a discharged, armed state. Select SUB, allow 50 ms to settle and play A, B, A, A, A at 20 ms intervals. The B packet clears the first A. Three more A hits should fall short.

SUB lets B cancel an expected beat. In ADD the first A after B should fire because the three packets total 2.75 V.

## Play it

Stop both clocks low after the SUB run. Hold RESET high to empty the remaining charge, switch DRAIN to ADD and wait 50 ms. Release RESET, keep both inputs low for at least 8 ms and check LEVEL is near zero. Start the same pattern with a fresh A edge. For a separate reach test, start at 3.5 V on LINE. Balance the two amounts, raise AMTB and lower LINE toward its 2.5 V minimum with the other hand. Watch LEVEL.

AMTA and AMTB light with their settings. LEAK lights with drain demand, so the lamp can fade as LEVEL empties even while the slider stays high.

**Try to break it.** Patch both clocks. Reject if the switch catches the LINE grip, if a subtracting pulse leaves more than 60 mV after the zero clamp, or if a simultaneous A survives an active floor guard.

**Curation.** Keep for rhythmic cancellation once the guard stays quiet near zero. Avoid promising independent lanes at the floor.

## Compare at the same height

Compact keeps 7 HP, saving 4 HP against Play and 3 HP against the 10 HP sketch. The A and B sockets give a short visual route back to each weight. Play leaves more room for repeated LINE sweeps.

### Compact · 7 HP

Keep the two packet weights together on the left. Reach down from the decay side for LINE before crossing the patch row. DRAIN sits above AMTB. Follow the B cable straight up past the slot to change sign.

Bring A and B in under their faders. Route RESET down beside B and drop the output leads below the lower row.

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 11 HP

A break in the upper bank marks the move from individual weights to common thresholds. LINE sits farther below that bank. The lever is directly below AMTB. LINE stays to the right.

Keep all plugs on the left and dress them downward in signal order. Reach for LINE from the open lower right.

55.48 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Reading the drawing

[Signal diagram and 10 controls](../../C04/P018-A.md) · [Parts by instance](../../C04/P018-A.csv) · [Contour paths and track ends](study.json) · [Review and assumptions](../review.md)

Both alternatives use the same labels, switch positions and fittings. The two columns give limiting pair and actual / required distance in mm. Span reports room left inside 105 mm. Feature is the generator threshold.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | iA / neighbour · 0.3 / 0.05 | iA / neighbour · 1 / 0.05 |
| body | iA / support · 0.45 / 0.05 | iA / support · 1.15 / 0.05 |
| column | iA / oLEVEL · 15 / 13.68 | iA / iB · 23 / 13.68 |
| drape | iRESET / kLINE · 6.52078 / 0.1 | iA / sAMTA · 5.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tDRAIN ADD / tDRAIN DRAIN · 0.6299 / 0.05 | tDRAIN ADD / tDRAIN DRAIN · 0.6299 / 0.05 |
| legend | tDRAIN ADD / tDRAIN · 0.1725 / 0.05 | tDRAIN ADD / tDRAIN · 0.1725 / 0.05 |
| motion | sAMTA / sAMTB · 4.9 / 0.1 | sAMTA / sAMTB · 5.3 / 0.1 |
| pitch | sAMTA / sAMTB · 11.6 / 9.7 | sAMTA / sAMTB · 12 / 9.7 |
| plug | iB / iRESET · 1.6 / 0.1 | iB / sAMTA · 4.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sAMTA / sAMTB · 0.6 / 0.1 | kLINE / tDRAIN · 0.98 / 0.1 |
| screw | tDRAIN / M3-1 · 5.07202 / 0.05 | oFIRE / M3-2 · 7.5 / 0.05 |
| span | sAMTB / kLINE · 59.1228 / 0 | sAMTB / kLINE · 46.9162 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 24.1 / 12 | jack shoulders · 92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

The rear envelopes first fit by area alone at 4 HP. Keep the Compact heights and compress only the horizontal positions. Each failed trial rules out that arrangement alone.

| HP | Width and failure | Limiting pair · actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iA / iB fails column. | iA / iB · 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iA / iB fails column. | iA / iB · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sAMTA / sAMTB fails reach. | sAMTA / sAMTB · -1.1024 / 0.1 |
