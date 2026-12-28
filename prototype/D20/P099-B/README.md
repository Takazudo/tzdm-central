# Patch Beacon · B

**Physical hold · hand and bench tests NOT RUN.**

Send bursts through a reverb. Return to PROBE, set SILENT to ALL and find a useful LISTEN level. Move to GAP and stretch SPACE. Hear the decay between injections while watching SEEN on a gate monitor.

SILENT closes MON during injection without closing the detector. In continuous mode GAP keeps MON shut even at zero LEVEL.

Read the period from the SPACE lamp during clock high. LEVEL and LISTEN respond to positive wiper peaks, even if a later stage closes the sound. SEEN is a separate gate for sustained energy near 796 Hz.

Leave slack for moving PROBE. Send MON to a rack mixer. Preserve headroom for THRU plus injection. BURST up gives continuous sound and down gives gaps. SPACE lengthens the cycle and GATE increases the on fraction.

**Risk.** A switching spike can sound like the start of a tail. Compare against a quiet probe.

**Curation.** Keep for isolating decay. Check switching noise and detector independence before judging a quiet room.

## Compare at the same height

Compact saves 3 HP against Play and 5 HP against the 14 HP sketch. Follow the source, clock and return in one row. Play drops the return below the other two for live probing.

**Try both.** Fit THRU and SEND. Reconnect PROBE twice while riding LISTEN. Reject a changed LEVEL or confusion between the two GAP positions. Try BURST up with SILENT down and verify the closed monitor.

### Compact · 9 HP · 45.32 × 128.5 mm

Find BURST above SILENT at the right edge. The upper lever changes excitation, the lower changes listening. Fit the lower row first. Drop upper leads between the lower names.

Pair PROBE with LISTEN, SPACE with LISTEN, SILENT with LISTEN. Test both ends of travel.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print at 100%](Compact-print.svg)

### Play · 12 HP · 60.6 × 128.5 mm

SILENT sits below LISTEN. BURST stays left beside the clock control, separating the two GAP choices. Drop the left stack vertically. Read each socket at its right shoulder.

Pair PROBE with LISTEN, SPACE with LISTEN, SILENT with LISTEN. Test both ends of travel.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print at 100%](Play-print.svg)

[Signal diagram](../../C20/P099-B.md) · [Expanded parts](../../C20/P099-B.csv) · [Signal paths and fader directions](study.json) · [Scale review](../review.md)

## Check the front

Both layouts use each listed part once. Switch states read top to bottom. No control name intersects the modeled straight leads. Check oblique bends separately.

| ID | Ink | States | Role | Part |
| --- | --- | --- | --- | --- |
| sLEVEL | LEVEL | — | Raise injected source independently of through audio | PTL30-10R0-103B2 |
| sSPACE | SPACE | — | Stretch burst cycle and gaps together | PTL30-10R0-103B2 |
| sLISTEN | LISTEN | — | Raise probe monitor without changing SEEN | PTL30-10R0-103B2 |
| kFREQ | FREQ | — | Raise triangle frequency toward and through detector band | PTV09A-4025F-B104 |
| kGATE | GATE | — | Increase burst duty fraction | PTV09A-4025F-B104 |
| tBURST | BURST | ON / GAP | Select continuous excitation or timed bursts | 2MS1T1B1M2QES-5 |
| iTHRU | THRU | — | Keep existing path audible during gaps | HYCW-PJ301CM-146B |
| iPROBE | PROBE | — | Listen to return and test near 796 Hz | HYCW-PJ301CM-146B |
| oSEND | SEND | — | Combine THRU and gated injection | HYCW-PJ301CM-146B |
| oMON | MON | — | Rack monitor after LISTEN | HYCW-PJ301CM-146B |
| oSEEN | SEEN | — | Report sustained energy near 796 Hz | HYCW-PJ301CM-146B |
| tSILENT | SILENT | ALL / GAP | Monitor continuously or during injection gaps only | 2MS1T1B1M2QES-5 |

## Limits in mm

Each entry gives actual / required. Span is space remaining inside 105 mm. Feature reports a checked threshold. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | sLEVEL / neighbour · 0.5 / 0.05 | iPROBE / neighbour · 0.8 / 0.05 |
| body | oMON / support · 0.77 / 0.05 | iPROBE / support · 0.95 / 0.05 |
| column | iPROBE / oMON · 15 / 13.68 | iPROBE / oMON · 19 / 13.68 |
| drape | iPROBE / kGATE · 9.27042 / 0.1 | iTHRU / sLEVEL · 8.7 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tSILENT ALL / tSILENT SILENT · 0.6299 / 0.05 | tSILENT ALL / tSILENT SILENT · 0.6299 / 0.05 |
| legend | tBURST ON / tBURST · 0.11475 / 0.05 | tBURST ON / tBURST · 0.11475 / 0.05 |
| motion | kFREQ / sLEVEL · 5.93275 / 0.1 | sLISTEN / tBURST · 6.25 / 0.1 |
| pitch | sLEVEL / sSPACE · 14 / 9.7 | sLEVEL / sSPACE · 13 / 9.7 |
| plug | iPROBE / iTHRU · 4.3 / 0.1 | iTHRU / sLEVEL · 7.85 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kFREQ / kGATE · 0.439089 / 0.1 | kFREQ / tBURST · 0.812233 / 0.1 |
| screw | oSEND / M3-2 · 6.5 / 0.05 | sSPACE / M3-1 · 13.8908 / 0.05 |
| span | iPROBE / sLISTEN · 27.46 / 0 | sSPACE / sLISTEN · 38.9981 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 28.7 / 12 | jack shoulders · 76 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear area alone requires at least 5 HP. Each trial reduces horizontal pitch at fixed height without scaling parts, fingers or letters. A failed row rules out that arrangement only.

### Compact

| HP | Failure | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iPROBE / iTHRU fails column. | iPROBE / iTHRU · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iPROBE / iTHRU fails column. | iPROBE / iTHRU · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kFREQ / kGATE fails reach. | kFREQ / kGATE · -1.81451 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). kFREQ / kGATE fails reach. | kFREQ / kGATE · -0.708815 / 0.1 |

### Play

| HP | Failure | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sLEVEL / sSPACE fails reach. | sLEVEL / sSPACE · -5.637 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sLEVEL / sSPACE fails reach. | sLEVEL / sSPACE · -4.5644 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sLISTEN / tBURST fails reach. | sLISTEN / tBURST · -3.6178 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sLISTEN / tBURST fails reach. | sLISTEN / tBURST · -2.6848 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sLISTEN / tBURST fails reach. | sLISTEN / tBURST · -1.7736 / 0.1 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). sLISTEN / tBURST fails reach. | sLISTEN / tBURST · -0.8334 / 0.1 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kFREQ / tBURST fails reach. | kFREQ / tBURST · -0.02653 / 0.1 |
