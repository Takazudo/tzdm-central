# P031-Core · Undertone Organ

**Proposed instrument · physical hold · listening, hand and bench tests unrun.**

Tune the internal pulse once, then patch a 420 Hz square into EXT and monitor MIX. Keep DRY just audible. Raise DIV2, bring in DIV3 and DIV5 together and finish on DIV7.

Expect a fixed top over 210, 140, 84 and 60 Hz. LOW isolates the last two. Uneven pulse duty can hide a missed count, so solo each bar and count for ten seconds.

**Red sliders** · DIV2, DIV3, DIV5, DIV7, DRY. Brightness follows the physical setting (0–2.3 mA target). An external command leaves that indication alone. Read the relative heights of DIV2, DIV3, DIV5 and DIV7 against DRY. A lit bar can still be silent during clear or a missing clock.

**For the collection** · Choose Core for a sustained pedal chord. A adds a phrase restart that interrupts the bass.

[Signal flow and 11 front roles](../../C07/P031-Core.md) · [Proposed parts](../../C07/P031-Core-bom.md) · [Instance list](../../C07/P031-Core.csv) · [Electrical limits](../../C07/engineering.md#p031)

## Compare at equal height

Prefer Compact at 12 HP. The lower DRY start breaks the divisor line. The empty space between EXT and MIX separates sources from returns. It saves 5 HP against Play and 2 HP against the 14 HP sketch. Play offers a different reach. DRY starts above the bank. Hold it there by sight while the two middle fingers rise.

**Try on both** · With EXT, MIX and LOW in place, push DIV3 and DIV5 together from bottom to top. Reject any drift of DIV7 or DRY.

### Compact · 12 HP

60.6 × 128.5 mm · architecture/dimensions.mdx · project panel table

Four divisors run left to right above the pitch dials. Approach the EXT and MIX sockets from below so neither lead returns over the middle two strokes.

[Bare](Compact-visual_evidence.svg) · [Cutouts](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 17 HP

85.96 × 128.5 mm · Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

Bring leads down the left edge. Follow the pitch pair up to the four wider drawbars. The far right is reserved for the source and any cut.

[Bare](Play-visual_evidence.svg) · [Cutouts](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

[Paths and finger pairs](study.json) · [Drawing review](../review.md) · [Comparison index](../README.md)

Both layouts retain every C07 label and circuit role. Check the 50 mm bar at 100% before judging reach. The straight leads miss the control names. Recheck with bent leads and the lower title in view.

## Limiting pairs

Values show actual / required mm under the [screen assumptions](../../panel-tools/README.md). Span is room left inside the 105 mm reach. Feature records the generator threshold.

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sDIV2 / neighbour · 0.5000 / 0.05 | iEXT / neighbour · 1.5000 / 0.05 |
| body | sDIV2 / support · 1.1500 / 0.05 | iEXT / support · 1.6500 / 0.05 |
| centre | bTUNE / label mask · 8.9833 / 0.05 | bTUNE / label mask · 11.2996 / 0.05 |
| column | — | iEXT / oMIX · 30.6660 / 13.68 |
| drape | bTUNE / oMIX · 23.2345 / 0.1 | iEXT / sDIV2 · 9.0000 / 0.1 |
| feature | white / thin · 0.1500 / 0.15 | white / thin · 0.1500 / 0.15 |
| label | bTUNE − / bTUNE TUNE · 1.1798 / 0.05 | bTUNE − / bTUNE TUNE · 1.1798 / 0.05 |
| legend | oLOW LOW / oLOW · 0.6116 / 0.05 | iPITCH PITCH / iPITCH · 0.6716 / 0.05 |
| motion | sDIV2 / sDIV3 · 4.8000 / 0.1 | sDIV2 / sDIV3 · 6.3000 / 0.1 |
| pitch | sDIV2 / sDIV3 · 11.5000 / 9.7 | sDIV2 / sDIV3 · 13.0000 / 9.7 |
| plug | iEXT / iPITCH · 2.0000 / 0.1 | iEXT / sDIV2 · 8.1500 / 0.1 |
| print | white / edge · 0.6000 / 0.6 | white / edge · 0.6000 / 0.6 |
| reach | sDIV2 / sDIV3 · 0.5000 / 0.1 | sDIV2 / sDIV3 · 2.0000 / 0.1 |
| screw | iPITCH / M3-2 · 9.5000 / 0.05 | oLOW / M3-2 · 7.5000 / 0.05 |
| span | sDIV3 / sDIV5 · 72.4040 / 0 | sDIV3 / sDIV5 · 71.8451 / 0 |
| strip | M3 / rail · 2.4950 / 0 | M3 / rail · 2.4750 / 0 |
| support | jack shoulders · 45.0000 / 12 | jack shoulders · 92.0000 / 12 |
| web | M3-1 / edge · 0.9050 / 0.8 | M3-1 / edge · 0.9050 / 0.8 |

## Narrower faces

At 6 HP the rectangles first fit by total area, ignoring gaps. Four touching grip lanes plus DRY need at least 4 × 11.1 + 2 × 5.55 = 55.5 mm in one bank. Even 11 HP gives only 55.48 mm. Each trial below changes x centres in proportion to the face and keeps y, bodies, hands and print fixed. It rules out that arrangement alone.

| HP | Trial | Actual / required mm |
| --- | --- | --- |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iEXT / iPITCH fails column. | 0.0000 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iEXT / iPITCH fails column. | 0.0000 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). iEXT / iPITCH fails column. | 0.0000 / 13.68 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iEXT / iPITCH fails column. | 0.0000 / 13.68 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). sDIV2 / sDIV3 fails reach. | -1.4167 / 0.1 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sDIV3 / sDIV5 fails reach. | -0.4717 / 0.1 |
