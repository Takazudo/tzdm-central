# P031-Core · Undertone Organ

Hold DRY steady. Bring DIV3 and DIV5 up around DIV2, then hear the deepest two alone at LOW.

**Physical hold · tests NOT RUN.** One instrument with either panel. [Electrical assumptions](engineering.md#p031) · [Proposed parts](P031-Core-bom.md) · [Expanded CSV](P031-Core.csv)

## Signal flow

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  path["engine · path · mixed"]
  send["front · send · analog"]
  time["engine · time · mixed"]
  rack -->|"VCC, VEE, GND, +REF, -REF, 5V, CREF · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC, VEE, GND, +REF, -REF, 5V, CREF · supply"| path
  rack -->|"VCC, VEE, GND, +REF, -REF, 5V, CREF · supply"| time
  time -->|"D2A D3A D5B D7C dryClock · logic 0/5 V"| path
  hands -->|"DIV2, DIV3, GND, DIV5, DIV7, DRY, FREQ, TUNE · buffered control"| path
  hands -->|"PITCH, GND · buffered input"| path
  path -->|"INT, GND · normal feed"| hands
  hands -->|"EXT, GND · logic"| time
  path -->|"MIX, LOW, GND · audio"| send
```

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Protect the bus and furnish VCC, VEE, GND, +REF, -REF, 5V, CREF | Shrouded entry, filtered precision reference and inverter, filtered local regulator | 28 |
| hands | Read DIV2, DIV3, DIV5, DIV7, DRY, FREQ, TUNE, PITCH, EXT | Input followers, lamp feedback and debounced toggles where fitted | 51 |
| path | Divide a single conditioned edge stream | AS3340AD pulse and four synchronous modulo loops. Switch DC fader levels, remove their means and sum. | 73 |
| send | Drive MIX, LOW | Local unity feedback before series isolation | 8 |
| time | Wrap counters at the selected terminal word | Schmitt NAND control and synchronous counters | 19 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, 5V |
| mate6 | mate6.plug ↔ mate6.socket | CREF, NC, NC |
| mate11 | mate11.plug ↔ mate11.socket | DIV2, DIV3, GND |
| mate14 | mate14.plug ↔ mate14.socket | DIV5, DIV7, GND |
| mate17 | mate17.plug ↔ mate17.socket | DRY, FREQ, GND |
| mate20 | mate20.plug ↔ mate20.socket | TUNE, GND, NC |
| mate22 | mate22.plug ↔ mate22.socket | PITCH, GND, NC |
| mate24 | mate24.plug ↔ mate24.socket | INT, GND, NC |
| mate26 | mate26.plug ↔ mate26.socket | EXT, GND, NC |
| mate28 | mate28.plug ↔ mate28.socket | MIX, LOW, GND |

## Playing states

DIV2 stays high one of two states, DIV3 one of three, DIV5 two of five, DIV7 three of seven. At 420 Hz this gives 210, 140, 84 and 60 Hz. Each switch feeds 51 kΩ and a 1 µF series part into 100 kΩ. Even with low switch impedance the corner is about 1.6 Hz. Deep gain is −0.51 per leg, restored for LOW and weighted 20/51 at MIX. Bound MIX by 5 × 5 × 0.20 = 5 V before transients. A source duty far from 50% changes level. Allow 1 s to settle.

| Condition | Response |
| --- | --- |
| Timing | A Schmitt stage reads EXT. Separate inversions distribute one common rising countClock and isolate dryClock. Two falling samples qualify clear release. Require both phases ≥20 µs and 20 Hz…10 kHz. |
| Startup | Bring up both rails together. Discard the first second and wait for stable outputs. |
| Reset | Count from zero after enable. DRY follows EXT even during clear. Power reset leaves AC tails. |
| Simultaneous | A plug takes precedence over pitch. Any edge during insertion can count. Faders add independently. |
| Clipping | Above clock limits expect missed edges. Excess mix clips at driver swing. |
| Inactive | Without clocks the switched levels settle to DC and all coupling capacitors discharge. Internal oscillator runs while disconnected. |
| Failure | Odd-duty registers can mask a skipped count. Discard output on rail loss or a sustained short. |
| Recovery | Remove the offending patch and reduce levels. If state persists, discharge both rails and restart, then repeat the witness. |
| Impedance | Keep raw wipers on front. Keep timing capacitors, virtual grounds and any stored charge on engine. Cross only buffered signals, logic and the listed contact filters. |
| Depth with cable | Front and engine, 10 mm shoulder, 12 mm stack. About 53 mm including rear plug and cable by two-board precedent, allow 5 mm extra pending bend and engagement tests. |

## Panel interface

Original legend retained for each ID. Toggle order is open then grounded.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sDIV2 | DIV2 | unipolar fader | live | Set the voice at source frequency divided by 2 | 0…5 V, continuous | As set, up increases | High impedance follower | Red follows physical setting, 0…2.3 mA. External CV does not move the indication | sDIV2.panel |
| sDIV3 | DIV3 | unipolar fader | live | Set the voice at source frequency divided by 3 | 0…5 V, continuous | As set, up increases | High impedance follower | Red follows physical setting, 0…2.3 mA. External CV does not move the indication | sDIV3.panel |
| sDIV5 | DIV5 | unipolar fader | live | Set the voice at source frequency divided by 5 | 0…5 V, continuous | As set, up increases | High impedance follower | Red follows physical setting, 0…2.3 mA. External CV does not move the indication | sDIV5.panel |
| sDIV7 | DIV7 | unipolar fader | live | Set the voice at source frequency divided by 7 | 0…5 V, continuous | As set, up increases | High impedance follower | Red follows physical setting, 0…2.3 mA. External CV does not move the indication | sDIV7.panel |
| sDRY | DRY | unipolar fader | secondary | Set undivided square level independently | 0…5 V, continuous | As set, up increases | High impedance follower | Red follows physical setting, 0…2.3 mA. External CV does not move the indication | sDRY.panel |
| kFREQ | FREQ | continuous | live | Set free-running pitch before fine tune | 0…5 V, continuous | As set, clockwise increases | High impedance follower | — | kFREQ.panel |
| bTUNE | TUNE | centre click | secondary | Trim pitch above or below the centre note | ±5 V, zero at click | As set, clockwise increases | High impedance follower | — | bTUNE.panel |
| iPITCH | PITCH | input | patch | Add pitch before the oscillator | 0…2 V, nominal octave/V within combined range | 0 V | 1 MΩ | — | iPITCH.panel |
| iEXT | EXT | input | patch | Replace internal pulse with an external square | 0/5 V, low ≤0.8 high ≥2.2 | INT | 100 kΩ shunt + 100 kΩ hysteresis input | — | iEXT.panel |
| oMIX | MIX | output | patch | Listen to all five registers | ±5 V target before series loss | Driven, TN open | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — | oMIX.panel |
| oLOW | LOW | output | patch | Listen to the deep pair alone after any cut | ±5 V target before series loss | Driven, TN open | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — | oLOW.panel |

## Calculated limits

[Review calculations and rejection limits](review.md#p031)

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Seventh period | 1000 × 7 / 420 | 16.667 ms | Clock has one rising edge per period |
| Lamp ceiling | 5 × 2.31 | 11.55 mA | 5.01 V on 2.178 kΩ, rounded up |
| Reference load | 0.625s + 0.063k + 1.25b + 1 + 0 | 5.438 mA | s, k, b are track counts at −20%, 1 mA for networks plus 0.67 per bipolar offset trim |
| Dual rail allowance | 8 × 6 + 2 × 0.05 + 1 × 12 | 60.1 mA | In order of fitted types only. OPA4197IPWR, TMUX6112PWR, AS3340AD |
| Regulator input | 7 + 3 + 1.2 per comparator pair + 0.54 per toggle + 5 per source IC on 5V | 11.2 mA | Quiescent allowance, logic, CREF, collector pulls, contacts and source. Verify transient loads |
| Regulator heat | 6.3 × (input − 7) + 11.3 × 7 | 105.56 mW | Ignore filter drop for heat estimate |
| Positive rail | dual + regulator + lamps + reference load + 1.2 + comparator packages + 8 | 98.488 mA | Continuous proposal including 8 mA signal and output allowance |
| Negative rail | dual + 7 per negative regulator + 5 per SSI2130 + 10 + 0 | 77.1 mA | Includes inverted reference loads and signal returns |

## Rejection test

Odd-duty registers can mask a skipped count.

Apply 420 Hz at EXT. Solo each register for 10 s after settling. Count rising crossings and inspect DC.

Pass if the following holds. 2100, 1400, 840 and 600 cycles within one boundary count, mean below 30 mV.

## Package audit

179 proposed instances across 133 groups. Assembly remains unconfirmed for every group. Open manufacturer or suffix evidence covers 1206L016WR, AS3340AD, BAT54S,215, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, RC0603FR-0724KL, RC0603FR-07470RL, RC0603FR-07499KL, RT0603BRD071K5L, RT0603BRD075K76L, TC33X-2-103E, TC33X-2-203E, TC33X-2-501E. See CSV for the consequence and next check per line.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/sDIV2 plus wiper, minus E, drive B · 7/6/5 hands/sDIV3 plus wiper, minus E, drive B · 8/9/10 hands/sDIV5 plus wiper, minus E, drive B · 14/13/12 hands/sDIV7 plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/sDRY plus wiper, minus E, drive B · 7/6/5 hands/kFREQ unity wiper buffer · 8/9/10 hands/bTUNE unity wiper buffer · 14/13/12 hands/iPITCH sense follower, local feedback | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | 1/2/3 send/oMIX plus audio, unity feedback before limit · 7/6/5 send/oLOW plus audio, unity feedback before limit | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iEXT plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| handsamp1 | 1/2/3 DIV2 from + DIV2 wiper and − DIV2 unity feedback · 7/6/5 DIV3 from + DIV3 wiper and − DIV3 unity feedback · 8/9/10 DIV5 from + DIV5 wiper and − DIV5 unity feedback · 14/13/12 DIV7 from + DIV7 wiper and − DIV7 unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3 DRY from + DRY wiper and − DRY unity feedback | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsamp2VCC, handsamp2VEE |
| pathreg1 | regulator Local negative supply for AS3340AD only | — | pathreg1VEE |
| pathas1 | oscillator 1 RZ, 2 RT, 4 pulse, 5 width, 6/9 sync open, 7 tracking, 8/10 unused outputs, 11 timing, 13 LIN, 14 scale, 15 SUM | — | pathas1VCC, pathas1NEG5 |
| pathamp1 | 1/2/3 internal from + internal tap and − internal unity feedback · 7/6/5 deep from + GND and − lowSum · 8/9/10 lower from + GND and − lower virtual ground · 14/13/12 MIX from + GND and − mixSum | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 LOW from + lower and − LOW unity feedback | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp2VCC, pathamp2VEE |
| timenand1 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 STOP = NAND(POR, 5V) · 9/10/8 RUN = NAND(STOP, STOP) · 12/13/11 fall = NAND(EXT, 5V) | — | timenand15V |
| timenand2 | 1/2/3 countClock = NAND(fall, 5V) · 4/5/6 dryClock = NAND(fall, 5V) · 9/10/8 notD2A = NAND(D2A, D2A) · 12/13/11 notD3B = NAND(D3B, D3B) | — | timenand25V |
| timenand3 | 1/2/3 notD5C = NAND(D5C, D5C) · 4/5/6 N10 = NAND(D7B, D7C) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand35V |
| timeff1 | 1/2/3/4/5/6 sync1 samples 5V on fall rise. /CLR RUN, /PRE high, complement notsync1 · 13/12/11/10/9/8 enable samples sync1 on fall rise. /CLR RUN, /PRE high, complement notenable | — | timeff15V |
| timebinary1 | counter D2 CLK=countClock /CLR=enable /LOAD=notD2A (low at QA), QA to DIV2 gate, unused outputs isolated | — | timebinary15V |
| timebinary2 | counter D3 CLK=countClock /CLR=enable /LOAD=notD3B (low at QB), QA to DIV3 gate, unused outputs isolated | — | timebinary25V |
| timebinary3 | counter D5 CLK=countClock /CLR=enable /LOAD=notD5C (low at QC), QB to DIV5 gate, unused outputs isolated | — | timebinary35V |
| timebinary4 | counter D7 CLK=countClock /CLR=enable /LOAD=N10 (low at QB AND QC), QC to DIV7 gate, unused outputs isolated | — | timebinary45V |
| pathmux1 | 3/1/2 DRY through switch high on dryClock to DRY switched · 14/16/15 DIV2 through switch high on D2A to DIV2 switched · 11/9/10 DIV3 through switch high on D3A to DIV3 switched · 6/8/7 DIV5 through switch high on D5B to DIV5 switched | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 DIV7 through switch high on D7C to DIV7 switched | 14/16/15 S, SEL and D grounded · 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux2VCC, pathmux2VEE |
