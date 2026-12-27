# P036-Core · Harmonic Extractor

Patch EVEN and ODD into separate monitor channels. Send a 200 Hz cosine at 5 V peak, isolate H3 in OUT and move DRIVE below centre without disturbing H2.

**Physical hold · hardware NOT RUN.** One instrument with either front. [Grouped parts](P036-Core-bom.md) · [Expanded obligations](P036-Core.csv) · [Electrical assumptions](engineering.md)

## Playing surface

| Source | Legend | Function | Range or throws | Normal | Load or lamp | Priority | Part |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sROOT | ROOT | Raise x in OUT only | mute to unity  | Start down or fully anticlockwise | Positive wiper half cycles and DC. Dark at zero, 2.2 kΩ sense. | live | PTL30-10R0-103B2 |
| sH2 | H2 | Raise E in OUT only | mute to unity  | Start down or fully anticlockwise | Positive wiper half cycles and DC. Dark at zero, 2.2 kΩ sense. | live | PTL30-10R0-103B2 |
| sH3 | H3 | Raise O in OUT only | mute to unity  | Start down or fully anticlockwise | Positive wiper half cycles and DC. Dark at zero, 2.2 kΩ sense. | live | PTL30-10R0-103B2 |
| kDRIVE | DRIVE | Raise amplitude to trade cancellation for root leakage | 0–5 V, unity at 2.5 V without CV  | Start down or fully anticlockwise | Buffered wiper | live | PTV09A-4025F-B104 |
| iIN | IN | Sine, mark 5 V peak at unity | ±5 V nominal  | 0 V | 1 MΩ shunt, 4.7 kΩ sense | patch | HYCW-PJ301CM-146B |
| iD-CV | D-CV | Positive opens drive | ±1 V  | 0 V | 1 MΩ shunt, 4.7 kΩ sense | patch | HYCW-PJ301CM-146B |
| oOUT | OUT | Scaled sum of partials · driver takes OUT | ≤3.55 V peak at calibration  | Continuous even when unloaded, normal isolated | 1.5 kΩ source, ≥100 kΩ, ≤1 nF | patch | HYCW-PJ301CM-146B |
| oEVEN | EVEN | E direct, including DC · driver takes E | 2.5 V peak at calibration  | Continuous even when unloaded, normal isolated | 1.5 kΩ source, ≥100 kΩ, ≤1 nF | patch | HYCW-PJ301CM-146B |
| oODD | ODD | O direct, including leakage · driver takes O | 3.125 V peak ideal  | Continuous even when unloaded, normal isolated | 1.5 kΩ source, ≥100 kΩ, ≤1 nF | patch | HYCW-PJ301CM-146B |

## Signal and supply paths

```mermaid
flowchart LR
  rack["Protection and bias · engine"]
  face["Playing surface · front"]
  drive["Set the polynomial scale · engine"]
  multiply["Generate signed products · engine"]
  draw["Extract and sum partials · engine"]
  rack -->|"VCC VEE GND · power bus1"| face
  rack -->|"+REF -REF · power bus2"| face
  rack -->|"VCC VEE GND · power"| drive
  rack -->|"VCC VEE GND · power"| multiply
  rack -->|"VCC VEE GND · power"| draw
  face -->|"IN · analog bus2"| drive
  face -->|"DRIVE D-CV · analog bus3"| drive
  rack -->|"-REF · analog"| drive
  drive -->|"x negativex · analog"| multiply
  drive -->|"x · analog"| draw
  multiply -->|"S C · analog"| draw
  rack -->|"-REF · analog"| draw
  draw -->|"x · analog bus3"| face
  face -->|"ROOT H2 · analog bus4"| draw
  draw -->|"E · analog bus4"| face
  draw -->|"O OUT · analog bus5"| face
  face -->|"H3 · analog bus5"| draw
```

| Block | Domain | Purpose | Operation | Topology |
| --- | --- | --- | --- | --- |
| rack | power | Protection and bias | Isolate polarity faults and establish quiet references | Shrouded ±12 V entry, Schottky and PTC per rail, bulk storage and ±5 V reference |
| face | mixed | Playing surface | Sense patch and movement, drive lamps and isolate cables | Buffered controls and protected tips. Cross only driven nodes. |
| drive | analog | Set the polynomial scale | Convert DRIVE and modulation to exponential gain | Unity inversion after current to voltage conversion. EC = 0.125 − DRIVE/20 − D-CV/40 V. |
| multiply | analog | Generate signed products | S = x·y/10, C = x·S/10 − 3x/16 | SOIC four quadrant pair. Buffered negative x divider 130 kΩ over 30 kΩ feeds the second Z. |
| draw | analog | Extract and sum partials | E = 2.5 − 2S and O = −10C. OUT is one third of the three drawbars. | Each tap precedes its level. Invert the sum twice, first through a divider-equivalent 30 kΩ input per voice. |

At unity, S = 1.25(1 + cos 2ωt). Subtract its DC and double with opposite sign. Z on the second product cancels 3x/16 only for the calibrated amplitude. The root coefficient at O is 1.875A − 0.075A³, with third coefficient −0.025A³. Tap a single product and the 200 Hz term remains, hence the separate cancel divider. No input gives +2.5 V at E, a deliberate DC consequence. Keep DC out of a loudspeaker path.

## Operating states

| Condition | Proposed response |
| --- | --- |
| Timing | Continuous products. Use 50–1000 Hz sine trials after 1 s for bias. 1 MHz typical multiplier bandwidth is not cancellation bandwidth. |
| Startup | Check both rails and bias, start muted for 1 s. Respect any longer acquisition below. |
| Reset | No external reset. Reapply both rails from discharge and repeat acquisition. No retained user state. |
| Simultaneous | DRIVE and D-CV add in dB. Drawbars change only OUT, so the direct spectrum stays audible. |
| Clipping | Constrain &#124;x&#124; and &#124;y&#124; to 5 V for isolation. At 7 V equal peaks O reaches −21.175 V ideal and the output saturates. |
| Inactive | Silencing ROOT cannot null leakage in O. Silence at IN still produces even DC. |
| Failure | Two-percent full-scale product error can swamp a quiet partial. On rail loss, unplug or overload discard output until requalified. |
| Recovery | Centre DRIVE, reduce input to 4 V and verify both products recover before recalibrating. |
| Impedance | Local buffers before crossings. Keep summing, lamp sense, timing and hold nodes local. Ground sleeves and conductive panel. |
| Depth With Cable | Front and engine. 10 mm shoulder + two 1.6 mm boards + 12 mm gap + 18.1 mm connector allowance + about 10 mm bend = 53.3 mm. Check socket height, post compression and actual ribbon. |

## Calculated limits

| Quantity | Calculation | Result | Conditions |
| --- | --- | --- | --- |
| Odd third | −10 × 5³ / 400 | -3.125 V peak | ideal 5 V cosine |
| Leakage at reduced drive | 1.875×4 − 0.075×4³ | 2.7 V peak | 4 V after drive |
| Cancellation sensitivity | abs(1.875 − 0.225×25) × 0.05 | 0.1875 V peak | first order root leak for 1% amplitude error |
| Multiplier offset exposure | 10 × 0.02 × 10 | 2 V | single product error at rated ±15 V, not a lower rail guarantee |
| Positive rail | 68 + 1.2 + 0.663 + 12.6 + 10 + 0 | 92.46 mA | Proposed package and load envelope in engineering.md, no short |
| Negative magnitude | 68 + 0 + 12.6 + 10 + 0 | 90.6 mA | Proposed package and load envelope in engineering.md, no short |

**Below 96 mA screen only.** Reference load allowance 0.663 mA, lamps 12.6 mA, regulator including overhead 0 mA. Screen every sustained fault separately. Recheck hot hold before any physical step.

## Experiment · NOT RUN

Two-percent full-scale product error can swamp a quiet partial.

Sweep 4–5 V at 200 Hz with DRIVE calibrated, record DC and FFT independently at E and O.

Proposed pass condition — At 5 V the 400 and 600 Hz lines respectively exceed the root by 12 dB. At 4 V expect the O root above the third.

## Physical accounting

125 proposed items, 12 IC packages, 26/39 assigned slots, 9 controls and 5 connector pairs. Missing exact order codes on 0 items. Routes outside Standard include global 3, unresolved 49.

| Pair | Front | Engine | Contacts in order |
| --- | --- | --- | --- |
| bus1 | bus1.plug | bus1.socket | VCC / VEE / GND |
| bus2 | bus2.plug | bus2.socket | +REF / -REF / IN |
| bus3 | bus3.plug | bus3.socket | DRIVE / D-CV / x |
| bus4 | bus4.plug | bus4.socket | ROOT / E / H2 |
| bus5 | bus5.plug | bus5.socket | O / H3 / OUT |

| Package | Part | Used slots | Parked slots | Bypass IDs |
| --- | --- | --- | --- | --- |
| bias.ic | REF5050AIDGKR | 1 reference | — | bias.ic.VCC |
| pool.engine.amp.1 | OPA4197IPWR | 1/2/3 rack/bias invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | OPA4197IPWR | 1/2/3 face/iIN sense follower, local feedback · 7/6/5 face/kDRIVE unity wiper buffer · 8/9/10 face/iD-CV sense follower, local feedback · 14/13/12 face/oEVEN plus audio, unity feedback before limit | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | OPA4197IPWR | 1/2/3 face/oODD plus audio, unity feedback before limit · 7/6/5 face/oOUT plus audio, unity feedback before limit | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| engine_amp1 | OPA4197IPWR | 1/2/3 drive / halfRef follows halfRef tap at plus, output to minus · 7/6/5 drive / EC inverting sum of halfRef, DRIVE, D-CV with plus grounded · 8/9/10 drive / negativex transimpedance, plus ground, minus at current output · 14/13/12 drive / x inverting sum of negativex with plus grounded | — | engine_amp1VCC, engine_amp1VEE |
| engine_amp2 | OPA4197IPWR | 1/2/3 multiply / cancel follows cancel tap at plus, output to minus · 7/6/5 draw / E inverting sum of S, -REF with plus grounded · 8/9/10 draw / O inverting sum of C with plus grounded · 14/13/12 draw / negativeMix inverting sum of ROOT, H2, H3 with plus grounded | — | engine_amp2VCC, engine_amp2VEE |
| engine_amp3 | OPA4197IPWR | 1/2/3 draw / OUT inverting sum of negativeMix with plus grounded | 7/6/5 Plus grounded, local follower with isolated output · 8/9/10 Plus grounded, local follower with isolated output · 14/13/12 Plus grounded, local follower with isolated output | engine_amp3VCC, engine_amp3VEE |
| engine_cell1 | SSI2164S-TU | 2/3/4 drive / negativex from IN, control EC, current to negativex minus | 7/6/5 I, EC and O grounded · 10/11/12 I, EC and O grounded · 15/14/13 I, EC and O grounded | engine_cell1VCC, engine_cell1VEE |
| engine_multiply1 | AD633ARZ | 7/8/1/2/4/5 multiply / X1 x, X2 ground, Y1 x, Y2 ground, Z ground, W S | — | engine_multiply1VCC, engine_multiply1VEE |
| engine_multiply2 | AD633ARZ | 7/8/1/2/4/5 multiply / X1 x, X2 ground, Y1 S, Y2 ground, Z cancel, W C | — | engine_multiply2VCC, engine_multiply2VEE |
| front_amp1 | OPA4197IPWR | 1/2/3 face / sROOT lamp plus buffered wiper, minus E, output B · 7/6/5 face / ROOT follows sROOT wiper at plus, output to minus · 8/9/10 face / sH2 lamp plus buffered wiper, minus E, output B · 14/13/12 face / H2 follows sH2 wiper at plus, output to minus | — | front_amp1VCC, front_amp1VEE |
| front_amp2 | OPA4197IPWR | 1/2/3 face / sH3 lamp plus buffered wiper, minus E, output B · 7/6/5 face / H3 follows sH3 wiper at plus, output to minus | 8/9/10 Plus grounded, local follower with isolated output · 14/13/12 Plus grounded, local follower with isolated output | front_amp2VCC, front_amp2VEE |

## Open evidence by identity

| Candidate | Unresolved fields and next checks |
| --- | --- |
| 1206L016WR | assembly — No assembly commitment for 1206L016WR Confirm exact package, process and service for C151161 before route selection manufacturer evidence — Mirror or family limits cannot qualify this role Obtain exact manufacturer drawing and limits for 1206L016WR |
| AD633ARZ | error — At the lower rails product offset can bury the third harmonic or skew a crossfade. Characterize zero, gain and feedthrough at ±11.3 V, including temperature. |
| BAV199-7-F | assembly — No assembly commitment for BAV199-7-F Confirm exact package, process and service for C155248 before route selection pinout — Wrong clamp direction Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence — Mirror or family limits cannot qualify this role Obtain exact manufacturer drawing and limits for BAV99,215 |
| CC0603JRNPO9BN220 | assembly — No assembly commitment for CC0603JRNPO9BN220 Confirm exact package, process and service for C105620 before route selection |
| CC0603KRX7R9BB104 | assembly — No assembly commitment for CC0603KRX7R9BB104 Confirm exact package, process and service for C14663 before route selection |
| CL10A105KB8NNNC | assembly — No assembly commitment for CL10A105KB8NNNC Confirm exact package, process and service for C15849 before route selection |
| CL31A106KBHNNNE | assembly — No assembly commitment for CL31A106KBHNNNE Confirm exact package, process and service for C13585 before route selection |
| HX PZ2.54-1x3P TP-YQ | assembly — No assembly commitment for HX PZ2.54-1x3P TP-YQ Confirm exact package, process and service for C41417360 before route selection manufacturer evidence — Mirror or family limits cannot qualify this role Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | assembly — No assembly commitment for HYCW-PJ301CM-146B Confirm exact package, process and service for C56407603 before route selection manufacturer evidence — Mirror or family limits cannot qualify this role Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B model — Drawing lacks listing cross-reference Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | assembly — No assembly commitment for IDC2.54-01-05PZS Confirm exact package, process and service for C7501626 before route selection key — Shifted or reversed cable Confirm pin 1 and shroud with keyed cable manufacturer evidence — Mirror or family limits cannot qualify this role Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| OPA4197IPWR | assembly — No assembly commitment for OPA4197IPWR Confirm exact package, process and service for C2057327 before route selection |
| PM254V-11-03-H85 | assembly — No assembly commitment for PM254V-11-03-H85 Confirm exact package, process and service for C541850 before route selection manufacturer evidence — Mirror or family limits cannot qualify this role Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp — Low-current brightness unspecified Check B positive and E negative at 1 mA |
| PTV09A-4025F-B104 | assembly — No assembly commitment for PTV09A-4025F-B104 Confirm exact package, process and service for C5830005 before route selection |
| RC0603FR-071ML | assembly — No assembly commitment for RC0603FR-071ML Confirm exact package, process and service for C105578 before route selection |
| RC0603FR-071R2L | assembly — No assembly commitment for RC0603FR-071R2L Confirm exact package, process and service for C137771 before route selection |
| RC0603FR-074K7L | assembly — No assembly commitment for RC0603FR-074K7L Confirm exact package, process and service for C99782 before route selection |
| RC1206FR-7W1K5L | assembly — No assembly commitment for RC1206FR-7W1K5L Confirm exact package, process and service for C4049550 before route selection |
| REF5050AIDGKR | assembly — No assembly commitment for REF5050AIDGKR Confirm exact package, process and service for C194571 before route selection |
| RT0603BRD0751KL | assembly — No assembly commitment for RT0603BRD0751KL Confirm exact package, process and service for C861458 before route selection |
| SS14-E3/61T | assembly — No assembly commitment for SS14-E3/61T Confirm exact package, process and service for C47460 before route selection |
| SSI2164S-TU | tube qualification — A split lot may not retain the requested tube packing. Confirm original label, feeder intake and assembly route. |
