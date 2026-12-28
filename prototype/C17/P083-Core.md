# P083-Core · Parallel Returns

Loop both sends straight back and reverse the first wet strip.

**Physical hold · tests NOT RUN.** One instrument with either panel. [Electrical assumptions](engineering.md#p083) · [Proposed parts](P083-Core-bom.md) · [Expanded CSV](P083-Core.csv)

## Signal flow

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  path["engine · path · analog"]
  send["front · send · analog"]
  time["engine · time · logic"]
  rack -->|"VCC, VEE, GND, +REF, 5V · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC VEE GND +REF -REF · supply"| path
  rack -->|"5V GND · supply"| time
  time -->|"polarity, fade and send enables · 0/5 V logic"| path
  hands -->|"ALEV, BLEV · send level"| send
  hands -->|"IN, RETA, GND, RETB · audio or CV"| path
  path -->|"SUM, GND · audio"| send
  hands -->|"DRY, FXA, GND, FXB, SEND · buffered track"| path
  path -->|"drive, GND · track drive"| hands
  hands -->|"INVARC, INVBRC, GND · filtered contact"| time
```

### Inside the transfer

* IN → SEND cell → ALEV → SEND1
* IN → SEND cell → BLEV → SEND2
* RETA,B → positive / negative switches ← delayed INVA,B → FXA,B cells
* IN → DRY cell → fixed gain sum ← FXA and FXB → SUM

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Protect ±12 V, establish reference and local services | Shrouded entry and filtered reference with inverter, local 5 V regulator with fixed 4.7 kΩ ∥ 51 kΩ load | 26 |
| hands | Read IN, RETA, RETB, DRY, FXA, FXB, SEND, ALEV, BLEV, INVA, INVB | Local followers, LED feedback and contact filters where fitted | 52 |
| path | Balance dry and two independently reversible returns | Shared drive cell, two buffered trims, guarded polarity switches, wet VC ramps and fixed reserve summer | 83 |
| send | Drive SEND1, SEND2, SUM | Feedback upstream of 1.5 kΩ | 10 |
| time | Resolve INVA, INVB | 5 V NAND gates | 35 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, 5V, NC |
| mate11 | mate11.plug ↔ mate11.socket | IN, RETA, GND |
| mate14 | mate14.plug ↔ mate14.socket | RETB, GND, NC |
| mate16 | mate16.plug ↔ mate16.socket | SUM, GND, NC |
| mate18 | mate18.plug ↔ mate18.socket | DRY, FXA, GND |
| mate21 | mate21.plug ↔ mate21.socket | FXB, SEND, GND |
| mate24 | mate24.plug ↔ mate24.socket | drive, GND, NC |
| mate26 | mate26.plug ↔ mate26.socket | INVARC, INVBRC, GND |

## Playing states

Each wet level closes before its delayed sign changes and returns after a second guard. The dry path remains outside these switches. Both loops start from IN after common SEND. Their return polarities do not affect either send.

| Condition | Response |
| --- | --- |
| Timing | Allow 80 ms per throw. Hold the polarity through both 10 ms delay stages. |
| Startup | Apply both rails. Begin with attenuation high and disregard the first two seconds. |
| Reset | After cold start the switch requests propagate before evaluating polarity. No latched mute. |
| Simultaneous | Both sign changes fade independently. Neither changes send A or dry level. Both loops start from IN after common SEND. Their return polarities do not affect either send. |
| Inactive | No internal loopback. Open returns are grounded. Empty IN still admits externally driven returns. |
| Clipping | Reduce external gain first when a processor clips. Delay or acoustic feedback can defeat cancellation. |
| Failure | A contact transition or loop latency can spoil the null. Treat rail loss, excessive heating and sustained short as invalid output. |
| Recovery | Remove the patch fault, turn down the mix, allow reservoirs to discharge and the PTC to cool before restarting. |
| Impedance | Keep unbuffered wipers on front, summing and timing nodes on engine except the local wiper glide. Cross buffered signals, supply returns and named switch filters only. |
| Depth with cable | Front and engine. 10 mm jack shoulder, 12 mm posts, about 43.3 mm plugged or 53 mm with bend. Allow 5 mm uncertainty pending connector, cable and panel tests. |

## Panel interface

On INVA and INVB, NOR (+) keeps the corresponding return polarity. INV (−) reverses it. The proposed order is open first (throw 3), then grounded (throw 1). Verify lever direction before accepting either panel.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iIN | IN | input | patch | Dry source and loop drive | ±5 V peak | 0 V | 1 MΩ shunt | — | iIN.panel |
| iRETA | RETA | input | patch | First return | ±5 V peak | 0 V | 1 MΩ shunt | — | iRETA.panel |
| iRETB | RETB | input | patch | Second return | ±5 V peak | 0 V | 1 MΩ shunt | — | iRETB.panel |
| oSEND1 | SEND1 | output | patch | Feed processor A | ±5 V nominal, keep below ±9 V | Driven, TN isolated | 1.5 kΩ to ≥100 kΩ and ≤1 nF | — | oSEND1.panel |
| oSEND2 | SEND2 | output | patch | Feed processor B | ±5 V nominal, keep below ±9 V | Driven, TN isolated | 1.5 kΩ to ≥100 kΩ and ≤1 nF | — | oSEND2.panel |
| oSUM | SUM | output | patch | Fixed reserve mix | ±5 V nominal, keep below ±9 V | Driven, TN isolated | 1.5 kΩ to ≥100 kΩ and ≤1 nF | — | oSUM.panel |
| sDRY | DRY | unipolar fader | live | Direct contribution | 0…5 V | As set, up increases | High impedance wiper follower | Integral red LED tracks travel, 0…2.31 mA, independent of patch and arbitration | sDRY.panel |
| sFXA | FXA | unipolar fader | live | Bring back loop A | 0…5 V | As set, up increases | High impedance wiper follower | Integral red LED tracks travel, 0…2.31 mA, independent of patch and arbitration | sFXA.panel |
| sFXB | FXB | unipolar fader | live | Bring back loop B | 0…5 V | As set, up increases | High impedance wiper follower | Integral red LED tracks travel, 0…2.31 mA, independent of patch and arbitration | sFXB.panel |
| kSEND | SEND | continuous | secondary | Raise common drive | 0…5 V | As set, clockwise increases | High impedance wiper follower | — | kSEND.panel |
| kALEV | ALEV | continuous | secondary | Trim first send | 0…1 continuous | As set, clockwise increases | High impedance wiper follower | — | partkALEV |
| kBLEV | BLEV | continuous | secondary | Trim second send | 0…1 continuous | As set, clockwise increases | High impedance wiper follower | — | partkBLEV |
| tINVA | INVA | two-state toggle | live | Change first return polarity | Two positions | Maintained, open then grounded | 10 kΩ pull to local 5 V | NOR → INV | parttINVA |
| tINVB | INVB | two-state toggle | live | Change second return polarity | Two positions | Maintained, open then grounded | 10 kΩ pull to local 5 V | NOR → INV | parttINVB |

## Calculated limits

[Review calculations and rejection limits](engineering.md#p083)

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Two wet returns in phase | 2 × 2 × 20/51 | 1.56863 V | Unity gains and unloaded direct returns |
| Lamp drive | 3 × 2.31 | 6.93 mA | 5.01 V over 2.178 kΩ, rounded up per slider |
| Reference output | 0.63 per illuminated track + 0.064 per DC dial + 1 | 2.954 mA | Track tolerance −20%, 1 mA reserve for dividers, ladder and inverter, hold charging checked separately |
| Dual supplies | 4 × 6 + 6 × 3 + 1 × 8 + 2 × 0.05 | 50.1 mA | Each rail, idle allowance in order OPA4197IPWR / OPA4991IPWR / SSI2164S-TU / TMUX6112PWR |
| Minimum regulator load | 4.75 × (1/4.7 + 1/51) / 1.02 − 0.05 | 1.0321 mA | Parallel kΩ, ±2% envelope, 50 µA backfeed allowance, no credit for CMOS or pulls |
| Maximum regulator load | 1.25 + 2 + 0.54 × 2 + 1.14 × 0 + 0 | 4.33 mA | Fixed shunt, logic reserve, toggle and gate pulls, divider and four local 51 kΩ pulls if fitted |
| 5 V regulator input | 7 + maximum load | 11.33 mA | Includes bias allowance, excludes power-up |
| Minimum regulator supply | 11.3 − 0.102 × input current in mA | 10.1443 V | 100 Ω feed at +2%, upper supply ≤12 V. Require 7…20 V and 1…40 mA load for 4.75…5.25 V output |
| Regulator dissipation | 12 × 7 + 7.25 × maximum load | 115.3925 mW | At 12 V input and 4.75 V output, ignoring feed drop. Check actual junction temperature |
| Positive rail | dual + lamps + reference + 1.2 + regulator + 0.0 + 8 | 80.514 mA | Includes comparator supply and 8 mA combined signal reserve. Check hot PTC and inrush. |
| Negative rail | dual + 9 | 59.1 mA | 8 mA signal reserve and 1 mA for negative reference distribution |

## Rejection test

A contact transition or loop latency can spoil the null.

Use a 2 V peak 100 Hz sine, full SEND, trims and wet levels, minimum DRY. Flip INVA, then INVB.

Pass if the following holds. One reverse gives less than 0.12 V peak at SUM after settling. Both reversed recover the negative sum within 0.2 V.

## Package audit

206 proposed instances across 162 groups. Assembly remains unconfirmed for every group. Open manufacturer or suffix evidence covers 1206L016WR, 2MS1T1B1M2QES-5, BAV99,215, CC0603JRNPO9BN561, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, RC0603FR-07499RL. See CSV for the consequence and next check per line.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/iIN sense follower, local feedback · 7/6/5 hands/iRETA sense follower, local feedback · 8/9/10 hands/iRETB sense follower, local feedback · 14/13/12 send/oSEND1 plus audio, unity feedback before limit | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/oSEND2 plus audio, unity feedback before limit · 7/6/5 send/oSUM plus audio, unity feedback before limit · 8/9/10 hands/sDRY plus wiper, minus E, drive B · 14/13/12 hands/sFXA plus wiper, minus E, drive B | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | 1/2/3 hands/sFXB plus wiper, minus E, drive B · 7/6/5 hands/kSEND unity wiper buffer | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| handsamp1 | 1/2/3 DRY from + DRY wiper and − DRY unity feedback · 7/6/5 FXA from + FXA wiper and − FXA unity feedback · 8/9/10 FXB from + FXB wiper and − FXB unity feedback · 14/13/12 ALEV from + ALEV tap and − ALEV unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3 BLEV from + BLEV tap and − BLEV unity feedback | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsamp2VCC, handsamp2VEE |
| timenand1 | 1/2/3 INVA = NAND(INVARC, INVARC) · 4/5/6 INVB = NAND(INVBRC, INVBRC) · 9/10/8 notAflipRC = NAND(AflipRC, AflipRC) · 12/13/11 Aflip = NAND(notAflipRC, notAflipRC) | — | timenand15V |
| timenand2 | 1/2/3 notAendRC = NAND(AendRC, AendRC) · 4/5/6 Aend = NAND(notAendRC, notAendRC) · 9/10/8 N7 = NAND(INVA, Aend) · 12/13/11 notN7 = NAND(N7, N7) | — | timenand25V |
| timenand3 | 1/2/3 notINVA = NAND(INVA, INVA) · 4/5/6 notAend = NAND(Aend, Aend) · 9/10/8 N11 = NAND(notINVA, notAend) · 12/13/11 notN11 = NAND(N11, N11) | — | timenand35V |
| timenand4 | 1/2/3 N13 = NAND(N7, N11) · 4/5/6 notAselectedStableRC = NAND(AselectedStableRC, AselectedStableRC) · 9/10/8 AselectedStable = NAND(notAselectedStableRC, notAselectedStableRC) · 12/13/11 notAflip = NAND(Aflip, Aflip) | — | timenand45V |
| timenand5 | 1/2/3 notAselectedStable = NAND(AselectedStable, AselectedStable) · 4/5/6 N18 = NAND(notAflip, notAselectedStable) · 9/10/8 notN18 = NAND(N18, N18) · 12/13/11 N20 = NAND(Aflip, AselectedStable) | — | timenand55V |
| timenand6 | 1/2/3 notN20 = NAND(N20, N20) · 4/5/6 notN13 = NAND(N13, N13) · 9/10/8 notBflipRC = NAND(BflipRC, BflipRC) · 12/13/11 Bflip = NAND(notBflipRC, notBflipRC) | — | timenand65V |
| timenand7 | 1/2/3 notBendRC = NAND(BendRC, BendRC) · 4/5/6 Bend = NAND(notBendRC, notBendRC) · 9/10/8 N27 = NAND(INVB, Bend) · 12/13/11 notN27 = NAND(N27, N27) | — | timenand75V |
| timenand8 | 1/2/3 notINVB = NAND(INVB, INVB) · 4/5/6 notBend = NAND(Bend, Bend) · 9/10/8 N31 = NAND(notINVB, notBend) · 12/13/11 notN31 = NAND(N31, N31) | — | timenand85V |
| timenand9 | 1/2/3 N33 = NAND(N27, N31) · 4/5/6 notBselectedStableRC = NAND(BselectedStableRC, BselectedStableRC) · 9/10/8 BselectedStable = NAND(notBselectedStableRC, notBselectedStableRC) · 12/13/11 notBflip = NAND(Bflip, Bflip) | — | timenand95V |
| timenand10 | 1/2/3 notBselectedStable = NAND(BselectedStable, BselectedStable) · 4/5/6 N38 = NAND(notBflip, notBselectedStable) · 9/10/8 notN38 = NAND(N38, N38) · 12/13/11 N40 = NAND(Bflip, BselectedStable) | — | timenand105V |
| timenand11 | 1/2/3 notN40 = NAND(N40, N40) · 4/5/6 notN33 = NAND(N33, N33) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand115V |
| pathamp1 | 1/2/3 SENDVC from + GND and − SENDVC virtual ground · 7/6/5 negDrive from + GND and − negDrive node · 8/9/10 drive from + GND and − drive virtual ground · 14/13/12 DRYVC from + GND and − DRYVC virtual ground | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 Anegative from + GND and − Anegative virtual ground · 7/6/5 Aselected from + Aselected tap and − Aselected unity feedback · 8/9/10 Again from + Arise and − Again unity feedback · 14/13/12 FXAVC from + GND and − FXAVC virtual ground | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 Bnegative from + GND and − Bnegative virtual ground · 7/6/5 Bselected from + Bselected tap and − Bselected unity feedback · 8/9/10 Bgain from + Brise and − Bgain unity feedback · 14/13/12 FXBVC from + GND and − FXBVC virtual ground | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 mix from + GND and − mix node · 7/6/5 SUM from + GND and − SUM virtual ground | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp4VCC, pathamp4VEE |
| pathquad1 | 2/3/4 negDrive current input, VC SENDVC, current into negDrive node · 7/6/5 direct current input, VC DRYVC, current into mix node · 10/11/12 Areturn current input, VC FXAVC, current into mix node · 15/14/13 Breturn current input, VC FXBVC, current into mix node | — | pathquad1VCC, pathquad1VEE |
| pathmux1 | 3/1/2 protected AselectedLo through switch high on notN18 to Aselected tap · 14/16/15 protected AselectedHi through switch high on notN20 to Aselected tap · 11/9/10 FXA through switch high on N13 to Awet · 6/8/7 GND through switch high on notN13 to Afall | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 protected BselectedLo through switch high on notN38 to Bselected tap · 14/16/15 protected BselectedHi through switch high on notN40 to Bselected tap · 11/9/10 FXB through switch high on N33 to Bwet · 6/8/7 GND through switch high on notN33 to Bfall | — | pathmux2VCC, pathmux2VEE |
