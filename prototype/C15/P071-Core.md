# P071-Core · Returning Drift

Tune from PATH and monitor ERROR. Let the pitch stray above and below the click, then hold MUTE and raise PULL.

**Physical hold · tests NOT RUN.** One instrument with either panel. [Electrical assumptions](engineering.md#p071) · [Proposed parts](P071-Core-bom.md) · [Expanded CSV](P071-Core.csv)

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
  time -->|"RUN, STOP, drive and feedback enables · logic"| path
  hands -->|"WANDER, PULL, GND, BOUND, HOME · control"| path
  hands -->|"MUTE, GND · gate"| time
  path -->|"PATH, ERROR, GND · CV"| send
```

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Supply the two boards | Series Schottky and PTC, reservoirs, 5 V regulator, precision positive reference and inverter | 28 |
| hands | Read WANDER, PULL, BOUND, HOME, MUTE | Protected followers, metered sliders and switch conditioning as listed | 28 |
| path | Return displacement toward zero, then add the home voltage | White AC product into a leaky summing integrator with variable OTA return and opposed diode feedback | 80 |
| time | Arbitrate RUN, STOP, drive and feedback enables | RC power clear and Schmitt NAND logic | 7 |
| send | Drive PATH, ERROR | Split DC feedback on CV and simple series isolation on logic | 12 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | 5V, +REF, -REF |
| mate6 | mate6.plug ↔ mate6.socket | CREF, NC, NC |
| mate11 | mate11.plug ↔ mate11.socket | WANDER, PULL, GND |
| mate14 | mate14.plug ↔ mate14.socket | BOUND, HOME, GND |
| mate17 | mate17.plug ↔ mate17.socket | MUTE, GND, NC |
| mate19 | mate19.plug ↔ mate19.socket | PATH, ERROR, GND |

## Playing states

MUTE disconnects the disturbance only. Tuning changes affect PATH immediately.

| Condition | Response |
| --- | --- |
| Timing | Continuous. Allow 5 s for the DC block. B rest lasts about 0.405…1.099 s and ignores new contacts until the 16.8 ms nominal guard ends and the ramp drains below 49.5 mV. |
| Startup | Apply both rails with gates low. Allow 5 s for bias and initial state. Discard partial cycles. |
| Reset | Power clear shorts the feedback capacitor through a limiter. Start at the current centre. |
| Simultaneous | MUTE disconnects the disturbance only. Tuning changes affect PATH immediately. |
| Clipping | Soft knees have finite slope. An overload can exceed ±4 V displacement. Reduce WANDER before the tip reaches ±9 V. |
| Inactive | The source keeps running behind MUTE. The displacement loop never sees the home control. |
| Failure | Input offset can move the resting note as PULL changes. A rail dip invalidates the state. |
| Recovery | Remove the offending input or load. Discharge both rails and POR before restart. Verify the initial state and repeat the test. |
| Impedance | Keep capacitors, summing nodes and thresholds on engine, raw wipers and jack protection on front. Only conditioned signals and named normals cross. |
| Depth with cable | Two boards. Allow 53 mm with cable plus 5 mm provisional clearance. Confirm bend, shroud, internal height and 12 mm mate engagement. |

## Panel interface

Original legend retained for each ID. Toggle order is open then grounded.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sWANDER | WANDER | unipolar fader | live | Open the AC disturbance path before MUTE | 0…5 V | As set, up increases | Buffered wiper | Red meter follows travel, dark to 2.3 mA. No CV or event indication | sWANDER.panel |
| sPULL | PULL | unipolar fader | live | Increase the restoring conductance without moving home | 0…5 V | As set, up increases | Buffered wiper | Red meter follows travel, dark to 2.3 mA. No CV or event indication | sPULL.panel |
| kBOUND | BOUND | continuous | secondary | Raise the magnitude at which the diode return assists PULL | 0…5 V | As set, clockwise increases | Buffered wiper | — | kBOUND.panel |
| bHOME | HOME | centre click | live | Tune the resting point by −2.5…+2.5 V | ±5 V, centre nominal zero | As set, clockwise increases | Buffered wiper | — | bHOME.panel |
| iMUTE | MUTE | input | patch | Hold high for return alone. Leave the restoring current active after any rest | 0/5 V, ≤0.8 low and ≥2.2 high | 0 V | 100 kΩ shunt and 100 kΩ series to detector | — | iMUTE.panel |
| oPATH | PATH | output | patch | Tune from the moving centre plus displacement | ±9 V nominal | Driven, TN open | ≥100 kΩ and ≤10 nF, DC feedback | — | oPATH.panel |
| oERROR | ERROR | output | patch | Read signed displacement above or below the moving centre | ±4 V nominal | Driven, TN open | ≥100 kΩ and ≤10 nF, DC feedback | — | oERROR.panel |

## Calculated limits

[Review calculations and rejection limits](review.md#p071)

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Muted e-fold at full pull | 1 / (1 + 19.2 × 146.04 / 500) | 0.1513332 s | 1 µF, 146.04 µA bias, no diode current |
| Untrimmed input error referred to displacement | 4 mV × 500 | 2 V | OTA example before parallel leak. Verify null across bias range |
| Red meters | 2 × 2.31 | 4.62 mA | 5.01 V and 2.178 kΩ, rounded upward |
| Positive reference | 2 × 0.63 + 1 × 0.064 + 1 × 1.26 + 1 × 0.68 + 1.3 | 4.564 mA | Track minimums, bipolar trims and divider allowance |
| Package reserve | 5 × 6 + 3 × 0.64 + 1 × 5.4 + 1 × 6 + 2 × 0.05 + 1 × 1 | 44.42 mA | Each rail, conservative mirrored comparator allowance. OPA4197IPWR, OPA4990IPWR, LM13700MX/NOPB, AD633ARZ-R7, TMUX6112PWR, LM393BIPWR |
| Regulator input | 7 + 2 + 1 × 5 + 1 × 1.14 + 0 × 0.54 | 15.14 mA | Quiescence, logic and threshold allowance, provisional source, gate and collector or toggle pulls |
| 5 V heat | 7 × 12 + (input − 7) × 7 | 140.98 mW | 12 V upper rail ignoring feed loss |
| Positive rail | Packages + regulator + meters + reference + 1.2 + 7 | 76.944 mA | Active estimate. Verify 7 mA network and tip allocation plus reference quiescence |
| Negative rail | Packages + reference + 7 | 55.984 mA | Mirror full reference load to cover inverter and bipolar returns |

## Rejection test

Input offset can move the resting note as PULL changes.

At BOUND high, mute at ±1 V ERROR and repeat at both PULL ends.

Pass if the following holds. Both signs converge within 50 mV of home and the high setting halves the measured return time.

## Package audit

155 proposed instances across 128 groups. Assembly remains unconfirmed for every group. Open manufacturer or suffix evidence covers 1206L016WR, BAT54S,215, BAV99,215, DS1001-01-08BT1NSF6X-JKB, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, NOISE2, PM254V-11-03-H85, TC33X-2-203E. See CSV for the consequence and next check per line.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/sWANDER plus wiper, minus E, drive B · 7/6/5 hands/sPULL plus wiper, minus E, drive B · 8/9/10 hands/kBOUND unity wiper buffer · 14/13/12 hands/bHOME unity wiper buffer | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/oPATH plus CV, split feedback at tip and driver · 7/6/5 send/oERROR plus CV, split feedback at tip and driver | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iMUTE plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| handsamp1 | 1/2/3 WANDER from + WANDER wiper and − WANDER unity feedback · 7/6/5 PULL from + PULL wiper and − PULL unity feedback | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsamp1VCC, handsamp1VEE |
| timenand1 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 STOP = NAND(POR, 5V) · 9/10/8 RUN = NAND(STOP, STOP) · 12/13/11 notMUTE = NAND(MUTE, MUTE) | — | timenand15V |
| timenand2 | 1/2/3 N5 = NAND(RUN, notMUTE) · 4/5/6 notN5 = NAND(N5, N5) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand25V |
| pathnoise1 | source White pulses into WHITEband, pink unused | — | pathnoise15V |
| pathamp1 | 1/2/3 centre from + centre tap and − centre unity feedback · 7/6/5 minusHome from + GND and − minusHome virtual ground · 8/9/10 PATH from + PATH plus and − PATH minus · 14/13/12 centred from + centred tap and − centred unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 ERROR from + GND and − ERROR virtual ground · 7/6/5 WHITEband from + WHITEband tap and − WHITEband unity feedback · 8/9/10 WHITE from + WHITE tap and − WHITE unity feedback · 14/13/12 minusError from + GND and − minusError virtual ground | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 bound from + bound tap and − bound unity feedback · 7/6/5 upper from + upper plus and − upper minus · 8/9/10 negBound from + GND and − negBound virtual ground · 14/13/12 lower from + GND and − lower virtual ground | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 pullDrive from + GND and − pullDrive virtual ground · 7/6/5 pull from + GND and − pull virtual ground | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp4VCC, pathamp4VEE |
| pathmux1 | 3/1/2 soft current through switch high on RUN to ERROR virtual ground · 14/16/15 decay feed through switch high on RUN to ERROR virtual ground · 11/9/10 drive feed through switch high on notN5 to ERROR virtual ground · 6/8/7 restore current through switch high on RUN to ERROR virtual ground | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 restore current through switch high on STOP to GND · 14/16/15 ERROR reset feed through switch high on STOP to ERROR virtual ground | 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux2VCC, pathmux2VEE |
| pathmul1 | product wind = (WHITE − GND) × (WANDER − GND) / 10 V + GND | — | pathmul1VCC, pathmul1VEE |
| pathota1 | 1/2/3/4/5/7/8 restore IABC, diode open, + and − at restore plus and minus, I to restore current, both buffer pins open | 16/15/14/13/12/10/9 Inputs at ground, bias, diode, buffers and output open | pathota1VCC, pathota1VEE |
