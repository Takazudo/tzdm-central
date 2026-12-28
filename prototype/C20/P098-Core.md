# P098-Core · Leak Finder

Split a clean 1 kHz sine into A and B. Match LEVEL and FINE with RESID low, then raise only the error.

**Physical hold · tests NOT RUN.** [Circuit equations and limits](engineering.md#p098) · [BOM](P098-Core-bom.md) · [Expanded CSV](P098-Core.csv)

At 2 V peak on A and 1.99 V on adjusted B the 10 mV residual becomes approximately 110 mV before jack loss at full RESID. A 0.5% positive trim of B nearly removes it.

## Signal path

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · analog"]
  path["engine · path · analog"]
  send["front · send · analog"]
  rack -->|"VCC, VEE, GND · supply"| hands
  rack -->|"VCC, VEE, GND · protected supplies"| path
  hands -->|"VCC VEE GND · supply"| send
  hands -->|"A, matchedB, GND · comparison pair"| path
  path -->|"error, reference, GND · isolated monitor feeds"| hands
  hands -->|"residue → NULL, REF → MATCH · audio"| send
```

| Block | Purpose | Implementation | Instances |
| --- | --- | --- | --- |
| rack | Protect the rack and derive VCC, VEE, GND | Shrouded entry with power | 8 |
| hands | Read LEVEL, FINE, FLIP, RESID, REF, A, B | Signed trim, polarity, bridge monitor scaling and residual feedback limiter | 43 |
| path | Measure A minus the corrected second path | Matched four-arm bridge, low-offset dual amplifier and two separate monitors | 6 |
| send | Drive NULL, MATCH | 1.5 kΩ outside fast feedback, tip sensing on slow CV only | 4 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate5 | mate5.plug ↔ mate5.socket | A, matchedB, GND |
| mate8 | mate8.plug ↔ mate8.socket | error, reference, GND |

## Conditions and response

| Condition | Response |
| --- | --- |
| Timing | Match a steady sine after one second. Reduce RESID before FLIP. Let contact bounce end and trim again. |
| Startup | Lower levels and ignore output until both rails settle for two seconds, then apply the test signal. |
| Reset | Continuous analog comparison. Remove large errors and check baseline after overload. |
| Simultaneous | Apply LEVEL and FINE together, then polarity. REF always monitors A, so changing REF does not move the null. |
| Clipping | Feedback diodes reduce residual gain toward one on large errors. They do not clamp the output to a fixed voltage. Lower inputs before large polarity steps. |
| Inactive | Empty A leaves inverted corrected B. Empty B leaves A. Both empty leave offsets and noise. |
| Failure | Path phase can dominate the matched bridge and mimic distortion. Discard observations made during a short or rail loss. |
| Recovery | Remove the fault, discharge, restart and repeat the rejection test with a known source. |
| Impedance | Keep FINE and LEVEL on front. Cross matched buffered sources. Preserve short bridge connections on engine and return isolated monitor feeds. |
| Depth with cable | Two boards. 10 mm front shoulder, 12 mm posts, about 43.3 mm to plug and 53 mm with bend. Allow 5 mm more while cable and mate engagement remain unverified. |

## Panel interface

Each legend retains the source ID and role. Switch order follows throws 3 then 1. Check physical orientation on a sample.

| ID | Legend | Role | Priority | Action | Span | Normal | Load | States or lamp | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kLEVEL | LEVEL | continuous | secondary | Match test B against A | 0…2× B | As set, clockwise increases | 100 kΩ continuous | — | partkLEVEL |
| bFINE | FINE | centre click | live | Trim B around a real zero correction at the click | −2…+2% of B | As set, clockwise increases | 10 kΩ linear | — | partbFINE |
| tFLIP | FLIP | two-state toggle | setup | Keep or invert scaled B | positive / negative | As set, throw 3 then 1 | 1 MΩ break return plus high impedance receiver | NOR → INV | parttFLIP |
| sRESID | RESID | unipolar fader | live | Raise monitored error, trim down before patching | 0…11× small signal | As set, up increases | 10 kΩ linear | Red follows positive wiper peaks at 1 mA per 2.2 V, dark on negative swings | partsRESID |
| sREF | REF | unipolar fader | secondary | Scale A independently at MATCH | 0…100% | As set, up increases | 10 kΩ linear | Red follows positive wiper peaks at 1 mA per 2.2 V, dark on negative swings | partsREF |
| iA | A | input | patch | Reference path | ±2 V calibration, ±5 V max | 0 V | 1 MΩ | — | iA.panel |
| iB | B | input | patch | Path under test | ±2 V calibration, ±5 V at reduced gain | 0 V | 1 MΩ | — | iB.panel |
| oNULL | NULL | output | patch | Limited monitor of A minus adjusted B | ±5 V working ceiling | Driven, silent without excitation | 1.5 kΩ series, ≥100 kΩ and ≤1 nF cable | — | oNULL.panel |
| oMATCH | MATCH | output | patch | Reference monitor from A via REF | ±5 V | Driven, silent without excitation | 1.5 kΩ series, ≥100 kΩ and ≤1 nF cable | — | oMATCH.panel |

## Calculated limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Array common-mode term | 2 × 0.005/100 × 11 × 1000 | 1.1 mV | A grade, ideal balanced source, excludes offsets, phase and trim |
| Lamp allowance | 2 × 5.3/2.178 | 4.8669 mA | Peak per positive wiper or clock high. Reserve 2.44 mA per lamp |
| Analog packages | 4 × 6 + 1 × 3 | 27.0 mA | Allowance per rail, in order of OPA4197IPWR, OPA2197IDR |
| Opposed fault | 24²/1485 | 0.3879 W | Single tip, 1% minimum limit, check duration and temperature |
| Positive rail | analog + logic + reference load + lamp reserve + comparator pairs + processor + 12 | 43.88 mA | 12 mA for reference IC, signal currents, cables and control networks. Check the sum at full signal |
| Negative rail | analog + lamp reserve + 12 | 43.88 mA | Includes dark return paths. No positive-only regulator loads |

## Rejection test

Path phase can dominate the matched bridge and mimic distortion.

Use two equal buffered 2 V peak feeds. Minimise at 1 kHz, measure 100 Hz to 10 kHz, reverse B and restore with FLIP.

Proposed acceptance — After trim at 1 kHz the fundamental at full RESID is under 22 mV peak. MATCH holds its amplitude as RESID changes. Record wideband degradation.

## Package audit

61 proposed instances across 49 assembly-unconfirmed groups. Open manufacturer or suffix evidence covers 1206L016WR, 2MS1T1B1M2QES-5, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85. See the CSV for consequences, remaining gaps and next checks.

| Package | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| pool.front.amp.1 | 1/2/3 hands/iA sense follower, local feedback · 7/6/5 hands/iB sense follower, local feedback · 8/9/10 send/oNULL plus audio, unity feedback before limit · 14/13/12 send/oMATCH plus audio, unity feedback before limit | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| handsamp1 | 1/2/3 corrected from + B and − corrected unity feedback · 7/6/5 coarseBuffer from + coarse and − coarseBuffer unity feedback · 8/9/10 mirror from + GND and − mirror node · 14/13/12 trim from + fine and − trim unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3 inverted from + GND and − scale node · 7/6/5 positive from + GND and − sign return · 8/9/10 matchedB from + signed tap and − matchedB unity feedback · 14/13/12 REF from + REF wiper and − REF unity feedback | — | handsamp2VCC, handsamp2VEE |
| handsamp3 | 1/2/3 REF B from + REF and − REF E · 7/6/5 RESID from + RESID wiper and − RESID unity feedback · 8/9/10 RESID B from + RESID and − RESID E · 14/13/12 residue from + RESID and − gain node | — | handsamp3VCC, handsamp3VEE |
| pathdual1 | 1/2/3 error from bridge plus and minus · 7/6/5 reference follows A for the monitor | — | pathdual1VCC, pathdual1VEE |

## Outside the fitted count

| Class | Item | Count |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 |
| finish | Black jack nuts | 2 |
| finish | Red jack nuts | 2 |
| finish | Silver 6 × 9 × 0.5 mm washers | 4 |
| finish | Toggle nut sets | 1 |
| finish | Toggle washers | 1 |
| finish | 1.4 mm toggle spacers | 1 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
