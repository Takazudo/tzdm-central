# P075-Core · Restless Latch

Turn noise down, sweep PUSH across both thresholds and then invite random flips while leaving GLIDE still.

**Physical hold · tests NOT RUN.** One instrument with either panel. [Electrical assumptions](engineering.md#p075) · [Proposed parts](P075-Core-bom.md) · [Expanded CSV](P075-Core.csv)

## Signal flow

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  path["engine · path · mixed"]
  time["engine · time · logic"]
  send["front · send · analog"]
  rack -->|"VCC, VEE, GND, 5V, +REF, -REF · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC, VEE, GND, 5V, +REF, -REF · supply"| path
  rack -->|"5V GND · supply"| time
  time -->|"STATE, dwell and clear · logic"| path
  path -->|"up and down crossings, timing completion · collector logic"| time
  path -->|"PUSH through decision pair · event"| time
  hands -->|"NOISE, WALL, GND, GLIDE, LOCK, BIAS · control"| path
  hands -->|"PUSH, GND · input"| path
  time -->|"STATE, GND · logic"| send
  path -->|"SHADE, GND · CV"| send
```

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Supply the two boards | Series Schottky and PTC, reservoirs, 5 V regulator, precision positive reference and inverter | 24 |
| hands | Read NOISE, WALL, GLIDE, LOCK, BIAS, PUSH | Protected followers, metered sliders and switch conditioning as listed | 30 |
| path | Flip only across the opposing threshold and follow the new destination | AC noise multiplier and bipolar summer, state-selected comparator pair, toggle register, two dwell intervals and controlled slew | 103 |
| time | Arbitrate STATE, dwell and clear | RC power clear and Schmitt NAND logic with registered decisions and timed events | 39 |
| send | Drive STATE, SHADE | Split DC feedback on CV and simple series isolation on logic | 8 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | 5V, +REF, -REF |
| mate12 | mate12.plug ↔ mate12.socket | NOISE, WALL, GND |
| mate15 | mate15.plug ↔ mate15.socket | GLIDE, LOCK, GND |
| mate18 | mate18.plug ↔ mate18.socket | BIAS, GND, NC |
| mate20 | mate20.plug ↔ mate20.socket | PUSH, GND, NC |
| mate22 | mate22.plug ↔ mate22.socket | STATE, GND, NC |
| mate24 | mate24.plug ↔ mate24.socket | SHADE, GND, NC |

## Playing states

Only the opposite crossing counts. Wait for blanking, dwell, discharge guard and the empty comparator. Evaluate the present demand once on release.

| Condition | Response |
| --- | --- |
| Timing | Asynchronous. Fixed blanking about 7 ms inside an adjustable dwell of roughly 40…110 ms. Add a nominal 16.8 ms discharge guard and require ramp below 49.5 mV before rechecking PUSH. |
| Startup | Apply both rails with gates low. Allow 5 s for bias and initial state. Discard partial cycles. |
| Reset | Power clear chooses low. A demand already present at release may immediately set high. |
| Simultaneous | Only the opposite crossing counts. Wait for blanking, dwell, discharge guard and the empty comparator. Evaluate the present demand once on release. |
| Clipping | Bias or WALL can put a threshold outside the available drive. Return both toward minimum bias and width to recover. |
| Inactive | Locked excursions are discarded. GLIDE never feeds back to the decision. |
| Failure | Noise peaks and wall settings can pin one state. A rail dip invalidates the state. |
| Recovery | Remove the offending input or load. Discharge both rails and POR before restart. Verify the initial state and repeat the test. |
| Impedance | Keep capacitors, summing nodes and thresholds on engine, raw wipers and jack protection on front. Only conditioned signals and named normals cross. |
| Depth with cable | Two boards. Allow 53 mm with cable plus 5 mm provisional clearance. Confirm bend, shroud, internal height and 12 mm mate engagement. |

## Panel interface

Original legend retained for each ID. Toggle order is open then grounded.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sNOISE | NOISE | unipolar fader | live | Increase the random term at the switching thresholds | 0…5 V | As set, up increases | Buffered wiper | Red meter follows travel, dark to 2.3 mA. No CV or event indication | sNOISE.panel |
| sWALL | WALL | unipolar fader | live | Widen both thresholds symmetrically around zero | 0…5 V | As set, up increases | Buffered wiper | Red meter follows travel, dark to 2.3 mA. No CV or event indication | sWALL.panel |
| sGLIDE | GLIDE | unipolar fader | live | Reduce SHADE steering current without moving the thresholds | 0…5 V | As set, up increases | Buffered wiper | Red meter follows travel, dark to 2.3 mA. No CV or event indication | sGLIDE.panel |
| kLOCK | LOCK | continuous | secondary | Increase the minimum dwell after either transition | 0…5 V | As set, clockwise increases | Buffered wiper | — | kLOCK.panel |
| bBIAS | BIAS | centre click | live | Favour the low or high state equally about the click | ±5 V, centre nominal zero | As set, clockwise increases | Buffered wiper | — | bBIAS.panel |
| iPUSH | PUSH | input | patch | Add half of an external voltage before both thresholds | ±5 V | 0 V | 1 MΩ shunt | — | iPUSH.panel |
| oSTATE | STATE | output | patch | Read the accepted high or low decision immediately | 0/5 V nominal | Driven, TN open | ≥100 kΩ and ≤1 nF, 1.5 kΩ isolated | — | oSTATE.panel |
| oSHADE | SHADE | output | patch | Follow the selected destination with adjustable glide | 0/5 V nominal | Driven, TN open | ≥100 kΩ and ≤10 nF, DC feedback | — | oSHADE.panel |

## Calculated limits

[Review calculations and rejection limits](review.md#p075)

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Positive PUSH threshold | 2 × (2/2 + 5 × 20/1020) | 2.196078 V | BIAS centred, WALL 2 V, settled recoil-free state |
| Highest ideal switching magnitude | 5/2 + 5/2 + 5 × 5/10 | 7.5 V | Allow full scale AC white transient before optional recoil |
| Red meters | 3 × 2.31 | 6.93 mA | 5.01 V and 2.178 kΩ, rounded upward |
| Positive reference | 3 × 0.63 + 1 × 0.064 + 1 × 1.26 + 0 × 0.68 + 1.3 | 4.514 mA | Track minimums, bipolar trims and divider allowance |
| Package reserve | 3 × 6 + 6 × 0.64 + 1 × 5.4 + 1 × 6 + 1 × 0.05 + 2 × 1 | 35.29 mA | Each rail, conservative mirrored comparator allowance. OPA4197IPWR, OPA4990IPWR, LM13700MX/NOPB, AD633ARZ-R7, TMUX6112PWR, LM393BIPWR |
| Regulator input | 7 + 2 + 1 × 5 + 0 × 1.14 + 4 × 0.54 | 16.16 mA | Quiescence, logic and threshold allowance, provisional source, gate and collector or toggle pulls |
| 5 V heat | 7 × 12 + (input − 7) × 7 | 148.12 mW | 12 V upper rail ignoring feed loss |
| Positive rail | Packages + regulator + meters + reference + 1.2 + 7 | 71.094 mA | Active estimate. Verify 7 mA network and tip allocation plus reference quiescence |
| Negative rail | Packages + reference + 7 | 46.804 mA | Mirror full reference load to cover inverter and bipolar returns |

## Rejection test

Noise peaks and wall settings can pin one state.

Ramp PUSH slowly in both directions. Repeat with GLIDE at both ends and count 500 noisy dwells at two WALL settings.

Pass if the following holds. Thresholds stay within 0.1 V of ±2.196 V, median dwell increases with WALL and the ramp speed changes independently.

## Package audit

204 proposed instances across 175 groups. Assembly remains unconfirmed for every group. Open manufacturer or suffix evidence covers 1206L016WR, BAV99,215, DS1001-01-08BT1NSF6X-JKB, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, NOISE2, PM254V-11-03-H85. See CSV for the consequence and next check per line.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/sNOISE plus wiper, minus E, drive B · 7/6/5 hands/sWALL plus wiper, minus E, drive B · 8/9/10 hands/sGLIDE plus wiper, minus E, drive B · 14/13/12 hands/kLOCK unity wiper buffer | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/bBIAS unity wiper buffer · 7/6/5 hands/iPUSH sense follower, local feedback · 8/9/10 send/oSTATE plus audio, unity feedback before limit · 14/13/12 send/oSHADE plus CV, split feedback at tip and driver | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsamp1 | 1/2/3 NOISE from + NOISE wiper and − NOISE unity feedback · 7/6/5 WALL from + WALL wiper and − WALL unity feedback · 8/9/10 GLIDE from + GLIDE wiper and − GLIDE unity feedback | 14/13/12 Ground plus, feedback minus, output isolated | handsamp1VCC, handsamp1VEE |
| timenand1 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 STOP = NAND(POR, 5V) · 9/10/8 RUN = NAND(STOP, STOP) · 12/13/11 N4 = NAND(upward, notSTATE) | — | timenand15V |
| timenand2 | 1/2/3 notN4 = NAND(N4, N4) · 4/5/6 N6 = NAND(downward, STATE) · 9/10/8 notN6 = NAND(N6, N6) · 12/13/11 N8 = NAND(N4, N6) | — | timenand25V |
| timenand3 | 1/2/3 notinhibit = NAND(inhibit, inhibit) · 4/5/6 N10 = NAND(N8, notinhibit) · 9/10/8 notN10 = NAND(N10, N10) · 12/13/11 N12 = NAND(notN10, RUN) | — | timenand35V |
| timenand4 | 1/2/3 notN12 = NAND(N12, N12) · 4/5/6 notechoRC = NAND(echoRC, echoRC) · 9/10/8 echo = NAND(notechoRC, notechoRC) · 12/13/11 notecho = NAND(echo, echo) | — | timenand45V |
| timenand5 | 1/2/3 N17 = NAND(STATE, notecho) · 4/5/6 notN17 = NAND(N17, N17) · 9/10/8 N19 = NAND(notSTATE, echo) · 12/13/11 notN19 = NAND(N19, N19) | — | timenand55V |
| timenand6 | 1/2/3 N21 = NAND(N17, N19) · 4/5/6 notblankack = NAND(blankack, blankack) · 9/10/8 N23 = NAND(RUN, notblankack) · 12/13/11 notN23 = NAND(N23, N23) | — | timenand65V |
| timenand7 | 1/2/3 notblankackRC = NAND(blankackRC, blankackRC) · 4/5/6 blankack = NAND(notblankackRC, notblankackRC) · 9/10/8 notdwellguardack = NAND(dwellguardack, dwellguardack) · 12/13/11 N28 = NAND(RUN, notdwellguardack) | — | timenand75V |
| timenand8 | 1/2/3 notN28 = NAND(N28, N28) · 4/5/6 notdwellguardackRC = NAND(dwellguardackRC, dwellguardackRC) · 9/10/8 dwellguardack = NAND(notdwellguardackRC, notdwellguardackRC) · 12/13/11 N32 = NAND(dwellempty, notdwellguard) | — | timenand85V |
| timenand9 | 1/2/3 dwellReady = NAND(N32, N32) · 4/5/6 N34 = NAND(RUN, dwellearly) · 9/10/8 notN34 = NAND(N34, N34) · 12/13/11 N36 = NAND(notblank, notdwell) | — | timenand95V |
| timenand10 | 1/2/3 notN36 = NAND(N36, N36) · 4/5/6 inhibit = NAND(notN36, dwellReady) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand105V |
| pathnoise1 | source White pulses into WHITEband, pink unused | — | pathnoise15V |
| pathamp1 | 1/2/3 WHITEband from + WHITEband tap and − WHITEband unity feedback · 7/6/5 WHITE from + WHITE tap and − WHITE unity feedback · 8/9/10 stimulus from + stimulus tap and − stimulus unity feedback · 14/13/12 biased from + biased tap and − biased unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 pushed from + pushed tap and − pushed unity feedback · 7/6/5 wallSpan from + wallSpan tap and − wallSpan unity feedback · 8/9/10 floor from + floor tap and − floor unity feedback · 14/13/12 down from + GND and − down virtual ground | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 up from + GND and − up virtual ground · 7/6/5 negative from + GND and − negative virtual ground · 8/9/10 drive from + GND and − drive virtual ground · 14/13/12 dwelllevel from + dwelllevel tap and − dwelllevel unity feedback | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 dwellread from + dwell ramp and − dwellread unity feedback · 7/6/5 goal from + goal tap and − goal unity feedback · 8/9/10 slewBias from + GND and − slewBias virtual ground · 14/13/12 SHADEsense from + SHADE damping and − SHADEsense unity feedback | — | pathamp4VCC, pathamp4VEE |
| pathamp5 | 1/2/3 SHADEsteer from + goal and − SHADE feedback · 7/6/5 SHADE from + SHADE node and − SHADE unity feedback | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp5VCC, pathamp5VEE |
| pathmul1 | product random = (WHITE − GND) × (NOISE − GND) / 10 V + GND | — | pathmul1VCC, pathmul1VEE |
| pathcmp1 | 1/2/3 upward open collector, + upwardP and − upwardN · 7/6/5 downward open collector, + downwardP and − downwardN | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 dwellearly open collector, + dwelllevel and − dwellread · 7/6/5 dwellempty open collector, + dwell threshold and − dwellread | — | pathcmp2VCC |
| timeff1 | 1/2/3/4/5/6 STATE samples notSTATE on notN12 rise. /CLR RUN, /PRE high, complement notSTATE · 13/12/11/10/9/8 blankrequest samples 5V on N21 rise. /CLR notN23, /PRE high, complement notblankrequest | — | timeff15V |
| timeff2 | 1/2/3/4/5/6 dwellguardrequest samples 5V on notdwell rise. /CLR notN28, /PRE high, complement notdwellguardrequest · 13/12/11/10/9/8 dwell samples 5V on N21 rise. /CLR notN34, /PRE high, complement notdwell | — | timeff25V |
| timetime1 | 13/1/2/3/14/15 blank on blankrequest rise at B, A low, /CLR RUN, inverse notblank · 5/9/10/11/6/7 dwellguard on dwellguardrequest rise at B, A low, /CLR RUN, inverse notdwellguard | — | timetime15V |
| pathmux1 | 3/1/2 dwell charge through switch high on dwell to dwell ramp · 14/16/15 dwell sink through switch high on notdwell to GND · 11/9/10 goal low branch through switch high on notSTATE to goal tap · 6/8/7 goal high branch through switch high on STATE to goal tap | — | pathmux1VCC, pathmux1VEE |
| pathota1 | 1/2/3/4/5/7/8 SHADE IABC, diode open, + positive and − negative of SHADE, current to SHADE damping, both buffer pins open | 16/15/14/13/12/10/9 Inputs at ground, bias, diode, buffers and output open | pathota1VCC, pathota1VEE |
