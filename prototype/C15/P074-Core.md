# P074-Core · Three-state Orbit

Patch X to pitch and Y to position. Raise FLARE while listening for increasingly distinct Z accents.

**Physical hold · tests NOT RUN.** One instrument with either panel. [Electrical assumptions](engineering.md#p074) · [Proposed parts](P074-Core-bom.md) · [Expanded CSV](P074-Core.csv)

## Signal flow

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  path["engine · path · mixed"]
  time["engine · time · logic"]
  send["front · send · analog"]
  rack -->|"VCC, VEE, GND, 5V, +REF, -REF, CREF · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC, VEE, GND, 5V, +REF, -REF, CREF · supply"| path
  rack -->|"5V GND · supply"| time
  time -->|"Reset and integration permission · logic"| path
  path -->|"six limit decisions and any height crossing · collector logic"| time
  hands -->|"LIMIT, PUSH, GND, SPEED, FLARE · control"| path
  hands -->|"NUDGE, GND · input"| path
  hands -->|"RESET, GND · gate"| time
  path -->|"X, Y, GND, Z · CV"| send
```

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Supply the two boards | Series Schottky and PTC, reservoirs, 5 V regulator, precision positive reference and inverter | 28 |
| hands | Read LIMIT, PUSH, SPEED, FLARE, NUDGE, RESET | Protected followers, metered sliders and switch conditioning as listed | 36 |
| path | Follow a bounded three-coordinate trajectory | Weighted derivatives, four-quadrant product, transconductance cells and three integrating amplifiers with common current steering | 179 |
| time | Arbitrate Reset and integration permission | RC power clear and Schmitt NAND logic | 19 |
| send | Drive X, Y, Z | Split DC feedback on CV and simple series isolation on logic | 14 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | 5V, +REF, -REF |
| mate6 | mate6.plug ↔ mate6.socket | CREF, NC, NC |
| mate12 | mate12.plug ↔ mate12.socket | LIMIT, PUSH, GND |
| mate15 | mate15.plug ↔ mate15.socket | SPEED, FLARE, GND |
| mate18 | mate18.plug ↔ mate18.socket | NUDGE, GND, NC |
| mate20 | mate20.plug ↔ mate20.socket | RESET, GND, NC |
| mate22 | mate22.plug ↔ mate22.socket | X, Y, GND |
| mate25 | mate25.plug ↔ mate25.socket | Z, GND, NC |

## Playing states

Reseed wins over motion. PUSH and NUDGE sum before attenuation. Changes to LIMIT can deliberately restart the orbit.

| Condition | Response |
| --- | --- |
| Timing | Continuous. Use RESET high ≥20 ms and allow 250 ms recovery. Coordinate limit automatically stretches clear. Allow 10 ms between clean peak crossings. |
| Startup | Apply both rails with gates low. Allow 5 s for bias and initial state. Discard partial cycles. |
| Reset | Any limit violation or high RESET initiates a stretched reseed at X about +0.455 V and Y and Z at zero. |
| Simultaneous | Reseed wins over motion. PUSH and NUDGE sum before attenuation. Changes to LIMIT can deliberately restart the orbit. |
| Clipping | A coordinate past ±LIMIT initiates recovery. Continuous overdrive can cause repeated resets. Start again with neutral forcing. |
| Inactive | During reset each transconductor dumps into ground and the seed resistors set the initial values. |
| Failure | Multiplier offset can overwhelm the seed term. A rail dip invalidates the state. |
| Recovery | Remove the offending input or load. Discharge both rails and POR before restart. Verify the initial state and repeat the test. |
| Impedance | Keep capacitors, summing nodes and thresholds on engine, raw wipers and jack protection on front. Only conditioned signals and named normals cross. |
| Depth with cable | Two boards. Allow 53 mm with cable plus 5 mm provisional clearance. Confirm bend, shroud, internal height and 12 mm mate engagement. |

## Panel interface

Original legend retained for each ID. Toggle order is open then grounded.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kLIMIT | LIMIT | continuous | secondary | Set the common automatic restart magnitude from 5 to 7.5 V | 0…5 V | As set, clockwise increases | Buffered wiper | — | kLIMIT.panel |
| bPUSH | PUSH | centre click | live | Add or subtract a steady X drive around the centre click | ±5 V, centre nominal zero | As set, clockwise increases | Buffered wiper | — | bPUSH.panel |
| sSPEED | SPEED | unipolar fader | live | Increase all three integration currents together | 0…5 V | As set, up increases | Buffered wiper | Red meter follows travel, dark to 2.3 mA. No CV or event indication | sSPEED.panel |
| sFLARE | FLARE | unipolar fader | live | Raise the bounded orbit parameter from 1.94 to 5.92 | 0…5 V | As set, up increases | Buffered wiper | Red meter follows travel, dark to 2.3 mA. No CV or event indication | sFLARE.panel |
| iNUDGE | NUDGE | input | patch | Apply a temporary X drive at the PUSH scaling | ±5 V | 0 V | 1 MΩ shunt | — | iNUDGE.panel |
| iRESET | RESET | input | patch | Hold high to reseed the orbit with positive X and zero Y and Z | 0/5 V, ≤0.8 low and ≥2.2 high | 0 V | 100 kΩ shunt and 100 kΩ series to detector | — | iRESET.panel |
| oX | X | output | patch | First orbit coordinate at half mathematical scale | ±7.5 V nominal | Driven, TN open | ≥100 kΩ and ≤10 nF, DC feedback | — | oX.panel |
| oY | Y | output | patch | Quadrature partner at half mathematical scale | ±7.5 V nominal | Driven, TN open | ≥100 kΩ and ≤10 nF, DC feedback | — | oY.panel |
| oZ | Z | output | patch | Positive flare coordinate at quarter scale | 0…7.5 V nominal | Driven, TN open | ≥100 kΩ and ≤10 nF, DC feedback | — | oZ.panel |

## Calculated limits

[Review calculations and rejection limits](review.md#p074)

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Z command at launch | −0.1 × 5 × 10/1010 | -0.0049505 V | Zero Z, trimmed product offset, no forcing |
| Z command error from product offset | 2 × 50 | 100 mV | Untrimmed ±15 V data. Much larger than launch command, screen at actual supply |
| Red meters | 2 × 2.31 | 4.62 mA | 5.01 V and 2.178 kΩ, rounded upward |
| Positive reference | 2 × 0.63 + 1 × 0.064 + 1 × 1.26 + 4 × 0.68 + 1.3 | 6.604 mA | Track minimums, bipolar trims and divider allowance |
| Package reserve | 5 × 6 + 5 × 0.64 + 2 × 5.4 + 1 × 6 + 3 × 0.05 + 4 × 1 | 54.15 mA | Each rail, conservative mirrored comparator allowance. OPA4197IPWR, OPA4990IPWR, LM13700MX/NOPB, AD633ARZ-R7, TMUX6112PWR, LM393BIPWR |
| Regulator input | 7 + 2 + 0 × 5 + 1 × 1.14 + 6 × 0.54 | 13.38 mA | Quiescence, logic and threshold allowance, provisional source, gate and collector or toggle pulls |
| 5 V heat | 7 × 12 + (input − 7) × 7 | 128.66 mW | 12 V upper rail ignoring feed loss |
| Positive rail | Packages + regulator + meters + reference + 1.2 + 7 | 86.954 mA | Active estimate. Verify 7 mA network and tip allocation plus reference quiescence |
| Negative rail | Packages + reference + 7 | 67.754 mA | Mirror full reference load to cover inverter and bipolar returns |

## Rejection test

Multiplier offset can overwhelm the seed term.

Scan FLARE at both SPEED ends with LIMIT high. Log 200 revolutions of XY and mark Z maxima, then reset.

Pass if the following holds. A repeatable small loop and a region with peak variation over 10% both exist without limit resets. Both reseed within 50 mV.

## Package audit

276 proposed instances across 240 groups. Assembly remains unconfirmed for every group. Open manufacturer or suffix evidence covers 1206L016WR, BAT54S,215, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, TC33X-2-203E. See CSV for the consequence and next check per line.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/kLIMIT unity wiper buffer · 7/6/5 hands/bPUSH unity wiper buffer · 8/9/10 hands/sSPEED plus wiper, minus E, drive B · 14/13/12 hands/sFLARE plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/iNUDGE sense follower, local feedback · 7/6/5 send/oX plus CV, split feedback at tip and driver · 8/9/10 send/oY plus CV, split feedback at tip and driver · 14/13/12 send/oZ plus CV, split feedback at tip and driver | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iRESET plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| handsamp1 | 1/2/3 SPEED from + SPEED wiper and − SPEED unity feedback · 7/6/5 FLARE from + FLARE wiper and − FLARE unity feedback | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsamp1VCC, handsamp1VEE |
| pathamp1 | 1/2/3 dx from + GND and − dx virtual ground · 7/6/5 dy from + GND and − dy virtual ground · 8/9/10 zero from + zero tap and − zero unity feedback · 14/13/12 constant from + constant tap and − constant unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 dz from + GND and − dz virtual ground · 7/6/5 X from + GND and − X virtual ground · 8/9/10 Y from + GND and − Y virtual ground · 14/13/12 Z from + GND and − Z virtual ground | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 negRate from + GND and − negRate virtual ground · 7/6/5 rate from + GND and − rate virtual ground · 8/9/10 centreTerm from + centreTerm tap and − centreTerm unity feedback · 14/13/12 flareTerm from + flareTerm tap and − flareTerm unity feedback | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 negParameter from + GND and − negParameter virtual ground · 7/6/5 parameter from + GND and − parameter virtual ground · 8/9/10 negZ from + GND and − negZ virtual ground · 14/13/12 negPush from + GND and − negPush virtual ground | — | pathamp4VCC, pathamp4VEE |
| pathamp5 | 1/2/3 force from + GND and − force virtual ground · 7/6/5 negY from + GND and − negY virtual ground · 8/9/10 damping from + damping tap and − damping unity feedback · 14/13/12 margin from + margin tap and − margin unity feedback | — | pathamp5VCC, pathamp5VEE |
| pathamp6 | 1/2/3 negLimit from + GND and − negLimit virtual ground · 7/6/5 ceiling from + GND and − ceiling virtual ground · 8/9/10 seed from + seed tap and − seed unity feedback | 14/13/12 Ground plus, feedback minus, output isolated | pathamp6VCC, pathamp6VEE |
| pathmul1 | product curve = (X − parameter) × (Z − GND) / 10 V + zero | — | pathmul1VCC, pathmul1VEE |
| pathcmp1 | 1/2/3 XHigh open collector, + XHighP and − XHighN · 7/6/5 XLow open collector, + XLowP and − XLowN | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 YHigh open collector, + YHighP and − YHighN · 7/6/5 YLow open collector, + YLowP and − YLowN | — | pathcmp2VCC |
| pathcmp3 | 1/2/3 ZHigh open collector, + ZHighP and − ZHighN · 7/6/5 ZLow open collector, + ZLowP and − ZLowN | — | pathcmp3VCC |
| timenand1 | 1/2/3 notRESET = NAND(RESET, RESET) · 4/5/6 notXHigh = NAND(XHigh, XHigh) · 9/10/8 N3 = NAND(notRESET, notXHigh) · 12/13/11 notN3 = NAND(N3, N3) | — | timenand15V |
| timenand2 | 1/2/3 notXLow = NAND(XLow, XLow) · 4/5/6 N6 = NAND(notN3, notXLow) · 9/10/8 notN6 = NAND(N6, N6) · 12/13/11 notYHigh = NAND(YHigh, YHigh) | — | timenand25V |
| timenand3 | 1/2/3 N9 = NAND(notN6, notYHigh) · 4/5/6 notN9 = NAND(N9, N9) · 9/10/8 notYLow = NAND(YLow, YLow) · 12/13/11 N12 = NAND(notN9, notYLow) | — | timenand35V |
| timenand4 | 1/2/3 notN12 = NAND(N12, N12) · 4/5/6 notZHigh = NAND(ZHigh, ZHigh) · 9/10/8 N15 = NAND(notN12, notZHigh) · 12/13/11 notN15 = NAND(N15, N15) | — | timenand45V |
| timenand5 | 1/2/3 notZLow = NAND(ZLow, ZLow) · 4/5/6 N18 = NAND(notN15, notZLow) · 9/10/8 notresetTail = NAND(resetTail, resetTail) · 12/13/11 notPOR = NAND(POR, POR) | — | timenand55V |
| timenand6 | 1/2/3 STOP = NAND(POR, notresetTail) · 4/5/6 RUN = NAND(STOP, STOP) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand65V |
| pathota1 | 1/2/3/4/5/7/8 speedX IABC, diode open, + and − at speedX plus and minus, I to speedX current, both buffer pins open · 16/15/14/13/12/10/9 speedY IABC, diode open, + and − at speedY plus and minus, I to speedY current, both buffer pins open | — | pathota1VCC, pathota1VEE |
| pathota2 | 1/2/3/4/5/7/8 speedZ IABC, diode open, + and − at speedZ plus and minus, I to speedZ current, both buffer pins open | 16/15/14/13/12/10/9 Inputs at ground, bias, diode, buffers and output open | pathota2VCC, pathota2VEE |
| pathmux1 | 3/1/2 speedX current through switch high on RUN to X virtual ground · 14/16/15 speedX current through switch high on STOP to GND · 11/9/10 X reset feed through switch high on STOP to X virtual ground · 6/8/7 X initial through switch high on STOP to X virtual ground | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 speedY current through switch high on RUN to Y virtual ground · 14/16/15 speedY current through switch high on STOP to GND · 11/9/10 Y reset feed through switch high on STOP to Y virtual ground · 6/8/7 speedZ current through switch high on RUN to Z virtual ground | — | pathmux2VCC, pathmux2VEE |
| pathmux3 | 3/1/2 speedZ current through switch high on STOP to GND · 14/16/15 Z reset feed through switch high on STOP to Z virtual ground | 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux3VCC, pathmux3VEE |
