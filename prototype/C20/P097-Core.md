# P097-Core · Pedal Compass

Loop PED to RET, set HPF low, match SEND and BACK, then exchange the two buses with THROW.

**Physical hold · tests NOT RUN.** [Circuit equations and limits](engineering.md#p097) · [BOM](P097-Core-bom.md) · [Expanded CSV](P097-Core.csv)

A 5 V peak voice at full SEND produces 0.455 V unloaded. At 1 kHz, low HPF and unity pedal, full BACK nearly restores 5 V. At centre the two isolated contributions are each about 0.49 of input.

## Signal path

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · analog"]
  path["engine · path · analog"]
  send["front · send · analog"]
  rack -->|"VCC, VEE, GND, +REF, -REF · supply"| hands
  rack -->|"VCC, VEE, GND, +REF, -REF · protected supplies"| path
  hands -->|"VCC VEE GND · supply"| send
  hands -->|"feed · pedal level"| send
  hands -->|"IN, W, GND · rack audio"| path
  hands -->|"THROW, MOVE, GND · control"| path
  path -->|"MAIN, CUE, GND · exchange buses"| send
```

| Block | Purpose | Implementation | Instances |
| --- | --- | --- | --- |
| rack | Protect the rack and derive VCC, VEE, GND, +REF, -REF | Shrouded entry with power, reference | 20 |
| hands | Read IN, RET, MOVE, SEND, BACK, THROW, HPF, PHASE | Buffered send, return high pass, polarity and comparison | 49 |
| path | Exchange dry and wet without disturbing pedal calibration | Piecewise control voltages, four exponential gain cells and two summing receivers | 70 |
| send | Drive PED, MAIN, CUE | 1.5 kΩ outside fast feedback, tip sensing on slow CV only | 12 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, NC |
| mate8 | mate8.plug ↔ mate8.socket | IN, W, GND |
| mate11 | mate11.plug ↔ mate11.socket | THROW, MOVE, GND |
| mate14 | mate14.plug ↔ mate14.socket | MAIN, CUE, GND |

## Conditions and response

| Condition | Response |
| --- | --- |
| Timing | Coupling poles settle before calibration. Move THROW continuously. Wait 40 ms after a lever change and allow clicks at transitions. |
| Startup | Lower levels and ignore output until both rails settle for two seconds, then apply the test signal. |
| Reset | No stored state. Lower SEND before repatching and allow five seconds for the unloaded coupling capacitor to discharge. |
| Simultaneous | MOVE and THROW average. At the normal they track together. A plugged zero halves the travel. PHASE reverses only the return. |
| Clipping | Keep BACK × RET × 11 below 5 V peak. Excess or bipolar MOVE can cause unintended gain and clipping before the jack. Remove MOVE and lower BACK. |
| Inactive | Empty RET removes wet. At full wet MAIN is then quiet apart from leakage. The send stays live in ordinary operation. |
| Failure | A return hotter than expected can saturate before either bus fades it down. Discard observations made during a short or rail loss. |
| Recovery | Remove the fault, discharge, restart and repeat the rejection test with a known source. |
| Impedance | Keep the return capacitor and calibrated faders beside their buffers. Cross audio and position to the VCA receivers. Return both buses at low impedance. |
| Depth with cable | Two boards. 10 mm front shoulder, 12 mm posts, about 43.3 mm to plug and 53 mm with bend. Allow 5 mm more while cable and mate engagement remain unverified. |

## Panel interface

Each legend retains the source ID and role. Switch order follows throws 3 then 1. Check physical orientation on a sample.

| ID | Legend | Role | Priority | Action | Span | Normal | Load | States or lamp | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iIN | IN | input | patch | Dry source and pedal feed | ±5 V | 0 V | 1 MΩ | — | iIN.panel |
| iRET | RET | input | patch | AC-couple pedal output | ±0.45 V nominal, ±5 V at reduced BACK | 0 V | 1 MΩ | — | iRET.panel |
| iMOVE | MOVE | input | patch | Average external position with THROW | 0…5 V | THROW via 1 kΩ | 1 MΩ | — | iMOVE.panel |
| oPED | PED | output | patch | AC send to high impedance pedal | ±0.455 V nominal | Driven, silent without excitation | 1.5 kΩ series, ≥100 kΩ and ≤1 nF cable | — | partoPED |
| oMAIN | MAIN | output | patch | Dry to return bus | ±5 V nominal | Driven, silent without excitation | 1.5 kΩ series, ≥100 kΩ and ≤1 nF cable | — | oMAIN.panel |
| oCUE | CUE | output | patch | Return to comparison bus | ±5 V nominal | Driven, silent without excitation | 1.5 kΩ series, ≥100 kΩ and ≤1 nF cable | — | oCUE.panel |
| sSEND | SEND | unipolar fader | secondary | Raise pedal excitation | 0…1/11 of IN | As set, up increases | 10 kΩ linear | Red follows positive wiper peaks at 1 mA per 2.2 V, dark on negative swings | partsSEND |
| sBACK | BACK | unipolar fader | secondary | Bring filtered return to rack level | 0…11× RET | As set, up increases | 10 kΩ linear | Red follows positive wiper peaks at 1 mA per 2.2 V, dark on negative swings | partsBACK |
| sTHROW | THROW | unipolar fader | live | Move MAIN toward wet and CUE toward comparison | 0…5 V | As set, up increases | 10 kΩ linear | Red follows setting up to 2.3 mA, before arbitration | sTHROW.panel |
| kHPF | HPF | continuous | secondary | Raise return bass cutoff | 14.5…159 Hz | As set, clockwise increases | 100 kΩ continuous | — | partkHPF |
| tPHASE | PHASE | two-state toggle | setup | Keep or invert return | positive / negative | As set, throw 3 then 1 | 1 MΩ break return plus high impedance receiver | NOR → INV | parttPHASE |

## Calculated limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Loop peak | 5 / 11 × 100/101.5 × 11 × 100/101.5 | 4.853308743235702 V | Two 100 kΩ terminations, direct polarity, ignore small coupling loss |
| Lamp allowance | 3 × 5.3/2.178 | 7.3003 mA | Peak per positive wiper or clock high. Reserve 2.44 mA per lamp |
| Reference load limit | 2 | 2 mA | Allocation for divider tracks, inverter and bias arms. Verify against 10 mA capability |
| Analog packages | 10 × 6 + 1 × 8 | 68.0 mA | Allowance per rail, in order of OPA4197IPWR, SSI2164S-TU |
| Opposed fault | 24²/1485 | 0.3879 W | Single tip, 1% minimum limit, check duration and temperature |
| Positive rail | analog + logic + reference load + lamp reserve + comparator pairs + processor + 12 | 89.32 mA | 12 mA for reference IC, signal currents, cables and control networks. Check the sum at full signal |
| Negative rail | analog + lamp reserve + 12 | 87.32 mA | Includes dark return paths. No positive-only regulator loads |

## Rejection test

A return hotter than expected can saturate before either bus fades it down.

Measure a 5 V peak 1 kHz loop into 100 kΩ and a known mono pedal. Check both endpoints, centre with both polarities and a 0 V MOVE plug.

Proposed acceptance — With loopback, PED stays below 0.50 V peak, full BACK recovers within 8% of unity, opposite leakage stays below −50 dB with independent sources. Reversing return polarity must deepen centre cancellation.

## Package audit

151 proposed instances across 127 assembly-unconfirmed groups. Open manufacturer or suffix evidence covers 1206L016WR, 2MS1T1B1M2QES-5, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85. See the CSV for consequences, remaining gaps and next checks.

| Package | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/iIN sense follower, local feedback · 7/6/5 hands/iRET sense follower, local feedback · 8/9/10 hands/iMOVE sense follower, local feedback · 14/13/12 send/oMAIN plus audio, unity feedback before limit | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/oCUE plus audio, unity feedback before limit · 7/6/5 hands/sTHROW plus wiper, minus E, drive B | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsamp1 | 1/2/3 THROW from + THROW wiper and − THROW unity feedback · 7/6/5 SEND from + SEND wiper and − SEND unity feedback · 8/9/10 SEND B from + SEND and − SEND E · 14/13/12 feed from + attenuated and − feed unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3 wetAC from + HP tap and − wetAC unity feedback · 7/6/5 BACK from + BACK wiper and − BACK unity feedback · 8/9/10 BACK B from + BACK and − BACK E · 14/13/12 wet from + BACK and − wet return | — | handsamp2VCC, handsamp2VEE |
| handsamp3 | 1/2/3 reverse from + GND and − polarity node · 7/6/5 W from + wet selected and − W unity feedback | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsamp3VCC, handsamp3VEE |
| pathamp1 | 1/2/3 position from + position tap and − position unity feedback · 7/6/5 u from + position and − u unity feedback · 8/9/10 backward from + GND and − backward virtual ground · 14/13/12 bias from + bias tap and − bias unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 drybend drive from + GND and − drybend virtual ground · 7/6/5 drybend from + drybend diode node and − drybend unity feedback · 8/9/10 drynegative from + GND and − drynegative virtual ground · 14/13/12 dryCV from + GND and − dryCV virtual ground | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 wetbend drive from + GND and − wetbend virtual ground · 7/6/5 wetbend from + wetbend diode node and − wetbend unity feedback · 8/9/10 wetnegative from + GND and − wetnegative virtual ground · 14/13/12 wetCV from + GND and − wetCV virtual ground | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 main from + GND and − main summing node · 7/6/5 MAIN from + GND and − MAIN virtual ground · 8/9/10 cue from + GND and − cue summing node · 14/13/12 CUE from + GND and − CUE virtual ground | — | pathamp4VCC, pathamp4VEE |
| pathquad1 | 2/3/4 direct current input, VC dryCV, current into main summing node · 7/6/5 return current input, VC wetCV, current into main summing node · 10/11/12 cueDry current input, VC wetCV, current into cue summing node · 15/14/13 cueWet current input, VC dryCV, current into cue summing node | — | pathquad1VCC, pathquad1VEE |

## Outside the fitted count

| Class | Item | Count |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 1 |
| finish | Black jack nuts | 3 |
| finish | Red jack nuts | 3 |
| finish | Silver 6 × 9 × 0.5 mm washers | 6 |
| finish | Toggle nut sets | 1 |
| finish | Toggle washers | 1 |
| finish | 1.4 mm toggle spacers | 1 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
