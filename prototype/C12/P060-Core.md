# P060-Core · Reversible Contour

Ease DRIVE through the stationary band, park at a shoulder, then undo the move.

**Physical hold · tests NOT RUN.** One instrument with either panel. [Electrical assumptions](engineering.md#p060) · [Proposed parts](P060-Core-bom.md) · [Expanded CSV](P060-Core.csv)

## Signal flow

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  path["engine · path · mixed"]
  time["engine · time · logic"]
  send["front · send · analog"]
  rack -->|"VCC, VEE, GND, 5V, CREF, +REF, -REF · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC VEE GND 5V +REF -REF · supply"| path
  rack -->|"5V GND · supply"| time
  path -->|"drive signs, speed, midpoint and end windows · 0/5 V thresholds"| time
  time -->|"RUN, STOP and travel permit · logic enable"| path
  hands -->|"BRAKE, DRIVE, GND, SPEED, PEAK, KNEE · buffered setting"| path
  hands -->|"MOVE, GND · DC voltage"| path
  hands -->|"HOME, GND · 0/5 V"| time
  path -->|"SHAPE, POS, GND · slow CV"| send
  time -->|"END, GND · logic pulse or level"| send
```

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Furnish protected rails, local logic and references | Shrouded header, diodes, PTCs, reservoirs, 5 V regulator and buffered reference pair | 28 |
| hands | Condition BRAKE, DRIVE, SPEED, PEAK, KNEE, MOVE, HOME | Wiper followers, red current meters, gate threshold and contact filters where fitted | 40 |
| path | Integrate only permitted signed travel and interpolate two straight segments | Window comparators, isolated charge store, complement selector and two products | 153 |
| time | Qualify RUN, STOP and travel permit | Power-on RC and Schmitt logic and endpoint interlocks | 14 |
| send | Drive SHAPE, POS, END | Tip feedback for DC, local feedback for pulses and levels | 12 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | 5V, CREF, +REF |
| mate6 | mate6.plug ↔ mate6.socket | -REF, NC, NC |
| mate12 | mate12.plug ↔ mate12.socket | BRAKE, DRIVE, GND |
| mate15 | mate15.plug ↔ mate15.socket | SPEED, PEAK, GND |
| mate18 | mate18.plug ↔ mate18.socket | KNEE, GND, NC |
| mate20 | mate20.plug ↔ mate20.socket | MOVE, GND, NC |
| mate22 | mate22.plug ↔ mate22.socket | HOME, GND, NC |
| mate24 | mate24.plug ↔ mate24.socket | SHAPE, POS, GND |
| mate27 | mate27.plug ↔ mate27.socket | END, GND, NC |

## Playing states

Select the smaller of position and remaining distance to form a triangular weight. Twice that weight addresses the shoulder. The remaining linear term sets the endpoint. Both directions use the same KNEE. No new state is selected by the pause.

| Condition | Response |
| --- | --- |
| Timing | Continuous response outside the window. Allow 2 ms after a step. Hold HOME ≥10 ms for discharge. |
| Startup | Ramp both rails together. Hold controls steady through the 100 ms RC start. Allow one second before the first event. |
| Reset | HOME stops integration and returns POS to zero. END then indicates the lower stop. |
| Simultaneous | HOME wins over MOVE. DRIVE and MOVE average before the symmetric deadband. Each limit blocks only outward travel. Both directions use the same KNEE. No new state is selected by the pause. |
| Clipping | The endpoint window stops normal outward travel. A forced overshoot needs inward drive or HOME. |
| Inactive | Zero demand or settled minimum SPEED isolates the charge outside HOME. Check both after downward sweeps. Changing PEAK or KNEE still edits the voltage at the parked point. |
| Failure | Small current errors accumulate between equal drive pulses. Discard output on rail loss. |
| Recovery | Remove external drive or short. Reapply reset where present, otherwise discharge rails and restart. Repeat the rejection test. |
| Impedance | Wipers and contact filters stay on front. Guard memory and virtual grounds locally on engine. Cross buffered signals and gate levels only. |
| Depth with cable | Two boards, 10 mm shoulder and 12 mm posts. Estimate 53 mm including plug and bend by analogy. Reserve another 5 mm pending mated cable tests. |

## Panel interface

The printed legend is the ID without its role prefix. Toggle order is open then grounded. Swap track ends for inverted faders and retain B positive, E negative, L isolated.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kBRAKE | BRAKE | continuous | live | Widen the stationary band | 0…5 V, continuous | As set, clockwise increases | Wiper into high impedance buffer | — | partkBRAKE |
| bDRIVE | DRIVE | centre click | live | Add signed manual motion | ±5 V, click at zero | As set, clockwise increases | Wiper into high impedance buffer | — | partbDRIVE |
| sSPEED | SPEED | unipolar fader | live | Multiply travel rate | 0…5 V, continuous | As set, up increases | Wiper into high impedance buffer | Red meter follows local travel, dark to 2.3 mA. L isolated | partsSPEED |
| sPEAK | PEAK | unipolar fader | live | Set the far endpoint level | 0…5 V, continuous | As set, up increases | Wiper into high impedance buffer | Red meter follows local travel, dark to 2.3 mA. L isolated | partsPEAK |
| sKNEE | KNEE | unipolar fader | live | Raise the centre shoulder | 0…5 V, continuous | As set, up increases | Wiper into high impedance buffer | Red meter follows local travel, dark to 2.3 mA. L isolated | partsKNEE |
| iMOVE | MOVE | input | patch | Add signed external motion | ±5 V | 0 V | 1 MΩ | — | iMOVE.panel |
| iHOME | HOME | input | patch | Hold at the origin | 0/5 V, low ≤0.8 high ≥2.2 | 0 V | 100 kΩ shunt and 100 kΩ sense | — | iHOME.panel |
| oSHAPE | SHAPE | output | patch | Bent contour | 0…5 V nominal | Output, TN open | ≥100 kΩ, ≤10 nF | — | oSHAPE.panel |
| oPOS | POS | output | patch | Linear travel | 0…5 V nominal | Output, TN open | ≥100 kΩ, ≤10 nF | — | oPOS.panel |
| oEND | END | output | patch | High at either limit | 0/5 V nominal | Output, TN open | ≥100 kΩ, ≤1 nF | — | oEND.panel |

## Separate finishing items

| Item | Count | Associated keys |
| --- | --- | --- |
| Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 | kBRAKE, bDRIVE |
| Black jack nuts | 2 | iMOVE, iHOME |
| Red jack nuts | 3 | oSHAPE, oPOS, oEND |
| Silver 6 × 9 × 0.5 mm washers | 5 | iMOVE, iHOME, oSHAPE, oPOS, oEND |
| Grounded 3U panel, selected alternative only | 1 | Whole instrument |
| 12 mm M3 loose stack posts | 4 | Whole instrument |
| M3 stack fasteners | 8 | Whole instrument |
| Rack fasteners, two diagonal | 2 | Whole instrument |
| Keyed rack power ribbon | 1 | Whole instrument |

## Calculated limits

[Review calculations and rejection limits](review.md#p060)

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Outbound distance | (2/2) × 5/10 × 0.2/0.2 | 0.5 V | DRIVE centred and MOVE +2 V |
| Lamp ceiling | 3 × 2.31 | 6.93 mA | 5.01 V across 2.178 kΩ, rounded up |
| Reference load | 0.63s + 0.064k + 1.26b + 0.2 | 3.414 mA | −20% track screen, inverter and two local followers. Trim tracks load hi and lo |
| Dual rail allowance | 3 × 6 + 7 × 1 + 3 × 6 + 1 × 0.05 | 43.05 mA | Per package, in order. OPA4197IPWR, OPA4196ID, AD633ARZ-R7, TMUX6112PWR |
| Regulator input | 7 + 3 + 1.13 × 1 + 0.54 × 6 | 14.37 mA | Quiescent, logic plus threshold divider, 4.7 kΩ gates, 10 kΩ collector pulls and contacts |
| Regulator heat | 6.3 × (input − 7) + 11.3 × 7 | 125.531 mW | Ignoring filter drop for heat estimate |
| Positive rail | dual + regulator + lamps + reference + 1.2 + comparator packages + 10 | 82.964 mA | 1 mA per comparator pair, reference idle and 10 mA signal reserve including trims, bias, loads |
| Negative rail | dual + 12 | 55.05 mA | Signal reserve and inverted reference. Fault currents separate |

## Rejection test

Small current errors accumulate between equal drive pulses.

Home, move to mid travel, then apply +2 V and −2 V MOVE for 200 ms each around a one-second pause. SPEED full, BRAKE low. Repeat with steady +2 V MOVE and lower SPEED to zero.

Pass if the following holds. At room temperature POS returns within 40 mV, drift under 20 mV during pause, SHAPE retrace within 60 mV.

## Package audit

247 proposed instances across 217 groups. Assembly remains unconfirmed for every group. Open manufacturer or suffix evidence covers 1206L016WR, BAT54S,215, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85. See CSV for the consequence and next check per line.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/iMOVE sense follower, local feedback · 7/6/5 send/oSHAPE plus CV, split feedback at tip and driver · 8/9/10 send/oPOS plus CV, split feedback at tip and driver · 14/13/12 send/oEND plus audio, unity feedback before limit | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iHOME plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| handsamp1 | 1/2/3 BRAKE from + BRAKE wiper and − BRAKE unity feedback · 7/6/5 DRIVE from + DRIVE wiper and − DRIVE unity feedback · 8/9/10 SPEED B from + SPEED wiper and − SPEED E · 14/13/12 SPEED from + SPEED wiper and − SPEED unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3 PEAK B from + PEAK wiper and − PEAK E · 7/6/5 PEAK from + PEAK wiper and − PEAK unity feedback · 8/9/10 KNEE B from + KNEE wiper and − KNEE E · 14/13/12 KNEE from + KNEE wiper and − KNEE unity feedback | — | handsamp2VCC, handsamp2VEE |
| pathamp1 | 1/2/3 hi from + +REF and − hi unity feedback · 7/6/5 lo from + −REF and − lo unity feedback · 8/9/10 bottom from + bottom tap and − bottom unity feedback · 14/13/12 top from + top tap and − top unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 hand from + hand tap and − hand unity feedback · 7/6/5 jack from + jack tap and − jack unity feedback · 8/9/10 demandMinus from + GND and − demandMinus virtual ground · 14/13/12 demand from + GND and − demand virtual ground | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 bandMinus from + GND and − bandMinus virtual ground · 7/6/5 band from + GND and − band virtual ground · 8/9/10 negative from + GND and − negative virtual ground · 14/13/12 POS from + GND and − POS VG | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 centre from + centre tap and − centre unity feedback · 7/6/5 remaining from + GND and − remaining virtual ground · 8/9/10 tent from + tent tap and − tent unity feedback · 14/13/12 tent4 from + tent and − tent4 feedback divider | — | pathamp4VCC, pathamp4VEE |
| pathamp5 | 1/2/3 negativeTent from + GND and − negativeTent virtual ground · 7/6/5 rightSpanMinus from + GND and − rightSpanMinus virtual ground · 8/9/10 rightSpan from + GND and − rightSpan virtual ground · 14/13/12 sum from + GND and − sum virtual ground | — | pathamp5VCC, pathamp5VEE |
| pathamp6 | 1/2/3 positiveSum from + GND and − positiveSum virtual ground · 7/6/5 SHAPE from + positiveSum and − SHAPE feedback divider | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp6VCC, pathamp6VEE |
| timenand1 | 1/2/3 notHOME = NAND(HOME, HOME) · 4/5/6 STOP = NAND(POR, notHOME) · 9/10/8 RUN = NAND(STOP, STOP) · 12/13/11 notendHi = NAND(endHi, endHi) | — | timenand15V |
| timenand2 | 1/2/3 notendLo = NAND(endLo, endLo) · 4/5/6 END = NAND(notendHi, notendLo) · 9/10/8 N8 = NAND(positive, notendHi) · 12/13/11 N10 = NAND(negativeGo, notendLo) | — | timenand25V |
| timenand3 | 1/2/3 N12 = NAND(N8, N10) · 4/5/6 notpositive = NAND(positive, positive) · 9/10/8 notnegativeGo = NAND(negativeGo, negativeGo) · 12/13/11 N15 = NAND(notpositive, notnegativeGo) | — | timenand35V |
| timenand4 | 1/2/3 N16 = NAND(N12, N15) · 4/5/6 notN16 = NAND(N16, N16) · 9/10/8 N18 = NAND(RUN, speedOpen) · 12/13/11 notN18 = NAND(N18, N18) | — | timenand45V |
| timenand5 | 1/2/3 N20 = NAND(notN16, notN18) · 4/5/6 notN20 = NAND(N20, N20) · 9/10/8 notright = NAND(right, right) | 12/13/11 Both inputs grounded, Y open | timenand55V |
| pathcmp1 | 1/2/3 positive open collector, + positiveP and − positiveM · 7/6/5 negativeGo open collector, + negativeGoP and − negativeGoM | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 speedOpen open collector, + speedOpenP and − speedOpenM · 7/6/5 endHi open collector, + endHiP and − endHiM | — | pathcmp2VCC |
| pathcmp3 | 1/2/3 endLo open collector, + endLoP and − endLoM · 7/6/5 right open collector, + midSense and − centre | — | pathcmp3VCC |
| pathmux1 | 3/1/2 POSclear switch through switch high on STOP to POS VG · 14/16/15 advance switch through switch high on notN20 to POS VG · 11/9/10 tent low branch through switch high on notright to tent tap · 6/8/7 tent high branch through switch high on right to tent tap | — | pathmux1VCC, pathmux1VEE |
| pathmul1 | product slope = (SPEED − GND) × (GND − demand) / 10 V + GND | — | pathmul1VCC, pathmul1VEE |
| pathmul2 | product shoulder = (tent4 − GND) × (KNEE − GND) / 10 V + GND | — | pathmul2VCC, pathmul2VEE |
| pathmul3 | product endPart = (rightSpan − GND) × (PEAK − GND) / 10 V + GND | — | pathmul3VCC, pathmul3VEE |
