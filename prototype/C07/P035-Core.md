# P035-Core · Reversing FM Voice

Choose DC, raise INDEX and sweep a slow bipolar ramp through the turning point. Bring up BACK to hear only reverse travel.

**Physical hold · tests NOT RUN.** One instrument with either panel. [Electrical assumptions](engineering.md#p035) · [Proposed parts](P035-Core-bom.md) · [Expanded CSV](P035-Core.csv)

## Signal flow

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  path["engine · path · mixed"]
  send["front · send · analog"]
  time["engine · time · mixed"]
  rack -->|"VCC, VEE, GND, +REF, -REF, 5V · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC, VEE, GND, +REF, -REF, 5V · supply"| path
  rack -->|"VCC, VEE, GND, +REF, -REF, 5V · supply"| time
  path -->|"directionOC · analog and comparator decisions"| time
  time -->|"forward, SIGN, STOP, AC pair and track when fitted · logic 0/5 V"| path
  hands -->|"PITCH, MOD, GND, I-CV · buffered input"| path
  path -->|"FULL, REV, GND · audio"| send
  time -->|"SIGN, GND · logic"| send
  hands -->|"INDEX, BACK, GND, FREQ, TUNE, BIAS · buffered control"| path
  hands -->|"ACRC, GND · filtered contact"| time
```

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Protect the bus and furnish VCC, VEE, GND, +REF, -REF, 5V | Shrouded entry, filtered precision reference and inverter, filtered local regulator | 24 |
| hands | Read PITCH, MOD, I-CV, INDEX, BACK, FREQ, TUNE, BIAS, AC | Input followers, lamp feedback and debounced toggles where fitted | 43 |
| path | Reverse a running triangle and reveal its negative intervals | Compare signed rate, rectify its modulus for LIN, steer TIME REVERSE and smooth the separate reverse VCA. | 95 |
| send | Drive FULL, REV, SIGN | Local unity feedback before series isolation | 11 |
| time | Qualify polarity and startup | Schmitt NAND control and reset and direction logic | 8 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, 5V |
| mate11 | mate11.plug ↔ mate11.socket | PITCH, MOD, GND |
| mate14 | mate14.plug ↔ mate14.socket | I-CV, GND, NC |
| mate16 | mate16.plug ↔ mate16.socket | FULL, REV, GND |
| mate19 | mate19.plug ↔ mate19.socket | SIGN, GND, NC |
| mate21 | mate21.plug ↔ mate21.socket | INDEX, BACK, GND |
| mate24 | mate24.plug ↔ mate24.socket | FREQ, TUNE, GND |
| mate27 | mate27.plug ↔ mate27.socket | BIAS, GND, NC |
| mate29 | mate29.plug ↔ mate29.socket | ACRC, GND, NC |

## Playing states

At −4 V MOD with full INDEX and centred BIAS, rate ≈ −1.422 V, magnitude gives 2.85 µA through 499 kΩ, about 57% of nominal speed. A 0…2.5 V triangle is centred at 1.25 V and inverted by 51/20 to ±3.19 V. The 1 kΩ × 100 nF control pole takes 0.46 ms to settle within 1%. Two Schmitt stages derive SIGN and forward. Forward switches +REF into the mute divider. Check direction and reverse gain before listening.

| Condition | Response |
| --- | --- |
| Timing | Keep combined pitch within the trimmed 50 Hz…3 kHz forward range. DC slow ramps first, then test at audio rates. |
| Startup | Bring up both rails together. Discard the first second and wait for stable outputs. |
| Reset | POR holds hard sync high. On release the core continues with the current rate. Stop at zero is intentional, changing sign never asserts sync. |
| Simultaneous | AC removes steady MOD before indexing. Signed rate = 2.5 + (100/499) BIAS + (100/51) × mod × index/10 in volts. Index is the average of INDEX and I-CV. |
| Clipping | Excess feedback or depth can overdrive the rectifier. Reduce depth before recovery. |
| Inactive | At INDEX zero only bias remains. BACK zero removes REV but preserves SIGN and FULL. |
| Failure | Offsets or chatter may produce a repeated sign change. Discard output on rail loss or a sustained short. |
| Recovery | Remove the offending patch and reduce levels. If state persists, discharge both rails and restart, then repeat the witness. |
| Impedance | Keep raw wipers on front. Keep timing capacitors, virtual grounds and any stored charge on engine. Cross only buffered signals, logic and the listed contact filters. |
| Depth with cable | Front and engine, 10 mm shoulder, 12 mm stack. About 53 mm including rear plug and cable by two-board precedent, allow 5 mm extra pending bend and engagement tests. |

## Panel interface

Original legend retained for each ID. Toggle order is open then grounded.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iPITCH | PITCH | input | patch | Add pitch before the oscillator | 0…2 V, nominal octave/V within combined range | 0 V | 1 MΩ | — | iPITCH.panel |
| iMOD | MOD | input | patch | Push instantaneous frequency through zero | ±5 V | 0 V | 1 MΩ | — | iMOD.panel |
| iI-CV | I-CV | input | patch | Average with INDEX | 0…5 V | INDEX via 1 kΩ | 1 MΩ | — | iI-CV.panel |
| oFULL | FULL | output | patch | Continuous centred triangle | ±3.19 V target before series loss | Driven, TN open | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — | oFULL.panel |
| oREV | REV | output | patch | Smoothed reverse-only triangle scaled by BACK | ±3.19 V target before series loss | Driven, TN open | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — | oREV.panel |
| oSIGN | SIGN | output | patch | High during backward travel | 0 or 5 V target before series loss | Driven, TN open | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — | oSIGN.panel |
| sINDEX | INDEX | unipolar fader | live | Raise signed modulation sensitivity | 0…5 V, continuous | As set, up increases | High impedance follower | Red follows physical setting, 0…2.3 mA. External CV does not move the indication | sINDEX.panel |
| sBACK | BACK | unipolar fader | secondary | Set reverse-only voice gain | 0…5 V, continuous | As set, up increases | High impedance follower | Red follows physical setting, 0…2.3 mA. External CV does not move the indication | sBACK.panel |
| kFREQ | FREQ | continuous | live | Set free-running pitch before fine tune | 0…5 V, continuous | As set, clockwise increases | High impedance follower | — | kFREQ.panel |
| bTUNE | TUNE | centre click | secondary | Trim pitch above or below the centre note | ±5 V, zero at click | As set, clockwise increases | High impedance follower | — | bTUNE.panel |
| bBIAS | BIAS | centre click | live | Move reversal threshold about nominal bias | ±5 V, zero at click | As set, clockwise increases | High impedance follower | — | bBIAS.panel |
| tAC | AC | two-state toggle | setup | Pass DC or block steady modulation | Two maintained positions | As set, open then grounded | 10 kΩ to +5 V | DC → AC | parttAC |

## Calculated limits

[Review calculations and rejection limits](review.md#p035)

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Turning voltage | −2.5 × 51 / (100 × 0.5) | -2.55 V | Nominal full index, unity normal and no offset |
| Lamp ceiling | 2 × 2.31 | 4.62 mA | 5.01 V on 2.178 kΩ, rounded up |
| Reference load | 0.625s + 0.063k + 1.25b + 1 + 0 | 4.813 mA | s, k, b are track counts at −20%, 1 mA for networks plus 0.67 per bipolar offset trim |
| Dual rail allowance | 9 × 6 + 1 × 8 + 2 × 6 + 1 × 0.05 | 74.05 mA | In order of fitted types only. OPA4197IPWR, SSI2164S-TU, AD633ARZ-R7, TMUX6112PWR |
| Regulator input | 7 + 3 + 1.2 per comparator pair + 0.54 per toggle + 5 per source IC on 5V | 16.74 mA | Quiescent allowance, logic, CREF, collector pulls, contacts and source. Verify transient loads |
| Regulator heat | 6.3 × (input − 7) + 11.3 × 7 | 140.462 mW | Ignore filter drop for heat estimate |
| Positive rail | dual + regulator + lamps + reference load + 1.2 + comparator packages + 8 | 110.423 mA | Continuous proposal including 8 mA signal and output allowance |
| Negative rail | dual + 7 per negative regulator + 5 per SSI2130 + 10 + 0 | 89.05 mA | Includes inverted reference loads and signal returns |

## Rejection test

Offsets or chatter may produce a repeated sign change.

Use a ±5 V 1 Hz triangle at MOD with INDEX and BACK full and BIAS centred. Scope FULL, SIGN, REV and the magnitude branch.

Pass if the following holds. One SIGN change per crossing, no FULL step above 50 mV at reversal and REV below 100 mV peak 1 ms into forward travel.

## Package audit

181 proposed instances across 137 groups. Assembly remains unconfirmed for every group. Open manufacturer or suffix evidence covers 1206L016WR, 2MS1T1B1M2QES-5, BAV99,215, CC0603JRNPO9BN561, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, RC0603FR-07270RL, RC0603FR-07499KL, RC0603FR-07499RL, TC33X-2-103E. See CSV for the consequence and next check per line.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/iPITCH sense follower, local feedback · 7/6/5 hands/iMOD sense follower, local feedback · 8/9/10 hands/iI-CV sense follower, local feedback · 14/13/12 send/oFULL plus audio, unity feedback before limit | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/oREV plus audio, unity feedback before limit · 7/6/5 send/oSIGN plus audio, unity feedback before limit · 8/9/10 hands/sINDEX plus wiper, minus E, drive B · 14/13/12 hands/sBACK plus wiper, minus E, drive B | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | 1/2/3 hands/kFREQ unity wiper buffer · 7/6/5 hands/bTUNE unity wiper buffer · 8/9/10 hands/bBIAS unity wiper buffer | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| handsamp1 | 1/2/3 INDEX from + INDEX wiper and − INDEX unity feedback · 7/6/5 BACK from + BACK wiper and − BACK unity feedback | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsamp1VCC, handsamp1VEE |
| timenand1 | 1/2/3 AC = NAND(ACRC, ACRC) · 4/5/6 notPOR = NAND(POR, POR) · 9/10/8 STOP = NAND(POR, 5V) · 12/13/11 RUN = NAND(STOP, STOP) | — | timenand15V |
| timenand2 | 1/2/3 notAC = NAND(AC, AC) · 4/5/6 SIGN = NAND(directionOC, 5V) · 9/10/8 forward = NAND(SIGN, 5V) | 12/13/11 Both inputs grounded, Y open | timenand25V |
| pathamp1 | 1/2/3 mid from + mid tap and − mid unity feedback · 7/6/5 coupled from + coupled tap and − coupled unity feedback · 8/9/10 feed from + feed tap and − feed unity feedback · 14/13/12 index from + index tap and − index unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 negative from + GND and − negative virtual ground · 7/6/5 positive from + GND and − positive virtual ground · 8/9/10 level from + level tap and − level unity feedback · 14/13/12 positiveDrive from + positive and − magnitude | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 negativeDrive from + negative and − magnitude · 7/6/5 quarter from + quarter tap and − quarter unity feedback · 8/9/10 FULL from + FULL plus and − FULL minus · 14/13/12 muteV from + muteV tap and − muteV unity feedback | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 envelope from + envelope tap and − envelope unity feedback · 7/6/5 selected from + GND and − audioSum · 8/9/10 REV from + GND and − REV virtual ground | 14/13/12 Ground plus, feedback minus, output isolated | pathamp4VCC, pathamp4VEE |
| pathtz1 | oscillator 1 triangle, 2/3 bias, 4/5/15/16/20/31 GND, 6/19/24/28/29/30 open, 9…13 zero mix current open, 7 EXPO, 14 TCAP, 17 STOP, 18 forward, 21 LIN, 22 scale, 23 mid, 26 BW, 32 mid. EP electrically isolated, 25 shunted | — | pathtz15V, pathtz1VEE |
| pathmux1 | 3/1/2 feed low branch through switch high on notAC to feed tap · 14/16/15 feed high branch through switch high on AC to feed tap · 11/9/10 +REF through switch high on forward to muteReference | 6/8/7 S, SEL and D grounded | pathmux1VCC, pathmux1VEE |
| pathmul1 | product depth = (feed − GND) × (index − GND) / 10 V + GND | — | pathmul1VCC, pathmul1VEE |
| pathmul2 | product reverse = (selected − GND) × (BACK − GND) / 10 V + GND | — | pathmul2VCC, pathmul2VEE |
| pathcmp1 | 1/2/3 directionOC open collector, + sign sense and − mid | 7/6/5 plus ground, minus +REF, output isolated | pathcmp1VCC |
| pathquad1 | 2/3/4 gate current input, VC envelope, current into audioSum | 7/6/5 All three pins grounded · 10/11/12 All three pins grounded · 15/14/13 All three pins grounded | pathquad1VCC, pathquad1VEE |
