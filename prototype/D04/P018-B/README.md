# Charge Beats · B

**Proposed · physical hold · hand and hardware tests NOT RUN**

Use NEAR for a soft pickup and FIRE for a bass drum. Set LEAK at minimum, LINE at 2.5 V and WARN halfway. Start with the capacitor discharged and LEVEL near zero. Hold both inputs low for at least 8 ms after releasing RESET. Play two 0.75 V A packets and one 1.25 V B packet 20 ms apart. Expect the pickup on hit two and the downbeat on hit three.

WARN moves the pickup between 25% and 75% of LINE without changing the final crossing. Its lamp follows the warning contribution.

## Play it

Keep LEAK at minimum and start discharged for the three-hit comparison. The second A takes LEVEL past the 1.25 V warning point. On a separate run, raise LEAK and listen for a delayed or missing beat as charge drains between hits. Return LEAK to minimum before balancing both weights, raising AMTB and trimming LINE. Adjust WARN alone to move the pickup.

AMTA and AMTB light with their settings. LEAK lights with drain demand, so the lamp can fade as LEVEL empties even while the slider stays high.

**Try to break it.** Patch both outputs alongside A and B. Reject if LINE is hidden or WARN moves LEAK. Overlap full packets and check the NEAR edge still precedes FIRE.

**Curation.** Keep as a cue source, conditional on the receiving voice accepting a 700 µs pulse. Closely spaced cues may sound like one strike.

## Compare at the same height

Compact keeps 9 HP, saving 4 HP against Play and 3 HP against the 12 HP sketch. The A and B sockets give a short visual route back to each weight. Play leaves more room for repeated LINE sweeps.

### Compact · 9 HP

Keep the two packet weights together on the left. Reach down from the decay side for LINE before crossing the patch row. WARN ends the row. NEAR sits between LEVEL and FIRE.

Bring A and B in under their faders. Route RESET down beside B and drop the output leads below the lower row.

45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 13 HP

A break in the upper bank marks the move from individual weights to common thresholds. LINE sits farther below that bank. The right pair separates decay and warning from the two weights. NEAR precedes FIRE on the left.

Keep all plugs on the left and dress them downward in signal order. Reach for LINE from the open lower right.

65.64 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Reading the drawing

[Signal diagram and 11 controls](../../C04/P018-B.md) · [Parts by instance](../../C04/P018-B.csv) · [Contour paths and track ends](study.json) · [Review and assumptions](../review.md)

Both alternatives use the same labels, switch positions and fittings. The two columns give limiting pair and actual / required distance in mm. Span reports room left inside 105 mm. Feature is the generator threshold.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sWARN / neighbour · 0.32 / 0.05 | sWARN / neighbour · 0.64 / 0.05 |
| body | iA / support · 0.65 / 0.05 | iA / support · 1.15 / 0.05 |
| column | iA / oLEVEL · 18 / 13.68 | iA / iB · 18.4 / 13.68 |
| drape | iRESET / kLINE · 12.1167 / 0.1 | iA / sAMTA · 5.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sWARN WARN / sLEAK LEAK · 3.52 / 0.05 | sAMTA AMTA / oLEVEL LEVEL · 2.92 / 0.05 |
| legend | oLEVEL LEVEL / oLEVEL · 0.6044 / 0.05 | iA A / iA · 0.71 / 0.05 |
| motion | sAMTA / sAMTB · 4.5 / 0.1 | sLEAK / sWARN · 4.8 / 0.1 |
| pitch | sAMTA / sAMTB · 11.2 / 9.7 | sLEAK / sWARN · 11.5 / 9.7 |
| plug | iA / iB · 2.5 / 0.1 | iB / sAMTA · 4.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sAMTA / sAMTB · 0.2 / 0.1 | sLEAK / sWARN · 0.5 / 0.1 |
| screw | oLEVEL / M3-2 · 7.63695 / 0.05 | oFIRE / M3-2 · 7.5 / 0.05 |
| span | sAMTB / kLINE · 52.4878 / 0 | sAMTB / kLINE · 43.59 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 37.6777 / 12 | jack shoulders · 92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

The rear envelopes first fit by area alone at 5 HP. Keep the Compact heights and compress only the horizontal positions. Each failed trial rules out that arrangement alone.

| HP | Width and failure | Limiting pair · actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iA / iB fails column. | iA / iB · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iA / iB fails column. | iA / iB · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sAMTB / sLEAK fails reach. | sAMTB / sLEAK · -2.3109 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sAMTA / sAMTB fails reach. | sAMTA / sAMTB · -1.0406 / 0.1 |
