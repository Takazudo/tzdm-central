# Return Trip · B

**Proposed · physical hold · hand and bench tests unrun.**

Feed a moving filter from S3 and return it at R3. Set SEND3 halfway and patch a gate to BYP. Reset with CLK low to select loop one. Hold BYP high through the first HIT (loop two) and the second HIT (loop three). Listen for dry at OUT. Release BYP while lamp 3 is lit, before the third HIT advances to loop four, to hear the running filter at half mix.

BYP changes the monitor while the sends keep rotating. Turning down four mixes on Core would erase their settings.

Hold RST with CLK low for loop one. The next rise selects two. HIT marks each qualified advance. Only the active S receives IN. Raising SEND adds more return at OUT while reducing dry. An empty R takes its own send before the output limiter. A patched zero breaks that normal. Listen for a short gap on a change of address.

Watch the red lamp in the active fader. Its position shows the setting and its light identifies the current lane regardless of level.

**Curation.** Keep for dropouts and reveals. Listen for a gap when the bypass changes state.

## Compare at equal scale

Compact at 11 HP saves 5 HP against Play and 3 HP against the earlier 14 HP sketch. Lower returns allow a straight pull from below. Play gives more room for two fingers inside a loop.

Tag the two ends of each loop. Drape the upper lead vertically and grip the lower plug by its shell. In Play part the upper return lead from the send below before unplugging.

**Try on both.** Patch all loops. Hold SEND3 halfway and pull just R3 with BYP high. Trace S3 and HIT through another cycle, then release. Reject a stopped send, loose S3 or missing dry normal.

**Compact.** Put the shared patch down the left side. Read SEND, S and R in one strip. Return plugs are below the sends, where a hand can pull one down and out. BYP is the last socket under OUT.

11 HP · 55.48 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

**Play.** Put the returns first under the tracks. Space the four loops at 18 mm. Separate the clock pair at bottom left from the input and mix below the middle loops. Find BYP beside OUT before the last HIT socket.

16 HP · 80.9 × 128.5 mm · https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Signal diagram and 18 front roles](../../C22/P109-B.md) · [Proposed parts](../../C22/P109-B.csv) · [Paths and paired reaches](study.json) · [Drawing review](../review.md)

Both fronts keep every circuit legend, including the switch states where fitted. No name intersects the modelled vertical leads. Check oblique cords by hand.

## Limiting dimensions

Each value gives actual / required in mm. Span is remaining room inside 105 mm. Feature is the generator threshold. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | iBYP / neighbour · 0.2 / 0.05 | oHIT / neighbour · 0.9 / 0.05 |
| body | iBYP / support · 0.35 / 0.05 | iBYP / oHIT · 1 / 0.1 |
| column | iBYP / oOUT · 18 / 13.68 | iR1 / oS1 · 18 / 13.68 |
| drape | iCLK / sSEND1 · 3.15 / 0.1 | iR1 / sSEND1 · 11.25 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sSEND4 SEND4 / sSEND3 SEND3 · 2.1364 / 0.05 | oOUT OUT / iBYP BYP · 1.3688 / 0.05 |
| legend | oS1 S1 / oS1 · 0.6572 / 0.05 | iIN IN / iIN · 0.626 / 0.05 |
| motion | sSEND1 / sSEND2 · 4.44 / 0.1 | sSEND1 / sSEND2 · 11.3 / 0.1 |
| pitch | sSEND1 / sSEND2 · 11.14 / 9.7 | sSEND1 / sSEND2 · 18 / 9.7 |
| plug | iIN / oS1 · 0.836166 / 0.1 | iBYP / oHIT · 0.5 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sSEND1 / sSEND2 · 0.14 / 0.1 | iBYP / oHIT · 0.5 / 0.1 |
| screw | iBYP / M3-2 · 8.5 / 0.05 | iCLK / M3-2 · 8.5 / 0.05 |
| span | sSEND3 / iR3 · 34.75 / 0 | sSEND3 / iR3 · 55.75 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 90 / 12 | jack shoulders · 72.7186 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Narrower trials

Packing rear rectangles without gaps first fits by area at 7 HP. The straight bank alone needs 4 × 11.1 = 44.4 mm for touching grip reserves and both seams. The trials keep y and scale x centres only. Each result rejects one arrangement.

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iR1 / iR2 fails column. | 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). iR1 / iR2 fails column. | 0 / 13.68 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iR1 / iR2 fails column. | 0 / 13.68 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). sSEND1 / sSEND2 fails reach. | -0.86 / 0.1 |
