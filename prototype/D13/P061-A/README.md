# Fader Velocity · A

**Proposed · physical hold · hand and bench tests NOT RUN**

Feed POS to a low pass and LAST to the brightness of a second voice. Monitor UP and DOWN on separate meters. Centre BIAS and lower SENSE. Raise PLAY through its full travel in a quarter second. Rest two seconds at the top, descend in one second and rest two seconds at the bottom. LAST should hold the first peak during the return, then step down when the motion detector releases. Allow 100 ms after each stop for release before the short copy and erase cycle.

LAST remembers either direction even at minimum SENSE. A pause ends the stroke and preserves LAST. To erase both memories, keep PLAY still, pulse CLEAR to 5 V for 20 ms and return it to 0 V for at least 20 ms. A continuing stroke can start a new capture after CLEAR goes low.

The two red lamps show PLAY position and DECAY setting. Judge the actual attack on the patched voice.

**Curation.** Keep for call and response if repeated notes survive the short transfer interval.

## Compare at equal height

Compact preserves the full gesture at 8 HP in the screen. It saves 6 HP against the 14 HP sketch and saves 4 HP against Play. Flick the right lane. Reach across to DECAY or up to the response dials between strokes. Play offers another reach. Keep the right hand on PLAY while the left works down from SENSE through BIAS to DECAY.

**Try both.** Patch all five sockets with knobs on both sides. Flick PLAY ten times for clearance, then separate measured strokes by two seconds. In a separate reset trial, pulse CLEAR during the copy and raise SENSE with the other hand. Reject a snag, stale peak after reset or change to POS.

### Compact · 8 HP

Flick the right lane. Reach across to DECAY or up to the response dials between strokes. Find CLEAR alone below the two throws. Take its cord between UP and DOWN. LAST ends the row.

POS starts the bottom row. Drop all leads below the stops and follow UP then DOWN to its right.

40.3 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 12 HP

Keep the right hand on PLAY while the left works down from SENSE through BIAS to DECAY. CLEAR heads the stack and LAST closes it.

Dress the left column straight down. Read the offset legends to the right of the cords.

60.6 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Follow the signal

[Circuit and playing states](../../C13/P061-A.md) · [Population](../../C13/P061-A.csv) · [Paths and polarity](study.json) · [Review](../review.md)

Both drawings keep each legend and all switch positions. Arrows list upper then lower states. No label ink lies beneath the modelled vertical leads. Test oblique drape separately.

| Control | Legend | Function |
| --- | --- | --- |
| sPLAY | PLAY | Move the filter and excite the direction detectors. Raw speed drives LAST at every SENSE setting. |
| sDECAY | DECAY | Raise the discharge destination toward zero for longer tails. |
| kSENSE | SENSE | Scale both rates before the dead band. UP and DOWN only. LAST reads speed before this control. |
| bBIAS | BIAS | At positive settings favour downward strokes. Click targets equal response. UP and DOWN only. LAST reads speed before this control. |
| oPOS | POS | Continuous position, independent of speed. |
| oUP | UP | Positive envelope of an ascent. |
| oDOWN | DOWN | Positive envelope of a descent. |
| oLAST | LAST | Peak speed of the last completed stroke, either direction. Hold through the next stroke and update on release. |
| iCLEAR | CLEAR | High cancels both peak memories. Movement outputs stay live. |

## Limiting dimensions

Actual / required in mm. Span shows room remaining within 105 mm. Feature is a checked threshold. See [screen assumptions](../../panel-tools/README.md) for the proposed envelopes.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | oLAST / neighbour · 0.3 / 0.05 | iCLEAR / neighbour · 2 / 0.05 |
| body | oDOWN / oLAST · 0.4 / 0.1 | iCLEAR / support · 2.15 / 0.05 |
| centre | bBIAS / label mask · 11.2996 / 0.05 | bBIAS / label mask · 5 / 0.05 |
| column | iCLEAR / oUP · 23 / 13.68 | iCLEAR / oPOS · 22 / 13.68 |
| drape | iCLEAR / sDECAY · 9.91048 / 0.1 | bBIAS / iCLEAR · 10 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sDECAY DECAY / iCLEAR CLEAR · 0.626 / 0.05 | bBIAS + / bBIAS BIAS · 1.5768 / 0.05 |
| legend | oDOWN DOWN / oLAST · 0.308798 / 0.05 | iCLEAR CLEAR / iCLEAR · 0.6716 / 0.05 |
| motion | bBIAS / sPLAY · 7.4 / 0.1 | bBIAS / kSENSE · 10 / 0.1 |
| pitch | sDECAY / sPLAY · 20 / 9.7 | sDECAY / sPLAY · 23 / 9.7 |
| plug | oDOWN / oLAST · 0.344564 / 0.1 | bBIAS / oPOS · 10.0238 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | oDOWN / oLAST · 0.344564 / 0.1 | bBIAS / kSENSE · 4 / 0.1 |
| screw | bBIAS / M3-1 · 5.01112 / 0.05 | oLAST / M3-2 · 9.5 / 0.05 |
| span | sPLAY / kSENSE · 53.6915 / 0 | sPLAY / kSENSE · 45.1538 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 29.8511 / 12 | jack shoulders · 88 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

At 4 HP the sum of the rear rectangles first fits by area on a support inset 0.1 mm each side and 109.8 mm high. Hold y, part sizes, type and hand reserves fixed. Reduce only the x coordinates in proportion to width. Each failure rejects that arrangement alone.

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 4 | same bank at reduced pitch, 20.0 mm (architecture/dimensions.mdx · project panel table). oDOWN / oLAST fails column. | 3 / 13.68 |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). oDOWN / oLAST fails column. | 3 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). oDOWN / oLAST fails column. | 3 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). oDOWN / oLAST fails column. | 3 / 13.68 |
