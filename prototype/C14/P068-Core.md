# P068-Core · Bend Table

Patch a rising envelope. Cross LOW and HIGH without moving the endpoints.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p068) · [Grouped population](P068-Core-bom.md) · [Per-instance CSV](P068-Core.csv)

## Playing states

Increasing CV traverses START, LOW, HIGH and END. Interior weights trade linearly. SLOPE goes high only while the delivered contour outruns its delayed copy. Tents sum to one, so equal heights produce a level contour. Positive segments can also mark timing via SLOPE.

| Condition | Response |
| --- | --- |
| Timing | No clock. Allow five SMOOTH constants, up to 51 ms nominal, then 50 ms for the slope detector to return low. |
| Startup | Settled CV sets the initial point. Disregard charging transients and SLOPE during the first 0.5 s. |
| Simultaneous | Multiple height edits add in proportion to the live basis weights. SHIFT enters before smoothing. |
| Clipping | The outer ramps flatten beyond their end knots for modest excursions. Overdrive beyond the rated travel may saturate hinge stages. |
| Inactive | Unweighted points are silent. A level or falling contour releases SLOPE after the comparison settles. |
| Reset | Power cycle after discharge. No user reset. Settled CV sets the initial point. Disregard charging transients and SLOPE during the first 0.5 s. |
| Failure | Subtraction mismatch can make a false peak or false gate. On rail loss disregard outputs and mute downstream. |
| Recovery | Remove the fault. Restart from discharged reservoirs. Verify references and a known patch after at least 0.5 s. |
| Impedance | Keep raw tracks and cable feedback on front, threshold nodes, stores and virtual earths on engine. Only driven signals and defined logic cross. |
| Depth with cable | 10 mm shoulder and 12 mm stack. Plan 43.3 mm through plugged header and 53–58 mm with cable. Engagement and bend unverified. |

## Signal flow

CV → four negative hinges → three clipped ramps → four tents → weighted faders → sum and SHIFT → SMOOTH → CURVE → delayed rise test → SLOPE

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  send["front · send · analog"]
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
  path -->|"shape · buffered before time control"| hands
  hands -->|"smooth · buffered after time control"| path
  hands -->|"SHIFT · buffered CV"| path
  hands -->|"START · buffered CV"| path
  hands -->|"LOW · buffered CV"| path
  hands -->|"HIGH · buffered CV"| path
  hands -->|"END · buffered CV"| path
  hands -->|"CV · buffered CV"| path
  path -->|"basisSTART · track drive"| hands
  path -->|"basisLOW · track drive"| hands
  path -->|"basisHIGH · track drive"| hands
  path -->|"basisEND · track drive"| hands
  path -->|"CURVE · buffered output"| send
  path -->|"SLOPE · buffered output"| send
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Protect and bias | Keyed bus, dual PTC and rectifier, filtered ±5 V reference, regulated logic | 25 |
| hands | Sense the patch and hand movements | Switched jacks, continuous tracks, independent lamp current returns | 41 |
| send | Drive one cable per output | 1.5 kΩ isolation, 100 kΩ and 1 nF split loop | 9 |
| path | Interpolate adjacent height controls | CV → four negative hinges → three clipped ramps → four tents → weighted faders → sum and SHIFT → SMOOTH → CURVE → delayed rise test → SLOPE | 117 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate8 | mate8.plug ↔ mate8.socket | 5V, GND, NC |
| mate10 | mate10.plug ↔ mate10.socket | shape, NC, NC |
| mate11 | mate11.plug ↔ mate11.socket | smooth, NC, NC |
| mate12 | mate12.plug ↔ mate12.socket | SHIFT, START, LOW |
| mate15 | mate15.plug ↔ mate15.socket | HIGH, END, CV |
| mate18 | mate18.plug ↔ mate18.socket | basisSTART, basisLOW, basisHIGH |
| mate21 | mate21.plug ↔ mate21.socket | basisEND, NC, NC |
| mate22 | mate22.plug ↔ mate22.socket | CURVE, SLOPE, NC |

## Surface and normals

IDs preserve original labels. Short print aliases appear alongside them. Only centre clicks are signed. Switch legends are ordered open then grounded.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kSMOOTH | SMTH | continuous | secondary | Round the corners | 0…10.15 ms pole | Live position, clockwise increases | 100 kΩ rheostat, local follower | — | partkSMOOTH |
| bSHIFT | SHIFT | centre click | live | Offset the result | ±0.5 V | Centre detent zero. Check actual offset | Buffered track | — | frontbSHIFT.panel |
| sSTART | START | unipolar fader | live | Height at 0 V | 0…5 V | Up increases, continuous | Buffered track | Red follows weighted contribution before selection. Dark with zero excitation | partsSTART |
| sLOW | LOW | unipolar fader | live | Height at 1 V | 0…5 V | Up increases, continuous | Buffered track | Red follows weighted contribution before selection. Dark with zero excitation | partsLOW |
| sHIGH | HIGH | unipolar fader | live | Height at 2 V | 0…5 V | Up increases, continuous | Buffered track | Red follows weighted contribution before selection. Dark with zero excitation | partsHIGH |
| sEND | END | unipolar fader | live | Height at 3 V | 0…5 V | Up increases, continuous | Buffered track | Red follows weighted contribution before selection. Dark with zero excitation | partsEND |
| iCV | CV | input | patch | Travel along the curve | 0…3 V | 0 V | 1 MΩ, series 4.7 kΩ | — | frontiCV.panel |
| oCURVE | CURVE | output | patch | Smoothed contour plus offset | −0.5…5.5 V | TN isolated, live result | ≥100 kΩ, 0…10 nF | — | frontoCURVE.panel |
| oSLOPE | SLOPE | output | patch | High on positive output movement above threshold | 0/5 V | TN isolated, live result | ≥100 kΩ, 0…10 nF | — | frontoSLOPE.panel |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Rise criterion | (5/101) / (100 kΩ × 100 nF) | 4.9505 V/s | Sustained output slope. Comparator offsets and noise excluded |
| Middle sample | 5 × (0.5 × 0.2 + 0.5 × 0.8) | 2.5 V | CV 1.5 V, LOW 20%, HIGH 80%, zero SHIFT. Return with BACK 60% on A. B holds this sample |
| Tent lamp | 1 V / 2.2 kΩ | 0.45455 mA | Full height at its knot. Confirm visibility, especially away from a knot |
| Dual supply packages | Sum of package count × rail allowance | 22.0 mA | See engineering notes for unloaded allocations |
| All lamps | 4 × 2.31 | 9.24 mA | Full 5 V track allowance even for weighted lamps |
| Reference | 0.625 per fader + 1.25 per signed + 0.063 per plain + 1.5 | 5.313 mA | Includes inverter, ladders, lifted comparisons and buffered targets. Screen below 10 mA |
| Logic | 9 + 0.54 per collector or lever + 1.13 per gate | 9.54 mA | Includes 7 mA overhead and 2 mA logic reserve if installed |
| Positive rail | 22 + 9.24 + 5.313 + 1.2 + 9.54 + 0.000 + 1 + 8 | 56.293 mA | Packages, lamps, reference and IQ, logic, processor, comparators, general drive |
| Negative rail | 22 + 10 | 32.0 mA | Sink and reference return reserve |
| Hot margin | 96 − larger rail | 39.707 mA | Continuous estimate. Inrush, sustained faults and rail imbalance unqualified |

## Rejection experiment

Subtraction mismatch can make a false peak or false gate.

Set all four halfway, sweep 0…3 V in 0.3 s and reverse. Raise HIGH alone and repeat with minimum smoothing.

Proposed pass condition. Flat within 80 mV at 2.5 V. Peak within 50 mV of 2 V input. Require SLOPE high on the steep ascent and low on descent.

## Package audit

192 proposed fitted instances across 166 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontbSHIFT unity wiper buffer · 7/6/5 hands/frontiCV sense follower, local feedback · 8/9/10 send/frontoCURVE plus CV, split feedback at tip and driver · 14/13/12 send/frontoSLOPE plus CV, split feedback at tip and driver | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| bank0 | 1/2/3 v1 from + tap1 and − v1 unity feedback · 7/6/5 v2 from + tap2 and − v2 unity feedback · 8/9/10 v3 from + tap3 and − v3 unity feedback · 14/13/12 r0rawdrive from + GND and − r0rawnull | — | bank0VCC, bank0VEE |
| bank1 | 1/2/3 r0 from + r0raw and − r0 unity feedback · 7/6/5 x1 from + x1half and − x1sense · 8/9/10 r1rawdrive from + GND and − r1rawnull · 14/13/12 r1 from + r1raw and − r1 unity feedback | — | bank1VCC, bank1VEE |
| bank2 | 1/2/3 x2 from + x2half and − x2sense · 7/6/5 r2rawdrive from + GND and − r2rawnull · 8/9/10 r2 from + r2raw and − r2 unity feedback · 14/13/12 x3 from + x3half and − x3sense | — | bank2VCC, bank2VEE |
| bank3 | 1/2/3 r3rawdrive from + GND and − r3rawnull · 7/6/5 r3 from + r3raw and − r3 unity feedback · 8/9/10 ramp0 from + ramp0half and − ramp0sense · 14/13/12 ramp1 from + ramp1half and − ramp1sense | — | bank3VCC, bank3VEE |
| bank4 | 1/2/3 ramp2 from + ramp2half and − ramp2sense · 7/6/5 basisSTART from + basisSTARThalf and − basisSTARTsense · 8/9/10 basisLOW from + basisLOWhalf and − basisLOWsense · 14/13/12 basisHIGH from + basisHIGHhalf and − basisHIGHsense | — | bank4VCC, bank4VEE |
| bank5 | 1/2/3 basisEND from + ramp2 and − basisEND unity feedback · 7/6/5 negWeight from + GND and − negWeight virtual ground · 8/9/10 negTrim from + GND and − negTrim virtual ground · 14/13/12 shape from + GND and − shape virtual ground | — | bank5VCC, bank5VEE |
| bank6 | 1/2/3 CURVE from + smooth and − CURVE unity feedback · 7/6/5 delayed from + recent and − delayed unity feedback · 8/9/10 rise from + risehalf and − risesense · 14/13/12 trip from + triptap and − trip unity feedback | — | bank6VCC, bank6VEE |
| handsslow1 | 1/2/3 smooth from + SMOOTH tap and − smooth unity feedback · 7/6/5 START B from + START and − START E · 8/9/10 START from + START wiper independent of lamp and − START unity feedback · 14/13/12 LOW B from + LOW and − LOW E | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 LOW from + LOW wiper independent of lamp and − LOW unity feedback · 7/6/5 HIGH B from + HIGH and − HIGH E · 8/9/10 HIGH from + HIGH wiper independent of lamp and − HIGH unity feedback · 14/13/12 END B from + END and − END E | — | handsslow2VCC, handsslow2VEE |
| handsslow3 | 1/2/3 END from + END wiper independent of lamp and − END unity feedback | 7/6/5 Ground plus, minus follows isolated output · 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow3VCC, handsslow3VEE |
| pathcmp1 | 1/2/3 SLOPE open collector, + SLOPEp and − SLOPEm | 7/6/5 plus ground, minus +REF, output isolated | pathcmp1VCC |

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
