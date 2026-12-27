# P037-Core · Moving Pass Window

Use a busy loop and patch both edge CVs. Raise LOW past HIGH with two fingers, then reopen while monitoring BAND. Mix REST back in at equal gain.

**Physical hold · hardware NOT RUN.** One instrument with either front. [Grouped parts](P037-Core-bom.md) · [Expanded obligations](P037-Core.csv) · [Electrical assumptions](engineering.md)

## Playing surface

| Source | Legend | Function | Range or throws | Normal | Load or lamp | Priority | Part |
| --- | --- | --- | --- | --- | --- | --- | --- |
| iIN | IN | Wideband source | ±4 V  | 0 V | 1 MΩ shunt, 4.7 kΩ sense | patch | HYCW-PJ301CM-146B |
| iL-CV | L-CV | Positive raises LOW | ±0.5 V, nominal octave/V  | 0 V | 1 MΩ shunt, 4.7 kΩ sense | patch | HYCW-PJ301CM-146B |
| iH-CV | H-CV | Positive raises HIGH | ±0.5 V, nominal octave/V  | 0 V | 1 MΩ shunt, 4.7 kΩ sense | patch | HYCW-PJ301CM-146B |
| oBAND | BAND | Selected bands before subtraction · driver takes SLOPE | ±4 V sine target  | Continuous even when unloaded, normal isolated | 1.5 kΩ source, ≥100 kΩ, ≤1 nF | patch | HYCW-PJ301CM-146B |
| oREST | REST | Dry minus BAND · driver takes REST | ±8 V design range  | Continuous even when unloaded, normal isolated | 1.5 kΩ source, ≥100 kΩ, ≤1 nF | patch | HYCW-PJ301CM-146B |
| sLOW | LOW | Raise LOW cutoff | 0–5 V, ≈5 octaves  | Start down or fully anticlockwise | Red position meter, 0–2.27 mA as raised. Does not follow external modulation. | live | PTL30-10R0-103B2 |
| sHIGH | HIGH | Raise HIGH cutoff | 0–5 V, ≈5 octaves  | Start down or fully anticlockwise | Red position meter, 0–2.27 mA as raised. Does not follow external modulation. | live | PTL30-10R0-103B2 |
| kSLOPE | SLOPE | Interpolate one and two complete windows | 6 to 12 dB/octave per flank  | Start down or fully anticlockwise | 100 kΩ track between driven ends | live | PTV09A-4025F-B104 |
| bSHIFT | SHIFT | Transpose both edges even during hold | ±5 V, ±0.50 octave  | Click for zero | Buffered wiper | live | PTV09A-4225F-B103 |

## Signal and supply paths

```mermaid
flowchart LR
  rack["Protection and bias · engine"]
  face["Playing surface · front"]
  edges["Move independent boundaries · engine"]
  poles["Separate pass and reject bands · engine"]
  subtract["Return the complement · engine"]
  rack -->|"VCC VEE GND · power bus1"| face
  rack -->|"+REF -REF · power bus2"| face
  rack -->|"VCC VEE GND · power"| edges
  rack -->|"VCC VEE GND · power"| poles
  rack -->|"VCC VEE GND · power"| subtract
  face -->|"IN · analog bus2"| poles
  poles -->|"IN SLOPE · analog"| subtract
  face -->|"SHIFT LOW L-CV · analog bus3"| edges
  rack -->|"-REF · analog"| edges
  edges -->|"ECL ECH · analog"| poles
  face -->|"HIGH H-CV · analog bus4"| edges
  poles -->|"L2 · analog bus4"| face
  poles -->|"L4 · analog bus5"| face
  face -->|"SLOPE · analog bus5"| poles
  subtract -->|"REST · analog bus5"| face
```

| Block | Domain | Purpose | Operation | Topology |
| --- | --- | --- | --- | --- |
| rack | power | Protection and bias | Isolate polarity faults and establish quiet references | Shrouded ±12 V entry, Schottky and PTC per rail, bulk storage and ±5 V reference |
| face | mixed | Playing surface | Sense patch and movement, drive lamps and isolate cables | Buffered controls and protected tips. Cross only driven nodes. |
| edges | analog | Move independent boundaries | Pre-sum each external modulation with its slider before common shift | EC = 1.2 − 0.2(slider + edge CV) − 0.02 SHIFT. Both sums track continuously. |
| poles | analog | Separate pass and reject bands | Each pole makes L = k(X−L)/s and H = X−L | A difference stage, inversion and a 1 nF current integrator form one stable real pole. Cascade LOW high-pass then HIGH low-pass twice. |
| subtract | analog | Return the complement | REST = original input minus selected BAND | Unity difference cell senses the pre-cable band voltage. |

Let g = 10^(−EC/0.66), k = g/(20 kΩ × 1 nF), f = k/2π. Each pass W = s/(s+kL) × kH/(s+kH). SLOPE blends W and W² as complex voltages. The intermediate settings can cancel by phase. A shared shift multiplies both edges. Crossing the edges gives finite rejection, never a hard mute. REST uses the selected instantaneous voltage, avoiding the phase error of separately tuned reject filters.

## Operating states

| Condition | Proposed response |
| --- | --- |
| Timing | Allow 40 ms after a sweep at the slow end. Use 0–5 V faders and ±0.5 V modulation. The extreme control interval is 0–1.4 V. |
| Startup | Check both rails and bias, start muted for 1 s. Respect any longer acquisition below. |
| Reset | No external reset. Reapply both rails from discharge and repeat acquisition. No retained user state. |
| Simultaneous | Low and high set independent real poles. They never exchange identities. SHIFT remains common. |
| Clipping | Limit to 4 V peak sines. The triangle bound for dry minus band is 8 V. Fast steps can exceed the sine bound. |
| Inactive | Dry silence discharges the integrators. Closing the window leaves most of the source in REST. |
| Failure | Phase rotation lifts REST above its expected peak. On rail loss, unplug or overload discard output until requalified. |
| Recovery | Back off CV, allow five slow time constants and verify unity residual reconstruction. |
| Impedance | Local buffers before crossings. Keep summing, lamp sense, timing and hold nodes local. Ground sleeves and conductive panel. |
| Depth With Cable | Front and engine. 10 mm shoulder + two 1.6 mm boards + 12 mm gap + 18.1 mm connector allowance + about 10 mm bend = 53.3 mm. Check socket height, post compression and actual ribbon. |

## Calculated limits

| Quantity | Calculation | Result | Conditions |
| --- | --- | --- | --- |
| Unity-cell corner | 1/(2π × 20000 × 1 nF) | 7957.747155 Hz | 1 nF C0G nominal |
| Open centre | 1/(1+100/1600) | 0.941176 V/V | 100 Hz lower and 1600 Hz upper at 400 Hz |
| Reversed steep | (1/17)² | 0.00346 V/V | same tone and swapped edges |
| Worst slow decay | 1/(2π × 7958 × 10^(−1.4/0.66)) | 0.002644 s | one pole at maximum EC |
| Positive rail | 62 + 1.2 + 3.163 + 4.7 + 10 + 0 | 81.06 mA | Proposed package and load envelope in engineering.md, no short |
| Negative magnitude | 62 + 1.25 + 0 + 10 + 0 | 73.25 mA | Proposed package and load envelope in engineering.md, no short |

**Below 96 mA screen only.** Reference load allowance 3.163 mA, lamps 4.7 mA, regulator including overhead 0 mA. Screen every sustained fault separately. Recheck hot hold before any physical step.

## Experiment · NOT RUN

Phase rotation lifts REST above its expected peak.

Use a 400 Hz sine with edges at 100 and 1600 Hz. Swap, repeat at both SLOPE stops, then sweep 40 Hz–10 kHz.

Proposed pass condition — Swapping costs at least 16 dB at shallow slope and 32 dB at steep. Matched 100 kΩ loads reconstruct dry within 4% below 2 kHz.

## Physical accounting

153 proposed items, 11 IC packages, 37/41 assigned slots, 9 controls and 5 connector pairs. Missing exact order codes on 0 items. Routes outside Standard include global 1, unresolved 57.

| Pair | Front | Engine | Contacts in order |
| --- | --- | --- | --- |
| bus1 | bus1.plug | bus1.socket | VCC / VEE / GND |
| bus2 | bus2.plug | bus2.socket | +REF / -REF / IN |
| bus3 | bus3.plug | bus3.socket | SHIFT / LOW / L-CV |
| bus4 | bus4.plug | bus4.socket | HIGH / H-CV / L2 |
| bus5 | bus5.plug | bus5.socket | L4 / SLOPE / REST |

| Package | Part | Used slots | Parked slots | Bypass IDs |
| --- | --- | --- | --- | --- |
| bias.ic | REF5050AIDGKR | 1 reference | — | bias.ic.VCC |
| pool.engine.amp.1 | OPA4197IPWR | 1/2/3 rack/bias invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | OPA4197IPWR | 1/2/3 face/iIN sense follower, local feedback · 7/6/5 face/bSHIFT unity wiper buffer · 8/9/10 face/sLOW plus wiper, minus E, drive B · 14/13/12 face/iL-CV sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | OPA4197IPWR | 1/2/3 face/sHIGH plus wiper, minus E, drive B · 7/6/5 face/iH-CV sense follower, local feedback · 8/9/10 face/oBAND plus audio, unity feedback before limit · 14/13/12 face/oREST plus audio, unity feedback before limit | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| engine_amp1 | OPA4197IPWR | 1/2/3 edges / neg5 follows -REF at plus, output to minus · 7/6/5 edges / sumL inverting sum of LOW, L-CV with plus grounded · 8/9/10 edges / posL inverting sum of sumL with plus grounded · 14/13/12 edges / ECL inverting sum of posL, SHIFT, -REF, neg5 with plus grounded | — | engine_amp1VCC, engine_amp1VEE |
| engine_amp2 | OPA4197IPWR | 1/2/3 edges / sumH inverting sum of HIGH, H-CV with plus grounded · 7/6/5 edges / posH inverting sum of sumH with plus grounded · 8/9/10 edges / ECH inverting sum of posH, SHIFT, -REF, neg5 with plus grounded · 14/13/12 poles / H1 = IN minus L1, equal matched ratios | — | engine_amp2VCC, engine_amp2VEE |
| engine_amp3 | OPA4197IPWR | 1/2/3 poles / N1 inverting sum of H1 with plus grounded · 7/6/5 poles / L1 transimpedance, plus ground, minus at current output · 8/9/10 poles / H2 = H1 minus L2, equal matched ratios · 14/13/12 poles / N2 inverting sum of H2 with plus grounded | — | engine_amp3VCC, engine_amp3VEE |
| engine_amp4 | OPA4197IPWR | 1/2/3 poles / L2 transimpedance, plus ground, minus at current output · 7/6/5 poles / H3 = L2 minus L3, equal matched ratios · 8/9/10 poles / N3 inverting sum of H3 with plus grounded · 14/13/12 poles / L3 transimpedance, plus ground, minus at current output | — | engine_amp4VCC, engine_amp4VEE |
| engine_amp5 | OPA4197IPWR | 1/2/3 poles / H4 = H3 minus L4, equal matched ratios · 7/6/5 poles / N4 inverting sum of H4 with plus grounded · 8/9/10 poles / L4 transimpedance, plus ground, minus at current output · 14/13/12 subtract / REST = IN minus SLOPE, equal matched ratios | — | engine_amp5VCC, engine_amp5VEE |
| front_amp1 | OPA4197IPWR | 1/2/3 face / LOW follows sLOW wiper at plus, output to minus · 7/6/5 face / HIGH follows sHIGH wiper at plus, output to minus · 8/9/10 face / SLOPE follows kSLOPE wiper at plus, output to minus | 14/13/12 Plus grounded, local follower with isolated output | front_amp1VCC, front_amp1VEE |
| engine_cell1 | SSI2164S-TU | 2/3/4 poles / L1 from N1, control ECL, current to L1 minus · 7/6/5 poles / L2 from N2, control ECH, current to L2 minus · 10/11/12 poles / L3 from N3, control ECL, current to L3 minus · 15/14/13 poles / L4 from N4, control ECH, current to L4 minus | — | engine_cell1VCC, engine_cell1VEE |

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
| RC0603FR-071ML | assembly — No assembly commitment for RC0603FR-071ML Confirm exact package, process and service for C105578 before route selection |
| RC0603FR-071R2L | assembly — No assembly commitment for RC0603FR-071R2L Confirm exact package, process and service for C137771 before route selection |
| RC0603FR-072K2L | assembly — No assembly commitment for RC0603FR-072K2L Confirm exact package, process and service for C114662 before route selection |
| RC0603FR-074K7L | assembly — No assembly commitment for RC0603FR-074K7L Confirm exact package, process and service for C99782 before route selection |
| RC1206FR-7W1K5L | assembly — No assembly commitment for RC1206FR-7W1K5L Confirm exact package, process and service for C4049550 before route selection |
| REF5050AIDGKR | assembly — No assembly commitment for REF5050AIDGKR Confirm exact package, process and service for C194571 before route selection |
| RT0603BRD0751KL | assembly — No assembly commitment for RT0603BRD0751KL Confirm exact package, process and service for C861458 before route selection |
| SS14-E3/61T | assembly — No assembly commitment for SS14-E3/61T Confirm exact package, process and service for C47460 before route selection |
| SSI2164S-TU | tube qualification — A split lot may not retain the requested tube packing. Confirm original label, feeder intake and assembly route. |
