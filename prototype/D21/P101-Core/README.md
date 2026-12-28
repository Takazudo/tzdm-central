# Relay · Core

**Physical hold. All playing and bench checks are proposals.**

Send CV to filter cutoff and HIT to the filter envelope. Leave NEXT empty and patch only WAIT3 in the cue bank. Hold the drummer’s gate high before stage 3. Count four more clocks with V3 lit. Let the gate fall and strike again. Listen for one new attack as V4 lights.

The lit V fader owns the live CV. A new CLK after an empty lane or NEXT anywhere can reserve another note. HIT follows playback by 1 ms and lasts 2 ms. With a WAIT cable, let that lane hear low after it starts, then a new rise. On overload the queue drains and the last lamp blinks at 4 Hz until reset.

**Curation.** Lead with this one for a duet. Unlike Guest List it can prolong the current sound indefinitely. A high level mistaken for a fresh edge would erase the pause.

## Compare the reach

Compact at 12 HP keeps the earlier width and saves 6 HP against Play. It keeps the advance cable below the playing hand. Choose Play for repeated cue swaps.

Override run. Patch a trigger to NEXT. Fill WAIT2 and WAIT4, then patch WAIT3 between them. Keep WAIT3 low. Clock to 2 and pulse WAIT2 to reach 3. Sweep V3 and pulse NEXT with the other hand. V4 should light with one new HIT. Reject a masked V2 or V4 mark or a snag on WAIT3.

Separate hold run. Reset, unplug NEXT and leave only WAIT3 patched in the bank. Hold WAIT3 high before entering 3. V3 must stay lit through four more clocks. Drop WAIT3 low, then raise it again. Only then should V4 light with one new HIT.

### Compact · 12 HP

Two rows below the bank. Find NEXT between RST and HIT below the centre cue. Bring the override in from below to keep the five voltage marks visible.

Paired reach · V3 with WAIT3 · V3 with NEXT

60.6 × 128.5 mm · architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 18 HP

Timing above shared signals at left. Run NEXT down the left between reset and HIT. The centre strip has a straight drop to WAIT3 for a late cue.

Paired reach · V3 with WAIT3 · V3 with NEXT

91.3 × 128.5 mm · https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Check the interface

8 × input, 5 × unipolar fader, 2 × output. Both arrangements keep the same control IDs and legends.

[Signal diagram](../../C21/P101-Core.md) · [Instance list](../../C21/P101-Core.csv) · [Paths and track directions](study.json) · [Visual review](../review.md) · [All versions](../choices.md)

## Limiting pairs

Actual / required in mm using the [panel screens](../../panel-tools/README.md). Span gives room left in a 105 mm reach. Feature gives the tested threshold.

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sV1 / neighbour · 0.2 / 0.05 | iCLK / neighbour · 2 / 0.05 |
| body | oCV / support · 0.45 / 0.05 | iCLK / support · 2.15 / 0.05 |
| column | iCLK / iWAIT1 · 32 / 13.68 | iCLK / iRST · 21 / 13.68 |
| drape | iWAIT1 / sV1 · 14.2502 / 0.1 | iCLK / sV1 · 8.5 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | iWAIT3 WAIT3 / iWAIT2 WAIT2 · 1.686 / 0.05 | oCV CV / iWAIT1 WAIT1 · 5.1832 / 0.05 |
| legend | oCV CV / oCV · 0.6044 / 0.05 | iWAIT1 WAIT1 / iWAIT1 · 0.6116 / 0.05 |
| motion | sV1 / sV2 · 4.45 / 0.1 | sV1 / sV2 · 8.375 / 0.1 |
| pitch | sV1 / sV2 · 11.15 / 9.7 | sV1 / sV2 · 15.075 / 9.7 |
| plug | iWAIT2 / iWAIT3 · 0.5 / 0.1 | iWAIT1 / iWAIT2 · 5.075 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sV1 / sV2 · 0.15 / 0.1 | sV1 / sV2 · 4.075 / 0.1 |
| screw | iCLK / M3-2 · 9.54934 / 0.05 | oCV / M3-2 · 14.5 / 0.05 |
| span | sV3 / iNEXT · 20.5927 / 0 | sV3 / iWAIT3 · 37.75 / 0 |
| strip | M3 / rail · 2.495 / 0 | M3 / rail · 2.605 / 0 |
| support | jack shoulders · 59.1108 / 12 | jack shoulders · 108.401 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear body area alone needs at least 7 HP. Below the choice, compress x positions only, retaining full size parts and grips. Each failure applies to this arrangement only.

- 7 HP · same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iWAIT1 / iWAIT2 fails column. iWAIT1 / iWAIT2 · 0 / 13.68 mm.
- 8 HP · same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). iWAIT1 / iWAIT2 fails column. iWAIT1 / iWAIT2 · 0 / 13.68 mm.
- 9 HP · same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iWAIT1 / iWAIT2 fails column. iWAIT1 / iWAIT2 · 0 / 13.68 mm.
- 10 HP · same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). iWAIT1 / iWAIT2 fails column. iWAIT1 / iWAIT2 · 0 / 13.68 mm.
- 11 HP · same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sV2 / sV3 fails reach. sV2 / sV3 · -0.7921 / 0.1 mm.

### Play spacing

Keep the left lane at 23 mm and the last nominal lane 8 mm from the right edge. The extra split in Keyholes shifts its right trio another 1.8 mm to the right. For this wider gesture allow 3 mm between 11 mm grips, or 5 mm on Guest List to distinguish four lever targets by touch. These are proposed comfort goals.

Axis pitch test · sV1 / sV2 · target 14 mm.

- 12 HP · 7.400 mm · too close
- 13 HP · 8.660 mm · too close
- 14 HP · 9.950 mm · too close
- 15 HP · 11.200 mm · too close
- 16 HP · 12.475 mm · too close
- 17 HP · 13.740 mm · too close
- 18 HP · 15.075 mm · meets target
