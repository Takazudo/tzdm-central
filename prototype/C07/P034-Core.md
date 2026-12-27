# P034-Core · Difference Tone

Tune BASE high, pull GAP toward unison and sweep TRIM across zero. Raise LEAK only after finding the beat.

**Physical hold · tests NOT RUN.** One instrument with either panel. [Electrical assumptions](engineering.md#p034) · [Proposed parts](P034-Core-bom.md) · [Expanded CSV](P034-Core.csv)

## Signal flow

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  path["engine · path · analog"]
  send["front · send · analog"]
  rack -->|"VCC, VEE, GND, +REF, -REF · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC, VEE, GND, +REF, -REF · supply"| path
  hands -->|"G-CV, B-CV, GND · buffered input"| path
  path -->|"DIFF, RAW, GND · audio"| send
  hands -->|"LEAK, DRIVE, GND, BASE, GAP, TRIM · buffered control"| path
```

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Protect the bus and furnish VCC, VEE, GND, +REF, -REF | Shrouded entry, filtered precision reference and inverter | 20 |
| hands | Read G-CV, B-CV, LEAK, DRIVE, BASE, GAP, TRIM | Input followers, lamp feedback and debounced toggles where fitted | 36 |
| path | Separate the two frequency products | Two OTA quadrature loops, drive multiplier and product multiplier, three buffered low-pass sections and an independent leak feed. | 132 |
| send | Drive DIFF, RAW | Local unity feedback before series isolation | 5 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, NC |
| mate7 | mate7.plug ↔ mate7.socket | G-CV, B-CV, GND |
| mate10 | mate10.plug ↔ mate10.socket | DIFF, RAW, GND |
| mate13 | mate13.plug ↔ mate13.socket | LEAK, DRIVE, GND |
| mate16 | mate16.plug ↔ mate16.socket | BASE, GAP, GND |
| mate19 | mate19.plug ↔ mate19.socket | TRIM, GND, NC |

## Playing states

Buffer each 51 kΩ carrier return before splitting to DRIVE or RAW and spill. Block and buffer the scaled product again before RAW. With measured 4 V peaks at the product path and DRIVE at 5 V the right input becomes 2 V. RAW = XY/10 V gives 0.4 V per product. At 200 Hz the three 20 kΩ × 10 nF sections pass 0.912, giving about 0.93 V peak after −51/20. Leakage adds −0.51 × LEAK/10 times the carrier average. At LEAK zero, feedthrough remains possible. A harmonic of ALT can also land in the pass band.

| Condition | Response |
| --- | --- |
| Timing | Continuous. Tune the carriers to 3.5…5 kHz and keep their difference below 500 Hz for useful separation. |
| Startup | Bring up both rails together. Discard the first second and wait for stable outputs. |
| Reset | Null all four OTA inputs at service, checking both axis centres throughout the sweep. Allow startup and warmup before tuning by ear or counter. No retrigger or stored phase. |
| Simultaneous | BASE and B-CV set both bias currents. A matched noninverting summer adds 100/499 × (GAP + G-CV) and 0.1 × TRIM volts to the right drive. DRIVE scales the product only. |
| Clipping | Excessive difference rolls off. Excess input or leakage can clip the product path. |
| Inactive | At zero DRIVE the ideal product disappears but LEAK still passes both carriers. Exact unison can produce DC. |
| Failure | Two warm carriers can drift through the apparent null. Discard output on rail loss or a sustained short. |
| Recovery | Remove the offending patch and reduce levels. If state persists, discharge both rails and restart, then repeat the witness. |
| Impedance | Keep raw wipers on front. Keep timing capacitors, virtual grounds and any stored charge on engine. Cross only buffered signals, logic and the listed contact filters. |
| Depth with cable | Front and engine, 10 mm shoulder, 12 mm stack. About 53 mm including rear plug and cable by two-board precedent, allow 5 mm extra pending bend and engagement tests. |

## Panel interface

Original legend retained for each ID. Toggle order is open then grounded.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iG-CV | G-CV | input | patch | Offset right frequency | ±5 V | 0 V | 1 MΩ | — | iG-CV.panel |
| iB-CV | B-CV | input | patch | Average with BASE | 0…5 V | BASE via 1 kΩ | 1 MΩ | — | iB-CV.panel |
| oDIFF | DIFF | output | patch | Low product plus deliberate carrier spill | ±4.5 V target before series loss | Driven, TN open | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — | oDIFF.panel |
| oRAW | RAW | output | patch | Unfiltered multiplier output | ±1.25 V target before series loss | Driven, TN open | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — | oRAW.panel |
| sLEAK | LEAK | unipolar fader | secondary | Add both carriers to the low product | 0…5 V, continuous | As set, up increases | High impedance follower | Red follows physical setting, 0…2.3 mA. External CV does not move the indication | sLEAK.panel |
| sDRIVE | DRIVE | unipolar fader | live | Scale the right product input | 0…5 V, continuous | As set, up increases | High impedance follower | Red follows physical setting, 0…2.3 mA. External CV does not move the indication | sDRIVE.panel |
| kBASE | BASE | continuous | live | Raise both carrier frequencies together | 0…5 V, continuous | As set, clockwise increases | High impedance follower | — | kBASE.panel |
| kGAP | GAP | continuous | live | Raise right carrier alone | 0…5 V, continuous | As set, clockwise increases | High impedance follower | — | kGAP.panel |
| bTRIM | TRIM | centre click | live | Move right carrier through unison | ±5 V, zero at click | As set, clockwise increases | High impedance follower | — | bTRIM.panel |

## Calculated limits

[Review calculations and rejection limits](review.md#p034)

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Upper rejection | −30 log10((1+(8200/795.8)²)/(1+(200/795.8)²)) | -60.105 dB | Three isolated first-order poles, no feedthrough |
| Lamp ceiling | 2 × 2.31 | 4.62 mA | 5.01 V on 2.178 kΩ, rounded up |
| Reference load | 0.625s + 0.063k + 1.25b + 1 + 2.68 | 6.306 mA | s, k, b are track counts at −20%, 1 mA for networks plus 0.67 per bipolar offset trim |
| Dual rail allowance | 11 × 6 + 2 × 5 + 3 × 6 | 94.0 mA | In order of fitted types only. OPA4197IPWR, LM13700MX/NOPB, AD633ARZ-R7 |
| Loaded carrier feed | 40 nA × 51.051 kΩ + 0.25 mV + 55 µA × 10 Ω + 0.005 mV | 2.848 mV | Rounded-up conditional limit after 100 ms. Verify each feed ≤10 mV with loads attached |
| OTA bias reserve | 4 × 1.1 | 4.4 mA | Four bias arms, each below 1.1 mA at the proposed drive limit |
| Positive rail | dual + OTA bias reserve + regulator + lamps + reference load + 1.2 + comparator packages + 8 | 118.526 mA | Continuous proposal including 8 mA signal and output allowance |
| Negative rail | dual + OTA bias reserve + 7 per negative regulator + 5 per SSI2130 + 10 + 2.68 | 111.08 mA | Includes inverted reference loads and signal returns |

## Rejection test

Two warm carriers can drift through the apparent null.

Trim for 4 and 4.2 kHz at the product pins. Set LEAK to zero and compare RAW and DIFF over 60 seconds.

Pass if the following holds. RAW shows 200 Hz and 8.2 kHz. DIFF suppresses the upper tone by ≥35 dB relative to the lower and the beat drifts less than 10 Hz.

## Package audit

193 proposed instances across 162 groups. Assembly remains unconfirmed for every group. Open manufacturer or suffix evidence covers 1206L016WR, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, RC0603FR-07499KL, TC33X-2-203E. See CSV for the consequence and next check per line.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/iG-CV sense follower, local feedback · 7/6/5 hands/iB-CV sense follower, local feedback · 8/9/10 send/oDIFF plus audio, unity feedback before limit · 14/13/12 send/oRAW plus audio, unity feedback before limit | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/sLEAK plus wiper, minus E, drive B · 7/6/5 hands/sDRIVE plus wiper, minus E, drive B · 8/9/10 hands/kBASE unity wiper buffer · 14/13/12 hands/kGAP unity wiper buffer | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | 1/2/3 hands/bTRIM unity wiper buffer | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| handsamp1 | 1/2/3 LEAK from + LEAK wiper and − LEAK unity feedback · 7/6/5 DRIVE from + DRIVE wiper and − DRIVE unity feedback | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsamp1VCC, handsamp1VEE |
| pathamp1 | 1/2/3 driveLeft from + driveLeft tap and − driveLeft unity feedback · 7/6/5 driveRight from + right plus and − right minus · 8/9/10 leftI from + GND and − leftI summing node · 14/13/12 negleftI from + GND and − negleftI virtual ground | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 leftIsixth from + leftIsixth tap and − leftIsixth unity feedback · 7/6/5 leftQ from + GND and − leftQ summing node · 8/9/10 negleftQ from + GND and − negleftQ virtual ground · 14/13/12 leftQsixth from + leftQsixth tap and − leftQsixth unity feedback | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 rightI from + GND and − rightI summing node · 7/6/5 negrightI from + GND and − negrightI virtual ground · 8/9/10 rightIsixth from + rightIsixth tap and − rightIsixth unity feedback · 14/13/12 rightQ from + GND and − rightQ summing node | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 negrightQ from + GND and − negrightQ virtual ground · 7/6/5 rightQsixth from + rightQsixth tap and − rightQsixth unity feedback · 8/9/10 leftFeed from + leftAC and − leftFeed unity feedback · 14/13/12 rightFeed from + rightAC and − rightFeed unity feedback | — | pathamp4VCC, pathamp4VEE |
| pathamp5 | 1/2/3 scaledFeed from + scaledAC and − scaledFeed unity feedback · 7/6/5 pole1 from + pole1 tap and − pole1 unity feedback · 8/9/10 pole2 from + pole2 tap and − pole2 unity feedback · 14/13/12 pole3 from + pole3 tap and − pole3 unity feedback | — | pathamp5VCC, pathamp5VEE |
| pathamp6 | 1/2/3 spill from + spill tap and − spill unity feedback · 7/6/5 DIFF from + GND and − DIFF virtual ground | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp6VCC, pathamp6VEE |
| pathota1 | 1/2/3/4/5/7/8 leftI Iabc, + reference, − tap, diodes open, buffer input grounded and output open. Iout to leftI summing node · 16/15/14/13/12/10/9 leftQ Iabc, + tap, − reference, diodes open, buffer input grounded and output open. Iout to leftQ summing node | — | pathota1VCC, pathota1VEE |
| pathota2 | 1/2/3/4/5/7/8 rightI Iabc, + reference, − tap, diodes open, buffer input grounded and output open. Iout to rightI summing node · 16/15/14/13/12/10/9 rightQ Iabc, + tap, − reference, diodes open, buffer input grounded and output open. Iout to rightQ summing node | — | pathota2VCC, pathota2VEE |
| pathmul1 | product scaled = (rightFeed − GND) × (DRIVE − GND) / 10 V + GND | — | pathmul1VCC, pathmul1VEE |
| pathmul2 | product RAW = (leftFeed − GND) × (scaledFeed − GND) / 10 V + GND | — | pathmul2VCC, pathmul2VEE |
| pathmul3 | product leak = (spill − GND) × (LEAK − GND) / 10 V + GND | — | pathmul3VCC, pathmul3VEE |
