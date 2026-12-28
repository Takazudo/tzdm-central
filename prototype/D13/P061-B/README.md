# Fader Velocity · B

**Proposed · physical hold · hand and bench tests NOT RUN**

Use STILL to enable a held chord, POS for its tone and UP and DOWN for contrasting percussion. Set BIAS at zero and DWELL low. Move PLAY, pause and extend DWELL before the next pause. Expect the chord to wait longer and a fresh decisive stroke to silence it.

Choose this over LAST for the length of the silence between strokes. The timer listens before SENSE. Very slow creep can still count as rest.

The two red lamps show PLAY position and DECAY setting. Judge the actual attack on the patched voice.

**Curation.** Reserve for deliberate rests until partial ramp reset and tremor are checked.

## Compare at equal height

Compact preserves the full gesture at 8 HP in the screen. It saves 4 HP against the 12 HP sketch and saves 6 HP against Play. Flick the right lane. Reach across to DECAY or up to the response dials between strokes. Play offers another reach. Keep the right hand on PLAY while the left works down from SENSE through BIAS to DECAY.

**Try both.** Fit the four leads between knobbed neighbours. Make ten full flicks while a second hand changes DWELL. Reject contact, or a chord that returns early after a clear restart stroke.

### Compact · 8 HP

Flick the right lane. Reach across to DECAY or up to the response dials between strokes. DWELL sits below the throws and STILL ends the row.

POS starts the bottom row. Drop all leads below the stops and follow UP then DOWN to its right.

40.3 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 14 HP

Keep the right hand on PLAY while the left works down from SENSE through BIAS to DECAY. Find DWELL above PLAY and STILL below DOWN.

Dress the left column straight down. Read the offset legends to the right of the cords.

70.8 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Follow the signal

[Circuit and playing states](../../C13/P061-B.md) · [Population](../../C13/P061-B.csv) · [Paths and polarity](study.json) · [Review](../review.md)

Both drawings keep each legend and all switch positions. Arrows list upper then lower states. No label ink lies beneath the modelled vertical leads. Test oblique drape separately.

| Control | Legend | Function |
| --- | --- | --- |
| sPLAY | PLAY | Move the filter and excite the direction detectors. Raw speed drives STILL at every SENSE setting. |
| sDECAY | DECAY | Raise the discharge destination toward zero for longer tails. |
| kSENSE | SENSE | Scale both rates before the dead band. UP and DOWN only. STILL reads speed before this control. |
| bBIAS | BIAS | At positive settings favour downward strokes. Click targets equal response. UP and DOWN only. STILL reads speed before this control. |
| oPOS | POS | Continuous position, independent of speed. |
| oUP | UP | Positive envelope of an ascent. |
| oDOWN | DOWN | Positive envelope of a descent. |
| oSTILL | STILL | Low on either stroke after detection. Go high only after a fresh DWELL interval below the release threshold. |
| kDWELL | DWELL | Increase the fraction of the rest ramp required for stillness. |

## Limiting dimensions

Actual / required in mm. Span shows room remaining within 105 mm. Feature is a checked threshold. See [screen assumptions](../../panel-tools/README.md) for the proposed envelopes.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | oPOS / neighbour · 0.3 / 0.05 | oDOWN / neighbour · 2 / 0.05 |
| body | oDOWN / oSTILL · 0.4 / 0.1 | oDOWN / support · 2.15 / 0.05 |
| centre | bBIAS / label mask · 11.2996 / 0.05 | bBIAS / label mask · 5 / 0.05 |
| column | — | oDOWN / oSTILL · 29.3333 / 13.68 |
| drape | kDWELL / oUP · 12.4955 / 0.1 | bBIAS / oPOS · 10 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | bBIAS + / bBIAS BIAS · 1.5768 / 0.05 | bBIAS + / bBIAS BIAS · 1.5768 / 0.05 |
| legend | oDOWN DOWN / oDOWN · 0.6116 / 0.05 | oPOS POS / oPOS · 0.6572 / 0.05 |
| motion | bBIAS / sPLAY · 7.4 / 0.1 | bBIAS / kSENSE · 10 / 0.1 |
| pitch | sDECAY / sPLAY · 20 / 9.7 | sDECAY / sPLAY · 32 / 9.7 |
| plug | oDOWN / oSTILL · 0.344564 / 0.1 | kSENSE / oPOS · 10.0238 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | oDOWN / oSTILL · 0.344564 / 0.1 | bBIAS / kSENSE · 4 / 0.1 |
| screw | bBIAS / M3-1 · 5.01112 / 0.05 | kDWELL / M3-1 · 7.78164 / 0.05 |
| span | sPLAY / kSENSE · 53.6915 / 0 | sPLAY / kSENSE · 41.152 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.515 / 0 |
| support | jack shoulders · 29.8511 / 12 | jack shoulders · 88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

At 4 HP the sum of the rear rectangles first fits by area on a support inset 0.1 mm each side and 109.8 mm high. Hold y, part sizes, type and hand reserves fixed. Reduce only the x coordinates in proportion to width. Each failure rejects that arrangement alone.

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). oDOWN / oSTILL fails column. | 3 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). oDOWN / oSTILL fails column. | 3 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). oDOWN / oSTILL fails column. | 3 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). oDOWN / oSTILL fails column. | 3 / 13.68 |
