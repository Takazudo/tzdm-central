# P079-Core · Rim Distance

Set GAP almost closed. Move PLACE toward the centre and monitor LATE beside PAIR as the second hit grows lower.

**Physical hold · hardware NOT RUN**

[Signal calculations and evidence](engineering.md#p079) · [Grouped parts](P079-Core-bom.md) · [Individual parts and terminals](P079-Core.csv)

## Operating states

Rim fires first. Moving inward raises low gain and attenuates the short woody component of the delayed stroke.

| Condition | Response |
| --- | --- |
| Timing | Use HIT ≥1 ms wide and ≥80 ms apart. 70 µs excitations. Allow 0.7 ms for reset plus the current ramp. Keep controls still for timing comparisons. |
| Reset | Clear pending at startup and after the second stroke. New HIT starts blanking and discharges the ramp. Residual audio is allowed to decay. |
| Startup | Bring up both rails with gates low. Mute externally for one second and confirm idle levels and stable references before playing. |
| Simultaneous | A new hit while waiting can overwrite the interval. A crossing exactly at reset may escape. Reject such a cycle and wait 80 ms. Rim fires first. Moving inward raises low gain and attenuates the short woody component of the delayed stroke. |
| Clipping | Extremes of feedback or external level can clip PAIR. Use ±3 V maximum on RETURN. Feedback stability must hold at both ends of TUNE. |
| Inactive | WOOD and PLACE weight different branches. Zero WOOD suppresses the transient to a residual, never the low resonator. No unmatched delayed trigger at rest. |
| Failure | Closely spaced opposite phases may leave a hole in the attack. |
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
  time -->|"5 V controls · first, second, reset, early and late enables"| path
  path -->|"5 V comparator · due"| time
  hands -->|"5 V gate · HIT, GND"| time
  hands -->|"buffered input · VEL, GND"| path
  path -->|"audio · PAIR, LATE, GND"| send
  hands -->|"buffered track · PLACE, TAIL, GND, WOOD, TUNE, GAP"| path
  path -->|"driven track · bodyB, bodyK, GND"| hands
```

| Block | Purpose | Topology | Instances |
| --- | --- | --- | --- |
| rack | Protect both rails and establish local references | Keyed feed, separate fuses and diodes, reservoirs and filtered supplies | 19 |
| hands | Read the playing surface | Hysteretic gate receiver, protected followers, lamp feedback and wiper buffers | 52 |
| time | Choose the first voice and latch the outstanding strike | Schmitt qualification, fixed logic and timed windows | 22 |
| path | Excite edge and body modes | Current ramp and comparator, two bootstrapped twin tees and exponential gain cells | 146 |
| send | Drive each cable independently | Unity feedback before each series limit | 5 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC · VEE · GND |
| mate3 | mate3.plug ↔ mate3.socket | 5V · CREF · GND |
| mate7 | mate7.plug ↔ mate7.socket | +REF · -REF · GND |
| mate14 | mate14.plug ↔ mate14.socket | HIT · GND · NC |
| mate16 | mate16.plug ↔ mate16.socket | VEL · GND · NC |
| mate18 | mate18.plug ↔ mate18.socket | PAIR · LATE · GND |
| mate21 | mate21.plug ↔ mate21.socket | PLACE · TAIL · GND |
| mate24 | mate24.plug ↔ mate24.socket | WOOD · TUNE · GND |
| mate27 | mate27.plug ↔ mate27.socket | GAP · GND · NC |
| mate29 | mate29.plug ↔ mate29.socket | bodyB · bodyK · GND |

## Front roles

Switch order runs from open to grounded. Continuous knobs have no detent. Both fronts use this exact set.

| Key | Print | Priority | Function | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iHIT | HIT | patch | Start the pair and restart the gap | 0/5 V, low ≤0.8 V, high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ receiver arm | — | iHIT.panel |
| iVEL | VEL | patch | Increase the strength of both impulses | 0…5 V | 0 V | 1 MΩ nominal | — | iVEL.panel |
| oPAIR | PAIR | patch | Mix the two strokes | ±5 V peak design ceiling | Decay to silence, TN isolated | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — | oPAIR.panel |
| oLATE | LATE | patch | Monitor the chronologically second voice | ±5 V peak design ceiling | Decay to silence, TN isolated | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — | oLATE.panel |
| sPLACE | PLACE | live | Move inward to shorten delay and bring out the low mode | 0…5 V continuous | As set, upward increases | High impedance wiper follower | Red tracks manual setting from dark to 2.3 mA, independent of patch offsets | sPLACE.panel |
| sTAIL | TAIL | live | Lengthen both resonances | 0…5 V continuous | As set, upward increases | High impedance wiper follower | Red tracks manual setting from dark to 2.3 mA, independent of patch offsets | sTAIL.panel |
| sWOOD | WOOD | live | Raise the edge component in the body blend | 0…5 V continuous | As set, upward increases | High impedance wiper follower | Red tracks manual setting from dark to 2.3 mA, independent of patch offsets | sWOOD.panel |
| kTUNE | TUNE | secondary | Raise the lower resonator frequency | bodyB → bodyK continuous | As set, clockwise increases, no detent | High impedance wiper follower | — | partkTUNE |
| kGAP | GAP | live | Stretch the separation most strongly at the rim | GND → +REF continuous | As set, clockwise increases, no detent | High impedance wiper follower | — | partkGAP |

## Calculated examples

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Inter-strike interval | .7 + 10 × 0.09901 | 1.690099 ms | PLACE 4.9 V and GAP 0 V. 10 µA into 100 nF after blanking. Allow reset residue and switch delay |
| Edge mode | 1/(2π × 20 kΩ × 10 nF) | 795.774715 Hz | Matched twin tee. Corresponding high body setting is 159 Hz |
| Most regenerative return | 100/104.7 − (10/51) × 10^(−5/6/.66) | 0.944399 ratio | TAIL high. Require measured loop stability with both cable loads and all TUNE settings |
| Delayed weight | 10^(−0.2 × (5 − PLACE)/.66) | 0.932603 relative | Internal low voice before 51/20 gain. In B a patched return bypasses this weight |
| Dual supply packages | 6 × 3 + 9 + 8 × 1 + .1 × 2 + 5 × 1 | 40.2 mA | Per rail, wideband quads, low-current quads, VCA, switches and OTA respectively |
| Reference load | .625 × 3 + .063 × 2 + 1.2 | 3.201 mA | Include 20% track tolerance and reserve for bias and inverter |
| Red lamps | 3 × 2.31 | 6.93 mA | 5.01 V over 2.178 kΩ per fully raised lamp |
| Logic feed | 5.550 + 9 | 14.55 mA | 5 V loads plus regulator allowance, see engineering notes |
| Regulator minimum input | 11.3 − 14.550 × .0505 | 10.565225 V | Parallel 100 Ω arms at +1% |
| Regulator junction screen | 50 + 115 × .012 × 14.550 | 70.079 °C | Assume full 12 V input dissipated locally. Verify assembly thermal impedance |
| Positive rail | 40.2 + 1.6 + 3.201 + 1.2 + 6.93 + 14.55 + 0.00000 + 6 | 73.681 mA | Packages, comparators, reference load and IQ, lamps, logic, processor and signal drive. Excludes inrush and faults |
| Negative rail | 40.2 + 8 | 48.2 mA | Dual packages and sink reserve |
| Hot margin | 96 − 73.68100 | 22.319 mA | Against provisional hot hold screen. Stop if measured current consumes this reserve |

## Rejection test

Closely spaced opposite phases may leave a hole in the attack.

At full WOOD repeat HIT across PLACE in 10% increments, with GAP at both ends. Compare PAIR to the isolated edge contribution.

Proposed pass condition. Latency decreases monotonically and stays positive. Within 5 ms require at least half the isolated edge peak and one delayed event.

## Allocation

244 individual parts, 211 groups. All assembly routes await confirmation.

| Package | Active channels | Parked channels | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.front.amp.1 | 1/2/3 hands/reference invert +REF to −REF, plus grounded · 7/6/5 hands/iVEL sense follower, local feedback · 8/9/10 send/oPAIR plus audio, unity feedback before limit · 14/13/12 send/oLATE plus audio, unity feedback before limit | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/sPLACE plus wiper, minus E, drive B · 7/6/5 hands/sTAIL plus wiper, minus E, drive B · 8/9/10 hands/sWOOD plus wiper, minus E, drive B | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iHIT plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| handsbuffer1 | 1/2/3 PLACE from + PLACE wiper and − PLACE unity feedback · 7/6/5 TAIL from + TAIL wiper and − TAIL unity feedback · 8/9/10 WOOD from + WOOD wiper and − WOOD unity feedback · 14/13/12 TUNE from + TUNE wiper and − TUNE unity feedback | — | handsbuffer1VCC, handsbuffer1VEE |
| handsbuffer2 | 1/2/3 GAP from + GAP wiper and − GAP unity feedback | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsbuffer2VCC, handsbuffer2VEE |
| pathbuffer1 | 1/2/3 distance from + distance positive tap and − distance negative tap · 7/6/5 gapMix from + gapMix tap and − gapMix unity feedback · 8/9/10 limit from + limit tap and − limit unity feedback · 14/13/12 position from + position node and − position unity feedback | — | pathbuffer1VCC, pathbuffer1VEE |
| pathbuffer2 | 1/2/3 velocity from + velocity tap and − velocity unity feedback · 7/6/5 edgeImpulse from + edgeImpulse node and − edgeImpulse unity feedback · 8/9/10 bodyImpulse from + bodyImpulse node and − bodyImpulse unity feedback · 14/13/12 life from + life tap and − life unity feedback | — | pathbuffer2VCC, pathbuffer2VEE |
| pathbuffer3 | 1/2/3 edgebase from + edgebase tap and − edgebase unity feedback · 7/6/5 edgeadjust from + GND and − edgeneg · 8/9/10 edgereverse from + GND and − edgereverse virtual ground · 14/13/12 edgeband from + edgeband positive tap and − edgeband negative tap | — | pathbuffer3VCC, pathbuffer3VEE |
| pathbuffer4 | 1/2/3 bodyB from + bodyBnode and − bodyB unity feedback · 7/6/5 bodybase from + bodybase tap and − bodybase unity feedback · 8/9/10 bodyadjust from + GND and − bodyneg · 14/13/12 bodyreverse from + GND and − bodyreverse virtual ground | — | pathbuffer4VCC, pathbuffer4VEE |
| pathbuffer5 | 1/2/3 bodyband from + bodyband positive tap and − bodyband negative tap · 7/6/5 woodClick from + woodClick tap and − woodClick unity feedback · 8/9/10 lessWood from + lessWood positive tap and − lessWood negative tap · 14/13/12 woodVC from + GND and − woodVC virtual ground | — | pathbuffer5VCC, pathbuffer5VEE |
| pathbuffer6 | 1/2/3 attenWood from + GND and − attenWood virtual ground · 7/6/5 depth from + depth positive tap and − depth negative tap · 8/9/10 bodyMix from + GND and − bodyMix sum · 14/13/12 LATE from + bodyMix and − LATE unity feedback | — | pathbuffer6VCC, pathbuffer6VEE |
| pathbuffer7 | 1/2/3 PAIR from + GND and − PAIR virtual ground | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathbuffer7VCC, pathbuffer7VEE |
| timenand1 | 1/2/3 STOP = NAND(POR, 5V) · 4/5/6 RUN = NAND(STOP, STOP) · 9/10/8 N4 = NAND(pending, due) · 12/13/11 notN4 = NAND(N4, N4) | — | timenand15V |
| timenand2 | 1/2/3 N6 = NAND(RUN, notsecond) · 4/5/6 notN6 = NAND(N6, N6) · 9/10/8 N8 = NAND(notblank, pending) · 12/13/11 notN8 = NAND(N8, N8) | — | timenand25V |
| timenand3 | 1/2/3 N10 = NAND(RUN, notN8) · 4/5/6 notdue = NAND(due, due) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand35V |
| timetime1 | 13/1/2/3/14/15 first on HIT rise at B, A low, /CLR RUN, inverse notfirst, /Q open · 5/9/10/11/6/7 blank on HIT rise at B, A low, /CLR RUN, inverse notblank, Q open | — | timetime15V |
| timetime2 | 13/1/2/3/14/15 second on notN4 rise at B, A low, /CLR RUN, inverse notsecond | 5/9/10/11/6/7 A, B, clear low. Outputs and RC pins isolated | timetime25V |
| timeff1 | 1/2/3/4/5/6 pending samples 5V on notblank rise. /CLR notN6, /PRE high, complement notpending, /Q open | 13/12/11/10/9/8 D and clock grounded, preset and clear high, outputs open | timeff15V |
| pathota1 | 1/2/3/4/5/7/8 position bias from position bias chain, diode open, + CREF, − GND, I to position source, buffer in GND out open | 16/15/14/13/12/10/9 Inputs at ground, bias, diode, buffers and output open | pathota1VCC, pathota1VEE |
| pathmux1 | 3/1/2 position source through switch high on notdue to position node · 14/16/15 position source through switch high on due to GND · 11/9/10 position node through switch high on N10 to position clear · 6/8/7 edgeImpulse switch feed through switch high on first to edgeImpulse node | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 bodyImpulse switch feed through switch high on second to bodyImpulse node | 14/16/15 S, SEL and D grounded · 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux2VCC, pathmux2VEE |
| pathcmp1 | 1/2/3 due open collector, + position and − limit | 7/6/5 plus ground, minus +REF, output isolated | pathcmp1VCC |
| pathquad1 | 2/3/4 edgetrim current input, VC life, current into edgeneg · 7/6/5 bodytrim current input, VC life, current into bodyneg · 10/11/12 woodGain current input, VC attenWood, current into bodyMixsum · 15/14/13 lowGain current input, VC depth, current into bodyMixsum | — | pathquad1VCC, pathquad1VEE |
| pathamp1 | 1/2/3 edgeY from + edgesense and − edgeY unity feedback · 7/6/5 edgeK from + GND and − edgeK virtual ground · 8/9/10 bodyY from + bodysense and − bodyY unity feedback · 14/13/12 bodyK from + GND and − bodyK virtual ground | — | pathamp1VCC, pathamp1VEE |

## Open fields beyond assembly

| Candidate | Field | Consequence | Next test |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| BAT54S,215 | suffix | Packing variant only in listing | Check 12NC against manufacturer |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| CGA5L2C0G1H104J160AA | warm insulation | Unqualified one-second hold | Verify ≥5 GΩ at operating voltage and hot soak, including surface leakage |
| HX PZ2.54-1x3P TP-YQ | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B |
| HYCW-PJ301CM-146B | model | Drawing lacks listing cross-reference | Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | key | Shifted or reversed cable | Confirm pin 1 and shroud with keyed cable |
| IDC2.54-01-05PZS | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| OPA4191IPWR | loop stability | 2.5 MHz typical bandwidth changes loop phase | Measure settling and peaking at maximum pole frequency and cable capacitance |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
