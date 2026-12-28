# Two-finger Spread · A

**Proposed · physical hold · hand and bench tests NOT RUN**

Send GAP to bipolar pan, MID to filter pitch and LEAD to a gate indicator. Set WIDTH halfway. Cross the fingers once in ABS and repeat in R−L after settling. The image should rebound in ABS and pass through centre in R−L while the lead hand changes.

SIGN supplies direction to the pan without the extra remote input of B. A unipolar destination can silence half the move.

The red lights follow the physical heights. Use the LEAD destination to judge a close crossing.

**Curation.** Prefer for a bipolar destination once switch transients are acceptable.

## Compare at equal height

Compact preserves the full gesture at 7 HP in the screen. It saves 1 HP against the 8 HP sketch and saves 4 HP against Play. Set WIDTH above the matched lanes. Slide two fingertips across equal height on 14 mm centres. Play offers another reach. Approach the 21 mm pair from above and roll the thumb down to WIDTH after the crossing.

**Try both.** Cable SHIFT and all outputs. Sweep together, split and swap heights in each switch state. Reject contact loss or a hidden state name. Leave 40 ms after switching and verify MID is unchanged.

### Compact · 7 HP

Set WIDTH above the matched lanes. Slide two fingertips across equal height on 14 mm centres. Reach left of WIDTH for SIGN.

Take SHIFT down the left seam and the MID, GAP and LEAD fan below the fingers.

35.16 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 11 HP

Approach the 21 mm pair from above and roll the thumb down to WIDTH after the crossing. SIGN sits to the right of WIDTH, below RIGHT.

Keep all leads left. Read MID, GAP and LEAD from top to bottom below the inputs.

55.48 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Follow the signal

[Circuit and playing states](../../C13/P062-A.md) · [Population](../../C13/P062-A.csv) · [Paths and polarity](study.json) · [Review](../review.md)

Both drawings keep each legend and all switch positions. Arrows list upper then lower states. No label ink lies beneath the modelled vertical leads. Test oblique drape separately.

| Control | Legend | Function |
| --- | --- | --- |
| kWIDTH | WIDTH | Scale the gap alone. |
| sLEFT | LEFT | First finger position. |
| sRIGHT | RIGHT | Second finger position before remote adjustment. |
| iSHIFT | SHIFT | Add a common transpose to MID. |
| oMID | MID | Average the effective finger positions and add SHIFT. |
| oGAP | GAP | Scaled separation. R−L preserves sign. |
| oLEAD | LEAD | High for right above left outside the hysteresis band. |
| tSIGN | SIGN · ABS → R−L | Choose absolute or right minus left. |

## Limiting dimensions

Actual / required in mm. Span shows room remaining within 105 mm. Feature is a checked threshold. See [screen assumptions](../../panel-tools/README.md) for the proposed envelopes.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sRIGHT / neighbour · 0.66 / 0.05 | iSHIFT / neighbour · 2 / 0.05 |
| body | oGAP / oLEAD · 1 / 0.1 | iSHIFT / support · 2.15 / 0.05 |
| column | iSHIFT / oMID · 22 / 13.68 | iSHIFT / oMID · 29.3333 / 13.68 |
| drape | iSHIFT / sLEFT · 10.6401 / 0.1 | iSHIFT / kWIDTH · 9 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tSIGN ABS / tSIGN SIGN · 0.6299 / 0.05 | tSIGN ABS / tSIGN SIGN · 0.6299 / 0.05 |
| legend | tSIGN ABS / tSIGN · 0.1362 / 0.05 | tSIGN ABS / tSIGN · 0.1362 / 0.05 |
| motion | sLEFT / sRIGHT · 7.3 / 0.1 | kWIDTH / tSIGN · 11.6 / 0.1 |
| pitch | sLEFT / sRIGHT · 14 / 9.7 | sLEFT / sRIGHT · 21 / 9.7 |
| plug | oGAP / oLEAD · 0.5 / 0.1 | oMID / sLEFT · 9.65 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | oGAP / oLEAD · 0.5 / 0.1 | kWIDTH / tSIGN · 5.5 / 0.1 |
| screw | kWIDTH / M3-1 · 6.06033 / 0.05 | oLEAD / M3-2 · 9.5 / 0.05 |
| span | sLEFT / sRIGHT · 71.4404 / 0 | sLEFT / sRIGHT · 67.9696 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 31.8277 / 12 | jack shoulders · 88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

At 3 HP the sum of the rear rectangles first fits by area on a support inset 0.1 mm each side and 109.8 mm high. Hold y, part sizes, type and hand reserves fixed. Reduce only the x coordinates in proportion to width. Each failure rejects that arrangement alone.

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 3 | same bank at reduced pitch, 14.9 mm (architecture/dimensions.mdx · project panel table). oGAP / oLEAD fails column. | 0 / 13.68 |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). oGAP / oLEAD fails column. | 0 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). oGAP / oLEAD fails column. | 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). oGAP / oLEAD fails column. | 0 / 13.68 |
