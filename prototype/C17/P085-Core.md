# P085-Core · Queue Mixer

Hold three keys, release A then B, and listen for each already-held successor.

**Physical hold · tests NOT RUN.** One instrument with either panel. [Electrical assumptions](engineering.md#p085) · [Proposed parts](P085-Core-bom.md) · [Expanded CSV](P085-Core.csv)

## Signal flow

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  path["engine · path · analog"]
  send["front · send · analog"]
  time["engine · time · logic"]
  rack -->|"VCC, VEE, GND, +REF, 5V, CREF · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC VEE GND +REF -REF 5V · supply"| path
  rack -->|"5V GND · supply"| time
  time -->|"winner, idle and speed enables · 0/5 V logic"| path
  path -->|"Avalid Bvalid Cvalid slow · pulled up decisions"| time
  hands -->|"SUM driver, BUSY driver · protected source"| send
  hands -->|"A, B, GND, C, BED, HOLD, FADE · buffered track"| path
  hands -->|"ORDERRC, GND · filtered contact"| time
  hands -->|"INA, INB, GND, INC · audio or CV"| path
  hands -->|"KEYA, KEYB, GND, KEYC · gate"| path
  path -->|"SUM, GND · audio"| hands
  time -->|"BUSY, GND · logic"| hands
```

### Inside the transfer

* KEYA…C → comparator edges → HOLD tails → ordered arbitration → BUSY
* BED or unity per lane → FADE poles → final control voltages
* INA…C → A,B,C cells → final cells → common current receiver → SUM

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Protect ±12 V, establish reference and local services | Shrouded entry and filtered reference with inverter, local 5 V regulator with fixed 4.7 kΩ ∥ 51 kΩ load | 29 |
| hands | Read A, B, C, BED, HOLD, FADE, ORDER, INA, INB, INC, KEYA, KEYB, KEYC | Local followers, LED feedback and contact filters where fitted | 76 |
| path | Attenuate lower-priority tracks while a key owns the mix | Three level-sensitive tails, priority equations, separate slew capacitors and six gain cells | 130 |
| send | Drive SUM, BUSY | Feedback upstream of 1.5 kΩ | 4 |
| time | Resolve ORDER | 5 V NAND gates | 24 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, 5V, CREF |
| mate13 | mate13.plug ↔ mate13.socket | A, B, GND |
| mate16 | mate16.plug ↔ mate16.socket | C, BED, GND |
| mate19 | mate19.plug ↔ mate19.socket | HOLD, FADE, GND |
| mate22 | mate22.plug ↔ mate22.socket | ORDERRC, GND, NC |
| mate24 | mate24.plug ↔ mate24.socket | INA, INB, GND |
| mate27 | mate27.plug ↔ mate27.socket | INC, GND, NC |
| mate29 | mate29.plug ↔ mate29.socket | KEYA, KEYB, GND |
| mate32 | mate32.plug ↔ mate32.socket | KEYC, GND, NC |
| mate34 | mate34.plug ↔ mate34.socket | SUM, GND, NC |
| mate36 | mate36.plug ↔ mate36.socket | BUSY, GND, NC |

## Playing states

Extend each key before arbitration. Winners keep their fader setting. Non-winners fade down toward BED and return independently. Level logic re-evaluates all enabled requests including during release tails. ORDER changes priority without waiting for idle.

| Condition | Response |
| --- | --- |
| Timing | Request pulses ≥2 ms. Wait through the release threshold and up to seven fade constants for exact recovery. |
| Startup | Apply both rails. Begin with attenuation high and disregard the first two seconds. |
| Reset | With no requests, all tracks return and BUSY falls. Discharge stored charge before restart. |
| Simultaneous | A wins ABC and C wins CBA in a three-way tie. B beats only the last priority. Held losers need no new edge. Level logic re-evaluates all enabled requests including during release tails. ORDER changes priority without waiting for idle. |
| Inactive | Idle keeps each fader audible. Full BED keeps even losers audible. BUSY follows arbitration, not the tails of the audio fade. |
| Clipping | Reduce all three input levels on mix overload. A sustained high key holds its claim. Remove it and wait through HOLD. |
| Failure | Edge arbitration would lose B when A expires. Treat rail loss, excessive heating and sustained short as invalid output. |
| Recovery | Remove the patch fault, turn down the mix, allow reservoirs to discharge and the PTC to cool before restarting. |
| Impedance | Keep unbuffered wipers on front, summing and timing nodes on engine except the local wiper glide. Cross buffered signals, supply returns and named switch filters only. |
| Depth with cable | Front and engine. 10 mm jack shoulder, 12 mm posts, about 43.3 mm plugged or 53 mm with bend. Allow 5 mm uncertainty pending connector, cable and panel tests. |

## Panel interface

Original legend retained. Toggle states follow physical order, open first.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sA | A | unipolar fader | live | Fader for lane A | 0…5 V | As set, up increases | High impedance wiper follower | Integral red LED tracks travel, 0…2.31 mA, independent of patch and arbitration | partsA |
| sB | B | unipolar fader | live | Fader for lane B | 0…5 V | As set, up increases | High impedance wiper follower | Integral red LED tracks travel, 0…2.31 mA, independent of patch and arbitration | partsB |
| sC | C | unipolar fader | live | Fader for lane C | 0…5 V | As set, up increases | High impedance wiper follower | Integral red LED tracks travel, 0…2.31 mA, independent of patch and arbitration | partsC |
| sBED | BED | unipolar fader | live | Raise non-winning tracks toward unity | 0…5 V | As set, up increases | High impedance wiper follower | Integral red LED tracks travel, 0…2.31 mA, independent of patch and arbitration | partsBED |
| kHOLD | HOLD | continuous | secondary | Extend each request after release | 0…5 V | As set, clockwise increases | High impedance wiper follower | — | partkHOLD |
| kFADE | FADE | continuous | secondary | Select a longer suppression and recovery time | 0…5 V, two sectors at mid travel with hysteresis | As set, clockwise increases | High impedance wiper follower | — | partkFADE |
| tORDER | ORDER | two-state toggle | live | Choose priority direction | Two positions | Maintained, open then grounded | 10 kΩ pull to local 5 V | ABC → CBA | parttORDER |
| iINA | INA | input | patch | Track A | ±5 V peak | 0 V | 1 MΩ shunt | — | iINA.panel |
| iINB | INB | input | patch | Track B | ±5 V peak | 0 V | 1 MΩ shunt | — | iINB.panel |
| iINC | INC | input | patch | Track C | ±5 V peak | 0 V | 1 MΩ shunt | — | iINC.panel |
| iKEYA | KEYA | input | patch | Request priority for A | 0/5 V, low ≤0.8 high ≥2.2 | 0 V | 100 kΩ shunt and 100 kΩ series | — | iKEYA.panel |
| iKEYB | KEYB | input | patch | Request priority for B | 0/5 V, low ≤0.8 high ≥2.2 | 0 V | 100 kΩ shunt and 100 kΩ series | — | iKEYB.panel |
| iKEYC | KEYC | input | patch | Request priority for C | 0/5 V, low ≤0.8 high ≥2.2 | 0 V | 100 kΩ shunt and 100 kΩ series | — | iKEYC.panel |
| oSUM | SUM | output | patch | Sum of audible portions | ±5 V nominal, keep below ±9 V | Driven, TN isolated | 1.5 kΩ to ≥100 kΩ and ≤1 nF | — | partoSUM |
| oBUSY | BUSY | output | patch | High while any request owns the mix | 0/5 V | Driven, TN isolated | 1.5 kΩ to ≥100 kΩ and ≤1 nF | — | partoBUSY |

## Calculated limits

[Review calculations and rejection limits](engineering.md#p085)

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Minimum tail | 100 × ln(4.976 / (2.917−0.021)) | 54.13 ms | Charged 100 nF, 1 MΩ, falling threshold with high feedback |
| Lamp drive | 4 × 2.31 | 9.24 mA | 5.01 V over 2.178 kΩ, rounded up per slider |
| Reference output | 0.63 per illuminated track + 0.064 per DC dial + 1 | 3.648 mA | Track tolerance −20%, 1 mA reserve for dividers, ladder and inverter, hold charging checked separately |
| Dual supplies | 2 × 6 + 8 × 3 + 2 × 8 + 3 × 0.05 | 52.15 mA | Each rail, idle allowance in order OPA4197IPWR / OPA4991IPWR / SSI2164S-TU / TMUX6112PWR |
| Minimum regulator load | 4.75 × (1/4.7 + 1/51) / 1.02 − 0.05 | 1.0321 mA | Parallel kΩ, ±2% envelope, 50 µA backfeed allowance, no credit for CMOS or pulls |
| Maximum regulator load | 1.25 + 2 + 0.54 × 1 + 1.14 × 3 + 0.62 | 7.83 mA | Fixed shunt, logic reserve, toggle and gate pulls, divider and four local 51 kΩ pulls if fitted |
| 5 V regulator input | 7 + maximum load | 14.83 mA | Includes bias allowance, excludes power-up |
| Minimum regulator supply | 11.3 − 0.102 × input current in mA | 9.7873 V | 100 Ω feed at +2%, upper supply ≤12 V. Require 7…20 V and 1…40 mA load for 4.75…5.25 V output |
| Regulator dissipation | 12 × 7 + 7.25 × maximum load | 140.7675 mW | At 12 V input and 4.75 V output, ignoring feed drop. Check actual junction temperature |
| Positive rail | dual + lamps + reference + 1.2 + regulator + 3.2 + 8 | 92.268 mA | Includes comparator supply and 8 mA combined signal reserve. Check hot PTC and inrush. |
| Negative rail | dual + 9 | 61.15 mA | 8 mA signal reserve and 1 mA for negative reference distribution |

## Rejection test

Edge arbitration would lose B when A expires.

Set ABC, HOLD minimum, FADE fast and BED down. Hold all for 1 s then release each leader at 0.5 s intervals.

Pass if the following holds. Dominance proceeds A, B, C within 180 ms per release with BUSY high until C expires. In CBA the order reverses.

## Package audit

263 proposed instances across 213 groups. Assembly remains unconfirmed for every group. Open manufacturer or suffix evidence covers 1206L016WR, 2MS1T1B1M2QES-5, BAT54S,215, BAV99,215, CC0603JRNPO9BN561, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, RC0603FR-07499RL. See CSV for the consequence and next check per line.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/iINA sense follower, local feedback · 7/6/5 hands/iINB sense follower, local feedback · 8/9/10 hands/iINC sense follower, local feedback | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iKEYA plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 hands/iKEYB plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| pool.front.cmp.2 | 1/2/3 hands/iKEYC plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.2.VCC |
| handsamp1 | 1/2/3 A B from + A wiper and − A E · 7/6/5 A from + A wiper and − A unity feedback · 8/9/10 B B from + B wiper and − B E · 14/13/12 B from + B wiper and − B unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3 C B from + C wiper and − C E · 7/6/5 C from + C wiper and − C unity feedback · 8/9/10 BED B from + BED wiper and − BED E · 14/13/12 BED from + BED wiper and − BED unity feedback | — | handsamp2VCC, handsamp2VEE |
| handsamp3 | 1/2/3 HOLD from + HOLD wiper and − HOLD unity feedback · 7/6/5 FADE from + FADE wiper and − FADE unity feedback · 8/9/10 SUM driver from + SUM and − SUM driver unity feedback · 14/13/12 BUSY driver from + BUSY and − BUSY driver unity feedback | — | handsamp3VCC, handsamp3VEE |
| timenand1 | 1/2/3 ORDER = NAND(ORDERRC, ORDERRC) · 4/5/6 notAvalid = NAND(Avalid, Avalid) · 9/10/8 Arequest = NAND(notAvalid, notAvalid) · 12/13/11 notBvalid = NAND(Bvalid, Bvalid) | — | timenand15V |
| timenand2 | 1/2/3 Brequest = NAND(notBvalid, notBvalid) · 4/5/6 notCvalid = NAND(Cvalid, Cvalid) · 9/10/8 Crequest = NAND(notCvalid, notCvalid) · 12/13/11 notBrequest = NAND(Brequest, Brequest) | — | timenand25V |
| timenand3 | 1/2/3 notCrequest = NAND(Crequest, Crequest) · 4/5/6 N10 = NAND(notBrequest, notCrequest) · 9/10/8 notArequest = NAND(Arequest, Arequest) · 12/13/11 notN10 = NAND(N10, N10) | — | timenand35V |
| timenand4 | 1/2/3 N13 = NAND(notArequest, notN10) · 4/5/6 notN13 = NAND(N13, N13) · 9/10/8 BUSY = NAND(notN13, notN13) · 12/13/11 notORDER = NAND(ORDER, ORDER) | — | timenand45V |
| timenand5 | 1/2/3 N17 = NAND(notBrequest, notCrequest) · 4/5/6 notN17 = NAND(N17, N17) · 9/10/8 N19 = NAND(ORDER, N17) · 12/13/11 N20 = NAND(Arequest, N19) | — | timenand55V |
| timenand6 | 1/2/3 notN20 = NAND(N20, N20) · 4/5/6 N22 = NAND(Arequest, notORDER) · 9/10/8 notN22 = NAND(N22, N22) · 12/13/11 N24 = NAND(Crequest, ORDER) | — | timenand65V |
| timenand7 | 1/2/3 notN24 = NAND(N24, N24) · 4/5/6 N26 = NAND(N22, N24) · 9/10/8 notN26 = NAND(N26, N26) · 12/13/11 N28 = NAND(Brequest, notN26) | — | timenand75V |
| timenand8 | 1/2/3 notN28 = NAND(N28, N28) · 4/5/6 N30 = NAND(notArequest, notBrequest) · 9/10/8 notN30 = NAND(N30, N30) · 12/13/11 N32 = NAND(notORDER, N30) | — | timenand85V |
| timenand9 | 1/2/3 N33 = NAND(Crequest, N32) · 4/5/6 notN33 = NAND(N33, N33) · 9/10/8 notslow = NAND(slow, slow) · 12/13/11 notBUSY = NAND(BUSY, BUSY) | — | timenand95V |
| timenand10 | 1/2/3 N37 = NAND(N20, BUSY) · 4/5/6 notN37 = NAND(N37, N37) · 9/10/8 N39 = NAND(N28, BUSY) · 12/13/11 notN39 = NAND(N39, N39) | — | timenand105V |
| timenand11 | 1/2/3 N41 = NAND(N33, BUSY) · 4/5/6 notN41 = NAND(N41, N41) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand115V |
| pathamp1 | 1/2/3 holdComplement from + GND and − holdComplement virtual ground · 7/6/5 holdFloor from + holdFloor tap and − holdFloor unity feedback · 8/9/10 threshold from + threshold star and − threshold unity feedback · 14/13/12 Aheld from + A hold and − Aheld unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 Bheld from + B hold and − Bheld unity feedback · 7/6/5 Cheld from + C hold and − Cheld unity feedback · 8/9/10 BEDVC from + GND and − BEDVC virtual ground · 14/13/12 midPoint from + midPoint star and − midPoint unity feedback | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 AVC from + GND and − AVC virtual ground · 7/6/5 Atrim from + GND and − Atrim node · 8/9/10 Acut from + A slew and − Acut unity feedback · 14/13/12 BVC from + GND and − BVC virtual ground | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 Btrim from + GND and − Btrim node · 7/6/5 Bcut from + B slew and − Bcut unity feedback · 8/9/10 CVC from + GND and − CVC virtual ground · 14/13/12 Ctrim from + GND and − Ctrim node | — | pathamp4VCC, pathamp4VEE |
| pathamp5 | 1/2/3 Ccut from + C slew and − Ccut unity feedback · 7/6/5 SUM from + GND and − SUM node | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp5VCC, pathamp5VEE |
| pathmux1 | 3/1/2 A charge through switch high on KEYA to A hold · 14/16/15 B charge through switch high on KEYB to B hold · 11/9/10 C charge through switch high on KEYC to C hold · 6/8/7 AOn through switch high on N37 to A target | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 ABed through switch high on notN37 to A target · 14/16/15 A fast pole through switch high on notslow to A slew · 11/9/10 BOn through switch high on N39 to B target · 6/8/7 BBed through switch high on notN39 to B target | — | pathmux2VCC, pathmux2VEE |
| pathmux3 | 3/1/2 B fast pole through switch high on notslow to B slew · 14/16/15 COn through switch high on N41 to C target · 11/9/10 CBed through switch high on notN41 to C target · 6/8/7 C fast pole through switch high on notslow to C slew | — | pathmux3VCC, pathmux3VEE |
| pathcmp1 | 1/2/3 Avalid open collector, + A sense and − threshold · 7/6/5 Bvalid open collector, + B sense and − threshold | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 Cvalid open collector, + C sense and − threshold · 7/6/5 slow open collector, + speed sense and − midPoint | — | pathcmp2VCC |
| pathquad1 | 2/3/4 Atrim current input, VC AVC, current into Atrim node · 7/6/5 Afinal current input, VC Acut, current into SUM node · 10/11/12 Btrim current input, VC BVC, current into Btrim node · 15/14/13 Bfinal current input, VC Bcut, current into SUM node | — | pathquad1VCC, pathquad1VEE |
| pathquad2 | 2/3/4 Ctrim current input, VC CVC, current into Ctrim node · 7/6/5 Cfinal current input, VC Ccut, current into SUM node | 10/11/12 All three pins grounded · 15/14/13 All three pins grounded | pathquad2VCC, pathquad2VEE |
