# Patch Beacon · A

**Physical hold · hand and bench tests NOT RUN.**

Insert a quiet noise source into EXT, send short bursts through a resonant patch and follow the return with PROBE. Lengthen SPACE until each tail clears. Unplug EXT to hear the local triangle again.

Swapping in noise excites several resonances at once while retaining Core’s timing. FREQ still sets the internal oscillator.

Read the period from the SPACE lamp during clock high. LEVEL and LISTEN respond to positive wiper peaks, even if a later stage closes the sound. SEEN is a separate gate for sustained energy near 796 Hz.

Leave slack for moving PROBE. Send MON to a rack mixer. Preserve headroom for THRU plus injection. BURST up gives continuous sound and down gives gaps. SPACE lengthens the cycle and GATE increases the on fraction.

**Risk.** A leaky normal can leave a pitched whistle under the noise. SEEN still responds to a narrow band.

**Curation.** Choose for comparing filter tails. Confirm substitution with silence before interpreting a noise response.

## Compare at the same height

Compact saves 3 HP against Play and 2 HP against the 10 HP sketch. Follow the source, clock and return in one row. Play drops the return below the other two for live probing.

**Try both.** Keep THRU and SEND fitted. Reseat PROBE twice while adjusting LISTEN, then plug a silent source into EXT. Reject a bumped LEVEL, a caught probe or remaining local tone.

### Compact · 8 HP · 40.3 × 128.5 mm

EXT fits between THRU and PROBE in the upper row. Feed it down between SEND and SEEN. Fit the lower row first. Drop upper leads between the lower names.

Pair PROBE with LISTEN, SPACE with LISTEN. Test both ends of travel.

architecture/dimensions.mdx · project panel table

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print at 100%](Compact-print.svg)

### Play · 11 HP · 55.48 × 128.5 mm

Place the substitute at the very top, so replacing the source need not disturb the lower probe and monitor pair. Drop the left stack vertically. Read each socket at its right shoulder.

Pair PROBE with LISTEN, SPACE with LISTEN. Test both ends of travel.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print at 100%](Play-print.svg)

[Signal diagram](../../C20/P099-A.md) · [Expanded parts](../../C20/P099-A.csv) · [Signal paths and fader directions](study.json) · [Scale review](../review.md)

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
| iEXT | EXT | — | Substitute external noise or other test signal | HYCW-PJ301CM-146B |

## Limits in mm

Each entry gives actual / required. Span is space remaining inside 105 mm. Feature reports a checked threshold. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | tBURST / neighbour · 0.1 / 0.05 | iEXT / neighbour · 0.8 / 0.05 |
| body | iTHRU / support · 0.45 / 0.05 | iEXT / support · 0.95 / 0.05 |
| column | iEXT / oSEEN · 15 / 13.68 | iEXT / iTHRU · 18.4 / 13.68 |
| drape | iPROBE / kGATE · 9.54483 / 0.1 | iEXT / sLEVEL · 8.7 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tBURST ON / tBURST BURST · 0.65675 / 0.05 | sLEVEL LEVEL / oSEND SEND · 0.436 / 0.05 |
| legend | tBURST ON / tBURST · 0.11475 / 0.05 | tBURST ON / tBURST · 0.11475 / 0.05 |
| motion | kFREQ / sLEVEL · 5.93275 / 0.1 | sLISTEN / tBURST · 6.25 / 0.1 |
| pitch | sLEVEL / sSPACE · 14 / 9.7 | sLEVEL / sSPACE · 13 / 9.7 |
| plug | iEXT / iPROBE · 1.7 / 0.1 | iTHRU / sLEVEL · 7.85 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | kFREQ / kGATE · 0.439089 / 0.1 | kFREQ / tBURST · 0.812233 / 0.1 |
| screw | oSEND / M3-2 · 6.57893 / 0.05 | oSEEN / M3-2 · 7.5 / 0.05 |
| span | iPROBE / sLISTEN · 27.5684 / 0 | sSPACE / sLISTEN · 38.9981 / 0 |
| strip | M3 / rail · 2.505 / 0 | M3 / rail · 2.475 / 0 |
| support | jack shoulders · 33.1837 / 12 | jack shoulders · 92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear area alone requires at least 5 HP. Each trial reduces horizontal pitch at fixed height without scaling parts, fingers or letters. A failed row rules out that arrangement only.

### Compact

| HP | Failure | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iEXT / iPROBE fails column. | iEXT / iPROBE · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iEXT / iPROBE fails column. | iEXT / iPROBE · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). kFREQ / kGATE fails reach. | kFREQ / kGATE · -0.877162 / 0.1 |

### Play

| HP | Failure | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sLEVEL / sSPACE fails reach. | sLEVEL / sSPACE · -5.1421 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iPROBE PROBE / kFREQ fails legend. | iPROBE PROBE / kFREQ · -4.6784 / 0.05 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iPROBE PROBE / kFREQ fails legend. | iPROBE PROBE / kFREQ · -4.6784 / 0.05 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). iPROBE PROBE / kFREQ fails legend. | iPROBE PROBE / kFREQ · -4.58084 / 0.05 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iPROBE PROBE / kFREQ fails legend. | iPROBE PROBE / kFREQ · -3.30849 / 0.05 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). iPROBE PROBE / kFREQ fails legend. | iPROBE PROBE / kFREQ · -1.56759 / 0.05 |
