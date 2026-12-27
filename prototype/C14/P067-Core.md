# P067-Core · Elastic Unison

Hold LEAD at 1 V and bend MATE away and back. Set CATCH to 40% and EXTRA to 20%.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p067) · [Grouped population](P067-Core-bom.md) · [Per-instance CSV](P067-Core.csv)

## Playing states

Enter below CATCH, release above CATCH + EXTRA. In between, remember the previous choice. If both comparator requests assert, release wins. Release and capture give two answers at 250 mV distance. SLIDE changes only the audible transition.

| Condition | Response |
| --- | --- |
| Timing | DC tracking, allow 2 ms for decisions and five SLIDE time constants for settling. Pair lever changes with 50 ms settling. |
| Startup | Slow RC clear forces release for roughly 100 ms. Capture a close pair when RUN rises. Verify after a fully discharged restart. |
| Simultaneous | Both pitches move continuously. Measure distance to the new anchor. Threshold overlap releases before recapture. |
| Clipping | Outside 0…4 V the distance stage may saturate. Treat HELD as invalid until both sources return. |
| Inactive | Released passes MATE. Captured passes the anchor. HELD reports selection even while VOICE is still gliding. |
| Reset | Power cycle after discharge. No user reset. Slow RC clear forces release for roughly 100 ms. Capture a close pair when RUN rises. Verify after a fully discharged restart. |
| Failure | Rectifier crossover or offset can collapse the memory band. On rail loss disregard outputs and mute downstream. |
| Recovery | Remove the fault. Restart from discharged reservoirs. Verify references and a known patch after at least 0.5 s. |
| Impedance | Keep raw tracks and cable feedback on front, threshold nodes, stores and virtual earths on engine. Only driven signals and defined logic cross. |
| Depth with cable | 10 mm shoulder and 12 mm stack. Plan 43.3 mm through plugged header and 53–58 mm with cable. Engagement and bend unverified. |

## Signal flow

LEAD target and MATE → difference → precision absolute value → two comparisons → Schmitt latch → source switches → SLIDE → VOICE. HELD reads latch.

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
  path -->|"selected · buffered before time control"| hands
  hands -->|"glide · buffered after time control"| path
  hands -->|"LEAD · buffered CV"| path
  hands -->|"MATE · buffered CV"| path
  hands -->|"CATCH · buffered CV"| path
  hands -->|"EXTRA · buffered CV"| path
  path -->|"VOICE · buffered output"| send
  path -->|"HELD · buffered output"| send
  rack -->|"5V GND · supply"| time
  path -->|"capture and escape · logic"| time
  time -->|"capture decision · logic"| path
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Protect and bias | Keyed bus, dual PTC and rectifier, filtered ±5 V reference, regulated logic | 25 |
| hands | Sense the patch and hand movements | Switched jacks, continuous tracks, independent lamp current returns | 33 |
| send | Drive one cable per output | 1.5 kΩ isolation, 100 kΩ and 1 nF split loop | 9 |
| time | Resolve switching order | Schmitt NAND gates and the assigned timing sections | 10 |
| path | Separate capture from escape | LEAD target and MATE → difference → precision absolute value → two comparisons → Schmitt latch → source switches → SLIDE → VOICE. HELD reads latch. | 57 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate8 | mate8.plug ↔ mate8.socket | 5V, GND, NC |
| mate10 | mate10.plug ↔ mate10.socket | selected, NC, NC |
| mate11 | mate11.plug ↔ mate11.socket | glide, NC, NC |
| mate12 | mate12.plug ↔ mate12.socket | LEAD, MATE, CATCH |
| mate15 | mate15.plug ↔ mate15.socket | EXTRA, NC, NC |
| mate16 | mate16.plug ↔ mate16.socket | VOICE, HELD, NC |

## Surface and normals

IDs preserve original labels. Short print aliases appear alongside them. Only centre clicks are signed. Switch legends are ordered open then grounded.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iLEAD | LEAD | input | patch | Anchor pitch | 0…4 V | 0 V | 1 MΩ, series 4.7 kΩ | — | frontiLEAD.panel |
| iMATE | MATE | input | patch | Free pitch | 0…4 V | 0 V | 1 MΩ, series 4.7 kΩ | — | frontiMATE.panel |
| oVOICE | VOICE | output | patch | Smoothed selection | 0…4.59 V | TN isolated, live result | ≥100 kΩ, 0…10 nF | — | frontoVOICE.panel |
| oHELD | HELD | output | patch | High while captured, independent of pause | 0/5 V | TN isolated, live result | ≥100 kΩ, 0…10 nF | — | frontoHELD.panel |
| sCATCH | CATCH | unipolar fader | live | Enter inside this radius | 0…0.50 V | Up increases, continuous | Buffered track | Red shows setting | frontsCATCH.panel |
| sEXTRA | EXTRA | unipolar fader | live | Add to release radius | 0…0.50 V | Up increases, continuous | Buffered track | Red shows setting | frontsEXTRA.panel |
| kSLIDE | SLIDE | continuous | secondary | Smooth changes, direct at zero | 0…101.5 ms pole | Live position, clockwise increases | 100 kΩ rheostat, local follower | — | partkSLIDE |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Capture | 2.0 V × 10 / 100 | 0.2 V | CATCH at 40% |
| Escape | (2.0 + 1.0) V × 10 / 100 | 0.3 V | EXTRA at 20%. A 250 mV bend retains the previous decision |
| Slew pole | (100 + 1.5) kΩ × 1 µF | 101.5 ms | Maximum nominal. At zero the direct feed bypasses the pole |
| Captured pitch | 1 + 0 | 1 V | LEAD 1 V, MATE 150 mV above anchor. Settle before pausing |
| Dual supply packages | Sum of package count × rail allowance | 37.05 mA | See engineering notes for unloaded allocations |
| All lamps | 2 × 2.31 | 4.62 mA | Full 5 V track allowance even for weighted lamps |
| Reference | 0.625 per fader + 1.25 per signed + 0.063 per plain + 1.5 | 2.813 mA | Includes inverter, ladders, lifted comparisons and buffered targets. Screen below 10 mA |
| Logic | 9 + 0.54 per collector or lever + 1.13 per gate | 10.08 mA | Includes 7 mA overhead and 2 mA logic reserve if installed |
| Positive rail | 37.05 + 4.62 + 2.813 + 1.2 + 10.08 + 0.000 + 1 + 8 | 64.763 mA | Packages, lamps, reference and IQ, logic, processor, comparators, general drive |
| Negative rail | 37.05 + 10 | 47.05 mA | Sink and reference return reserve |
| Hot margin | 96 − larger rail | 31.237 mA | Continuous estimate. Inrush, sustained faults and rail imbalance unqualified |

## Rejection experiment

Rectifier crossover or offset can collapse the memory band.

Sweep in both signs at 0.05 V/s, then stop at 250 mV from both directions. Repeat with zero EXTRA.

Proposed pass condition. Require transitions within 20 mV of 200 and 300 mV, correct history at 250 mV and no persistent oscillation at zero EXTRA.

## Package audit

134 proposed fitted instances across 102 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontiLEAD sense follower, local feedback · 7/6/5 hands/frontiMATE sense follower, local feedback · 8/9/10 send/frontoVOICE plus CV, split feedback at tip and driver · 14/13/12 send/frontoHELD plus CV, split feedback at tip and driver | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/frontsCATCH plus wiper, minus E, drive B · 7/6/5 hands/frontsEXTRA plus wiper, minus E, drive B | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsslow1 | 1/2/3 CATCH from + CATCH wiper independent of lamp and − CATCH unity feedback · 7/6/5 EXTRA from + EXTRA wiper independent of lamp and − EXTRA unity feedback · 8/9/10 glide from + SLIDE tap and − glide unity feedback | 14/13/12 Ground plus, minus follows isolated output | handsslow1VCC, handsslow1VEE |
| timenand1 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 STOP = NAND(POR, 5V) · 9/10/8 RUN = NAND(STOP, STOP) · 12/13/11 notfar = NAND(far, far) | — | timenand15V |
| timenand2 | 1/2/3 N5 = NAND(RUN, notfar) · 4/5/6 notN5 = NAND(N5, N5) · 9/10/8 N7 = NAND(near, notN5) · 12/13/11 notN7 = NAND(N7, N7) | — | timenand25V |
| timenand3 | 1/2/3 HELD = NAND(N7, released) · 4/5/6 N10 = NAND(RUN, notfar) · 9/10/8 notN10 = NAND(N10, N10) · 12/13/11 released = NAND(notN10, HELD) | — | timenand35V |
| timenand4 | 1/2/3 notHELD = NAND(HELD, HELD) | 4/5/6 Both inputs grounded, Y open · 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand45V |
| pathamp1 | 1/2/3 anchor from + LEAD and − anchor unity feedback · 7/6/5 error from + errorhalf and − errorsense · 8/9/10 rectrawdrive from + GND and − rectrawnull · 14/13/12 rect from + rectraw and − rect unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 distance from + GND and − distance virtual ground · 7/6/5 negCATCH from + GND and − negCATCH virtual ground · 8/9/10 negEXTRA from + GND and − negEXTRA virtual ground · 14/13/12 enter from + GND and − enter virtual ground | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 escape from + GND and − escape virtual ground · 7/6/5 selected from + selectedtap and − selected unity feedback · 8/9/10 VOICE from + glide and − VOICE unity feedback | 14/13/12 Ground plus, feedback minus, output isolated | pathamp3VCC, pathamp3VEE |
| pathcmp1 | 1/2/3 near open collector, + nearp and − nearm · 7/6/5 far open collector, + farp and − farm | — | pathcmp1VCC |
| pathmux1 | 3/1/2 selectedyesarm through switch high on HELD to selectedtap · 14/16/15 selectednoarm through switch high on notHELD to selectedtap | 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux1VCC, pathmux1VEE |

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
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 1 |
| finish | Black jack nuts | 2 |
| finish | Red jack nuts | 2 |
| finish | Silver 6 × 9 × 0.5 mm washers | 4 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
