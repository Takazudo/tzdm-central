# Charge Beats · Core

**Proposed · physical hold · hand and hardware tests NOT RUN**

Feed two clocks to A and B. Monitor LEVEL and send FIRE to a low drum. With LEAK down and LINE at 2.5 V, calibrate A to 0.75 V per hit and B to 1.25 V. Two A hits and one B, 20 ms apart, should make just one beat.

Both lanes add. Unlike the drain option, a second rhythm can only advance the beat at minimum leakage.

## Play it

Set LEAK once, balance both amounts together and then raise AMTB alone. Keep a finger there as you turn LINE until the beat moves.

AMTA and AMTB light with their settings. LEAK lights with drain demand, so the lamp can fade as LEVEL empties even while the slider stays high.

**Try to break it.** Patch both clocks and hold B high for one second. Reject an obscured LINE pointer, a repeated FIRE or LEVEL above 50 mV after the discharge interval.

**Curation.** Keep as the simplest way to hear accumulation. Check for drift over widely spaced hits before judging small weights.

## Compare at the same height

Compact keeps 7 HP, saving 4 HP against Play and 3 HP against the 10 HP sketch. The A and B sockets give a short visual route back to each weight. Play leaves more room for repeated LINE sweeps.

### Compact · 7 HP

Keep the two packet weights together on the left. Reach down from the decay side for LINE before crossing the patch row. A and B sit within 1 mm of their amount axes.

Bring A and B in under their faders. Route RESET down beside B and drop the output leads below the lower row.

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 11 HP

A break in the upper bank marks the move from individual weights to common thresholds. LINE sits farther below that bank. Follow A and B down the left before reaching right to LINE.

Keep all plugs on the left and dress them downward in signal order. Reach for LINE from the open lower right.

55.48 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Reading the drawing

[Signal diagram and 9 controls](../../C04/P018-Core.md) · [Parts by instance](../../C04/P018-Core.csv) · [Contour paths and track ends](study.json) · [Review and assumptions](../review.md)

Both alternatives use the same labels, switch positions and fittings. The two columns give limiting pair and actual / required distance in mm. Span reports room left inside 105 mm. Feature is the generator threshold.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | iA / neighbour · 0.3 / 0.05 | iA / neighbour · 1 / 0.05 |
| body | iA / support · 0.45 / 0.05 | iA / support · 1.15 / 0.05 |
| column | iA / oLEVEL · 18 / 13.68 | iA / iB · 23 / 13.68 |
| drape | iRESET / kLINE · 12.3876 / 0.1 | iA / sAMTA · 5.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sAMTB AMTB / sAMTA AMTA · 3.9476 / 0.05 | sAMTA AMTA / iRESET RESET · 2.7616 / 0.05 |
| legend | oLEVEL LEVEL / oLEVEL · 0.6044 / 0.05 | iA A / iA · 0.71 / 0.05 |
| motion | sAMTA / sAMTB · 4.9 / 0.1 | sAMTA / sAMTB · 5.3 / 0.1 |
| pitch | sAMTA / sAMTB · 11.6 / 9.7 | sAMTA / sAMTB · 12 / 9.7 |
| plug | iB / iRESET · 1.6 / 0.1 | iB / sAMTA · 4.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sAMTA / sAMTB · 0.6 / 0.1 | sAMTA / sAMTB · 1 / 0.1 |
| screw | oLEVEL / M3-2 · 7.6118 / 0.05 | oFIRE / M3-2 · 7.5 / 0.05 |
| span | sAMTB / kLINE · 55.1731 / 0 | sAMTB / kLINE · 46.9162 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 25.6689 / 12 | jack shoulders · 92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

The rear envelopes first fit by area alone at 4 HP. Keep the Compact heights and compress only the horizontal positions. Each failed trial rules out that arrangement alone.

| HP | Width and failure | Limiting pair · actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iA / iB fails column. | iA / iB · 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iA / iB fails column. | iA / iB · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sAMTA / sAMTB fails reach. | sAMTA / sAMTB · -1.1024 / 0.1 |
