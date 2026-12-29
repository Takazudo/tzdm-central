# Patch Beacon · Core

**Physical hold · hand and bench tests NOT RUN.**

Pass a quiet phrase through THRU. Add a low triangle at LEVEL, choose gaps and stretch SPACE. Take SEND through a filter, move PROBE from its input to its output and raise LISTEN. Compare the returning bursts on MON.

The return can be auditioned while the source stays fixed. Core leaves the whole attack available for tracing a missing stage.

Read the period from the SPACE lamp during clock high. LEVEL and LISTEN respond to positive wiper peaks, even if a later stage closes the sound. SEEN is a separate gate for sustained energy near 796 Hz.

Leave slack for moving PROBE. Send MON to a rack mixer. Preserve headroom for THRU plus injection. BURST up gives continuous sound and down gives gaps. SPACE lengthens the cycle and GATE increases the on fraction.

**Risk.** Local bleed can raise SEEN with PROBE open. An off-band tone can also pass unheard by the detector.

**Curation.** Start here for tracing. Check the open-probe baseline at maximum injection before trusting an activity indication.

## Compare at the same height

Compact saves 3 HP against Play and 2 HP against the 10 HP sketch. Follow the source, clock and return in one row. Play drops the return below the other two for live probing.

**Try both.** Fit THRU and SEND. Mark LEVEL and reconnect PROBE twice while working LISTEN. Reject a moved mark or blocked grip. With THRU quiet, check for low SEEN at open PROBE, then loop back near 796 Hz.

### Compact · 8 HP · 40.3 × 128.5 mm

PROBE enters above the gap between SEEN and MON. Reach down from LISTEN to its right-hand monitor. Fit the lower row first. Drop upper leads between the lower names.

Pair PROBE with LISTEN, SPACE with LISTEN. Test both ends of travel.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print at 100%](Compact-print.svg)

### Play · 11 HP · 55.48 × 128.5 mm

PROBE starts the return section below SEND. The lowered LISTEN stroke is separated from the upper source pair. Drop the left stack vertically. Read each socket at its right shoulder.

Pair PROBE with LISTEN, SPACE with LISTEN. Test both ends of travel.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print at 100%](Play-print.svg)

[Signal diagram](../../C20/P099-Core.md) · [Expanded parts](../../C20/P099-Core.csv) · [Signal paths and fader directions](study.json) · [Scale review](../review.md)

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

## Limits in mm

Each entry gives actual / required. Span is space remaining inside 105 mm. Feature reports a checked threshold. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | tBURST / neighbour · 0.1 / 0.05 | iPROBE / neighbour · 0.8 / 0.05 |
| body | oMON / support · 0.77 / 0.05 | iPROBE / support · 0.95 / 0.05 |
| column | iPROBE / oMON · 15 / 13.68 | iPROBE / oMON · 19 / 13.68 |
| drape | iPROBE / kGATE · 9.27042 / 0.1 | iTHRU / sLEVEL · 8.7 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tBURST ON / tBURST BURST · 0.65675 / 0.05 | tBURST ON / tBURST BURST · 0.65675 / 0.05 |
| legend | tBURST ON / tBURST · 0.11475 / 0.05 | tBURST ON / tBURST · 0.11475 / 0.05 |
| motion | kFREQ / sLEVEL · 5.93275 / 0.1 | sLISTEN / tBURST · 6.25 / 0.1 |
| pitch | sLEVEL / sSPACE · 14 / 9.7 | sLEVEL / sSPACE · 13 / 9.7 |
| plug | iPROBE / iTHRU · 4.3 / 0.1 | iTHRU / sLEVEL · 7.85 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kFREQ / kGATE · 0.439089 / 0.1 | kFREQ / tBURST · 0.812233 / 0.1 |
| screw | oSEND / M3-2 · 6.5 / 0.05 | sSPACE / M3-1 · 10.5944 / 0.05 |
| span | iPROBE / sLISTEN · 27.46 / 0 | sSPACE / sLISTEN · 38.9981 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 28.7 / 12 | jack shoulders · 76 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear area alone requires at least 5 HP. Each trial reduces horizontal pitch at fixed height without scaling parts, fingers or letters. A failed row rules out that arrangement only.

### Compact

| HP | Failure | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iPROBE / iTHRU fails column. | iPROBE / iTHRU · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). kFREQ / kGATE fails reach. | kFREQ / kGATE · -2.10617 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kFREQ / kGATE fails reach. | kFREQ / kGATE · -0.877162 / 0.1 |

### Play

| HP | Failure | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sLEVEL / sSPACE fails reach. | sLEVEL / sSPACE · -5.1421 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sLISTEN / tBURST fails reach. | sLISTEN / tBURST · -4.0519 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sLISTEN / tBURST fails reach. | sLISTEN / tBURST · -3.0288 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sLISTEN / tBURST fails reach. | sLISTEN / tBURST · -2.0097 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sLISTEN / tBURST fails reach. | sLISTEN / tBURST · -1.0144 / 0.1 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). kFREQ / tBURST fails reach. | kFREQ / tBURST · -0.078094 / 0.1 |
