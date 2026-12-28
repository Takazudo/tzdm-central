# P082-B · Hinge Stereo

**Proposed front · Physical hold · Hardware and hand tests NOT RUN**

Use a slow opposed sweep at 1 V peak with the crossover near 1 kHz. Open both bands, switch CROSS from NORM to REV and compare SIDE below 100 Hz and above 10 kHz. Expect little low change and nearly reversed treble phase. A mono audition should remove both.

Set LEAN at zero. Move AIR against BASS and set SPLIT under the held upper stroke. Leave CROSS in REV and toggle MONO twice with a finger guarding LEAN.

Limit L, R and any SIDEIN to ±2 V peak including DC and transients. Attenuate ±5 V upstream to 0.4 or less. Start TRIM at or below 55% electrical travel. Keep WIDTH within 0–5 V. Positive CV narrows both bands. SIDE stays live through MONO, which defeats LEAN as well as spread.

The red lamps follow manual travel only, up to a proposed 2.31 mA. Read the fader position independently of the sound.

**Curation.** Keep B for swapping upper placement without an external source. Equal widths in REV change phase through the crossover, so use Core for an unchanged stereo reference.

Try to disprove it. Wire both stereo pairs. Check both state names after each throw. Fail if the wrong switch moves, the lower band reverses too or MONO changes SIDE.

## Compare at equal scale

Prefer Compact at 10 HP. It saves 8 HP against the first sketch and 7 HP against Play. CROSS sits to the right of MONO. Read the two upper states before the A/B listen. CROSS belongs under the band hand on the left. MONO is across the panel beside LEAN, isolating the listening check. The 9 HP trial fails reach (sAIR / sBASS · -0.2309 / 0.1 mm actual / required).

[Circuit and signal flow](../../C17/P082-B.md) · [Population](../../C17/P082-B.csv) · [Paths and track directions](study.json) · [Review method](../README.md)

Use both print sheets at 100%. Check each 50 mm reference before touching the mock-up. Values below are calculated actual / required in mm. Negative values indicate overlap.

### Compact · 10 HP · 50.5 mm

architecture/dimensions.mdx · project panel table

CROSS sits to the right of MONO. Read the two upper states before the A/B listen.

Drop the leads below the bank to keep the fader paths clear. Fit the lowest sockets first. Follow LEFT → RIGHT → SIDE → L → R → WIDTH.

Try these pairs through both stops. BASS + AIR · MONO + LEAN · AIR + SPLIT. Wire both stereo pairs. Check both state names after each throw. Fail if the wrong switch moves, the lower band reverses too or MONO changes SIDE.

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print](Compact-print.svg)

| Check | Limiting pair and mm | Basis |
| --- | --- | --- |
| adjacent | sBASS / neighbour · 0.5 / 0.05 | continuous obstacle flush to either module seam |
| body | iL / support · 1.15 / 0.05 | 109.8 high support inset 0.1 per side |
| centre | bLEAN / label mask · 10.875 / 0.05 | clearance from exposed centre tick to name and title masks |
| column | iL / oLEFT · 20 / 13.68 | jack column pitch |
| drape | bLEAN / iWIDTH · 11 / 0.1 | hanging Ø4 cable vs hand, lever or indicator |
| feature | white / thin · 0.15 / 0.15 | certified lower threshold of generator thin test |
| label | tCROSS NORM / tCROSS CROSS · 0.67075 / 0.05 | separate label boxes |
| legend | tCROSS NORM / tCROSS · 0.11475 / 0.05 | legend vs swept silhouette |
| motion | sAIR / sBASS · 5.3 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| pitch | sAIR / sBASS · 12 / 9.7 | no zero-room MIX4 exception |
| plug | iL / iR · 3 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| print | white / edge · 0.6 / 0.6 | draw bounds |
| reach | sAIR / sBASS · 1 / 0.1 | simultaneous grip across both strokes |
| screw | kSPLIT / M3-1 · 6.31514 / 0.05 | full Ø6 head sweep vs hand or hardware |
| span | sAIR / kSPLIT · 71.6599 / 0 | remaining two-finger span at opposite stops |
| strip | M3 / rail · 2.525 / 0 | 5.08 threaded strip play |
| support | jack shoulders · 38.1608 / 12 | minimum proposed support span at 10 mm |
| web | M3-1 / edge · 0.905 / 0.8 | metal from opening to edge |

### Play · 17 HP · 85.96 mm

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

CROSS belongs under the band hand on the left. MONO is across the panel beside LEAN, isolating the listening check.

Dress the patch down the left, keeping the stroke side free. Fit the lowest sockets first. Follow WIDTH → SIDE → R → RIGHT → L → LEFT.

Try these pairs through both stops. BASS + AIR · MONO + LEAN · AIR + SPLIT. Wire both stereo pairs. Check both state names after each throw. Fail if the wrong switch moves, the lower band reverses too or MONO changes SIDE.

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print](Play-print.svg)

| Check | Limiting pair and mm | Basis |
| --- | --- | --- |
| adjacent | iL / neighbour · 1 / 0.05 | continuous obstacle flush to either module seam |
| body | iL / support · 1.15 / 0.05 | 109.8 high support inset 0.1 per side |
| centre | bLEAN / label mask · 11.2996 / 0.05 | clearance from exposed centre tick to name and title masks |
| column | iL / iR · 22 / 13.68 | jack column pitch |
| drape | kTRIM / oLEFT · 7 / 0.1 | hanging Ø4 cable vs hand, lever or indicator |
| feature | white / thin · 0.15 / 0.15 | certified lower threshold of generator thin test |
| label | tCROSS NORM / tCROSS CROSS · 0.67075 / 0.05 | separate label boxes |
| legend | tCROSS NORM / tCROSS · 0.11475 / 0.05 | legend vs swept silhouette |
| motion | kSPLIT / sAIR · 7.15 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| pitch | sAIR / sBASS · 33 / 9.7 | no zero-room MIX4 exception |
| plug | oRIGHT / sBASS · 8.65 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| print | white / edge · 0.6 / 0.6 | draw bounds |
| reach | bLEAN / kTRIM · 2 / 0.1 | simultaneous grip across both strokes |
| screw | sAIR / M3-1 · 15.2516 / 0.05 | full Ø6 head sweep vs hand or hardware |
| span | sBASS / sAIR · 60.0639 / 0 | remaining two-finger span at opposite stops |
| strip | M3 / rail · 2.475 / 0 | 5.08 threaded strip play |
| support | jack shoulders · 48.3322 / 12 | minimum proposed support span at 10 mm |
| web | M3-1 / edge · 0.905 / 0.8 | metal from opening to edge |

## Front audit

13 mapped controls among 210 proposed fitted items in either layout. Switch states read up / down. Each identifier retains its literal legend after the initial kind letter.

| ID | Action | State or role | Instance | Compact group | Play group |
| --- | --- | --- | --- | --- | --- |
| iL | Left programme | input | iL.panel | input | patch 1 |
| iR | Right programme | input | iR.panel | input | patch 2 |
| iWIDTH | Positive voltage narrows both side bands | input | iWIDTH.panel | input | patch 3 |
| oLEFT | Mid plus selected spread | output | oLEFT.panel | decode | patch 1 |
| oRIGHT | Mid minus selected spread | output | oRIGHT.panel | decode | patch 2 |
| oSIDE | Processed side before mono and lean | output | oSIDE.panel | decode | patch 3 |
| sBASS | Open lower side | unipolar fader | sBASS.panel | BASS | BASS |
| sAIR | Open upper side | unipolar fader | sAIR.panel | AIR | AIR |
| kSPLIT | Raise the side crossover | continuous | kSPLIT.panel | bands | bands |
| kTRIM | Attenuate after band summation, before width CV | continuous | partkTRIM | spread | spread |
| bLEAN | Steer mid toward LEFT at negative settings and RIGHT at positive | centre click | partbLEAN | monitor | monitor |
| tMONO | Listen to mid only | ST / MONO | parttMONO | monitor | monitor |
| tCROSS | Reverse upper placement | NORM / REV | parttCROSS | bands | bands |

## Narrower trials

The starting sketch was 18 HP. Even gapless body rectangles require at least 5 HP. These trials reduce horizontal pitch while preserving body dimensions, strokes, type and grip sizes.

| HP | Trial | Limiting pair and mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iL / iR fails column. | iL / iR · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iL / iR fails column. | iL / iR · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iL / iR fails column. | iL / iR · 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). kSPLIT / sAIR fails reach. | kSPLIT / sAIR · -1.7317 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sAIR / sBASS fails reach. | sAIR / sBASS · -0.2309 / 0.1 |
