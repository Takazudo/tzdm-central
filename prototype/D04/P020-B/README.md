# Reverse Reply · B

**Proposed · physical hold · hand and hardware tests NOT RUN**

Record 100, 350 and 700 ms in a one-second bar. Set SIZE to one quarter and TRIM to full. With STRCH at zero expect 225, 487.5 and 675 ms. At 5 V expect 375 and 812.5 ms. The next one-second BAR cancels the 1125 ms request.

The scale changes both the reversed timing and the window duration. TRIM alone would leave the first delay untouched.

## Play it

Set WIDTH and hold the playing list at a boundary. Sweep TRIM from FREEZE, then hold TRIM steady while turning SIZE. Watch FIRST for the new offset only after BAR.

Read TRIM and WIDTH from their red settings. Monitor FULL separately. It flags an extra capture attempt after 64 hits.

**Try to break it.** Patch STRCH, BAR and REPLY. Reject a lead crossing the SIZE grip, an accidental WIDTH change or a late attack crossing the next BAR. Step STRCH midway to check sampling.

**Curation.** Keep for call and response across unequal lengths. Explain early cancellation before offering very long replies.

## Compare at the same height

Compact keeps 9 HP, saving 2 HP against Play and 3 HP against the 12 HP sketch. The downward reach to freeze ends before the patch. Play suits a hand entering from above a populated row.

### Compact · 9 HP

Move up from FREEZE to TRIM on the left. Leave the right hand at WIDTH for the next boundary. SIZE lies directly above the STRCH end of the input row.

Run BAR, IN and CLEAR below the controls. Take REPLY, FIRST and FULL out at the foot, in that order.

45.32 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 11 HP

Reach up between the slot heads to freeze. Descend left for TRIM, right for WIDTH. SIZE is below the bank opposite the upper freeze gesture. STRCH is fourth down.

Bring the frame and capture leads down the left. Return the playback signals through the lower end of the same stack.

55.48 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Reading the drawing

[Signal diagram and 11 controls](../../C04/P020-B.md) · [Parts by instance](../../C04/P020-B.csv) · [Contour paths and track ends](study.json) · [Review and assumptions](../review.md)

Both alternatives use the same labels, switch positions and fittings. The two columns give limiting pair and actual / required distance in mm. Span reports room left inside 105 mm. Feature is the generator threshold.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | iBAR / neighbour · 0.2 / 0.05 | sWIDTH / neighbour · 0.5 / 0.05 |
| body | iBAR / support · 0.35 / 0.05 | iBAR / support · 1.15 / 0.05 |
| column | iBAR / oREPLY · 18 / 13.68 | iBAR / iIN · 15.33 / 13.68 |
| drape | iCLEAR / kSIZE · 12.4955 / 0.1 | iBAR / sTRIM · 5.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tFREEZE REC / tFREEZE FREEZE · 0.7461 / 0.05 | sTRIM TRIM / oREPLY REPLY · 0.05 / 0.05 |
| legend | tFREEZE REC / tFREEZE · 0.1461 / 0.05 | tFREEZE REC / tFREEZE · 0.1461 / 0.05 |
| motion | kSIZE / sWIDTH · 9.54298 / 0.1 | sTRIM / tFREEZE · 12.6138 / 0.1 |
| pitch | sTRIM / sWIDTH · 27.32 / 9.7 | sTRIM / sWIDTH · 30.48 / 9.7 |
| plug | iCLEAR / iSTRCH · 0.8 / 0.1 | iCLEAR / sTRIM · 4.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | iCLEAR / iSTRCH · 0.8 / 0.1 | iCLEAR / sTRIM · 2.5 / 0.1 |
| screw | oREPLY / M3-2 · 7.59459 / 0.05 | oFULL / M3-2 · 7.5 / 0.05 |
| span | kSIZE / sTRIM · 49.7681 / 0 | kSIZE / sTRIM · 48.1488 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 34.8 / 12 | jack shoulders · 92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

The rear envelopes first fit by area alone at 4 HP. Keep the Compact heights and compress only the horizontal positions. Each failed trial rules out that arrangement alone.

| HP | Width and failure | Limiting pair · actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). iBAR / iIN fails column. | iBAR / iIN · 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iBAR / iIN fails column. | iBAR / iIN · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iBAR / iIN fails column. | iBAR / iIN · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iCLEAR / iIN fails column. | iCLEAR / iIN · 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). iCLEAR / iSTRCH fails plug. | iCLEAR / iSTRCH · -0.3963 / 0.1 |
