# P039-Core · Voltage Terraces

Patch all three outputs and S-CV. Set DRIVE fully up. Run a ±2 V slow triangle, move BIAS through zero with STEP low, then widen the gaps.

**Physical hold · hardware NOT RUN.** One instrument with either front. [Grouped parts](P039-Core-bom.md) · [Expanded obligations](P039-Core.csv) · [Electrical assumptions](engineering.md)

## Playing surface

| Source | Legend | Function | Range or throws | Normal | Load or lamp | Priority | Part |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sSTEP | STEP | Increase the span, leaving DAC heights fixed | 0–5 V  | Start down or fully anticlockwise | Red position meter, 0–2.27 mA as raised. Does not follow external modulation. | live | PTL30-10R0-103B2 |
| sBLEND | BLEND | Interpolate original input and selected staircase | dry to wet  | Start down or fully anticlockwise | Positive wiper half cycles and DC. Dark at zero, 2.2 kΩ sense. | live | PTL30-10R0-103B2 |
| kDRIVE | DRIVE | Set amplitude presented to the thresholds | silence to unity  | Start down or fully anticlockwise | 100 kΩ track between driven ends | live | PTV09A-4025F-B104 |
| bBIAS | BIAS | Offset only the comparator signal | ±5 V for ±1 V offset  | Click for zero | Buffered wiper | live | PTV09A-4225F-B103 |
| iIN | IN | Triangle or audio | ±3 V  | 0 V | 1 MΩ shunt, 4.7 kΩ sense | patch | HYCW-PJ301CM-146B |
| iS-CV | S-CV | Positive spreads the boundaries | ±2 V  | 0 V | 1 MΩ shunt, 4.7 kΩ sense | patch | HYCW-PJ301CM-146B |
| oSTAIR | STAIR | Selected voltage code · driver takes linear | nominal ±2 V  | Continuous even when unloaded, normal isolated | 1.5 kΩ source, ≥100 kΩ, ≤1 nF | patch | HYCW-PJ301CM-146B |
| oERROR | ERROR | IN minus STAIR · driver takes ERROR | up to ±5 V  | Continuous even when unloaded, normal isolated | 1.5 kΩ source, ≥100 kΩ, ≤1 nF | patch | HYCW-PJ301CM-146B |
| oMIX | MIX | Buffered BLEND · driver takes BLEND | nominal ±3 V  | Continuous even when unloaded, normal isolated | 1.5 kΩ source, ≥100 kΩ, ≤1 nF | patch | HYCW-PJ301CM-146B |

## Signal and supply paths

```mermaid
flowchart LR
  rack["Protection and bias · engine"]
  face["Playing surface · front"]
  span["Set the terrace walls · engine"]
  compare["Read the thermometer · engine"]
  dac["Turn counts into plateaux · engine"]
  error["Expose the missing voltage · engine"]
  rack -->|"VCC VEE GND · power bus1"| face
  rack -->|"+REF -REF · power bus2"| face
  rack -->|"VCC VEE GND · power"| span
  rack -->|"VCC VEE GND 5V +REF · power"| compare
  rack -->|"VCC VEE GND 5V +REF · power"| dac
  rack -->|"VCC VEE GND · power"| error
  rack -->|"-REF · analog"| span
  rack -->|"-REF · analog"| dac
  face -->|"IN · analog bus2"| span
  face -->|"DRIVE BIAS STEP · analog bus3"| span
  face -->|"S-CV · analog bus4"| span
  span -->|"IN · analog"| error
  span -->|"X negV negThird third V · analog"| compare
  compare -->|"N0 N1 N2 N3 · logic"| dac
  dac -->|"linear · analog"| error
  error -->|"linear ERROR · analog bus4"| face
```

| Block | Domain | Purpose | Operation | Topology |
| --- | --- | --- | --- | --- |
| rack | power | Protection and bias | Isolate polarity faults and establish quiet references | Shrouded ±12 V entry, Schottky and PTC per rail, bulk storage and ±5 V reference and 5 V logic with two 100 Ω parallel feeds and permanent 4.4 kΩ series preload. |
| face | mixed | Playing surface | Sense patch and movement, drive lamps and isolate cables | Buffered controls and protected tips. Cross only driven nodes. |
| span | analog | Set the terrace walls | Build symmetric boundaries around the biased waveform | V = 1 + 0.4 STEP + 0.2 S-CV. Buffered outer values and one-third taps set four transitions. |
| compare | mixed | Read the thermometer | Compare level-shifted signal and references in the positive domain | Buffer each midpoint with +5 reference. One offsetX follower drives four plus inputs. Each threshold follower drives one minus input. Each collector has a pull-up to logic and a Schmitt inverter. |
| dac | mixed | Turn counts into plateaux | Read complementary thermometer bits as negative weights | Four equal 100 kΩ inputs and 20 kΩ feedback. Two −5 V branches add 2 V. Capture, when present, precedes conversion. |
| error | analog | Expose the missing voltage | Subtract the staircase from the original input | Equal-ratio subtractor and separate dry to wet fade. |

X = DRIVE wiper + 0.2 BIAS. At span V the thresholds are −V, −V/3, V/3 and V. Average both sides separately with +REF to stay between about 0.4 and 4.6 V over the intended input range. Each collector is high above threshold. Schmitt inversion gives N = 1 below. For 5 V logic the DAC returns 2 − sum(N) volts. No analog hysteresis at the four decision points, so hovering inputs can chatter even with clean logic transitions. A single mixed comparator would lose intermediate steps. The shared midpoint follower supplies four LM393B plus pins. Count all four currents against one shared source and a fifth at each individual threshold comparison. Use voltages measured at the buffered controls. See the full error chain in engineering.md.

## Operating states

| Condition | Proposed response |
| --- | --- |
| Timing | Use ≤1 kHz triangles and allow 10 µs between threshold changes. Each 4.7 kΩ pull-up at 50 pF takes 0.52 µs for 10–90%. Comparator overdrive and bounce need verification. |
| Startup | Check both rails and bias, start muted for 1 s. Respect any longer acquisition below. |
| Reset | No external reset. Reapply both rails from discharge and repeat acquisition. No retained user state. |
| Simultaneous | STEP and S-CV alter crossings, not heights. BIAS moves X alone. ERROR always subtracts from the original dry input. |
| Clipping | Keep X within ±4 V and span 0.6–3.4 V. Faster or larger signals can produce missing codes or common-mode violation. |
| Inactive | No input with zero BIAS selects the middle code apart from offsets. BLEND down leaves MIX dry regardless of the code. |
| Failure | Near a wall, comparator dispersion creates repeated transitions. On rail loss, unplug or overload discard output until requalified. |
| Recovery | Return BIAS to centre and lower amplitude. Check a five-level slow ramp in both directions. |
| Impedance | Local buffers before crossings. Keep summing, lamp sense, timing and hold nodes local. Ground sleeves and conductive panel. |
| Depth With Cable | Front and engine. 10 mm shoulder + two 1.6 mm boards + 12 mm gap + 18.1 mm connector allowance + about 10 mm bend = 53.3 mm. Check socket height, post compression and actual ribbon. |

## Calculated limits

| Quantity | Calculation | Result | Conditions |
| --- | --- | --- | --- |
| Plateau count | 1 + crossings of four distinct thresholds | 5 levels | 2 V peak, STEP and S-CV zero, DRIVE full |
| Wide-step count | 1 + crossings at ±1 V only | 3 levels | same signal, STEP 5 V, span 3 V |
| Shared comparator load | 4 × (50 + 25) | 300 nA | Hot bias plus full offset-current allowance per pin, intentionally conservative |
| Comparator load referred to X | 2 × (4+1) × 75 nA × 50.05 kΩ | 37.5375 mV | Conservative source-resistance ceiling even with the five followers |
| Comparison allowance | 2 × (9 + 1.51 + 1 + 18.76875 + 4) | 68.5575 mV | Two midpoint ratios, follower bias and offset, five pin loads, comparator offset |
| Wall uncertainty | 22 + 76 + 68.5575 | 166.5575 mV | Input and wall synthesis plus comparison. Use a rounded ±180 mV static guard at measured settings. |
| Supply gain error | 4 × 0.2 × 0.25 | 0.2 V | all four bits high at ±5% logic rail error before logic output drops |
| Guaranteed resistor load floor | 4750 / (4400 × 1.01) | 1.068857 mA | Within the regulated window. Even at 1 mA the load line is below 4.75 V. |
| Preload ceiling | 5250 / (4400 × 0.99) | 1.205234 mA | Steady 5.25 V |
| Logic output allowance | 1.21 + 4 × 1.13 + 0 × 0.18 + 0 × 2.76 + 0 × 10 + 3 | 8.73 mA | Bleed, collector pulls, divider, LINK overlap, noise and logic reserve. No noise source. |
| Logic feed sum | 8.73 + 9 | 17.73 mA | Includes bias allowance. Reserve 22 mA at VCC. |
| Regulator input floor | 11.3 − 22 × 50.5 / 1000 | 10.189 V | Both feed arms present |
| Per feed resistor ceiling | (22 × 0.0505)² / 99 × 1000 | 12.467889 mW | Two 100 Ω arms, ±1%, steady screen |
| Regulator power ceiling | 12 × 22 | 264 mW | Conservative full input power |
| Regulator junction screen | 50 + 115 × 0.012 × 22 | 80.36 °C | At 50 °C ambient using SOIC estimate, check local heating |
| Positive rail | 54 + 24.8 + 2.538 + 6.55 + 10 + 0 | 97.89 mA | Proposed package and load envelope in engineering.md, no short |
| Negative magnitude | 54 + 1.25 + 4.2 + 10 + 0 | 69.45 mA | Proposed package and load envelope in engineering.md, no short |

**HOLD above 96 mA.** Reference load allowance 2.538 mA, lamps 6.55 mA, regulator including overhead 22 mA. Screen every sustained fault separately. Recheck hot hold before any physical step.

## Experiment · NOT RUN

Near a wall, comparator dispersion creates repeated transitions.

At 10 Hz count plateaux at STEP 0 and 5 V, sum ERROR and STAIR with equal loads, then dwell just off a wall.

Proposed pass condition — Obtain five then three levels and under 4% full-scale sum error. No extra edges outside a ±180 mV input-referred guard.

## Physical accounting

141 proposed items, 14 IC packages, 40/46 assigned slots, 9 controls and 4 connector pairs. Missing exact order codes on 0 items. Routes outside Standard include unresolved 54.

| Pair | Front | Engine | Contacts in order |
| --- | --- | --- | --- |
| bus1 | bus1.plug | bus1.socket | VCC / VEE / GND |
| bus2 | bus2.plug | bus2.socket | +REF / -REF / IN |
| bus3 | bus3.plug | bus3.socket | DRIVE / BIAS / STEP |
| bus4 | bus4.plug | bus4.socket | S-CV / linear / ERROR |

| Package | Part | Used slots | Parked slots | Bypass IDs |
| --- | --- | --- | --- | --- |
| bias.ic | REF5050AIDGKR | 1 reference | — | bias.ic.VCC |
| five.ic | UA78L05ACDR | 1 logic | — | five.ic.input, five.ic.output |
| pool.engine.amp.1 | OPA4197IPWR | 1/2/3 rack/bias invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | OPA4197IPWR | 1/2/3 face/iIN sense follower, local feedback · 7/6/5 face/bBIAS unity wiper buffer · 8/9/10 face/sSTEP plus wiper, minus E, drive B · 14/13/12 face/iS-CV sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | OPA4197IPWR | 1/2/3 face/oSTAIR plus audio, unity feedback before limit · 7/6/5 face/oERROR plus audio, unity feedback before limit · 8/9/10 face/oMIX plus audio, unity feedback before limit | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| front_amp1 | OPA4197IPWR | 1/2/3 face / DRIVE follows kDRIVE wiper at plus, output to minus · 7/6/5 face / STEP follows sSTEP wiper at plus, output to minus · 8/9/10 face / sBLEND lamp plus buffered wiper, minus E, output B · 14/13/12 face / BLEND follows sBLEND wiper at plus, output to minus | — | front_amp1VCC, front_amp1VEE |
| engine_amp1 | OPA4197IPWR | 1/2/3 span / negX inverting sum of DRIVE, BIAS with plus grounded · 7/6/5 span / X inverting sum of negX with plus grounded · 8/9/10 span / negSpan inverting sum of STEP, S-CV with plus grounded · 14/13/12 span / V inverting sum of negSpan, -REF with plus grounded | — | engine_amp1VCC, engine_amp1VEE |
| engine_amp2 | OPA4197IPWR | 1/2/3 span / negV inverting sum of V with plus grounded · 7/6/5 span / third follows third tap at plus, output to minus · 8/9/10 span / negThird follows negThird tap at plus, output to minus · 14/13/12 compare / offsetX follows offsetX tap at plus, output to minus | — | engine_amp2VCC, engine_amp2VEE |
| engine_amp3 | OPA4197IPWR | 1/2/3 compare / offsetnegV follows offsetnegV tap at plus, output to minus · 7/6/5 compare / offsetnegThird follows offsetnegThird tap at plus, output to minus · 8/9/10 compare / offsetthird follows offsetthird tap at plus, output to minus · 14/13/12 compare / offsetV follows offsetV tap at plus, output to minus | — | engine_amp3VCC, engine_amp3VEE |
| engine_amp4 | OPA4197IPWR | 1/2/3 dac / Q0 follows N0 at plus, output to minus · 7/6/5 dac / Q1 follows N1 at plus, output to minus · 8/9/10 dac / Q2 follows N2 at plus, output to minus · 14/13/12 dac / Q3 follows N3 at plus, output to minus | — | engine_amp4VCC, engine_amp4VEE |
| engine_amp5 | OPA4197IPWR | 1/2/3 dac / linear inverting sum of Q0, Q1, Q2, Q3, -REF with plus grounded · 7/6/5 error / ERROR = IN minus linear, equal matched ratios | 8/9/10 Plus grounded, local follower with isolated output · 14/13/12 Plus grounded, local follower with isolated output | engine_amp5VCC, engine_amp5VEE |
| engine_cmp1 | LM393BIPWR | 1/2/3 compare / plus offsetX, minus offsetnegV, collector T0 high above threshold · 7/6/5 compare / plus offsetX, minus offsetnegThird, collector T1 high above threshold | — | engine_cmp1VCC |
| engine_cmp2 | LM393BIPWR | 1/2/3 compare / plus offsetX, minus offsetthird, collector T2 high above threshold · 7/6/5 compare / plus offsetX, minus offsetV, collector T3 high above threshold | — | engine_cmp2VCC |
| engine_nand1 | SN74HC132PWR | 1/2/3 compare / Invert T0 to N0, high below threshold · 4/5/6 compare / Invert T1 to N1, high below threshold · 9/10/8 compare / Invert T2 to N2, high below threshold · 12/13/11 compare / Invert T3 to N3, high below threshold | — | engine_nand15V |

## Open evidence by identity

| Candidate | Unresolved fields and next checks |
| --- | --- |
| 1206L016WR | assembly — No assembly commitment for 1206L016WR Confirm exact package, process and service for C151161 before route selection manufacturer evidence — Mirror or family limits cannot qualify this role Obtain exact manufacturer drawing and limits for 1206L016WR |
| BAV199-7-F | assembly — No assembly commitment for BAV199-7-F Confirm exact package, process and service for C155248 before route selection pinout — Wrong clamp direction Confirm numbered leads and diode polarity |
| BAV99,215 | assembly — No assembly commitment for BAV99,215 Confirm exact package, process and service for C2500 before route selection manufacturer evidence — Mirror or family limits cannot qualify this role Obtain exact manufacturer drawing and limits for BAV99,215 |
| CC0603JRNPO9BN220 | assembly — No assembly commitment for CC0603JRNPO9BN220 Confirm exact package, process and service for C105620 before route selection |
| CC0603KRX7R9BB104 | assembly — No assembly commitment for CC0603KRX7R9BB104 Confirm exact package, process and service for C14663 before route selection |
| CL10A105KB8NNNC | assembly — No assembly commitment for CL10A105KB8NNNC Confirm exact package, process and service for C15849 before route selection |
| CL31A106KBHNNNE | assembly — No assembly commitment for CL31A106KBHNNNE Confirm exact package, process and service for C13585 before route selection |
| HX PZ2.54-1x3P TP-YQ | assembly — No assembly commitment for HX PZ2.54-1x3P TP-YQ Confirm exact package, process and service for C41417360 before route selection manufacturer evidence — Mirror or family limits cannot qualify this role Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | assembly — No assembly commitment for HYCW-PJ301CM-146B Confirm exact package, process and service for C56407603 before route selection manufacturer evidence — Mirror or family limits cannot qualify this role Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B model — Drawing lacks listing cross-reference Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | assembly — No assembly commitment for IDC2.54-01-05PZS Confirm exact package, process and service for C7501626 before route selection key — Shifted or reversed cable Confirm pin 1 and shroud with keyed cable manufacturer evidence — Mirror or family limits cannot qualify this role Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| OPA4197IPWR | assembly — No assembly commitment for OPA4197IPWR Confirm exact package, process and service for C2057327 before route selection |
| PM254V-11-03-H85 | assembly — No assembly commitment for PM254V-11-03-H85 Confirm exact package, process and service for C541850 before route selection manufacturer evidence — Mirror or family limits cannot qualify this role Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | assembly — No assembly commitment for PTL30-10R0-103B2 Confirm exact package, process and service for C17590043 before route selection lamp — Low-current brightness unspecified Check B positive and E negative at 1 mA |
| PTV09A-4225F-B103 | assembly — No assembly commitment for PTV09A-4225F-B103 Confirm exact package, process and service for C5440403 before route selection |
| RC0603FR-07100RL | assembly — No assembly commitment for RC0603FR-07100RL Confirm exact package, process and service for C105588 before route selection |
| RC0603FR-071ML | assembly — No assembly commitment for RC0603FR-071ML Confirm exact package, process and service for C105578 before route selection |
| RC0603FR-071R2L | assembly — No assembly commitment for RC0603FR-071R2L Confirm exact package, process and service for C137771 before route selection |
| RC0603FR-072K2L | assembly — No assembly commitment for RC0603FR-072K2L Confirm exact package, process and service for C114662 before route selection |
| RC0603FR-074K7L | assembly — No assembly commitment for RC0603FR-074K7L Confirm exact package, process and service for C99782 before route selection |
| RC1206FR-7W1K5L | assembly — No assembly commitment for RC1206FR-7W1K5L Confirm exact package, process and service for C4049550 before route selection |
| REF5050AIDGKR | assembly — No assembly commitment for REF5050AIDGKR Confirm exact package, process and service for C194571 before route selection |
| RT0603BRD0751KL | assembly — No assembly commitment for RT0603BRD0751KL Confirm exact package, process and service for C861458 before route selection |
| SS14-E3/61T | assembly — No assembly commitment for SS14-E3/61T Confirm exact package, process and service for C47460 before route selection |
| UA78L05ACDR | assembly — No assembly commitment for UA78L05ACDR Confirm exact package, process and service for C87360 before route selection |
