# P084-Core · Turntable Field

Turn a steady source clockwise with a slow 0…5 V orbit ramp.

**Physical hold · tests NOT RUN.** One instrument with either panel. [Electrical assumptions](engineering.md#p084) · [Proposed parts](P084-Core-bom.md) · [Expanded CSV](P084-Core.csv)

## Signal flow

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  path["engine · path · analog"]
  send["front · send · analog"]
  rack -->|"VCC, VEE, GND, +REF · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC VEE GND +REF -REF · supply"| path
  path -->|"position, GND · position CV"| hands
  hands -->|"CURVE, DEPTH, GND, ANGLE, SPILL · buffered track"| path
  hands -->|"IN, GND · audio or CV"| path
  path -->|"NW, NE, GND, SE, SW · audio"| send
```

### Inside the transfer

* ORBIT → ±DEPTH + ANGLE → limiting → CURVE glide → hinges → four distance voltages
* IN → forward cells → four current receivers → NW NE SE SW
* IN → SPILL → opposite cells → same four receivers

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Protect ±12 V, establish reference and local services | Shrouded entry and filtered reference with inverter | 20 |
| hands | Read CURVE, DEPTH, ANGLE, SPILL, IN, ORBIT | Local followers, LED feedback and contact filters where fitted | 36 |
| path | Move a source and its quieter opposite around four corners | Signed orbit track, clipped position, glide, three precision hinges and two four-cell gain banks | 158 |
| send | Drive NW, NE, SE, SW | Feedback upstream of 1.5 kΩ | 13 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, NC, NC |
| mate6 | mate6.plug ↔ mate6.socket | position, GND, NC |
| mate8 | mate8.plug ↔ mate8.socket | CURVE, DEPTH, GND |
| mate11 | mate11.plug ↔ mate11.socket | ANGLE, SPILL, GND |
| mate14 | mate14.plug ↔ mate14.socket | IN, GND, NC |
| mate16 | mate16.plug ↔ mate16.socket | NW, NE, GND |
| mate19 | mate19.plug ↔ mate19.socket | SE, SW, GND |

## Playing states

ANGLE runs NW → NE → SE → SW → NW. Shape the motion with CURVE. The two banks share four distance voltages in opposite order. Corner polarity is inverted throughout. Set ANGLE to zero, DEPTH fully positive, SPILL low. Reset the ramp slowly through the wrap comparison.

| Condition | Response |
| --- | --- |
| Timing | Continuous with 4.7…104.7 ms nominal glide. Wait 1 s at endpoints. |
| Startup | Apply both rails. Begin with attenuation high and disregard the first two seconds. |
| Reset | On restart the glide charges toward the present position. No index memory. |
| Simultaneous | Add ORBIT through DEPTH to ANGLE before limiting. Beyond the endpoints hold NW. To pass through NW repeat the ramp. Set ANGLE to zero, DEPTH fully positive, SPILL low. Reset the ramp slowly through the wrap comparison. |
| Inactive | At the click, ORBIT should vanish. No separate mute. SPILL at minimum leaves cell leakage. |
| Clipping | Main and rear can add. Reduce sources if a corner approaches ±9 V. A clipped motion CV parks at the nearest end. |
| Failure | Hinge offsets can jump the NW image at the ends. Treat rail loss, excessive heating and sustained short as invalid output. |
| Recovery | Remove the patch fault, turn down the mix, allow reservoirs to discharge and the PTC to cool before restarting. |
| Impedance | Keep unbuffered wipers on front, summing and timing nodes on engine except the local wiper glide. Cross buffered signals, supply returns and named switch filters only. |
| Depth with cable | Front and engine. 10 mm jack shoulder, 12 mm posts, about 43.3 mm plugged or 53 mm with bend. Allow 5 mm uncertainty pending connector, cable and panel tests. |

## Panel interface

Original legend retained. Toggle states follow physical order, open first.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kCURVE | CURVE | continuous | secondary | Round fast trajectory changes with a longer glide | Nominal 4.7…104.7 ms time constant | As set, clockwise increases | High impedance wiper follower | — | partkCURVE |
| bDEPTH | DEPTH | centre click | secondary | Reverse or scale the orbit excursion | −1…+1, centre click zero | As set, clockwise increases | High impedance wiper follower | — | partbDEPTH |
| sANGLE | ANGLE | unipolar fader | live | Sweep clockwise starting at NW | 0…5 V | As set, up increases | High impedance wiper follower | Integral red LED tracks travel, 0…2.31 mA, independent of patch and arbitration | partsANGLE |
| sSPILL | SPILL | unipolar fader | live | Raise quieter antipodal copy | 0…5 V | As set, up increases | High impedance wiper follower | Integral red LED tracks travel, 0…2.31 mA, independent of patch and arbitration | partsSPILL |
| iIN | IN | input | patch | Main point source | ±5 V peak | 0 V | 1 MΩ shunt | — | iIN.panel |
| iORBIT | ORBIT | input | patch | Move azimuth by signed depth | ±5 V peak | 0 V | 1 MΩ shunt | — | iORBIT.panel |
| oNW | NW | output | patch | Front left | ±5 V nominal, keep below ±9 V | Driven, TN isolated | 1.5 kΩ to ≥100 kΩ and ≤1 nF | — | oNW.panel |
| oNE | NE | output | patch | Front right | ±5 V nominal, keep below ±9 V | Driven, TN isolated | 1.5 kΩ to ≥100 kΩ and ≤1 nF | — | oNE.panel |
| oSE | SE | output | patch | Rear right | ±5 V nominal, keep below ±9 V | Driven, TN isolated | 1.5 kΩ to ≥100 kΩ and ≤1 nF | — | oSE.panel |
| oSW | SW | output | patch | Rear left | ±5 V nominal, keep below ±9 V | Driven, TN isolated | 1.5 kΩ to ≥100 kΩ and ≤1 nF | — | oSW.panel |

## Calculated limits

[Review calculations and rejection limits](engineering.md#p084)

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Adjacent gain at half travel between corners | 10^(−0.2 × 0.625 / 0.66) | 0.64656 V/V | Distance 0.625 V, settled |
| Lamp drive | 2 × 2.31 | 4.62 mA | 5.01 V over 2.178 kΩ, rounded up per slider |
| Reference output | 0.63 per illuminated track + 0.064 per DC dial + 1 | 2.26 mA | Track tolerance −20%, 1 mA reserve for dividers, ladder and inverter, hold charging checked separately |
| Dual supplies | 3 × 6 + 10 × 3 + 3 × 8 | 72.0 mA | Each rail, idle allowance in order OPA4197IPWR / OPA4991IPWR / SSI2164S-TU |
| Positive rail | dual + lamps + reference + 1.2 + regulator + 0.0 + 8 | 88.08 mA | Includes comparator supply and 8 mA combined signal reserve. Check hot PTC and inrush. |
| Negative rail | dual + 9 | 81.0 mA | 8 mA signal reserve and 1 mA for negative reference distribution |

## Rejection test

Hinge offsets can jump the NW image at the ends.

Hold each quarter point for a second with a 1 V peak tone, then compare the first and last samples at each output.

Pass if the following holds. The largest signal moves NW, NE, SE, SW, NW. Endpoint magnitudes differ by less than 0.7 dB and midpoint neighbours match within 1 dB.

## Package audit

227 proposed instances across 197 groups. Assembly remains unconfirmed for every group. Open manufacturer or suffix evidence covers 1206L016WR, BAV99,215, CC0603JRNPO9BN561, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, RC0603FR-07499RL. See CSV for the consequence and next check per line.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/iIN sense follower, local feedback · 7/6/5 hands/iORBIT sense follower, local feedback · 8/9/10 send/oNW plus audio, unity feedback before limit · 14/13/12 send/oNE plus audio, unity feedback before limit | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/oSE plus audio, unity feedback before limit · 7/6/5 send/oSW plus audio, unity feedback before limit | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsamp1 | 1/2/3 CURVE from + glide tap and − CURVE unity feedback · 7/6/5 reverseOrbit from + GND and − inverting ORBIT junction · 8/9/10 DEPTH from + DEPTH tap and − DEPTH unity feedback · 14/13/12 ANGLE B from + ANGLE wiper and − ANGLE E | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3 ANGLE from + ANGLE wiper and − ANGLE unity feedback · 7/6/5 SPILL B from + SPILL wiper and − SPILL E · 8/9/10 SPILL from + SPILL wiper and − SPILL unity feedback | 14/13/12 Ground plus, feedback minus, output isolated | handsamp2VCC, handsamp2VEE |
| pathamp1 | 1/2/3 start driver from + GND and − start sense · 7/6/5 start from + start rectified and − start unity feedback · 8/9/10 over driver from + GND and − over sense · 14/13/12 over from + over rectified and − over unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 end from + GND and − end virtual ground · 7/6/5 position from + GND and − position virtual ground · 8/9/10 halfRef from + halfRef star and − halfRef unity feedback · 14/13/12 quarterRef from + quarterRef star and − quarterRef unity feedback | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 rearRef from + rearRef star and − rearRef unity feedback · 7/6/5 r1 driver from + GND and − r1 sense · 8/9/10 r1 from + r1 rectified and − r1 unity feedback · 14/13/12 r2 driver from + GND and − r2 sense | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 r2 from + r2 rectified and − r2 unity feedback · 7/6/5 r3 driver from + GND and − r3 sense · 8/9/10 r3 from + r3 rectified and − r3 unity feedback · 14/13/12 minusY from + GND and − minusY virtual ground | — | pathamp4VCC, pathamp4VEE |
| pathamp5 | 1/2/3 p3 from + GND and − p3 virtual ground · 7/6/5 minusX from + GND and − minusX virtual ground · 8/9/10 X from + GND and − X virtual ground · 14/13/12 Y from + GND and − Y virtual ground | — | pathamp5VCC, pathamp5VEE |
| pathamp6 | 1/2/3 NWvc from + GND and − NWvc virtual ground · 7/6/5 NEvc from + GND and − NEvc virtual ground · 8/9/10 SEvc from + GND and − SEvc virtual ground · 14/13/12 SWvc from + GND and − SWvc virtual ground | — | pathamp6VCC, pathamp6VEE |
| pathamp7 | 1/2/3 SPILLVC from + GND and − SPILLVC virtual ground · 7/6/5 opposite from + GND and − opposite node · 8/9/10 spillSource from + GND and − spillSource virtual ground · 14/13/12 NW from + GND and − NW node | — | pathamp7VCC, pathamp7VEE |
| pathamp8 | 1/2/3 NE from + GND and − NE node · 7/6/5 SE from + GND and − SE node · 8/9/10 SW from + GND and − SW node | 14/13/12 Ground plus, feedback minus, output isolated | pathamp8VCC, pathamp8VEE |
| pathquad1 | 2/3/4 opposite current input, VC SPILLVC, current into opposite node · 7/6/5 NWmain current input, VC NWvc, current into NW node · 10/11/12 NWcopy current input, VC SEvc, current into NW node · 15/14/13 NEmain current input, VC NEvc, current into NE node | — | pathquad1VCC, pathquad1VEE |
| pathquad2 | 2/3/4 NEcopy current input, VC SWvc, current into NE node · 7/6/5 SEmain current input, VC SEvc, current into SE node · 10/11/12 SEcopy current input, VC NWvc, current into SE node · 15/14/13 SWmain current input, VC SWvc, current into SW node | — | pathquad2VCC, pathquad2VEE |
| pathquad3 | 2/3/4 SWcopy current input, VC NEvc, current into SW node | 7/6/5 All three pins grounded · 10/11/12 All three pins grounded · 15/14/13 All three pins grounded | pathquad3VCC, pathquad3VEE |
