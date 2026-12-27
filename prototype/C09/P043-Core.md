# P043-Core · Phase Ladder

Bring TAP4 alone into WET, then pair DRY with TAP2 on MIX to sweep a cancellation.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p043) · [Grouped population](P043-Core-bom.md) · [Per-instance CSV](P043-Core.csv)

## Playing states

Integrate the sum of the input and the negative low-pass result. Recover minus input minus twice that result, then take each even stage through its own buffer. The three tap contributions remain in phase order. Matched DRY and TAP2 cancel at the first common corner.

| Condition | Response |
| --- | --- |
| Timing | Continuous sweep. Each pole settles to 1% in about 4.6/(2πf). Allow at least 50 ms after a corner step before evaluating cancellations. |
| Startup | Six local feedback paths establish the capacitor states. Start with taps down, settle at mid sweep and then raise one at a time. |
| Reset | Power cycle only. The three tap contributions remain in phase order. Matched DRY and TAP2 cancel at the first common corner. |
| Simultaneous | F-CV changes every pair, SPREAD offsets the second and third pair. DRY never enters WET. |
| Clipping | A large sweep or coherent transient can overload a subtractor. Reduce signal and sweep range, then check unity through each tap. |
| Inactive | Closed returns remove that tap from both sums without breaking the phase chain. DRY alone remains available on MIX. |
| Failure | Integrator excess phase makes the later all-pass copies change amplitude. |
| Recovery | Remove fault, discharge both reservoirs, reapply both rails and repeat startup with outputs muted. Verify steady state before patching. |
| Impedance | Keep timing, storage and summing nodes on the engine. Raw wipers terminate on the front. Only driven signals cross with their listed returns. |
| Depth with cable | 10 mm shoulder, 12 mm stack, estimated 43.3 mm through plug. Reserve 53…58 mm including bend. Engagement and cable unknown. |

## Signal flow

```text
SWEEP + F-CV → common pole control → SPREAD offsets for pairs 2, 3
IN → stages 1, 2 → stage 3 → stage 4 → stages 5, 6
2, 4, 6 → buffers → TAP2, TAP4, TAP6
numbered returns → wet sum → WET
IN → DRY → scaled dry + wet sum → MIX
```

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  send["front · send · analog"]
  path["engine · path · analog"]
  rack -->|"VCC · supply"| hands
  rack -->|"VEE · supply"| hands
  rack -->|"GND · supply"| hands
  rack -->|"+REF · supply"| hands
  rack -->|"-REF · supply"| hands
  rack -->|"GND · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC VEE GND ±REF · supply"| path
  hands -->|"DRY · buffered input or wiper"| path
  hands -->|"TAP2 · buffered input or wiper"| path
  hands -->|"TAP4 · buffered input or wiper"| path
  hands -->|"TAP6 · buffered input or wiper"| path
  hands -->|"SWEEP · buffered input or wiper"| path
  hands -->|"SPREAD · buffered input or wiper"| path
  hands -->|"IN · buffered input or wiper"| path
  hands -->|"F-CV · buffered input or wiper"| path
  path -->|"branch2 · buffered returns"| hands
  path -->|"branch4 · buffered returns"| hands
  path -->|"branch6 · buffered returns"| hands
  path -->|"MIX · pre-driver"| send
  path -->|"WET · pre-driver"| send
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Limit rail faults and supply both boards | Shrouded bus, Schottkys, PTCs, reservoirs, REF5050 and precision inverter | 20 |
| hands | Read the patch and playing surface | Protected followers, buffered tracks and independent red lamp returns | 42 |
| send | Isolate patch cables | Local feedback before each 1.5 kΩ limit | 8 |
| path | Interfere dry sound with selected phase copies | Six 2164 integrators and subtractors → three tap buffers → independent audio faders → attenuated wet and dry sums | 142 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate8 | mate8.plug ↔ mate8.socket | DRY, TAP2, TAP4 |
| mate11 | mate11.plug ↔ mate11.socket | TAP6, SWEEP, SPREAD |
| mate14 | mate14.plug ↔ mate14.socket | IN, F-CV, NC |
| mate16 | mate16.plug ↔ mate16.socket | branch2, branch4, branch6 |
| mate19 | mate19.plug ↔ mate19.socket | MIX, WET, NC |

## Surface and normals

Legends retain their source text. Only centre clicks are signed. Switch legends are ordered open then grounded.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sDRY | DRY | unipolar fader | live | Bring the original into MIX | 0…1 travel | Live position, up increases | High impedance wiper follower | Red follows positive wiper excursions, dark without a positive contribution | partsDRY |
| sTAP2 | TAP2 | unipolar fader | live | Raise the buffered stage 2 return | 0…1 travel | Live position, up increases | High impedance wiper follower | Red follows positive wiper excursions, dark without a positive contribution | partsTAP2 |
| sTAP4 | TAP4 | unipolar fader | live | Raise the buffered stage 4 return | 0…1 travel | Live position, up increases | High impedance wiper follower | Red follows positive wiper excursions, dark without a positive contribution | partsTAP4 |
| sTAP6 | TAP6 | unipolar fader | live | Raise the buffered stage 6 return | 0…1 travel | Live position, up increases | High impedance wiper follower | Red follows positive wiper excursions, dark without a positive contribution | partsTAP6 |
| sSWEEP | SWEEP | unipolar fader | live | Raise all six corners together | about 458 Hz…2.62 kHz | Live position, up increases | High impedance wiper follower | Red tracks manual wiper. External modulation excluded | frontsSWEEP.panel |
| kSPREAD | SPREAD | continuous | secondary | Lower the last four corners in two steps | 0…about 1.7 octaves | Live position, clockwise increases | High impedance wiper follower | — | frontkSPREAD.panel |
| iIN | IN | input | patch | Excite all six sections unless split | ±3 V audio, DC coupled | 0 V | 1 MΩ tip, 4.7 kΩ protection | — | frontiIN.panel |
| iF-CV | F-CV | input | patch | Raise the common corner | ±2 V | 0 V | 1 MΩ tip, 4.7 kΩ protection | — | frontiF-CV.panel |
| oMIX | MIX | output | patch | Sum dry and active taps | ±6 V design ceiling | Zero for silence after settling, allow offset | 1.5 kΩ source into ≥100 kΩ, ≤1 nF | — | frontoMIX.panel |
| oWET | WET | output | patch | Sum the three numbered returns alone | ±6 V design ceiling | Zero for silence after settling, allow offset | 1.5 kΩ source into ≥100 kΩ, ≤1 nF | — | frontoWET.panel |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Open pole | 1/(2π × 51 kΩ × 1 nF) | 3120.685 Hz | Cell gain unity |
| Equal-corner notch | 3120.685 × 10^(−0.3/0.66) | 1095.73234 Hz | Half sweep, no CV, spread zero. Inverted TAP2 changes cancellation to addition |
| TAP4 return | 3 × 22/100 | 0.66 V peak | One fully open tap, before cable |
| Aligned limit | 4 × 3 × 22/100 | 2.64 V peak | Coherent worst case without transient peaking |
| Positive reference | 5 × .625 + 1 × .063 + 0 × 1.25 + 1.1 | 4.288 mA | Pessimistic full track loads including signal pots, inverter and 1 mA local allocation |
| Integral lamps | 5 × 2.31 | 11.55 mA | 5.01 V on 2.178 kΩ, allow 6 V on RASP |
| 5 V feed | No regulator | 0 mA | 7 mA regulator, 2 mA switching and control reserve, collector loads and optional HOLD gate |
| Positive rail | 45 + 11.55 + 4.288 + 1.2 + 0 + 0 + 6 | 68.038 mA | Dual supply packages, lamps, tracks, reference IQ, logic, comparator packages and drive reserve |
| Negative rail | 45 + 8 | 53.0 mA | Dual supply packages and sink reserve |
| Hot rail margin | 96 − max(positive, negative) | 27.962 mA | Continuous screen only. Recheck hot PTC resistance and combined faults |

## Rejection experiment

Integrator excess phase makes the later all-pass copies change amplitude.

With SPREAD zero sweep a 3 V tone over 100 Hz…4 kHz. Check TAP4 alone, then set equal DRY and TAP2 and move SWEEP.

Proposed pass condition. WET stays within 1.5 dB of 0.65 V peak. Require a ≥15 dB moving notch near 1.1 kHz at half SWEEP.

## Package audit

212 proposed fitted instances across 188 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| ref.ic | 1 reference | — | ref.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/ref invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontsSWEEP plus wiper, minus E, drive B · 7/6/5 hands/frontkSPREAD unity wiper buffer · 8/9/10 hands/frontiIN sense follower, local feedback · 14/13/12 hands/frontiF-CV sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/frontoMIX plus audio, unity feedback before limit · 7/6/5 send/frontoWET plus audio, unity feedback before limit | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsslow1 | 1/2/3 DRY from + DRY wiper and − DRY unity feedback · 7/6/5 DRY B from + DRY and − DRY E · 8/9/10 TAP2 from + TAP2 wiper and − TAP2 unity feedback · 14/13/12 TAP2 B from + TAP2 and − TAP2 E | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 TAP4 from + TAP4 wiper and − TAP4 unity feedback · 7/6/5 TAP4 B from + TAP4 and − TAP4 E · 8/9/10 TAP6 from + TAP6 wiper and − TAP6 unity feedback · 14/13/12 TAP6 B from + TAP6 and − TAP6 E | — | handsslow2VCC, handsslow2VEE |
| handsslow3 | 1/2/3 SWEEP from + SWEEP wiper independent of lamp and − SWEEP unity feedback | 7/6/5 Ground plus, minus follows isolated output · 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow3VCC, handsslow3VEE |
| pathslow1 | 1/2/3 fall from + fallhalf and − fallsense · 7/6/5 inverseCV from + GND and − inverseCV virtual ground · 8/9/10 negControl from + GND and − negControl virtual ground · 14/13/12 control from + GND and − control virtual ground | — | pathslow1VCC, pathslow1VEE |
| pathslow2 | 1/2/3 spacing from + spacingtap and − spacing unity feedback · 7/6/5 negativeBand0 from + GND and − negativeBand0 virtual ground · 8/9/10 vc0 from + GND and − vc0 virtual ground · 14/13/12 negativeBand1 from + GND and − negativeBand1 virtual ground | — | pathslow2VCC, pathslow2VEE |
| pathslow3 | 1/2/3 vc1 from + GND and − vc1 virtual ground · 7/6/5 negativeBand2 from + GND and − negativeBand2 virtual ground · 8/9/10 vc2 from + GND and − vc2 virtual ground · 14/13/12 section1lp from + GND and − section1null | — | pathslow3VCC, pathslow3VEE |
| pathslow4 | 1/2/3 section1 from + GND and − section1feedback · 7/6/5 section2lp from + GND and − section2null · 8/9/10 section2 from + GND and − section2feedback · 14/13/12 branch2 from + section2 and − branch2 unity feedback | — | pathslow4VCC, pathslow4VEE |
| pathslow5 | 1/2/3 section3lp from + GND and − section3null · 7/6/5 section3 from + GND and − section3feedback · 8/9/10 section4lp from + GND and − section4null · 14/13/12 section4 from + GND and − section4feedback | — | pathslow5VCC, pathslow5VEE |
| pathslow6 | 1/2/3 branch4 from + section4 and − branch4 unity feedback · 7/6/5 section5lp from + GND and − section5null · 8/9/10 section5 from + GND and − section5feedback · 14/13/12 section6lp from + GND and − section6null | — | pathslow6VCC, pathslow6VEE |
| pathslow7 | 1/2/3 section6 from + GND and − section6feedback · 7/6/5 branch6 from + section6 and − branch6 unity feedback · 8/9/10 wetSum from + GND and − wetSum virtual ground · 14/13/12 WET from + GND and − WET virtual ground | — | pathslow7VCC, pathslow7VEE |
| pathslow8 | 1/2/3 MIX from + GND and − MIX virtual ground · 7/6/5 negDry from + GND and − negDry virtual ground | 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | pathslow8VCC, pathslow8VEE |
| cell1 | 2/3/4 section1I, control vc0, current into section1null · 7/6/5 section2I, control vc0, current into section2null · 10/11/12 section3I, control vc1, current into section3null · 15/14/13 section4I, control vc1, current into section4null | — | cell1VCC, cell1VEE |
| cell2 | 2/3/4 section5I, control vc2, current into section5null · 7/6/5 section6I, control vc2, current into section6null | 10/11/12 Ground I, VC and O · 15/14/13 Ground I, VC and O | cell2VCC, cell2VEE |

## Open evidence

| MPN | Field | Consequence | Next check |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| HX PZ2.54-1x3P TP-YQ | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B |
| HYCW-PJ301CM-146B | model | Drawing lacks listing cross-reference | Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | key | Shifted or reversed cable | Confirm pin 1 and shroud with keyed cable |
| IDC2.54-01-05PZS | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| OPA4191IPWR | loop stability | 2.5 MHz typical bandwidth changes loop phase | Measure settling and peaking at maximum pole frequency and cable capacitance |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
| SSI2164S-TU | order_code | Listing does not distinguish TU from RT | Match sealed packing label and exact tube suffix before consignment |

## Outside the fitted total

| Category | Item | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 1 |
| finish | Black jack nuts | 2 |
| finish | Red jack nuts | 2 |
| finish | Silver 6 × 9 × 0.5 mm washers | 4 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
