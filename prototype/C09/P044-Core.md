# P044-Core · Spectral Imprint

Patch speech and sustained noise. Lower LOWMID as HIMID comes up, then move SHIFT one band.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p044) · [Grouped population](P044-Core-bom.md) · [Per-instance CSV](P044-Core.csv)

## Playing states

Separate voice and carrier with corresponding filters. Detect positive peaks, smooth each, scale with the fader, map to a destination and servo its gain. SHIFT has a central direct zone. Clockwise sends contour n to carrier n+1. Counterclockwise selects n−1.

| Condition | Response |
| --- | --- |
| Timing | Nominal clock about 13 kHz. Charge only above the stored voltage. Discharge continuously through the selected resistance. |
| Startup | STOP isolates eight sense inputs, inhibits all attack switches and discharges the live envelopes. Require at least 15 ms of STOP after valid rails. Lower faders until references settle. |
| Reset | Power cycle only. SHIFT has a central direct zone. Clockwise sends contour n to carrier n+1. Counterclockwise selects n−1. |
| Simultaneous | A positive band exceeding its buffered live store by about 0.15 V enables charge as decay continues. Negative and zero crossings leave the decay path alone. SHIFT moves all destinations together and drops any contour that falls outside the bank. |
| Clipping | Overlapping bands can add in phase. Reduce CARR first. A silent voice should release all channels. |
| Inactive | Closed faders suppress their contour. Silence on CARR still permits a positive ENV. |
| Failure | Loaded middle filters may overlap enough to erase the intended articulation. |
| Recovery | Remove fault, discharge both reservoirs, reapply both rails and repeat startup with outputs muted. Verify steady state before patching. |
| Impedance | Keep timing, storage and summing nodes on the engine. Raw wipers terminate on the front. Only driven signals cross with their listed returns. |
| Depth with cable | 10 mm shoulder, 12 mm stack, estimated 43.3 mm through plug. Reserve 53…58 mm including bend. Engagement and cable unknown. |

## Signal flow

```text
ATTACK, DECAY vs CLOCK ramp → fast charge and discharge duty
VOICE → four filters → four peak detectors → gated charge → four RC followers
band vs live store → isolated, lifted comparison → RUN-qualified charge gate
STOP → isolate comparator paths and discharge all four live stores
live followers → BASS, LOWMID, HIMID, AIR
scaled envelopes → 0.22 × sum → ENV
scaled envelopes → SHIFT destination → four servo commands
CARR → four filters → four controlled gains → sum → OUT
```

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
  rack -->|"5V · logic supply"| hands
  rack -->|"GND · logic supply"| hands
  hands -->|"ATTACK · buffered input or wiper"| path
  hands -->|"DECAY · buffered input or wiper"| path
  hands -->|"SHIFT · buffered input or wiper"| path
  hands -->|"BASS · buffered input or wiper"| path
  hands -->|"LOWMID · buffered input or wiper"| path
  hands -->|"HIMID · buffered input or wiper"| path
  hands -->|"AIR · buffered input or wiper"| path
  hands -->|"VOICE · buffered input or wiper"| path
  hands -->|"CARR · buffered input or wiper"| path
  path -->|"contour1 · buffered returns"| hands
  path -->|"contour2 · buffered returns"| hands
  path -->|"contour3 · buffered returns"| hands
  path -->|"contour4 · buffered returns"| hands
  path -->|"OUT · pre-driver"| send
  path -->|"ENV · pre-driver"| send
  rack -->|"5V GND · supply"| time
  path -->|"UPPER LOWER rising1…4 · 5 V logic"| time
  time -->|"RUN STOP allow1…4 DIRECT · switch commands"| path
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Limit rail faults and supply both boards | Shrouded bus, Schottkys, PTCs, reservoirs, REF5050 and precision inverter, UA78L05 | 25 |
| hands | Read the patch and playing surface | Protected followers, buffered tracks and independent red lamp returns | 43 |
| send | Isolate patch cables | Local feedback before each 1.5 kΩ limit | 5 |
| time | Decode band direction and sampling | Schmitt NAND decoder and hold release | 10 |
| path | Transfer four contours onto an independent carrier | Two four-band filter banks → four precision rectifiers with level-shifted comparison and attack/release stores → faders → adjacent switch matrix → four linear 2164 pairs | 269 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate8 | mate8.plug ↔ mate8.socket | 5V, GND, NC |
| mate10 | mate10.plug ↔ mate10.socket | ATTACK, DECAY, SHIFT |
| mate13 | mate13.plug ↔ mate13.socket | BASS, LOWMID, HIMID |
| mate16 | mate16.plug ↔ mate16.socket | AIR, VOICE, CARR |
| mate19 | mate19.plug ↔ mate19.socket | contour1, contour2, contour3 |
| mate22 | mate22.plug ↔ mate22.socket | contour4, NC, NC |
| mate23 | mate23.plug ↔ mate23.socket | OUT, ENV, NC |

## Surface and normals

Legends retain their source text. Only centre clicks are signed. Switch legends are ordered open then grounded.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kATTACK | ATTACK | continuous | secondary | Reduce charge duty to soften the onset | 2…100 ms RC | Live position, clockwise increases | High impedance wiper follower | — | frontkATTACK.panel |
| kDECAY | DECAY | continuous | secondary | Reduce discharge duty for a longer tail | 20…1000 ms RC | Live position, clockwise increases | High impedance wiper follower | — | frontkDECAY.panel |
| bSHIFT | SHIFT | centre click | secondary | Move the destination one band down, straight, or one up. No wrap | −5…+5 V, centre direct | Centre click targets zero, verify click error | High impedance wiper follower | — | frontbSHIFT.panel |
| sBASS | BASS | unipolar fader | live | Allow more of the BASS contour through | 0…1 travel | Live position, up increases | High impedance wiper follower | Red follows positive wiper excursions, dark without a positive contribution | partsBASS |
| sLOWMID | LOWMID | unipolar fader | live | Allow more of the LOWMID contour through | 0…1 travel | Live position, up increases | High impedance wiper follower | Red follows positive wiper excursions, dark without a positive contribution | partsLOWMID |
| sHIMID | HIMID | unipolar fader | live | Allow more of the HIMID contour through | 0…1 travel | Live position, up increases | High impedance wiper follower | Red follows positive wiper excursions, dark without a positive contribution | partsHIMID |
| sAIR | AIR | unipolar fader | live | Allow more of the AIR contour through | 0…1 travel | Live position, up increases | High impedance wiper follower | Red follows positive wiper excursions, dark without a positive contribution | partsAIR |
| iVOICE | VOICE | input | patch | Supply articulation | ±3 V audio, DC coupled | 0 V | 1 MΩ tip, 4.7 kΩ protection | — | frontiVOICE.panel |
| iCARR | CARR | input | patch | Supply the sound to articulate | ±3 V audio, DC coupled | 0 V | 1 MΩ tip, 4.7 kΩ protection | — | frontiCARR.panel |
| oOUT | OUT | output | patch | Sum the four opened carrier bands | ±6 V design ceiling | Zero for silence after settling, allow offset | 1.5 kΩ source into ≥100 kΩ, ≤1 nF | — | frontoOUT.panel |
| oENV | ENV | output | patch | 0.22 times sum of four scaled source contours before remapping | 0…5 V envelope | Zero for silence after settling, allow offset | 1.5 kΩ source into ≥100 kΩ, ≤1 nF | — | frontoENV.panel |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Negative half-cycle | (11.3/51 − 3/100)/(2/51 + 1/100 + 1/3000) | 3.86624 V at + | Each band at −3 V, nominal resistors, ideal enabled switch |
| Zero-store turn-on | (11.3/51)/(2/51 + 1/100) × 100/3000 | 0.15007 V voice | Deliberate input threshold above silence. Weak attacks can be missed |
| Startup discharge | 6.91 × 1.865 kΩ × 1.1 µF | 14.17587 ms | 0.1% at 350 Ω assumed switch resistance, qualify STOP width separately |
| Isolated band corners | 1/(2π × 100 kΩ × 10 nF) | 159.155 Hz | Other isolated poles 723 and 3386 Hz, buffered middle poles |
| Fast charge | (350 Ω + 2.55 kΩ ∥ 100 kΩ) × 1 µF | 2.8366 ms | 350 Ω assumed switch, continuously enabled, ignore concurrent bleed |
| Low band injection | 3 × (3/5) × 20/51 | 0.70588 V peak | 3 V held peak and 3 V corresponding carrier before overlap or loading |
| Comparator dividers | 8 × 12 V / 50.949 kΩ | 1.88424 mA | Round up to 2 mA for eight VCC arms, ignoring the positive sense voltages |
| Positive reference | 4 × .625 + 2 × .063 + 1 × 1.25 + 1.1 | 4.976 mA | Pessimistic full track loads including signal pots, inverter and 1 mA local allocation |
| Integral lamps | 4 × 2.31 | 9.24 mA | 5.01 V on 2.178 kΩ, allow 6 V on RASP |
| 5 V feed | 9 + 9 × .53 + gate allowance | 13.77 mA | 7 mA regulator, 2 mA switching and control reserve, collector loads and optional HOLD gate |
| Positive rail | 44.45 + 9.24 + 4.976 + 1.2 + 13.77 + 5 + 6 + 2 | 86.636 mA | Dual supply packages, lamps, tracks, reference IQ, logic, comparator packages, drive reserve and sense arms |
| Negative rail | 44.45 + 8 | 52.45 mA | Dual supply packages and sink reserve |
| Hot rail margin | 96 − max(positive, negative) | 9.364 mA | Continuous screen only. Recheck hot PTC resistance and combined faults |

## Rejection experiment

Loaded middle filters may overlap enough to erase the intended articulation.

Use 65, 340, 1550 and 8000 Hz bursts in sequence against noise, check the four individual faders and ENV, then change DECAY. Repeat on all four bands with negative, zero and positive excursions. Scope both comparator pins, STOP, charge enable and the live store from startup through five release constants.

Proposed pass condition. At each centre the expected contour must lead its strongest neighbour by ≥2 dB. Require the isolated ENV tail to lengthen at least 5×. Require a minimum 15 ms STOP, less than 0.1% residual initial charge, no attack on negative or zero input, reliable opening at 0.30 V above the store and monotone release. Keep both sensed pins between ground and VCC minus 2 V on valid rails.

## Package audit

352 proposed fitted instances across 322 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| ref.ic | 1 reference | — | ref.ic.VCC |
| regulator.ic | 1 logic | — | regulator.ic.input, regulator.ic.output |
| pool.engine.amp.1 | 1/2/3 rack/ref invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontkATTACK unity wiper buffer · 7/6/5 hands/frontkDECAY unity wiper buffer · 8/9/10 hands/frontbSHIFT unity wiper buffer · 14/13/12 hands/frontiVOICE sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/frontiCARR sense follower, local feedback · 7/6/5 send/frontoOUT plus audio, unity feedback before limit · 8/9/10 send/frontoENV plus audio, unity feedback before limit | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsslow1 | 1/2/3 BASS from + BASS wiper and − BASS unity feedback · 7/6/5 BASS B from + BASS and − BASS E · 8/9/10 LOWMID from + LOWMID wiper and − LOWMID unity feedback · 14/13/12 LOWMID B from + LOWMID and − LOWMID E | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 HIMID from + HIMID wiper and − HIMID unity feedback · 7/6/5 HIMID B from + HIMID and − HIMID E · 8/9/10 AIR from + AIR wiper and − AIR unity feedback · 14/13/12 AIR B from + AIR and − AIR E | — | handsslow2VCC, handsslow2VEE |
| pathslow1 | 1/2/3 shifted from + shiftedtap and − shifted unity feedback · 7/6/5 upper from + uppertap and − upper unity feedback · 8/9/10 lower from + lowertap and − lower unity feedback · 14/13/12 VOICE1 from + VOICE1low and − VOICE1 unity feedback | — | pathslow1VCC, pathslow1VEE |
| pathslow2 | 1/2/3 CARR1 from + CARR1low and − CARR1 unity feedback · 7/6/5 peak1drive from + VOICE1 and − peak1minus · 8/9/10 contour1 from + env1 and − contour1 unity feedback · 14/13/12 band1drive from + GND and − band1null | — | pathslow2VCC, pathslow2VEE |
| pathslow3 | 1/2/3 VOICE2isolated from + VOICE2high and − VOICE2isolated unity feedback · 7/6/5 VOICE2 from + VOICE2low and − VOICE2 unity feedback · 8/9/10 CARR2isolated from + CARR2high and − CARR2isolated unity feedback · 14/13/12 CARR2 from + CARR2low and − CARR2 unity feedback | — | pathslow3VCC, pathslow3VEE |
| pathslow4 | 1/2/3 peak2drive from + VOICE2 and − peak2minus · 7/6/5 contour2 from + env2 and − contour2 unity feedback · 8/9/10 band2drive from + GND and − band2null · 14/13/12 VOICE3isolated from + VOICE3high and − VOICE3isolated unity feedback | — | pathslow4VCC, pathslow4VEE |
| pathslow5 | 1/2/3 VOICE3 from + VOICE3low and − VOICE3 unity feedback · 7/6/5 CARR3isolated from + CARR3high and − CARR3isolated unity feedback · 8/9/10 CARR3 from + CARR3low and − CARR3 unity feedback · 14/13/12 peak3drive from + VOICE3 and − peak3minus | — | pathslow5VCC, pathslow5VEE |
| pathslow6 | 1/2/3 contour3 from + env3 and − contour3 unity feedback · 7/6/5 band3drive from + GND and − band3null · 8/9/10 VOICE4 from + VOICE4high and − VOICE4 unity feedback · 14/13/12 CARR4 from + CARR4high and − CARR4 unity feedback | — | pathslow6VCC, pathslow6VEE |
| pathslow7 | 1/2/3 peak4drive from + VOICE4 and − peak4minus · 7/6/5 contour4 from + env4 and − contour4 unity feedback · 8/9/10 band4drive from + GND and − band4null · 14/13/12 negativeOut from + GND and − negativeOutsum | — | pathslow7VCC, pathslow7VEE |
| pathslow8 | 1/2/3 OUT from + GND and − OUT virtual ground · 7/6/5 negativeEnv from + GND and − negativeEnv virtual ground · 8/9/10 ENV from + GND and − ENV virtual ground | 14/13/12 Ground plus, minus follows isolated output | pathslow8VCC, pathslow8VEE |
| pathcmp1 | 1/2/3 CLOCK open collector, + hyst and − saw · 7/6/5 ATTACKfast open collector, + saw and − ATTACKset | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 DECAYfast open collector, + saw and − DECAYset · 7/6/5 UPPER open collector, + hiPlus and − upper | — | pathcmp2VCC |
| pathcmp3 | 1/2/3 LOWER open collector, + loPlus and − shifted · 7/6/5 rising1 open collector, + voiceSense1 and − followSense1 | — | pathcmp3VCC |
| pathcmp4 | 1/2/3 rising2 open collector, + voiceSense2 and − followSense2 · 7/6/5 rising3 open collector, + voiceSense3 and − followSense3 | — | pathcmp4VCC |
| pathcmp5 | 1/2/3 rising4 open collector, + voiceSense4 and − followSense4 | 7/6/5 plus ground, minus +REF, output isolated | pathcmp5VCC |
| timenand1 | 1/2/3 notUPPER = NAND(UPPER, UPPER) · 4/5/6 notLOWER = NAND(LOWER, LOWER) · 9/10/8 N3 = NAND(notUPPER, notLOWER) · 12/13/11 DIRECT = NAND(N3, N3) | — | timenand15V |
| timenand2 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 STOP = NAND(POR, 5V) · 9/10/8 RUN = NAND(STOP, STOP) · 12/13/11 N8 = NAND(RUN, rising1) | — | timenand25V |
| timenand3 | 1/2/3 allow1 = NAND(N8, 5V) · 4/5/6 N10 = NAND(RUN, rising2) · 9/10/8 allow2 = NAND(N10, 5V) · 12/13/11 N12 = NAND(RUN, rising3) | — | timenand35V |
| timenand4 | 1/2/3 allow3 = NAND(N12, 5V) · 4/5/6 N14 = NAND(RUN, rising4) · 9/10/8 allow4 = NAND(N14, 5V) | 12/13/11 Both inputs grounded, Y open | timenand45V |
| pathmux1 | 3/1/2 VOICE1 through switch high on RUN to voiceSense1in · 14/16/15 contour1 through switch high on RUN to followSense1in · 11/9/10 peak1 through switch high on allow1 to charge1 · 6/8/7 reset1 through switch high on STOP to env1 | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 ATTACK1port through switch high on ATTACKfast to env1 · 14/16/15 DECAY1port through switch high on DECAYfast to env1 · 11/9/10 LOWMIDsafe through switch high on LOWER to select1 · 6/8/7 BASSsafe through switch high on DIRECT to select1 | — | pathmux2VCC, pathmux2VEE |
| pathmux3 | 3/1/2 GND through switch high on UPPER to select1 · 14/16/15 VOICE2 through switch high on RUN to voiceSense2in · 11/9/10 contour2 through switch high on RUN to followSense2in · 6/8/7 peak2 through switch high on allow2 to charge2 | — | pathmux3VCC, pathmux3VEE |
| pathmux4 | 3/1/2 reset2 through switch high on STOP to env2 · 14/16/15 ATTACK2port through switch high on ATTACKfast to env2 · 11/9/10 DECAY2port through switch high on DECAYfast to env2 · 6/8/7 HIMIDsafe through switch high on LOWER to select2 | — | pathmux4VCC, pathmux4VEE |
| pathmux5 | 3/1/2 LOWMIDsafe through switch high on DIRECT to select2 · 14/16/15 BASSsafe through switch high on UPPER to select2 · 11/9/10 VOICE3 through switch high on RUN to voiceSense3in · 6/8/7 contour3 through switch high on RUN to followSense3in | — | pathmux5VCC, pathmux5VEE |
| pathmux6 | 3/1/2 peak3 through switch high on allow3 to charge3 · 14/16/15 reset3 through switch high on STOP to env3 · 11/9/10 ATTACK3port through switch high on ATTACKfast to env3 · 6/8/7 DECAY3port through switch high on DECAYfast to env3 | — | pathmux6VCC, pathmux6VEE |
| pathmux7 | 3/1/2 AIRsafe through switch high on LOWER to select3 · 14/16/15 HIMIDsafe through switch high on DIRECT to select3 · 11/9/10 LOWMIDsafe through switch high on UPPER to select3 · 6/8/7 VOICE4 through switch high on RUN to voiceSense4in | — | pathmux7VCC, pathmux7VEE |
| pathmux8 | 3/1/2 contour4 through switch high on RUN to followSense4in · 14/16/15 peak4 through switch high on allow4 to charge4 · 11/9/10 reset4 through switch high on STOP to env4 · 6/8/7 ATTACK4port through switch high on ATTACKfast to env4 | — | pathmux8VCC, pathmux8VEE |
| pathmux9 | 3/1/2 DECAY4port through switch high on DECAYfast to env4 · 14/16/15 GND through switch high on LOWER to select4 · 11/9/10 AIRsafe through switch high on DIRECT to select4 · 6/8/7 HIMIDsafe through switch high on UPPER to select4 | — | pathmux9VCC, pathmux9VEE |
| cell1 | 2/3/4 band1senseI, control band1vc, current into band1null · 7/6/5 band1voiceI, control band1vc, current into negativeOutsum · 10/11/12 band2senseI, control band2vc, current into band2null · 15/14/13 band2voiceI, control band2vc, current into negativeOutsum | — | cell1VCC, cell1VEE |
| cell2 | 2/3/4 band3senseI, control band3vc, current into band3null · 7/6/5 band3voiceI, control band3vc, current into negativeOutsum · 10/11/12 band4senseI, control band4vc, current into band4null · 15/14/13 band4voiceI, control band4vc, current into negativeOutsum | — | cell2VCC, cell2VEE |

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
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 3 |
| finish | Black jack nuts | 2 |
| finish | Red jack nuts | 2 |
| finish | Silver 6 × 9 × 0.5 mm washers | 4 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
