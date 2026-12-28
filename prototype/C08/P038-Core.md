# P038-Core · Moving Vocal Tract

Feed a 4 V peak saw. Add air with BREATH and space the three peaks. With SCALE patched, narrow WIDTH while turning SIZE through zero. Compare the three bands in VOICE with F3 alone on HIGH. Then hold SIZE and SCALE at zero. With F3 down, raise F2 from bottom to top and listen for the pitch on HIGH to stay put.

**Physical hold · hardware NOT RUN.** One instrument with either front. [Grouped parts](P038-Core-bom.md) · [Expanded obligations](P038-Core.csv) · [Electrical assumptions](engineering.md)

## Playing surface

| Source | Legend | Function | Range or throws | Normal | Load or lamp | Priority | Part |
| --- | --- | --- | --- | --- | --- | --- | --- |
| kBREATH | BREATH | Turn toward filtered noise from external saw | dry to air  | Start down or fully anticlockwise | 100 kΩ track between driven ends | live | PTV09A-4025F-B104 |
| bSIZE | SIZE | Shift all peaks together. Positive raises frequencies. | ±5 V, ±0.50 octave  | Click for zero | Buffered wiper | live | PTV09A-4225F-B103 |
| sF1 | F1 | Raise peak 1 without changing the other two | 0–5 V, 2.52 octaves  | Start down or fully anticlockwise | Red position meter, 0–2.27 mA as raised. Does not follow external modulation. | live | PTL30-10R0-103B2 |
| sF2 | F2 | Raise peak 2 without changing the other two | 0–5 V, 2.52 octaves  | Start down or fully anticlockwise | Red position meter, 0–2.27 mA as raised. Does not follow external modulation. | live | PTL30-10R0-103B2 |
| sF3 | F3 | Raise peak 3 without changing the other two | 0–5 V, 2.52 octaves  | Start down or fully anticlockwise | Red position meter, 0–2.27 mA as raised. Does not follow external modulation. | live | PTL30-10R0-103B2 |
| sWIDTH | WIDTH | Increase damping and broaden all bands | 0–5 V, Q ≈5.72 to 2.39  | Start down or fully anticlockwise | Red position meter, 0–2.27 mA as raised. Does not follow external modulation. | live | PTL30-10R0-103B2 |
| iIN | IN | Saw or external noise | ±4 V  | 0 V | 1 MΩ shunt, 4.7 kΩ sense | patch | HYCW-PJ301CM-146B |
| iSCALE | SCALE | External transpose | ±0.5 V at ≈1 octave/V  | 0 V | 1 MΩ shunt, 4.7 kΩ sense | patch | HYCW-PJ301CM-146B |
| oVOICE | VOICE | Three-band mean · driver takes VOICE | ±3 V design target  | Continuous even when unloaded, normal isolated | 1.5 kΩ source, ≥100 kΩ, ≤1 nF | patch | HYCW-PJ301CM-146B |
| oHIGH | HIGH | B3 alone · driver takes B3 | ±3 V design target  | Continuous even when unloaded, normal isolated | 1.5 kΩ source, ≥100 kΩ, ≤1 nF | patch | HYCW-PJ301CM-146B |

## Signal and supply paths

```mermaid
flowchart LR
  rack["Protection and bias · engine"]
  face["Playing surface · front"]
  source["Excite the resonators · engine"]
  pitch["Maintain octave intervals · engine"]
  tract["Three parallel state-variable bands · engine"]
  voice["Isolate the F3 band on HIGH · engine"]
  rack -->|"VCC VEE GND · power bus1"| face
  rack -->|"+REF -REF · power bus2"| face
  rack -->|"VCC VEE GND 5V · power"| source
  rack -->|"VCC VEE GND · power"| pitch
  rack -->|"VCC VEE GND · power"| tract
  rack -->|"VCC VEE GND · power"| voice
  rack -->|"-REF · analog"| pitch
  source -->|"air · analog bus2"| face
  face -->|"BREATH · analog bus3"| source
  source -->|"BREATH · analog"| tract
  face -->|"SIZE SCALE · analog bus3"| pitch
  face -->|"WIDTH F1 F2 · analog bus4"| pitch
  pitch -->|"damping EC1 EC2 EC3 · analog"| tract
  tract -->|"B1 B2 B3 · analog"| voice
  face -->|"F3 · analog bus5"| pitch
  voice -->|"VOICE B3 · analog bus5"| face
```

| Block | Domain | Purpose | Operation | Topology |
| --- | --- | --- | --- | --- |
| rack | power | Protection and bias | Isolate polarity faults and establish quiet references | Shrouded ±12 V entry, Schottky and PTC per rail, bulk storage and ±5 V reference and 5 V logic with two 100 Ω parallel feeds and permanent 4.4 kΩ series preload. |
| face | mixed | Playing surface | Sense patch and movement, drive lamps and isolate cables | Buffered controls and protected tips. Cross only driven nodes. |
| source | mixed | Excite the resonators | Blend the external source with AC coupled white noise | Fixed programmed noise generator, filtered white output and passive blend. |
| pitch | analog | Maintain octave intervals | Offset the common bus separately for each resonance | EC = base − 0.1 F − 0.02 SIZE − 0.2 SCALE. WIDTH sets damping independently. |
| tract | analog | Three parallel state-variable bands | Integrate inverted high then inverted band, feed both back | H = −0.1 source − L − D, B = −kH/s, L = −kB/s, D = −dB. Keep each triplet in a separate quad. |
| voice | analog | Isolate the F3 band on HIGH | Average the three B voltages for VOICE | One inverting average then polarity restoration. Feed HIGH from B3 even when F2 is higher. |

Each B/source = 0.1ks/(s² + dks + k²) with k = 10^(−EC/0.66)/(20 kΩ × 1 nF). EC bases 1, 0.8 and 0.6 V come from −5, −4 and −3 V. Damping d = 10^(−(0.5 − 0.05 WIDTH)/0.66). The three frequency pairs share their own silicon with their damping cell. The fourth section is grounded. A shared damping bus sets bandwidth, so WIDTH also changes peak level. Separate dry and noise positions remain continuous on the fixed generator. HIGH is wired to B3. Its frequency follows F3 even when another band is tuned above it.

## Operating states

| Condition | Proposed response |
| --- | --- |
| Timing | White pulses near 100 kHz, 4.7 kΩ × 1 nF low pass at 33.9 kHz and 1 MΩ × 100 nF high pass at 1.59 Hz. Allow 1 s after power or source changes. |
| Startup | Check both rails and bias, start muted for 1 s. Respect any longer acquisition below. |
| Reset | No external reset. Reapply both rails from discharge and repeat acquisition. No retained user state. |
| Simultaneous | Colliding peaks add coherently, making the 1/3 mix essential. HIGH always follows B3. |
| Clipping | Keep excitation near 4 V peak. Upper F3 at simultaneous positive limits reaches EC −0.1 V, about 11.3 kHz. Loop delay there can reduce damping. |
| Inactive | BREATH down with IN empty removes excitation. Noise still runs, so check feedthrough and free oscillation. |
| Failure | The narrow loop self-excites at the high end. On rail loss, unplug or overload discard output until requalified. |
| Recovery | Broaden WIDTH and lower SIZE. Fully power cycle after a noise-source brownout. |
| Impedance | Local buffers before crossings. Keep summing, lamp sense, timing and hold nodes local. Ground sleeves and conductive panel. |
| Depth With Cable | Front and engine. 10 mm shoulder + two 1.6 mm boards + 12 mm gap + 18.1 mm connector allowance + about 10 mm bend = 53.3 mm. Check socket height, post compression and actual ribbon. |
| Processing | Purchased noise generator, internal timing near 100 kHz. No host converter, schedule, memory, programming or external reset. Check brownout. |

## Calculated limits

| Quantity | Calculation | Result | Conditions |
| --- | --- | --- | --- |
| F1 at centre | 7957.75 × 10^(−0.75/0.66) | 581.335246 Hz | all three faders 2.5 V, SIZE and SCALE zero |
| Peak ratio | 10^(0.2/0.66) | 2.009233 ratio | equal fader voltages |
| Aligned peak ceiling | 4 × 0.1 × 10^(0.5/0.66) | 2.288947 V peak | three equal peaks averaged, sine only |
| Decay to 1% | ln(100) × 5.723 / (π × 121) | 0.06934 s | slowest 121 Hz, narrowest band |
| Crossed F2 | 7957.75 × 10^(−(0.8 − 0.1 × 5)/0.66) | 2794.118602 Hz | F2 fully up, SIZE and SCALE zero |
| Crossed F3 on HIGH | 7957.75 × 10^(−0.6/0.66) | 981.068614 Hz | F3 fully down, SIZE and SCALE zero |
| Guaranteed resistor load floor | 4750 / (4400 × 1.01) | 1.068857 mA | Within the regulated window. Even at 1 mA the load line is below 4.75 V. |
| Preload ceiling | 5250 / (4400 × 0.99) | 1.205234 mA | Steady 5.25 V |
| Logic output allowance | 1.21 + 0 × 1.13 + 0 × 0.18 + 0 × 2.76 + 1 × 10 + 3 | 14.21 mA | Bleed, collector pulls, divider, LINK overlap, noise and logic reserve. NOISE2 current unknown, 10 mA is a conditional allocation only. |
| Logic feed sum | 14.21 + 9 | 23.21 mA | Includes bias allowance. Reserve 25 mA at VCC. |
| Regulator input floor | 11.3 − 25 × 50.5 / 1000 | 10.0375 V | Both feed arms present |
| Per feed resistor ceiling | (25 × 0.0505)² / 99 × 1000 | 16.100063 mW | Two 100 Ω arms, ±1%, steady screen |
| Regulator power ceiling | 12 × 25 | 300 mW | Conservative full input power |
| Regulator junction screen | 50 + 115 × 0.012 × 25 | 84.5 °C | At 50 °C ambient using SOIC estimate, check local heating |
| Positive rail | 96 + 26.2 + 4.413 + 9.4 + 10 + 0 | 146.01 mA | Proposed package and load envelope in engineering.md, no short |
| Negative magnitude | 96 + 1.25 + 0 + 10 + 0 | 107.25 mA | Proposed package and load envelope in engineering.md, no short |

**HOLD above 120 and 96 mA.** Reference load allowance 4.413 mA, lamps 9.4 mA, regulator including overhead 25 mA. Screen every sustained fault separately. Recheck hot hold before any physical step.

## Experiment · NOT RUN

The narrow loop self-excites at the high end.

With SIZE and SCALE at zero and F1 and F3 down, sweep F2 fully up in noise. Compare HIGH and VOICE. Measure each peak in noise, step SCALE by +0.5 V and remove both inputs using BREATH dry and grounded IN.

Proposed pass condition — HIGH stays near 981 Hz while F2 reaches about 2794 Hz in VOICE. Peak ratios remain within 5% of their previous values and all tails fall 40 dB within 150 ms.

## Physical accounting

223 proposed items, 18 IC packages, 48/63 assigned slots, 10 controls and 5 connector pairs. Missing exact order codes on 0 items. Routes outside Standard include global 3, hand 1, unresolved 66.

| Pair | Front | Engine | Contacts in order |
| --- | --- | --- | --- |
| bus1 | bus1.plug | bus1.socket | VCC / VEE / GND |
| bus2 | bus2.plug | bus2.socket | +REF / -REF / air |
| bus3 | bus3.plug | bus3.socket | BREATH / SIZE / SCALE |
| bus4 | bus4.plug | bus4.socket | WIDTH / F1 / F2 |
| bus5 | bus5.plug | bus5.socket | F3 / VOICE / B3 |

| Package | Part | Used slots | Parked slots | Bypass IDs |
| --- | --- | --- | --- | --- |
| bias.ic | REF5050AIDGKR | 1 reference | — | bias.ic.VCC |
| five.ic | UA78L05ACDR | 1 logic | — | five.ic.input, five.ic.output |
| pool.engine.amp.1 | OPA4197IPWR | 1/2/3 rack/bias invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | OPA4197IPWR | 1/2/3 face/iIN sense follower, local feedback · 7/6/5 face/bSIZE unity wiper buffer · 8/9/10 face/iSCALE sense follower, local feedback · 14/13/12 face/sWIDTH plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | OPA4197IPWR | 1/2/3 face/sF1 plus wiper, minus E, drive B · 7/6/5 face/sF2 plus wiper, minus E, drive B · 8/9/10 face/sF3 plus wiper, minus E, drive B · 14/13/12 face/oVOICE plus audio, unity feedback before limit | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | OPA4197IPWR | 1/2/3 face/oHIGH plus audio, unity feedback before limit | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| engine_white1 | NOISE2 | 3 source / White pulses to reconstruction filter | — | engine_white15V |
| engine_amp1 | OPA4197IPWR | 1/2/3 source / air follows AC input at plus, output to minus · 7/6/5 pitch / damping inverting sum of -REF, WIDTH with plus grounded · 8/9/10 pitch / neg4 follows neg4 tap at plus, output to minus · 14/13/12 pitch / neg3 follows neg3 tap at plus, output to minus | — | engine_amp1VCC, engine_amp1VEE |
| engine_amp2 | OPA4197IPWR | 1/2/3 pitch / EC1 inverting sum of F1, SIZE, SCALE, -REF with plus grounded · 7/6/5 tract / H1 inverting sum of BREATH, L1, D1 with plus grounded · 8/9/10 tract / B1 transimpedance, plus ground, minus at current output · 14/13/12 tract / L1 transimpedance, plus ground, minus at current output | — | engine_amp2VCC, engine_amp2VEE |
| engine_amp3 | OPA4197IPWR | 1/2/3 tract / D1 transimpedance, plus ground, minus at current output · 7/6/5 pitch / EC2 inverting sum of F2, SIZE, SCALE, neg4 with plus grounded · 8/9/10 tract / H2 inverting sum of BREATH, L2, D2 with plus grounded · 14/13/12 tract / B2 transimpedance, plus ground, minus at current output | — | engine_amp3VCC, engine_amp3VEE |
| engine_amp4 | OPA4197IPWR | 1/2/3 tract / L2 transimpedance, plus ground, minus at current output · 7/6/5 tract / D2 transimpedance, plus ground, minus at current output · 8/9/10 pitch / EC3 inverting sum of F3, SIZE, SCALE, neg3 with plus grounded · 14/13/12 tract / H3 inverting sum of BREATH, L3, D3 with plus grounded | — | engine_amp4VCC, engine_amp4VEE |
| engine_amp5 | OPA4197IPWR | 1/2/3 tract / B3 transimpedance, plus ground, minus at current output · 7/6/5 tract / L3 transimpedance, plus ground, minus at current output · 8/9/10 tract / D3 transimpedance, plus ground, minus at current output · 14/13/12 voice / negativeVoice inverting sum of B1, B2, B3 with plus grounded | — | engine_amp5VCC, engine_amp5VEE |
| engine_amp6 | OPA4197IPWR | 1/2/3 voice / VOICE inverting sum of negativeVoice with plus grounded | 7/6/5 Plus grounded, local follower with isolated output · 8/9/10 Plus grounded, local follower with isolated output · 14/13/12 Plus grounded, local follower with isolated output | engine_amp6VCC, engine_amp6VEE |
| front_amp1 | OPA4197IPWR | 1/2/3 face / BREATH follows kBREATH wiper at plus, output to minus · 7/6/5 face / WIDTH follows sWIDTH wiper at plus, output to minus · 8/9/10 face / F1 follows sF1 wiper at plus, output to minus · 14/13/12 face / F2 follows sF2 wiper at plus, output to minus | — | front_amp1VCC, front_amp1VEE |
| front_amp2 | OPA4197IPWR | 1/2/3 face / F3 follows sF3 wiper at plus, output to minus | 7/6/5 Plus grounded, local follower with isolated output · 8/9/10 Plus grounded, local follower with isolated output · 14/13/12 Plus grounded, local follower with isolated output | front_amp2VCC, front_amp2VEE |
| engine_cell1 | SSI2164S-TU | 2/3/4 tract / B1 from H1, control EC1, current to B1 minus · 7/6/5 tract / L1 from B1, control EC1, current to L1 minus · 10/11/12 tract / D1 from B1, control damping, current to D1 minus | 15/14/13 I, EC and O grounded | engine_cell1VCC, engine_cell1VEE |
| engine_cell2 | SSI2164S-TU | 2/3/4 tract / B2 from H2, control EC2, current to B2 minus · 7/6/5 tract / L2 from B2, control EC2, current to L2 minus · 10/11/12 tract / D2 from B2, control damping, current to D2 minus | 15/14/13 I, EC and O grounded | engine_cell2VCC, engine_cell2VEE |
| engine_cell3 | SSI2164S-TU | 2/3/4 tract / B3 from H3, control EC3, current to B3 minus · 7/6/5 tract / L3 from B3, control EC3, current to L3 minus · 10/11/12 tract / D3 from B3, control damping, current to D3 minus | 15/14/13 I, EC and O grounded | engine_cell3VCC, engine_cell3VEE |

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
| DS1001-01-08BT1NSF6X-JKB | fit — Generic outline cannot guarantee insertion. Compare actual NOISE2 pin width and seated height. |
| HX PZ2.54-1x3P TP-YQ | assembly — No assembly commitment for HX PZ2.54-1x3P TP-YQ Confirm exact package, process and service for C41417360 before route selection manufacturer evidence — Mirror or family limits cannot qualify this role Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | assembly — No assembly commitment for HYCW-PJ301CM-146B Confirm exact package, process and service for C56407603 before route selection manufacturer evidence — Mirror or family limits cannot qualify this role Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B model — Drawing lacks listing cross-reference Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | assembly — No assembly commitment for IDC2.54-01-05PZS Confirm exact package, process and service for C7501626 before route selection key — Shifted or reversed cable Confirm pin 1 and shroud with keyed cable manufacturer evidence — Mirror or family limits cannot qualify this role Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| NOISE2 | brand — Storefront names Microchip. The catalog identifies the programmed part by Electric Druid. Confirm labelled programmed part, DIP body and pin version before intake. rating — Limits, draw and dip restart unspecified. Verify 4.75–5.25 V, 10 mA allocation and cold restart with maker before trial. |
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
| SSI2164S-TU | tube qualification — A split lot may not retain the requested tube packing. Confirm original label, feeder intake and assembly route. |
| UA78L05ACDR | assembly — No assembly commitment for UA78L05ACDR Confirm exact package, process and service for C87360 before route selection |
