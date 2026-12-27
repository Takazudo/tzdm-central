# P070-Core · Motion Budget

Patch all three lanes and FREE. Increase BWT until both other voices retreat.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p070) · [Grouped population](P070-Core-bom.md) · [Per-instance CSV](P070-Core.csv)

## Playing states

With spare headroom each lane approaches unity. Above budget increase exponential attenuation until the sum meets the smoothed ceiling. FREE rectifies the residual. All controls share the same gain voltage. Demands 2, 2 and 1 V with 3 V budget predict 1.2, 1.2 and 0.6 V.

| Condition | Response |
| --- | --- |
| Timing | No sampling. Wait five RELAX poles plus servo recovery. Proposed 1 s observation, including overload. Brief overshoots are possible. |
| Startup | Begin with weights down. Ramp up after 0.5 s and check recovery from an initially saturated integrator. Instrument the status header with an isolated high-impedance probe. No installed meter. |
| Simultaneous | All demands enter the same error instantaneously. RELAX acts on ceiling changes only. More demand does not raise the commanded ceiling. |
| Clipping | Only 0…5 V positive demands count. Below zero limit, attenuation approaches the cell floor. Excess demand may overrun during settling. |
| Inactive | No demand means FREE equals the relaxed limit. Negative inputs and weight zero command silence, subject to residual feedthrough. |
| Reset | Power cycle after discharge. No user reset. Begin with weights down. Ramp up after 0.5 s and check recovery from an initially saturated integrator. Instrument the status header with an isolated high-impedance probe. No installed meter. |
| Failure | Class AB cell mismatch can distort ratios at low current. On rail loss disregard outputs and mute downstream. |
| Recovery | Remove the fault. Restart from discharged reservoirs. Verify references and a known patch after at least 0.5 s. |
| Impedance | Keep raw tracks and cable feedback on front, threshold nodes, stores and virtual earths on engine. Only driven signals and defined logic cross. |
| Depth with cable | 10 mm shoulder and 12 mm stack. Plan 43.3 mm through plugged header and 53–58 mm with cable. Engagement and bend unverified. |

## Signal flow

A B C → positive halves → weight tracks → gain cells → inverting receivers → OA OB OC. Receivers + smoothed limit → error integrator → cell controls and separate FREE rectifier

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
  path -->|"ceiling · buffered before time control"| hands
  hands -->|"limitSlow · buffered after time control"| path
  hands -->|"LIMIT · buffered CV"| path
  hands -->|"AWT · buffered CV"| path
  hands -->|"BWT · buffered CV"| path
  hands -->|"CWT · buffered CV"| path
  hands -->|"A · buffered CV"| path
  hands -->|"B · buffered CV"| path
  hands -->|"C · buffered CV"| path
  path -->|"positiveA · track drive"| hands
  path -->|"positiveB · track drive"| hands
  path -->|"positiveC · track drive"| hands
  path -->|"OA · buffered output"| send
  path -->|"OB · buffered output"| send
  path -->|"OC · buffered output"| send
  path -->|"FREE · buffered output"| send
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Protect and bias | Keyed bus, dual PTC and rectifier, filtered ±5 V reference, regulated logic | 26 |
| hands | Sense the patch and hand movements | Switched jacks, continuous tracks, independent lamp current returns | 45 |
| send | Drive one cable per output | 1.5 kΩ isolation, 100 kΩ and 1 nF split loop | 21 |
| path | Keep the sum within a common ceiling after settling | A B C → positive halves → weight tracks → gain cells → inverting receivers → OA OB OC. Receivers + smoothed limit → error integrator → cell controls and separate FREE rectifier | 111 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate8 | mate8.plug ↔ mate8.socket | 5V, GND, NC |
| mate10 | mate10.plug ↔ mate10.socket | ceiling, NC, NC |
| mate11 | mate11.plug ↔ mate11.socket | limitSlow, NC, NC |
| mate12 | mate12.plug ↔ mate12.socket | LIMIT, AWT, BWT |
| mate15 | mate15.plug ↔ mate15.socket | CWT, A, B |
| mate18 | mate18.plug ↔ mate18.socket | C, NC, NC |
| mate19 | mate19.plug ↔ mate19.socket | positiveA, positiveB, positiveC |
| mate22 | mate22.plug ↔ mate22.socket | OA, OB, OC |
| mate25 | mate25.plug ↔ mate25.socket | FREE, NC, NC |

## Surface and normals

IDs preserve original labels. Short print aliases appear alongside them. Only centre clicks are signed. Switch legends are ordered open then grounded.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kRELAX | RELAX | continuous | secondary | Slow ceiling motion | 0…101.5 ms pole | Live position, clockwise increases | 100 kΩ rheostat, local follower | — | partkRELAX |
| sLIMIT | LIMIT | unipolar fader | live | Common ceiling | 0…5 V | Up increases, continuous | Buffered track | Red shows setting | frontsLIMIT.panel |
| sAWT | AWT | unipolar fader | live | Scale demand A | 0…100% | Up increases, continuous | Buffered track | Red follows weighted contribution before selection. Dark with zero excitation | partsAWT |
| sBWT | BWT | unipolar fader | live | Scale demand B | 0…100% | Up increases, continuous | Buffered track | Red follows weighted contribution before selection. Dark with zero excitation | partsBWT |
| sCWT | CWT | unipolar fader | live | Scale demand C | 0…100% | Up increases, continuous | Buffered track | Red follows weighted contribution before selection. Dark with zero excitation | partsCWT |
| iA | A | input | patch | Demand A, negatives rejected | −5…+5 V | 0 V | 1 MΩ, series 4.7 kΩ | — | frontiA.panel |
| iB | B | input | patch | Demand B, negatives rejected | −5…+5 V | 0 V | 1 MΩ, series 4.7 kΩ | — | frontiB.panel |
| iC | C | input | patch | Demand C, negatives rejected | −5…+5 V | 0 V | 1 MΩ, series 4.7 kΩ | — | frontiC.panel |
| oOA | OA | output | patch | Allocated share for A | 0…5 V settled | TN isolated, live result | ≥100 kΩ, 0…10 nF | — | frontoOA.panel |
| oOB | OB | output | patch | Allocated share for B | 0…5 V settled | TN isolated, live result | ≥100 kΩ, 0…10 nF | — | frontoOB.panel |
| oOC | OC | output | patch | Allocated share for C | 0…5 V settled | TN isolated, live result | ≥100 kΩ, 0…10 nF | — | frontoOC.panel |
| oFREE | FREE | output | patch | Unused positive allowance | 0…5 V | TN isolated, live result | ≥100 kΩ, 0…10 nF | — | frontoFREE.panel |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Missing-rail clamp bias | V(A2) − V(K1) = VEE − GND | -11.3 V | Normal protected rails, reverse biased. Positive VEE excursion forward biases the clamp |
| Cell input | 5 / 51 kΩ | 98.0392 µA | At unity. Verify distortion and tracking including residual offset |
| Middle lane | 2 × 3 / (2 + 2 + 1) | 1.2 V | Requests 2, 2, 1 V and settled limit 3 V. Priority enabled on A |
| Full-demand headroom | 0.51 × (3 × 5 − 0) | 7.65 V | Peak before rectifying FREE. Allow 3.65 V to the assumed positive rail |
| Integrator rate | 1 V / (51 kΩ × 100 nF) | 196.07843 V/s | Per volt excess before steering. Check saturation recovery and loop stability |
| Dual supply packages | Sum of package count × rail allowance | 34.0 mA | See engineering notes for unloaded allocations |
| All lamps | 4 × 2.31 | 9.24 mA | Full 5 V track allowance even for weighted lamps |
| Reference | 0.625 per fader + 1.25 per signed + 0.063 per plain + 1.5 | 4.063 mA | Includes inverter, ladders, lifted comparisons and buffered targets. Screen below 10 mA |
| Logic | 9 + 0.54 per collector or lever + 1.13 per gate | 9.54 mA | Includes 7 mA overhead and 2 mA logic reserve if installed |
| Positive rail | 34 + 9.24 + 4.063 + 1.2 + 9.54 + 0.000 + 1 + 8 | 67.043 mA | Packages, lamps, reference and IQ, logic, processor, comparators, general drive |
| Negative rail | 34 + 10 | 44.0 mA | Sink and reference return reserve |
| Hot margin | 96 − larger rail | 28.957 mA | Continuous estimate. Inrush, sustained faults and rail imbalance unqualified |

## Rejection experiment

Class AB cell mismatch can distort ratios at low current.

Lower LIMIT through 5 V total and log all outputs at 3 V after 1 s. Repeat at 0 V and after opening the ceiling. Check the missing-rail clamp polarity and current with both rails and with VEE missing.

Proposed pass condition. Require sum 3 V ±0.12 V, FREE under 0.1 V, each ratio within 8% and residual sum under 0.1 V at zero limit. Require reverse bias at −11.3 V and clamp conduction only on positive VEE excursions.

## Package audit

203 proposed fitted instances across 156 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontsLIMIT plus wiper, minus E, drive B · 7/6/5 hands/frontiA sense follower, local feedback · 8/9/10 hands/frontiB sense follower, local feedback · 14/13/12 hands/frontiC sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/frontoOA plus CV, split feedback at tip and driver · 7/6/5 send/frontoOB plus CV, split feedback at tip and driver · 8/9/10 send/frontoOC plus CV, split feedback at tip and driver · 14/13/12 send/frontoFREE plus CV, split feedback at tip and driver | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| bank0 | 1/2/3 negArawdrive from + GND and − negArawnull · 7/6/5 negA from + negAraw and − negA unity feedback · 8/9/10 positiveA from + GND and − positiveA virtual ground · 14/13/12 negBrawdrive from + GND and − negBrawnull | — | bank0VCC, bank0VEE |
| bank1 | 1/2/3 negB from + negBraw and − negB unity feedback · 7/6/5 positiveB from + GND and − positiveB virtual ground · 8/9/10 negCrawdrive from + GND and − negCrawnull · 14/13/12 negC from + negCraw and − negC unity feedback | — | bank1VCC, bank1VEE |
| bank2 | 1/2/3 positiveC from + GND and − positiveC virtual ground · 7/6/5 ceiling from + LIMIT and − ceiling unity feedback · 8/9/10 minusA from + GND and − minusAsum · 14/13/12 OA from + GND and − OA virtual ground | — | bank2VCC, bank2VEE |
| bank3 | 1/2/3 minusB from + GND and − minusBsum · 7/6/5 OB from + GND and − OB virtual ground · 8/9/10 minusC from + GND and − minusCsum · 14/13/12 OC from + GND and − OC virtual ground | — | bank3VCC, bank3VEE |
| bank4 | 1/2/3 ceilingVC from + ceilingVCtap and − ceilingVC unity feedback · 7/6/5 shareddrive from + GND and − sharedNull · 8/9/10 negFree from + GND and − freeNull · 14/13/12 remaining from + GND and − remaining virtual ground | — | bank4VCC, bank4VEE |
| bank5 | 1/2/3 negSparerawdrive from + GND and − negSparerawnull · 7/6/5 negSpare from + negSpareraw and − negSpare unity feedback · 8/9/10 FREE from + GND and − FREE virtual ground | 14/13/12 Plus ground, minus local output, isolated | bank5VCC, bank5VEE |
| handsslow1 | 1/2/3 limitSlow from + RELAX tap and − limitSlow unity feedback · 7/6/5 LIMIT from + LIMIT wiper independent of lamp and − LIMIT unity feedback · 8/9/10 AWT B from + AWT and − AWT E · 14/13/12 AWT from + AWT wiper independent of lamp and − AWT unity feedback | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 BWT B from + BWT and − BWT E · 7/6/5 BWT from + BWT wiper independent of lamp and − BWT unity feedback · 8/9/10 CWT B from + CWT and − CWT E · 14/13/12 CWT from + CWT wiper independent of lamp and − CWT unity feedback | — | handsslow2VCC, handsslow2VEE |
| pathcmp1 | 1/2/3 overload open collector, + overloadp and − overloadm | 7/6/5 plus ground, minus +REF, output isolated | pathcmp1VCC |
| cell1 | 2/3/4 laneAI, control sharedVC, current into minusAsum · 7/6/5 laneBI, control sharedVC, current into minusBsum · 10/11/12 laneCI, control sharedVC, current into minusCsum | 15/14/13 Ground I, VC and O | cell1VCC, cell1VEE |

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
| finish | Black jack nuts | 3 |
| finish | Red jack nuts | 4 |
| finish | Silver 6 × 9 × 0.5 mm washers | 7 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
