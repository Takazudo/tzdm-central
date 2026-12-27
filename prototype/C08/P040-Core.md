# P040-Core · Unequal Clipping

Patch CLIP and CUT. Send a 3 V peak sine. Put BOTTOM at its deepest limit and TOP halfway, then raise DRIVE while leaving KNEE hard and OFFSET centred.

**Physical hold · hardware NOT RUN.** One instrument with either front. [Grouped parts](P040-Core-bom.md) · [Expanded obligations](P040-Core.csv) · [Electrical assumptions](engineering.md)

## Playing surface

| Source | Legend | Function | Range or throws | Normal | Load or lamp | Priority | Part |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sTOP | TOP | Raise ceiling | 0–5 V  | Start down or fully anticlockwise | Red position meter, 0–2.27 mA as raised. Does not follow external modulation. | live | PTL30-10R0-103B2 |
| sBOTTOM | BOTTOM | Move the floor farther below zero | 0–5 V  | Start down or fully anticlockwise | Red position meter, 0–2.27 mA as raised. Does not follow external modulation. | live | PTL30-10R0-103B2 |
| sDRIVE | DRIVE | Raise gain before offset | 0–5 V, about 0.50 to 2.01× at zero CV  | Start down or fully anticlockwise | Red position meter, 0–2.27 mA as raised. Does not follow external modulation. | live | PTL30-10R0-103B2 |
| kKNEE | KNEE | Turn toward diode rounding before the stops | hard to soft  | Start down or fully anticlockwise | 100 kΩ track between driven ends | live | PTV09A-4025F-B104 |
| bOFFSET | OFFSET | Move the waveform against fixed stops | ±5 V, adds ±1 V  | Click for zero | Buffered wiper | live | PTV09A-4225F-B103 |
| iIN | IN | Source for asymmetric saturation | ±3 V  | 0 V | 1 MΩ shunt, 4.7 kΩ sense | patch | HYCW-PJ301CM-146B |
| iD-CV | D-CV | Positive raises gain | ±1 V  | 0 V | 1 MΩ shunt, 4.7 kΩ sense | patch | HYCW-PJ301CM-146B |
| oCLIP | CLIP | hard directly · driver takes hard | ±8 V budget  | Continuous even when unloaded, normal isolated | 1.5 kΩ source, ≥100 kΩ, ≤1 nF | patch | HYCW-PJ301CM-146B |
| oCUT | CUT | Driven minus hard, includes soft rounding · driver takes CUT | ±9 V budget  | Continuous even when unloaded, normal isolated | 1.5 kΩ source, ≥100 kΩ, ≤1 nF | patch | HYCW-PJ301CM-146B |

## Signal and supply paths

```mermaid
flowchart LR
  rack["Protection and bias · engine"]
  face["Playing surface · front"]
  push["Set drive and DC · engine"]
  limits["Set positive and negative limits · engine"]
  knee["Round before limiting · engine"]
  shave["Enforce independent stops · engine"]
  residual["Separate lost peaks · engine"]
  rack -->|"VCC VEE GND · power bus1"| face
  rack -->|"+REF -REF · power bus2"| face
  rack -->|"VCC VEE GND · power"| push
  rack -->|"VCC VEE GND · power"| limits
  rack -->|"VCC VEE GND · power"| knee
  rack -->|"VCC VEE GND · power"| shave
  rack -->|"VCC VEE GND · power"| residual
  rack -->|"-REF · analog"| push
  rack -->|"+REF · analog"| limits
  face -->|"IN · analog bus2"| push
  face -->|"D-CV DRIVE OFFSET · analog bus3"| push
  push -->|"driven · analog"| knee
  push -->|"driven · analog"| residual
  face -->|"TOP BOTTOM · analog bus4"| limits
  limits -->|"ceiling floor · analog"| shave
  knee -->|"driven · analog bus4"| face
  knee -->|"soft · analog bus5"| face
  face -->|"KNEE · analog bus5"| knee
  knee -->|"KNEE · analog"| shave
  shave -->|"hard · analog"| residual
  residual -->|"hard · analog bus5"| face
  residual -->|"CUT · analog bus6"| face
```

| Block | Domain | Purpose | Operation | Topology |
| --- | --- | --- | --- | --- |
| rack | power | Protection and bias | Isolate polarity faults and establish quiet references | Shrouded ±12 V entry, Schottky and PTC per rail, bulk storage and ±5 V reference |
| face | mixed | Playing surface | Sense patch and movement, drive lamps and isolate cables | Buffered controls and protected tips. Cross only driven nodes. |
| push | analog | Set drive and DC | Drive both half cycles, then translate by OFFSET | EC = 0.2 − 0.08 DRIVE − 0.04 D-CV. Add signed offset after gain. |
| limits | analog | Set positive and negative limits | Map fader ends to magnitudes of 1 to 5 V | Average each fader with +REF using 20 kΩ and 80 kΩ. Invert the lower magnitude. |
| knee | analog | Round before limiting | Crossfade raw and diode-compressed drive | A reverse parallel pair bypasses part of an inverting feedback resistor at high amplitude. Restore polarity before blending. |
| shave | analog | Enforce independent stops | Select the lesser of KNEE and ceiling, then the greater of that and floor | Two active-diode contestants on each bus with opposite standby paths. Buffer each bus separately. |
| residual | analog | Separate lost peaks | CUT = driven input minus the clamped signal, always before post gain or return | Four equal ratios feed the residual driver. CLIP has its own finishing path. |

At 1.5× drive the raw sine reaches ±4.5 V. The upper stop is +3 V and the lower is −5 V, so only the positive lobe loses 1.5 V. Hard limiting first computes min(u, ceiling) and then max(result, floor). Standby diodes keep the losing amplifiers near conduction. Turning KNEE clockwise blends in a 20 kΩ feedback path shunted by two series junctions and 10 kΩ, one string per polarity. For 1.2 V total forward drop the compressed magnitude above onset is approximately (|u| + 2.4)/3. This is a curved input transfer ahead of the independent hard limits. The upper MIN bus can follow the entire negative drive before the lower stop acts. Its positive pull and the losing ceiling feedback both enter the winning sink. The lower MAX winner sources its pull and the standby path. Bounds include ±9 V knee and 5.1 V stop envelopes.

## Operating states

| Condition | Proposed response |
| --- | --- |
| Timing | Continuous, initially test 200 Hz then 10 kHz. Local 22 kΩ × 47 pF gives a 154 kHz scale, not a settling guarantee. |
| Startup | Check both rails and bias, start muted for 1 s. Respect any longer acquisition below. |
| Reset | No external reset. Reapply both rails from discharge and repeat acquisition. No retained user state. |
| Simultaneous | OFFSET follows gain. The hard floor and ceiling cannot cross. Increasing KNEE may prevent either stop being reached. |
| Clipping | CUT includes rounding. Below junction conduction and inside both stops, expect approximately zero. Stay below 9 V driven to preserve recovery margin. |
| Inactive | At zero OFFSET, silence should give nearly zero CUT. With positive bias a DC output is intentional. |
| Failure | Inactive clamp saturation delays handover. On rail loss, unplug or overload discard output until requalified. |
| Recovery | Remove the transient, lower DRIVE and inspect standby recovery near each limit. Reject oscillation or persistent DC. |
| Impedance | Local buffers before crossings. Keep summing, lamp sense, timing and hold nodes local. Ground sleeves and conductive panel. |
| Depth With Cable | Front and engine. 10 mm shoulder + two 1.6 mm boards + 12 mm gap + 18.1 mm connector allowance + about 10 mm bend = 53.3 mm. Check socket height, post compression and actual ribbon. |

## Calculated limits

| Quantity | Calculation | Result | Conditions |
| --- | --- | --- | --- |
| Positive turn-on angle | asin(3/4.5) | 41.8103 degrees | hard branch, unbiased |
| Peak cut | 4.5 − 3 | 1.5 V | same instant as positive peak |
| Highest driven magnitude | 3 × 10^(0.24/0.66) + 1 | 7.930389 V | maximum positive offset, drive and CV |
| MIN pull to +12 | (12 + 9) / 21.78 | 0.964187 mA | MIN follows −9 V at the worst pull corner |
| MAX pull to −12 | (12 + 5.1) / 21.78 | 0.785124 mA | MAX can reach the high stop at +5.1 V |
| Standby per bus | (9 + 5.1) / 21.78 | 0.647383 mA | One losing branch per bus, active feedback error included in reserve |
| MIN winner sink | (21 + 14.1) / 21.78 | 1.61157 mA | Upper pull plus standby |
| MAX winner source | (17.1 + 14.1) / 21.78 | 1.432507 mA | Independent extrema deliberately summed |
| Clamp supply reserve | round up (35.1 + 31.2) / 21.78 | 3.1 mA | Added to each rail beyond the ordinary 10 mA drive reserve |
| Positive rail | 53 + 1.2 + 3.788 + 7.05 + 10 + 3.1 | 78.14 mA | Proposed package and load envelope in engineering.md, no short |
| Negative magnitude | 53 + 1.25 + 0 + 10 + 3.1 | 67.35 mA | Proposed package and load envelope in engineering.md, no short |

**Below 96 mA screen only.** Reference load allowance 3.788 mA, lamps 7.05 mA, regulator including overhead 0 mA. Screen every sustained fault separately. Recheck hot hold before any physical step.

## Experiment · NOT RUN

Inactive clamp saturation delays handover.

Sweep 200 Hz amplitude through both limits, apply a 1 ms overdrive burst, then a 0.5 V tone.

Proposed pass condition — Independent knees within 0.15 V, then under 50 mV residual within 100 µs of return at hard setting.

## Physical accounting

146 proposed items, 10 IC packages, 31/37 assigned slots, 9 controls and 6 connector pairs. Missing exact order codes on 0 items. Routes outside Standard include global 1, unresolved 58.

| Pair | Front | Engine | Contacts in order |
| --- | --- | --- | --- |
| bus1 | bus1.plug | bus1.socket | VCC / VEE / GND |
| bus2 | bus2.plug | bus2.socket | +REF / -REF / IN |
| bus3 | bus3.plug | bus3.socket | D-CV / DRIVE / OFFSET |
| bus4 | bus4.plug | bus4.socket | TOP / BOTTOM / driven |
| bus5 | bus5.plug | bus5.socket | soft / KNEE / hard |
| bus6 | bus6.plug | bus6.socket | CUT / NC / NC |

| Package | Part | Used slots | Parked slots | Bypass IDs |
| --- | --- | --- | --- | --- |
| bias.ic | REF5050AIDGKR | 1 reference | — | bias.ic.VCC |
| pool.engine.amp.1 | OPA4197IPWR | 1/2/3 rack/bias invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | OPA4197IPWR | 1/2/3 face/iIN sense follower, local feedback · 7/6/5 face/iD-CV sense follower, local feedback · 8/9/10 face/sDRIVE plus wiper, minus E, drive B · 14/13/12 face/bOFFSET unity wiper buffer | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | OPA4197IPWR | 1/2/3 face/sTOP plus wiper, minus E, drive B · 7/6/5 face/sBOTTOM plus wiper, minus E, drive B · 8/9/10 face/oCLIP plus audio, unity feedback before limit · 14/13/12 face/oCUT plus audio, unity feedback before limit | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| front_amp1 | OPA4197IPWR | 1/2/3 face / DRIVE follows sDRIVE wiper at plus, output to minus · 7/6/5 face / TOP follows sTOP wiper at plus, output to minus · 8/9/10 face / BOTTOM follows sBOTTOM wiper at plus, output to minus · 14/13/12 face / KNEE follows kKNEE wiper at plus, output to minus | — | front_amp1VCC, front_amp1VEE |
| engine_amp1 | OPA4197IPWR | 1/2/3 push / ec inverting sum of -REF, D-CV, DRIVE with plus grounded · 7/6/5 push / minusGain transimpedance, plus ground, minus at current output · 8/9/10 push / negOffset inverting sum of OFFSET with plus grounded · 14/13/12 push / driven inverting sum of minusGain, negOffset with plus grounded | — | engine_amp1VCC, engine_amp1VEE |
| engine_amp2 | OPA4197IPWR | 1/2/3 limits / ceiling follows ceiling tap at plus, output to minus · 7/6/5 limits / mag follows mag tap at plus, output to minus · 8/9/10 limits / floor inverting sum of mag with plus grounded · 14/13/12 knee / softInv inverting sum of driven with plus grounded | — | engine_amp2VCC, engine_amp2VEE |
| engine_amp3 | OPA4197IPWR | 1/2/3 knee / soft inverting sum of softInv with plus grounded · 7/6/5 shave / upper follows min bus at plus, output to minus · 8/9/10 shave / hard follows max bus at plus, output to minus · 14/13/12 residual / CUT = driven minus hard, equal matched ratios | — | engine_amp3VCC, engine_amp3VEE |
| engine_cell1 | SSI2164S-TU | 2/3/4 push / minusGain from IN, control ec, current to minusGain minus | 7/6/5 I, EC and O grounded · 10/11/12 I, EC and O grounded · 15/14/13 I, EC and O grounded | engine_cell1VCC, engine_cell1VEE |
| engine_clamp1 | OPA4991IPWR | 1/2/3 shave / min0 plus KNEE, minus min0 sense, drive diode junction · 7/6/5 shave / min1 plus ceiling, minus min1 sense, drive diode junction · 8/9/10 shave / max0 plus upper, minus max0 sense, drive diode junction · 14/13/12 shave / max1 plus floor, minus max1 sense, drive diode junction | — | engine_clamp1VCC, engine_clamp1VEE |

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
