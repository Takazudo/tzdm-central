# P066-Core · Octave Corral

Send three octaves of melody to PITCH. Raise FLOOR just enough to rescue one low note.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p066) · [Grouped population](P066-Core-bom.md) · [Per-instance CSV](P066-Core.csv)

## Playing states

The active thresholds count every integer crossing relative to the floor. Each high subtracts 1 V from the initial +2 V. Stay in the last state within a guard band. At 0.10 V floor a 1.9 V note becomes 0.9 V, while 2.2 V becomes 0.2 V.

| Condition | Response |
| --- | --- |
| Timing | Continuous DC. Allow 2 ms after a crossing and 50 ms after a lever change. Test with ≥10 ms between notes. |
| Startup | Approach the first test point from below after rails settle. Power up inside a guard band permits either adjacent code. |
| Simultaneous | A pitch step and moving floor act on the same difference. Allow all crossed comparators to settle before reading. |
| Clipping | Finite code range. Outside 0…3 V the last offset persists and the folded note can leave the window. |
| Inactive | Off branches contribute no commanded current. SHIFT stays at the selected integer between crossings. |
| Reset | Power cycle after discharge. No user reset. Approach the first test point from below after rails settle. Power up inside a guard band permits either adjacent code. |
| Failure | Comparator and unit errors can displace separate crossings. On rail loss disregard outputs and mute downstream. |
| Recovery | Remove the fault. Restart from discharged reservoirs. Verify references and a known patch after at least 0.5 s. |
| Impedance | Keep raw tracks and cable feedback on front, threshold nodes, stores and virtual earths on engine. Only driven signals and defined logic cross. |
| Depth with cable | 10 mm shoulder and 12 mm stack. Plan 43.3 mm through plugged header and 53–58 mm with cable. Engagement and bend unverified. |

## Signal flow

FLOOR/5 + FINE/101 → subtract from PITCH → five lifted Schmitt tests → gated unit currents → signed SHIFT → add PITCH → FOLDED

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  send["front · send · analog"]
  time["engine · time · logic"]
  path["engine · path · mixed"]
  rack -->|"VCC · supply"| hands
  rack -->|"VEE · supply"| hands
  rack -->|"GND · supply"| hands
  rack -->|"+REF · supply"| hands
  rack -->|"-REF · supply"| hands
  rack -->|"GND · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC VEE GND ±REF 5V · supply"| path
  rack -->|"5V · supply"| hands
  rack -->|"GND · supply"| hands
  hands -->|"GUARD · buffered CV"| path
  hands -->|"FINE · buffered CV"| path
  hands -->|"FLOOR · buffered CV"| path
  hands -->|"PITCH · buffered CV"| path
  path -->|"FOLDED · buffered output"| send
  path -->|"SHIFT · buffered output"| send
  rack -->|"5V GND · supply"| time
  path -->|"boundary states · logic"| time
  time -->|"offset enables or pulse · logic"| path
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Protect and bias | Keyed bus, dual PTC and rectifier, filtered ±5 V reference, regulated logic | 25 |
| hands | Sense the patch and hand movements | Switched jacks, continuous tracks, independent lamp current returns | 20 |
| send | Drive one cable per output | 1.5 kΩ isolation, 100 kΩ and 1 nF split loop | 12 |
| time | Resolve switching order | Schmitt NAND gates and the assigned timing sections | 4 |
| path | Keep pitch classes inside a movable register | FLOOR/5 + FINE/101 → subtract from PITCH → five lifted Schmitt tests → gated unit currents → signed SHIFT → add PITCH → FOLDED | 128 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate8 | mate8.plug ↔ mate8.socket | 5V, GND, NC |
| mate10 | mate10.plug ↔ mate10.socket | GUARD, FINE, FLOOR |
| mate13 | mate13.plug ↔ mate13.socket | PITCH, NC, NC |
| mate14 | mate14.plug ↔ mate14.socket | FOLDED, SHIFT, NC |

## Surface and normals

IDs preserve original labels. Short print aliases appear alongside them. Only centre clicks are signed. Switch legends are ordered open then grounded.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kGUARD | GUARD | continuous | secondary | Widen both switching margins | 0…23.0 mV per side | Live position, clockwise increases | Buffered track | — | frontkGUARD.panel |
| bFINE | FINE | centre click | secondary | Trim lower edge | ±49.5 mV | Centre detent zero. Check actual offset | Buffered track | — | frontbFINE.panel |
| sFLOOR | FLOOR | unipolar fader | live | Lower edge | 0…1 V | Up increases, continuous | Buffered track | Red shows setting | frontsFLOOR.panel |
| iPITCH | PITCH | input | patch | Incoming melody | 0…3 V | 0 V | 1 MΩ, series 4.7 kΩ | — | frontiPITCH.panel |
| oFOLDED | FOLD | output | patch | Melody plus SHIFT | −0.10…3.10 V | TN isolated, live result | ≥100 kΩ, 0…10 nF | — | frontoFOLDED.panel |
| oSHIFT | SHIFT | output | patch | Signed transposition | −3…+2 V | TN isolated, live result | ≥100 kΩ, 0…10 nF | — | frontoSHIFT.panel |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Guard half width | 5 × 51 / 11 / (1000 + 10) | 22.9523 mV | Neglect switch on resistance and comparator bias |
| Unit error example | 1 − 100000 / (100000 + 200) | 1.996 mV | Assumed 200 Ω switch. Additional ratio and reference errors apply |
| Folded note | 2.2 − 2 | 0.2 V | Floor 0.1 V, well clear of the 2 V transition |
| Neighbour | 1.9 − 1 | 0.9 V | Same floor, WIDE on when present |
| Dual supply packages | Sum of package count × rail allowance | 43.2 mA | See engineering notes for unloaded allocations |
| All lamps | 1 × 2.31 | 2.31 mA | Full 5 V track allowance even for weighted lamps |
| Reference | 0.625 per fader + 1.25 per signed + 0.063 per plain + 1.5 | 3.438 mA | Includes inverter, ladders, lifted comparisons and buffered targets. Screen below 10 mA |
| Logic | 9 + 0.54 per collector or lever + 1.13 per gate | 11.7 mA | Includes 7 mA overhead and 2 mA logic reserve if installed |
| Positive rail | 43.2 + 2.31 + 3.438 + 1.2 + 11.7 + 0.000 + 3 + 8 | 72.848 mA | Packages, lamps, reference and IQ, logic, processor, comparators, general drive |
| Negative rail | 43.2 + 10 | 53.2 mA | Sink and reference return reserve |
| Hot margin | 96 − larger rail | 23.152 mA | Continuous estimate. Inrush, sustained faults and rail imbalance unqualified |

## Rejection experiment

Comparator and unit errors can displace separate crossings.

Ramp 0 to 3 V and back at 0.1 V/s with a 0.10 V floor and maximum guard. Log both tips and cents.

Proposed pass condition. Outside ±45 mV about each boundary require a 1 V window within 20 mV and adjacent SHIFT changes of 1 V ±15 mV.

## Package audit

189 proposed fitted instances across 168 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontkGUARD unity wiper buffer · 7/6/5 hands/frontbFINE unity wiper buffer · 8/9/10 hands/frontsFLOOR plus wiper, minus E, drive B · 14/13/12 hands/frontiPITCH sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/frontoFOLDED plus CV, split feedback at tip and driver · 7/6/5 send/frontoSHIFT plus CV, split feedback at tip and driver | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsslow1 | 1/2/3 FLOOR from + FLOOR wiper independent of lamp and − FLOOR unity feedback | 7/6/5 Ground plus, minus follows isolated output · 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow1VCC, handsslow1VEE |
| pathamp1 | 1/2/3 v1 from + tap1 and − v1 unity feedback · 7/6/5 v2 from + tap2 and − v2 unity feedback · 8/9/10 v3 from + tap3 and − v3 unity feedback · 14/13/12 base from + floorTap and − base unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 trim from + trimtap and − trim unity feedback · 7/6/5 negFloor from + GND and − negFloor virtual ground · 8/9/10 negX from + GND and − negX virtual ground · 14/13/12 x from + GND and − x virtual ground | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 minusOne from + GND and − minusOne virtual ground · 7/6/5 guardHigh from + guardHightap and − guardHigh unity feedback · 8/9/10 guardLow from + GND and − guardLow virtual ground · 14/13/12 SHIFT from + GND and − SHIFT virtual ground | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 negOut from + GND and − negOut virtual ground · 7/6/5 FOLDED from + GND and − FOLDED virtual ground | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp4VCC, pathamp4VEE |
| pathcmp1 | 1/2/3 q0 open collector, + q0p and − q0m · 7/6/5 q1 open collector, + q1p and − q1m | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 q2 open collector, + q2p and − q2m · 7/6/5 q3 open collector, + q3p and − q3m | — | pathcmp2VCC |
| pathcmp3 | 1/2/3 q4 open collector, + q4p and − q4m | 7/6/5 plus ground, minus +REF, output isolated | pathcmp3VCC |
| timenand1 | 1/2/3 notq0 = NAND(q0, q0) · 4/5/6 notq1 = NAND(q1, q1) · 9/10/8 notq2 = NAND(q2, q2) · 12/13/11 notq3 = NAND(q3, q3) | — | timenand15V |
| timenand2 | 1/2/3 notq4 = NAND(q4, q4) | 4/5/6 Both inputs grounded, Y open · 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand25V |
| pathmux1 | 3/1/2 q0guardHighsafe through switch high on q0 to q0guard · 14/16/15 q0guardLowsafe through switch high on notq0 to q0guard · 11/9/10 q1guardHighsafe through switch high on q1 to q1guard · 6/8/7 q1guardLowsafe through switch high on notq1 to q1guard | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 q2guardHighsafe through switch high on q2 to q2guard · 14/16/15 q2guardLowsafe through switch high on notq2 to q2guard · 11/9/10 q3guardHighsafe through switch high on q3 to q3guard · 6/8/7 q3guardLowsafe through switch high on notq3 to q3guard | — | pathmux2VCC, pathmux2VEE |
| pathmux3 | 3/1/2 q4guardHighsafe through switch high on q4 to q4guard · 14/16/15 q4guardLowsafe through switch high on notq4 to q4guard · 11/9/10 v1 through switch high on q0 to unit0 · 6/8/7 v1 through switch high on q1 to unit1 | — | pathmux3VCC, pathmux3VEE |
| pathmux4 | 3/1/2 v1 through switch high on q2 to unit2 · 14/16/15 v1 through switch high on q3 to unit3 · 11/9/10 v1 through switch high on q4 to unit4 | 6/8/7 S, SEL and D grounded | pathmux4VCC, pathmux4VEE |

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

## Outside the fitted total

| Category | Item | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 |
| finish | Black jack nuts | 1 |
| finish | Red jack nuts | 2 |
| finish | Silver 6 × 9 × 0.5 mm washers | 3 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
