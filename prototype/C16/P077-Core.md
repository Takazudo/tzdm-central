# P077-Core · Wire Drag

Loop HIT, monitor SHELL separately, and ease WIRE upward until only the strongest crests open the snare.

**Physical hold · hardware NOT RUN**

[Signal calculations and evidence](engineering.md#p077) · [Grouped parts](P077-Core-bom.md) · [Individual parts and terminals](P077-Core.csv)

## Operating states

The detector listens only to the buffered shell. SNAP changes the noise opening, never the threshold.

| Condition | Response |
| --- | --- |
| Timing | Use clean hits ≥1 ms wide and ≥20 ms apart. Brake 1.54 ms then excite for 0.7 ms. Each accepted crest reopens a 0.7 ms wire window. |
| Reset | Startup grounds the wire stores and brakes the mode. Each hit restarts the shell without clearing the decaying wires. |
| Startup | Bring up both rails with gates low. Mute externally for one second and confirm idle levels and stable references before playing. |
| Simultaneous | A crest during a wire pulse does not extend it. BEND changes can alter a ringing mode. Keep the lever stable for 50 ms before comparisons. The detector listens only to the buffered shell. SNAP changes the noise opening, never the threshold. |
| Clipping | Too much SKIN or ACC flattens the detector or shell. Below threshold there is no new wire excitation. Close SNAP to isolate leakage. |
| Inactive | The shell rings independently while the wire controls decay. A sustained above-threshold level fires once until it falls. |
| Failure | Too much positive feedback latches the detector and suppresses later wire bursts. |
| Recovery | Remove the offending patch and lower levels. After a short or supply loss let both reservoirs discharge, check rails, restart and repeat the experiment. |
| Impedance | Wipers, jack clamps and lamp loops stay on front. Timing charge, resonant feedback and virtual grounds stay on engine. Only driven tracks, buffered returns, logic and contact sense cross. |
| Depth with cable | 10 mm shoulder + 3.2 mm boards + 12 mm gap + 18.1 mm plug allowance + 10…15 mm bend gives 53.3…58.3 mm. Check actual key, post and cable. |

## Signal flow

```mermaid
flowchart LR
  rack["rack · engine · power"]
  hands["hands · front · mixed"]
  time["time · engine · mixed"]
  path["path · engine · mixed"]
  send["send · front · analog"]
  rack -->|"supply · VCC, VEE, GND, 5V, CREF"| hands
  hands -->|"supply · VCC VEE GND"| send
  hands -->|"reference · +REF, -REF, GND"| path
  rack -->|"supply · VCC VEE GND 5V CREF"| path
  rack -->|"supply · VCC VEE GND 5V CREF"| time
  time -->|"5 V controls · kick, bend enable, wire pulse, STOP"| path
  path -->|"5 V comparator · above"| time
  hands -->|"buffered track · WIRE, RING, GND, SNAP, TUNE, HIGH"| path
  path -->|"driven track · dark, bright, GND"| hands
  hands -->|"contact · BEND sense, GND"| time
  hands -->|"5 V gate · HIT, GND"| time
  hands -->|"buffered input · ACC, GND"| path
  path -->|"audio · SHELL, SNARE, GND"| send
```

| Block | Purpose | Topology | Instances |
| --- | --- | --- | --- |
| rack | Protect both rails and establish local references | Keyed feed, separate fuses and diodes, reservoirs and filtered supplies | 19 |
| hands | Read the playing surface | Hysteretic gate receiver, protected followers, lamp feedback and wiper buffers | 55 |
| time | Qualify hits and threshold crossings | Schmitt qualification, fixed logic and timed windows | 19 |
| path | Separate shell motion from wire threshold | Damped two-integrator mode, buffered, level-shifted crest detector, VCA returns | 126 |
| send | Drive each cable independently | Unity feedback before each series limit | 5 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC · VEE · GND |
| mate3 | mate3.plug ↔ mate3.socket | 5V · CREF · GND |
| mate7 | mate7.plug ↔ mate7.socket | +REF · -REF · GND |
| mate14 | mate14.plug ↔ mate14.socket | WIRE · RING · GND |
| mate17 | mate17.plug ↔ mate17.socket | SNAP · TUNE · GND |
| mate20 | mate20.plug ↔ mate20.socket | HIGH · GND · NC |
| mate22 | mate22.plug ↔ mate22.socket | dark · bright · GND |
| mate25 | mate25.plug ↔ mate25.socket | BEND sense · GND · NC |
| mate27 | mate27.plug ↔ mate27.socket | HIT · GND · NC |
| mate29 | mate29.plug ↔ mate29.socket | ACC · GND · NC |
| mate31 | mate31.plug ↔ mate31.socket | SHELL · SNARE · GND |

## Front roles

Switch order runs from open to grounded. Continuous knobs have no detent. Both fronts use this exact set.

| Key | Print | Priority | Function | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sWIRE | WIRE | live | Raise the positive crest needed to shake the wires | 0…5 V continuous | As set, upward increases | High impedance wiper follower | Red tracks manual setting from dark to 2.3 mA, independent of patch offsets | sWIRE.panel |
| sRING | RING | live | Let shell oscillations persist | 0…5 V continuous | As set, upward increases | High impedance wiper follower | Red tracks manual setting from dark to 2.3 mA, independent of patch offsets | sRING.panel |
| sSNAP | SNAP | live | Increase the level sampled by each wire opening | 0…5 V continuous | As set, upward increases | High impedance wiper follower | Red tracks manual setting from dark to 2.3 mA, independent of patch offsets | sSNAP.panel |
| kTUNE | TUNE | secondary | Raise the settled shell pitch | GND → +REF continuous | As set, clockwise increases, no detent | High impedance wiper follower | — | partkTUNE |
| kHIGH | HIGH | secondary | Move from softened to bright high-passed wire noise | dark → bright continuous | As set, clockwise increases, no detent | High impedance wiper follower | — | partkHIGH |
| tBEND | BEND | setup | FLAT holds tuning. DROP adds a short downward sweep | Maintained, two positions | As set, open then grounded | 10 kΩ pull to 5 V | FLAT → DROP | parttBEND |
| iHIT | HIT | patch | Kick the shell once | 0/5 V, low ≤0.8 V, high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ receiver arm | — | iHIT.panel |
| iACC | ACC | patch | Increase the force of the kick | 0…5 V | 0 V | 1 MΩ nominal | — | iACC.panel |
| oSHELL | SHELL | patch | Isolated ringing mode | ±5 V peak design ceiling | Decay to silence, TN isolated | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — | oSHELL.panel |
| oSNARE | SNARE | patch | Listen to the wire contribution alone | ±5 V peak design ceiling | Decay to silence, TN isolated | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — | oSNARE.panel |

## Calculated examples

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Settled frequency | 338.63 × 10^(−(.46078 − .1175)/.66) | 102.233805 Hz | Half TUNE after bend dies |
| Comparator low excursion | (−2.5 + 5 × 200/51)/(1 + 200/51 + .05) | 3.441136 V | −5 V shell, standby half, collector low. SKIN at −3 V has still more margin |
| Crest rising threshold | T + .05 × (T + 5 × 200/51)/(1 + 200/51) | 1.645721 V | T = 1505/1051 V at half WIRE. Collector low, feedback isolated from shell |
| Crest falling threshold | rising − 5 × .05 | 1.395721 V | Ideal 5 V high, zero low |
| Tail window | τ ln(2/1.64572) | 12.609321 ms | 2 V starting shell, RING full. For SKIN use an external copy of this decay |
| Wire time constant | 51 kΩ × 100 nF | 5.1 ms | Slow branch when fitted. Gain falls exponentially in control volts, not linearly in elapsed time |
| Dual supply packages | 6 × 3 + 7 + 8 × 2 + .1 × 2 + 5 × 0 | 41.2 mA | Per rail, wideband quads, low-current quads, VCA, switches and OTA respectively |
| Reference load | .625 × 3 + .063 × 2 + 1.2 | 3.201 mA | Include 20% track tolerance and reserve for bias and inverter |
| Red lamps | 3 × 2.31 | 6.93 mA | 5.01 V over 2.178 kΩ per fully raised lamp |
| Logic feed | 16.080 + 9 | 25.08 mA | 5 V loads plus regulator allowance, see engineering notes |
| Regulator minimum input | 11.3 − 25.080 × .0505 | 10.03346 V | Parallel 100 Ω arms at +1% |
| Regulator junction screen | 50 + 115 × .012 × 25.080 | 84.6104 °C | Assume full 12 V input dissipated locally. Verify assembly thermal impedance |
| Positive rail | 41.2 + 1.6 + 3.201 + 1.2 + 6.93 + 25.08 + 0.00000 + 6 | 85.211 mA | Packages, comparators, reference load and IQ, lamps, logic, processor and signal drive. Excludes inrush and faults |
| Negative rail | 41.2 + 8 | 49.2 mA | Dual packages and sink reserve |
| Hot margin | 96 − 85.21100 | 10.789 mA | Against provisional hot hold screen. Stop if measured current consumes this reserve |

## Rejection test

Too much positive feedback latches the detector and suppresses later wire bursts.

Hold BEND flat, SNAP and RING high. Sweep WIRE in ten steps and count burst strobes over 100 identical isolated hits.

Proposed pass condition. Median count never increases and falls at least once. Shell decay varies less than 5%. Require above low again after silence.

## Allocation

224 individual parts, 189 groups. All assembly routes await confirmation.

| Package | Active channels | Parked channels | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.front.amp.1 | 1/2/3 hands/reference invert +REF to −REF, plus grounded · 7/6/5 hands/sWIRE plus wiper, minus E, drive B · 8/9/10 hands/sRING plus wiper, minus E, drive B · 14/13/12 hands/sSNAP plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/iACC sense follower, local feedback · 7/6/5 send/oSHELL plus audio, unity feedback before limit · 8/9/10 send/oSNARE plus audio, unity feedback before limit | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iHIT plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| handsbuffer1 | 1/2/3 WIRE from + WIRE wiper and − WIRE unity feedback · 7/6/5 RING from + RING wiper and − RING unity feedback · 8/9/10 SNAP from + SNAP wiper and − SNAP unity feedback · 14/13/12 TUNE from + TUNE wiper and − TUNE unity feedback | — | handsbuffer1VCC, handsbuffer1VEE |
| handsbuffer2 | 1/2/3 HIGH from + HIGH wiper and − HIGH unity feedback | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsbuffer2VCC, handsbuffer2VEE |
| pathbuffer1 | 1/2/3 energy from + energy tap and − energy unity feedback · 7/6/5 force from + force node and − force unity feedback · 8/9/10 pitchKick from + pitchKick node and − pitchKick unity feedback · 14/13/12 bend from + bend node and − bend unity feedback | — | pathbuffer1VCC, pathbuffer1VEE |
| pathbuffer2 | 1/2/3 pitch from + GND and − pitch virtual ground · 7/6/5 decay from + decay tap and − decay unity feedback · 8/9/10 body from + body tap and − body unity feedback · 14/13/12 SHELL from + body and − SHELL feedback divider | — | pathbuffer2VCC, pathbuffer2VEE |
| pathbuffer3 | 1/2/3 wireFloor from + wireFloor tap and − wireFloor unity feedback · 7/6/5 wireTrip from + wireTrip tap and − wireTrip unity feedback · 8/9/10 detected from + crest and − detected unity feedback · 14/13/12 raw from + raw tap and − raw unity feedback | — | pathbuffer3VCC, pathbuffer3VEE |
| pathbuffer4 | 1/2/3 white from + white tap and − white unity feedback · 7/6/5 bright from + bright tap and − bright unity feedback · 8/9/10 dark from + dark tap and − dark unity feedback · 14/13/12 wireenv from + wireenv node and − wireenv unity feedback | — | pathbuffer4VCC, pathbuffer4VEE |
| pathbuffer5 | 1/2/3 wireVC from + wireVC positive tap and − wireVC negative tap · 7/6/5 wireSound from + GND and − wireSound sum · 8/9/10 SNARE from + GND and − SNARE virtual ground | 14/13/12 Ground plus, feedback minus, output isolated | pathbuffer5VCC, pathbuffer5VEE |
| timenand1 | 1/2/3 STOP = NAND(POR, 5V) · 4/5/6 RUN = NAND(STOP, STOP) · 9/10/8 BENDOn = NAND(BENDRC, BENDRC) · 12/13/11 N5 = NAND(RUN, notkick) | — | timenand15V |
| timetime1 | 13/1/2/3/14/15 kick on HIT rise at B, A low, /CLR RUN, inverse notkick · 5/9/10/11/6/7 push on notkick rise at B, A low, /CLR RUN, inverse notpush, /Q open | — | timetime15V |
| timetime2 | 13/1/2/3/14/15 burst on above rise at B, A low, /CLR RUN, inverse notburst, /Q open | 5/9/10/11/6/7 A, B, clear low. Outputs and RC pins isolated | timetime25V |
| pathmux1 | 3/1/2 force switch feed through switch high on push to force node · 14/16/15 pitchKick charge through switch high on kick to pitchKick node · 11/9/10 pitchKick node through switch high on STOP to pitchKick sink · 6/8/7 bend switch feed through switch high on BENDOn to bend node | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 XbrakeTap through switch high on N5 to Xsum · 14/16/15 YbrakeTap through switch high on N5 to Ysum · 11/9/10 wireenv charge through switch high on burst to wireenv node · 6/8/7 wireenv node through switch high on STOP to wireenv sink | — | pathmux2VCC, pathmux2VEE |
| pathquad1 | 2/3/4 Xrotate current input, VC pitch, current into Xsum · 7/6/5 Xloss current input, VC decay, current into Xsum · 10/11/12 Yrotate current input, VC pitch, current into Ysum · 15/14/13 Yloss current input, VC decay, current into Ysum | — | pathquad1VCC, pathquad1VEE |
| pathquad2 | 2/3/4 wirenoise current input, VC wireVC, current into wireSoundsum | 7/6/5 All three pins grounded · 10/11/12 All three pins grounded · 15/14/13 All three pins grounded | pathquad2VCC, pathquad2VEE |
| pathcmp1 | 1/2/3 above open collector, + wirePlus and − wireMinus | 7/6/5 plus ground, minus +REF, output isolated | pathcmp1VCC |
| pathnoise1 | source White pulse stream to anti-alias filter, pink isolated | — | pathnoise15V |
| pathamp1 | 1/2/3 minusY from + GND and − minusY virtual ground · 7/6/5 X from + GND and − Xsum · 8/9/10 Y from + GND and − Ysum · 14/13/12 rectifier from + SHELL and − sense | — | pathamp1VCC, pathamp1VEE |

## Open fields beyond assembly

| Candidate | Field | Consequence | Next test |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| 2MS1T1B1M2QES-5 | contacts | State may be reversed | Measure each throw at logic current |
| 2MS1T1B1M2QES-5 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 2MS1T1B1M2QES-5 |
| BAT54S,215 | suffix | Packing variant only in listing | Check 12NC against manufacturer |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| CGA5L2C0G1H104J160AA | warm insulation | Unqualified one-second hold | Verify ≥5 GΩ at operating voltage and hot soak, including surface leakage |
| DS1001-01-08BT1NSF6X-JKB | manufacturer evidence | Package or stress approval outstanding | Confirm DS1001-01-08BT1NSF6X-JKB drawing, ratings and limits at design temperature against manufacturer sheet |
| HX PZ2.54-1x3P TP-YQ | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B |
| HYCW-PJ301CM-146B | model | Drawing lacks listing cross-reference | Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | key | Shifted or reversed cable | Confirm pin 1 and shroud with keyed cable |
| IDC2.54-01-05PZS | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| NOISE2 | programmed device identity | Product SKU is explicit but the shop brand differs from the generator author | Confirm programmed DIP-8 label, version and current with Electric Druid before insertion |
| OPA4191IPWR | loop stability | 2.5 MHz typical bandwidth changes loop phase | Measure settling and peaking at maximum pole frequency and cable capacitance |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
