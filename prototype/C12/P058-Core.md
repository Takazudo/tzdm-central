# P058-Core · Crest Relay

Hold PLAY high and patch A and B to two oscillators. Increase OVER while watching PASS.

**Physical hold · tests NOT RUN.** One instrument with either panel. [Electrical assumptions](engineering.md#p058) · [Proposed parts](P058-Core-bom.md) · [Expanded CSV](P058-Core.csv)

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
  path -->|"high and low A/B, extra windows and OVER cutoff · 0/5 V thresholds"| time
  time -->|"RUN, STOP, direction and motion grants · logic enable"| path
  hands -->|"RESET, PLAY, GND · 0/5 V"| time
  path -->|"A, B, GND · slow CV"| send
  time -->|"PASS, GND · logic pulse or level"| send
  hands -->|"RATEA, RATEB, GND, OVER, ROUND · buffered setting"| path
```

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Furnish protected rails, local logic and references | Shrouded header, diodes, PTCs, reservoirs, 5 V regulator and buffered reference pair | 28 |
| hands | Condition RESET, PLAY, RATEA, RATEB, OVER, ROUND | Wiper followers, red current meters, gate threshold and contact filters where fitted | 36 |
| path | Pass motion at the crest of A and trough of B | Two independent OTA triangles with current diversion and parallel 10 ms smoothing paths | 177 |
| time | Qualify RUN, STOP, direction and motion grants | Power-on RC and Schmitt logic, direction and owner latches, two edge timers | 36 |
| send | Drive A, B, PASS | Tip feedback for DC, local feedback for pulses and levels | 15 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | 5V, CREF, +REF |
| mate6 | mate6.plug ↔ mate6.socket | -REF, NC, NC |
| mate12 | mate12.plug ↔ mate12.socket | RESET, PLAY, GND |
| mate15 | mate15.plug ↔ mate15.socket | A, B, GND |
| mate18 | mate18.plug ↔ mate18.socket | PASS, GND, NC |
| mate20 | mate20.plug ↔ mate20.socket | RATEA, RATEB, GND |
| mate23 | mate23.plug ↔ mate23.socket | OVER, ROUND, GND |

## Playing states

Each pair of endpoint detectors sets a direction latch. The opposite endpoint clears the edge register. Only an owner crossing while playing can start a pulse. That pulse sets the next owner immediately. Start with A ascending. B starts down at the crest. A subsequently leaves its crest going down.

| Condition | Response |
| --- | --- |
| Timing | RUN and PLAY allow motion. A renewed high A or low B clocks acceptance. Nominal PASS is 7 ms, with outgoing overlap allowed only above the OVER cutoff. Settle at minimum for 2 ms to disable both extensions. |
| Startup | Ramp both rails together. Hold controls steady through the 100 ms RC start. Allow one second before the first event. |
| Reset | Hold RESET ≥20 ms to seed A low and B high, clear acceptance and choose the leader. |
| Simultaneous | Reset wins. Pause freezes raw charge. A committed PASS and its overlap clock finish even during pause. Start with A ascending. B starts down at the crest. A subsequently leaves its crest going down. |
| Clipping | Short flight times can collide with PASS. Reduce rates, reset and check edge separation after changing OVER. |
| Inactive | The parked raw output holds while its filtered copy settles. PASS rests low. |
| Failure | A parked comparator may issue a second handoff before a fresh excursion. Discard output on rail loss. |
| Recovery | Remove external drive or short. Reapply reset where present, otherwise discharge rails and restart. Repeat the rejection test. |
| Impedance | Wipers and contact filters stay on front. Guard memory and virtual grounds locally on engine. Cross buffered signals and gate levels only. |
| Depth with cable | Two boards, 10 mm shoulder and 12 mm posts. Estimate 53 mm including plug and bend by analogy. Reserve another 5 mm pending mated cable tests. |

## Panel interface

The printed legend is the ID without its role prefix. Toggle order is open then grounded. Swap track ends for inverted faders and retain B positive, E negative, L isolated.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iRESET | RESET | input | patch | Seed both endpoints and ownership | 0/5 V, low ≤0.8 high ≥2.2 | 0 V | 100 kΩ shunt and 100 kΩ sense | — | iRESET.panel |
| iPLAY | PLAY | input | patch | High permits travel | 0/5 V, low ≤0.8 high ≥2.2 | 0 V | 100 kΩ shunt and 100 kΩ sense | — | iPLAY.panel |
| oA | A | output | patch | First parked wave | 0…5 V nominal | Output, TN open | ≥100 kΩ, ≤10 nF | — | oA.panel |
| oB | B | output | patch | Second parked wave | 0…5 V nominal | Output, TN open | ≥100 kΩ, ≤10 nF | — | oB.panel |
| oPASS | PASS | output | patch | Pulse at each ownership transfer | 0/5 V nominal | Output, TN open | ≥100 kΩ, ≤1 nF | — | oPASS.panel |
| sRATEA | RATEA | unipolar fader | live | Speed of A | 0…5 V, continuous | As set, up increases | Wiper into high impedance buffer | Red meter follows local travel, dark to 2.3 mA. L isolated | partsRATEA |
| sRATEB | RATEB | unipolar fader | live | Speed of B | 0…5 V, continuous | As set, up increases | Wiper into high impedance buffer | Red meter follows local travel, dark to 2.3 mA. L isolated | partsRATEB |
| sOVER | OVER | unipolar fader | live | Extend motion of the outgoing wave | 0…5 V, continuous | As set, up increases | Wiper into high impedance buffer | Red meter follows local travel, dark to 2.3 mA. L isolated | partsOVER |
| kROUND | ROUND | continuous | secondary | Blend toward low-pass corners | 0…5 V, continuous | As set, clockwise increases | Wiper into high impedance buffer | — | partkROUND |

## Separate finishing items

| Item | Count | Associated keys |
| --- | --- | --- |
| Jtung LS10125ZW D shaft knobs, verify insert and pointer | 1 | kROUND |
| Black jack nuts | 2 | iRESET, iPLAY |
| Red jack nuts | 3 | oA, oB, oPASS |
| Silver 6 × 9 × 0.5 mm washers | 5 | iRESET, iPLAY, oA, oB, oPASS |
| Grounded 3U panel, selected alternative only | 1 | Whole instrument |
| 12 mm M3 loose stack posts | 4 | Whole instrument |
| M3 stack fasteners | 8 | Whole instrument |
| Rack fasteners, two diagonal | 2 | Whole instrument |
| Keyed rack power ribbon | 1 | Whole instrument |

## Calculated limits

[Review calculations and rejection limits](review.md#p058)

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Half-scale overlap | −10 ln(1−1.25/5) | 2.876821 ms | OVER at 2.5 V and discharged timer |
| Lamp ceiling | 3 × 2.31 | 6.93 mA | 5.01 V across 2.178 kΩ, rounded up |
| Reference load | 0.63s + 0.064k + 1.26b + 0.2 | 2.154 mA | −20% track screen, inverter and two local followers. Trim tracks load hi and lo |
| Dual rail allowance | 3 × 6 + 6 × 1 + 1 × 5 + 2 × 6 + 3 × 0.05 | 41.15 mA | Per package, in order. OPA4197IPWR, OPA4196ID, LM13700MX/NOPB, AD633ARZ-R7, TMUX6112PWR |
| Regulator input | 7 + 3 + 1.13 × 2 + 0.54 × 7 | 16.04 mA | Quiescent, logic plus threshold divider, 4.7 kΩ gates, 10 kΩ collector pulls and contacts |
| Regulator heat | 6.3 × (input − 7) + 11.3 × 7 | 136.052 mW | Ignoring filter drop for heat estimate |
| Positive rail | dual + regulator + lamps + reference + 1.2 + comparator packages + 10 | 82.474 mA | 1 mA per comparator pair, reference idle and 10 mA signal reserve including trims, bias, loads |
| Negative rail | dual + 12 | 53.15 mA | Signal reserve and inverted reference. Fault currents separate |

## Rejection test

A parked comparator may issue a second handoff before a fresh excursion.

Run 100 PASS edges with unequal rates. Pause during overlap and resume. With the timers discharged, take OVER from full to minimum before the next handoff.

Pass if the following holds. At zero overlap only the new owner moves. Each recurring A crest has an intervening A trough. No extra pulse during pause.

## Package audit

292 proposed instances across 261 groups. Assembly remains unconfirmed for every group. Open manufacturer or suffix evidence covers 1206L016WR, BAT54S,215, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, TC33X-2-203E. See CSV for the consequence and next check per line.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iRESET plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 hands/iPLAY plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| pool.front.amp.1 | 1/2/3 send/oA plus CV, split feedback at tip and driver · 7/6/5 send/oB plus CV, split feedback at tip and driver · 8/9/10 send/oPASS plus audio, unity feedback before limit | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| handsamp1 | 1/2/3 RATEA B from + RATEA wiper and − RATEA E · 7/6/5 RATEA from + RATEA wiper and − RATEA unity feedback · 8/9/10 RATEB B from + RATEB wiper and − RATEB E · 14/13/12 RATEB from + RATEB wiper and − RATEB unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3 OVER B from + OVER wiper and − OVER E · 7/6/5 OVER from + OVER wiper and − OVER unity feedback · 8/9/10 ROUND from + ROUND wiper and − ROUND unity feedback | 14/13/12 Ground plus, feedback minus, output isolated | handsamp2VCC, handsamp2VEE |
| pathamp1 | 1/2/3 hi from + +REF and − hi unity feedback · 7/6/5 lo from + −REF and − lo unity feedback · 8/9/10 bottom from + bottom tap and − bottom unity feedback · 14/13/12 top from + top tap and − top unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 width from + width tap and − width unity feedback · 7/6/5 rawA from + GND and − rawA VG · 8/9/10 Atime from + elapsedA and − Atime unity feedback · 14/13/12 Adrive from + Adrive tap and − Adrive unity feedback | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 AbiasVHalf from + AbiasVHalf tap and − AbiasVHalf unity feedback · 7/6/5 AbiasVMinus from + GND and − AbiasVMinus virtual ground · 8/9/10 AbiasV from + GND and − AbiasV virtual ground · 14/13/12 Aslow from + Aslow tap and − Aslow unity feedback | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 rawB from + GND and − rawB VG · 7/6/5 Btime from + elapsedB and − Btime unity feedback · 8/9/10 Bdrive from + Bdrive tap and − Bdrive unity feedback · 14/13/12 BbiasVHalf from + BbiasVHalf tap and − BbiasVHalf unity feedback | — | pathamp4VCC, pathamp4VEE |
| pathamp5 | 1/2/3 BbiasVMinus from + GND and − BbiasVMinus virtual ground · 7/6/5 BbiasV from + GND and − BbiasV virtual ground · 8/9/10 Bslow from + Bslow tap and − Bslow unity feedback | 14/13/12 Ground plus, feedback minus, output isolated | pathamp5VCC, pathamp5VEE |
| timenand1 | 1/2/3 notRESET = NAND(RESET, RESET) · 4/5/6 STOP = NAND(POR, notRESET) · 9/10/8 RUN = NAND(STOP, STOP) · 12/13/11 N5 = NAND(PLAY, RUN) | — | timenand15V |
| timenand2 | 1/2/3 notN5 = NAND(N5, N5) · 4/5/6 N7 = NAND(notfromB, RUN) · 9/10/8 ownsB = NAND(notfromA, notownsB) · 12/13/11 notN7 = NAND(N7, N7) | — | timenand25V |
| timenand3 | 1/2/3 notownsB = NAND(notN7, ownsB) · 4/5/6 N11 = NAND(rawAHigh, RUN) · 9/10/8 N13 = NAND(rawALow, RUN) · 12/13/11 N15 = NAND(N13, RUN) | — | timenand35V |
| timenand4 | 1/2/3 rawADown = NAND(N11, notrawADown) · 4/5/6 notN15 = NAND(N15, N15) · 9/10/8 notrawADown = NAND(notN15, rawADown) · 12/13/11 N19 = NAND(rawAHigh, rawAHigh) | — | timenand45V |
| timenand5 | 1/2/3 Aarrival = NAND(N19, N19) · 4/5/6 N21 = NAND(notownsB, notN5) · 9/10/8 notN21 = NAND(N21, N21) · 12/13/11 notrawALow = NAND(rawALow, rawALow) | — | timenand55V |
| timenand6 | 1/2/3 N24 = NAND(RUN, notrawALow) · 4/5/6 notN24 = NAND(N24, N24) · 9/10/8 N26 = NAND(fromA, Aextra) · 12/13/11 notN26 = NAND(N26, N26) | — | timenand65V |
| timenand7 | 1/2/3 N28 = NAND(overOpen, notN26) · 4/5/6 N30 = NAND(ownsB, N28) · 9/10/8 N31 = NAND(notN5, N30) · 12/13/11 notN31 = NAND(N31, N31) | — | timenand75V |
| timenand8 | 1/2/3 N33 = NAND(rawBHigh, RUN) · 4/5/6 N35 = NAND(N33, RUN) · 9/10/8 N36 = NAND(rawBLow, RUN) · 12/13/11 notN35 = NAND(N35, N35) | — | timenand85V |
| timenand9 | 1/2/3 rawBDown = NAND(notN35, notrawBDown) · 4/5/6 notrawBDown = NAND(N36, rawBDown) · 9/10/8 N41 = NAND(rawBLow, rawBLow) · 12/13/11 Barrival = NAND(N41, N41) | — | timenand95V |
| timenand10 | 1/2/3 N43 = NAND(ownsB, notN5) · 4/5/6 notN43 = NAND(N43, N43) · 9/10/8 notrawBHigh = NAND(rawBHigh, rawBHigh) · 12/13/11 N46 = NAND(RUN, notrawBHigh) | — | timenand105V |
| timenand11 | 1/2/3 notN46 = NAND(N46, N46) · 4/5/6 N48 = NAND(fromB, Bextra) · 9/10/8 notN48 = NAND(N48, N48) · 12/13/11 N50 = NAND(overOpen, notN48) | — | timenand115V |
| timenand12 | 1/2/3 N52 = NAND(notownsB, N50) · 4/5/6 N53 = NAND(notN5, N52) · 9/10/8 notN53 = NAND(N53, N53) · 12/13/11 PASS = NAND(notfromA, notfromB) | — | timenand125V |
| pathcmp1 | 1/2/3 overOpen open collector, + overOpenP and − overOpenM · 7/6/5 rawAHigh open collector, + rawAHighP and − rawAHighM | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 rawALow open collector, + rawALowP and − rawALowM · 7/6/5 Aextra open collector, + AextraP and − AextraM | — | pathcmp2VCC |
| pathcmp3 | 1/2/3 rawBHigh open collector, + rawBHighP and − rawBHighM · 7/6/5 rawBLow open collector, + rawBLowP and − rawBLowM | — | pathcmp3VCC |
| pathcmp4 | 1/2/3 Bextra open collector, + BextraP and − BextraM | 7/6/5 plus ground, minus +REF, output isolated | pathcmp4VCC |
| pathmux1 | 3/1/2 rawAclear switch through switch high on STOP to rawA VG · 14/16/15 Adrive low branch through switch high on notrawADown to Adrive tap · 11/9/10 Adrive high branch through switch high on rawADown to Adrive tap · 6/8/7 A current through switch high on notN31 to rawA VG | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 A current through switch high on N31 to GND · 14/16/15 rawBclear switch through switch high on STOP to rawB VG · 11/9/10 rawBseed switch through switch high on STOP to rawB VG · 6/8/7 Bdrive low branch through switch high on notrawBDown to Bdrive tap | — | pathmux2VCC, pathmux2VEE |
| pathmux3 | 3/1/2 Bdrive high branch through switch high on rawBDown to Bdrive tap · 14/16/15 B current through switch high on notN53 to rawB VG · 11/9/10 B current through switch high on N53 to GND | 6/8/7 S, SEL and D grounded | pathmux3VCC, pathmux3VEE |
| timeff1 | 1/2/3/4/5/6 arrivedA samples notN21 on Aarrival rise. /CLR notN24, /PRE high, complement notarrivedA · 13/12/11/10/9/8 arrivedB samples notN43 on Barrival rise. /CLR notN46, /PRE high, complement notarrivedB | — | timeff15V |
| timetime1 | 13/1/2/3/14/15 fromA on arrivedA rise at B, A low, /CLR RUN, inverse notfromA · 5/9/10/11/6/7 fromB on arrivedB rise at B, A low, /CLR RUN, inverse notfromB | — | timetime15V |
| pathota1 | 1/2/3/4/5/7/8 A IABC, diode open, A plus and minus, A current, buffer in ground and out open · 16/15/14/13/12/10/9 B IABC, diode open, B plus and minus, B current, buffer in ground and out open | — | pathota1VCC, pathota1VEE |
| pathmul1 | product A = (Aslow − rawA) × (ROUND − GND) / 10 V + rawA | — | pathmul1VCC, pathmul1VEE |
| pathmul2 | product B = (Bslow − rawB) × (ROUND − GND) / 10 V + rawB | — | pathmul2VCC, pathmul2VEE |
