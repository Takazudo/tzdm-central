# Latency Window · Core

**Physical hold · hand and bench tests NOT RUN.**

Feed a variable delay. Set OPEN, CLOSE and WAIT to 10, 20 and 40 ms. Listen for GOOD with a 15 ms return. Lower CLOSE to 14 ms and launch again to hear LATE. Disconnect BACK and launch once more for MISS.

One report per accepted launch distinguishes an early return from an absent one. The endpoints belong to GOOD and a return exactly on the later deadline still counts as LATE.

Read OPEN and CLOSE together, then glance across the gap at WAIT. Red brightness tracks the three raw settings. CLOSE cannot fall below OPEN and WAIT stays at least 1 ms above CLOSE. The lamps do not show those clamps.

Split an external launch to START and the device, then return its pulse to BACK. Set THR while quiet. Let the window settle before launch. For a fresh trial allow at least 100 ms from launch and 2 ms low on the inputs. A busy START is ignored.

**Risk.** A stale edge can pose as the next reply. Real threshold skew makes near-boundary classifications uncertain.

**Curation.** Choose for sorting responses directly into trigger lanes. Check the returned edges with a common clock.

## Compare at the same height

Compact saves 3 HP against Play and 3 HP against the 12 HP sketch. Scan one ordered row for the result. Play isolates WAIT more strongly but turns the event order vertical.

**Try both.** Fit all four event leads in order. Move CLOSE toward OPEN while watching the WAIT mark. Reject any movement of WAIT. Restore CLOSE to 20 ms and reconnect BACK. Check OPEN at 10 ms and WAIT at 40 ms. On separate launches, try returns of 9, 15, 25 and 41 ms. Expect EARLY, GOOD, LATE and MISS respectively. Reject crossed outputs or a second report after MISS.

### Compact · 9 HP · 45.32 × 128.5 mm

Read four events from left to right under START and BACK. WAIT starts lower across a conspicuous gap. Fit the lower row first. Drop upper leads between the lower names.

Pair OPEN with CLOSE, CLOSE with WAIT. Test both ends of travel.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print at 100%](Compact-print.svg)

### Play · 12 HP · 60.6 × 128.5 mm

The deadline sits down and right of the paired edges. Read the four reports down the column after BACK. Drop the left stack vertically. Read each socket at its right shoulder.

Pair OPEN with CLOSE, CLOSE with WAIT. Test both ends of travel.

architecture/dimensions.mdx · project panel table

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print at 100%](Play-print.svg)

[Signal diagram](../../C20/P100-Core.md) · [Expanded parts](../../C20/P100-Core.csv) · [Signal paths and fader directions](study.json) · [Scale review](../review.md)

## Check the front

Both layouts use each listed part once. Switch states read top to bottom. No control name intersects the modeled straight leads. Check oblique bends separately.

| ID | Ink | States | Role | Part |
| --- | --- | --- | --- | --- |
| iSTART | START | — | Tap the outgoing launch, one outstanding test | HYCW-PJ301CM-146B |
| iBACK | BACK | — | Classify first return edge | HYCW-PJ301CM-146B |
| oEARLY | EARLY | — | Before OPEN | HYCW-PJ301CM-146B |
| oGOOD | GOOD | — | Within inclusive window | HYCW-PJ301CM-146B |
| oLATE | LATE | — | After CLOSE through deadline | HYCW-PJ301CM-146B |
| oMISS | MISS | — | No return through WAIT | HYCW-PJ301CM-146B |
| sOPEN | OPEN | — | Raise first acceptable delay | PTL30-10R0-103B2 |
| sCLOSE | CLOSE | — | Raise last acceptable delay | PTL30-10R0-103B2 |
| sWAIT | WAIT | — | Extend final deadline | PTL30-10R0-103B2 |
| kTHR | THR | — | Raise the live input switching threshold | PTV09A-4025F-B104 |

## Limits in mm

Each entry gives actual / required. Span is space remaining inside 105 mm. Feature reports a checked threshold. See the [screen assumptions](../../panel-tools/README.md).

| Screen | Compact | Play |
| --- | --- | --- |
| adjacent | oEARLY / neighbour · 0.2 / 0.05 | iBACK / neighbour · 0.8 / 0.05 |
| body | oEARLY / support · 0.35 / 0.05 | iBACK / support · 0.95 / 0.05 |
| column | iBACK / oLATE · 15 / 13.68 | iBACK / iSTART · 18.4 / 13.68 |
| drape | iSTART / kTHR · 16.0668 / 0.1 | iBACK / sOPEN · 8.7 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | sOPEN OPEN / sCLOSE CLOSE · 4.0764 / 0.05 | sOPEN OPEN / oEARLY EARLY · 0.436 / 0.05 |
| legend | iSTART START / iSTART · 0.6572 / 0.05 | iSTART START / iSTART · 0.751969 / 0.05 |
| motion | sCLOSE / sOPEN · 5.3 / 0.1 | sCLOSE / sOPEN · 6.3 / 0.1 |
| pitch | sCLOSE / sOPEN · 12 / 9.7 | sCLOSE / sOPEN · 13 / 9.7 |
| plug | oLATE / oMISS · 0.25 / 0.1 | iBACK / sOPEN · 7.85 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | oLATE / oMISS · 0.25 / 0.1 | sCLOSE / sOPEN · 2 / 0.1 |
| screw | oEARLY / M3-2 · 6.5 / 0.05 | oMISS / M3-2 · 7.5 / 0.05 |
| span | sCLOSE / sWAIT · 58.0293 / 0 | sCLOSE / sWAIT · 36.7999 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.495 / 0 |
| support | jack shoulders · 34.9 / 12 | jack shoulders · 92 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear area alone requires at least 5 HP. Each trial reduces horizontal pitch at fixed height without scaling parts, fingers or letters. A failed row rules out that arrangement only.

### Compact

| HP | Failure | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). oEARLY / oGOOD fails column. | oEARLY / oGOOD · 0 / 13.68 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). oEARLY / oGOOD fails column. | oEARLY / oGOOD · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). oGOOD / oLATE fails column. | oGOOD / oLATE · 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). oLATE / oMISS fails column. | oLATE / oMISS · 0 / 13.68 |

### Play

| HP | Failure | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). sCLOSE / sOPEN fails reach. | sCLOSE / sOPEN · -5.637 / 0.1 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). sCLOSE / sOPEN fails reach. | sCLOSE / sOPEN · -4.5644 / 0.1 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sCLOSE / sOPEN fails reach. | sCLOSE / sOPEN · -3.4575 / 0.1 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sCLOSE / sOPEN fails reach. | sCLOSE / sOPEN · -2.3548 / 0.1 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sCLOSE / sOPEN fails reach. | sCLOSE / sOPEN · -1.2779 / 0.1 |
| 10 | same bank at reduced pitch, 50.5 mm (architecture/dimensions.mdx · project panel table). sCLOSE / sOPEN fails reach. | sCLOSE / sOPEN · -0.1666 / 0.1 |
| 11 | same bank at reduced pitch, 55.48 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iSTART START / sOPEN fails legend. | iSTART START / sOPEN · 0 / 0.05 |
