# P082-Core · Hinge Stereo

Patch opposed sweeps, close BASS, then match both widths and check MONO.

**Physical hold · tests NOT RUN.** One instrument with either panel. [Electrical assumptions](engineering.md#p082) · [Proposed parts](P082-Core-bom.md) · [Expanded CSV](P082-Core.csv)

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
  time -->|"mono and band enables · 0/5 V logic"| path
  hands -->|"L, R, GND, WIDTH · audio or CV"| path
  path -->|"LEFT, RIGHT, GND, SIDE · audio"| send
  hands -->|"BASS, AIR, GND, SPLIT, TRIM, LEAN · buffered track"| path
  path -->|"sideMix, mid, GND, negMid · track drive"| hands
  hands -->|"MONORC, GND · filtered contact"| time
```

### Inside the transfer

* L,R → (L+R)/2 → mid → LEAN signed tap and decoders
* L,R → (L−R)/2 → error servo ← SPLIT → low → BASS cell
* Side − low → AIR cell
* BASS + AIR → TRIM → WIDTH cell → SIDE
* SIDE + LEAN tap → MONO defeat → opposite signs about mid → LEFT, RIGHT

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Protect ±12 V, establish reference and local services | Shrouded entry and filtered reference with inverter, local 5 V regulator | 24 |
| hands | Read L, R, WIDTH, BASS, AIR, SPLIT, TRIM, LEAN, MONO | Local followers, LED feedback and contact filters where fitted | 44 |
| path | Separate upper and lower stereo width | Mid and side encoder, VCA feedback integrator, complementary residual, gain cells and matrix | 104 |
| send | Drive LEFT, RIGHT, SIDE | Feedback upstream of 1.5 kΩ | 11 |
| time | Resolve MONO | 5 V NAND gates | 9 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, 5V, NC |
| mate9 | mate9.plug ↔ mate9.socket | L, R, GND |
| mate12 | mate12.plug ↔ mate12.socket | WIDTH, GND, NC |
| mate14 | mate14.plug ↔ mate14.socket | LEFT, RIGHT, GND |
| mate17 | mate17.plug ↔ mate17.socket | SIDE, GND, NC |
| mate19 | mate19.plug ↔ mate19.socket | BASS, AIR, GND |
| mate22 | mate22.plug ↔ mate22.socket | SPLIT, TRIM, GND |
| mate25 | mate25.plug ↔ mate25.socket | LEAN, GND, NC |
| mate27 | mate27.plug ↔ mate27.socket | sideMix, mid, GND |
| mate30 | mate30.plug ↔ mate30.socket | negMid, GND, NC |
| mate32 | mate32.plug ↔ mate32.socket | MONORC, GND, NC |

## Playing states

Split the difference signal once. Recombine selected bands, trim and narrow by CV before adding signed mid steering. At equal gains low plus error residual equals the original side. LEAN at centre removes mid steering.

| Condition | Response |
| --- | --- |
| Timing | Allow 100 ms after a crossover or switch change. No clock. Side is pre-monitor. |
| Startup | Apply both rails. Begin with attenuation high and disregard the first two seconds. |
| Reset | The integrator reacquires through low minus side feedback with nonzero minimum pole gain. |
| Simultaneous | Widths act independently. MONO bypasses both spread and steering while SIDE remains active. At equal gains low plus error residual equals the original side. LEAN at centre removes mid steering. |
| Inactive | At equal inputs the native side vanishes. LEAN still pans mid in stereo. |
| Clipping | Full steering plus unrelated side can overdrive decode. Cut TRIM and centre LEAN. Use only nonnegative WIDTH. |
| Failure | Wrong integrator sign or a delayed residual creates a notch. Treat rail loss, excessive heating and sustained short as invalid output. |
| Recovery | Remove the patch fault, turn down the mix, allow reservoirs to discharge and the PTC to cool before restarting. |
| Impedance | Keep unbuffered wipers on front, summing and timing nodes on engine except the local wiper glide. Cross buffered signals, supply returns and named switch filters only. |
| Depth with cable | Front and engine. 10 mm jack shoulder, 12 mm posts, about 43.3 mm plugged or 53 mm with bend. Allow 5 mm uncertainty pending connector, cable and panel tests. |

## Panel interface

Original legend retained. Toggle states follow physical order, open first.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iL | L | input | patch | Left programme | ±5 V peak | 0 V | 1 MΩ shunt | — | iL.panel |
| iR | R | input | patch | Right programme | ±5 V peak | 0 V | 1 MΩ shunt | — | iR.panel |
| iWIDTH | WIDTH | input | patch | Positive voltage narrows both side bands | 0…5 V | 0 V | 1 MΩ shunt | — | iWIDTH.panel |
| oLEFT | LEFT | output | patch | Mid plus selected spread | ±5 V nominal, keep below ±9 V | Driven, TN isolated | 1.5 kΩ to ≥100 kΩ and ≤1 nF | — | oLEFT.panel |
| oRIGHT | RIGHT | output | patch | Mid minus selected spread | ±5 V nominal, keep below ±9 V | Driven, TN isolated | 1.5 kΩ to ≥100 kΩ and ≤1 nF | — | oRIGHT.panel |
| oSIDE | SIDE | output | patch | Processed side before mono and lean | ±5 V nominal, keep below ±9 V | Driven, TN isolated | 1.5 kΩ to ≥100 kΩ and ≤1 nF | — | oSIDE.panel |
| sBASS | BASS | unipolar fader | live | Open lower side | 0…5 V | As set, up increases | High impedance wiper follower | Integral red LED tracks travel, 0…2.31 mA, independent of patch and arbitration | sBASS.panel |
| sAIR | AIR | unipolar fader | live | Open upper side | 0…5 V | As set, up increases | High impedance wiper follower | Integral red LED tracks travel, 0…2.31 mA, independent of patch and arbitration | sAIR.panel |
| kSPLIT | SPLIT | continuous | secondary | Raise the side crossover | 0…5 V | As set, clockwise increases | High impedance wiper follower | — | kSPLIT.panel |
| kTRIM | TRIM | continuous | secondary | Set side level before width CV | 0…1 continuous | As set, clockwise increases | High impedance wiper follower | — | partkTRIM |
| bLEAN | LEAN | centre click | secondary | Steer mid toward LEFT at negative settings and RIGHT at positive | −1…+1, centre click zero | As set, clockwise increases | High impedance wiper follower | — | partbLEAN |
| tMONO | MONO | two-state toggle | live | Listen to mid only | Two positions | Maintained, open then grounded | 10 kΩ pull to local 5 V | ST → MONO | parttMONO |

## Calculated limits

[Review calculations and rejection limits](engineering.md#p082)

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Upper residual at 100 Hz | 100 / √(100² + 3121²) | 0.032 V/V | Ideal one-pole high-pass at maximum split |
| Lamp drive | 2 × 2.31 | 4.62 mA | 5.01 V over 2.178 kΩ, rounded up per slider |
| Reference output | 0.63 per illuminated track + 0.064 per DC dial + 1 | 2.324 mA | Track tolerance −20%, 1 mA reserve for dividers, ladder and inverter, hold charging checked separately |
| Dual supplies | 4 × 6 + 6 × 3 + 1 × 8 + 1 × 0.05 | 50.05 mA | Each rail, idle allowance in order OPA4197IPWR / OPA4991IPWR / SSI2164S-TU / TMUX6112PWR |
| 5 V regulator input | 7 + 2 + 0.54 × 1 + 1.13 × 0 + 0 | 9.54 mA | Overhead, logic reserve, toggle and gate pulls, threshold and four local pulls if fitted |
| Regulator dissipation | 11.3 × 7 + 6.3 × (input − 7) | 95.102 mW | Ignoring positive feed drop, verify junction rise and switching load |
| Positive rail | dual + lamps + reference + 1.2 + regulator + 0.0 + 8 | 75.734 mA | Includes comparator supply and 8 mA combined signal reserve. Check hot PTC and inrush. |
| Negative rail | dual + 9 | 59.05 mA | 8 mA signal reserve and 1 mA for negative reference distribution |

## Rejection test

Wrong integrator sign or a delayed residual creates a notch.

Set TRIM and both widths full, SPLIT full, LEAN centred and WIDTH empty. Sweep 100 Hz…5 kHz at 1 V peak, then close BASS and check 100 Hz.

Pass if the following holds. SIDE stays within 1 dB of input during recombination and falls at least 24 dB at 100 Hz with BASS down. Mono rejects the opposed pair by 30 dB.

## Package audit

192 proposed instances across 145 groups. Assembly remains unconfirmed for every group. Open manufacturer or suffix evidence covers 1206L016WR, 2MS1T1B1M2QES-5, BAV99,215, CC0603JRNPO9BN561, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, RC0603FR-07499RL. See CSV for the consequence and next check per line.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/iL sense follower, local feedback · 7/6/5 hands/iR sense follower, local feedback · 8/9/10 hands/iWIDTH sense follower, local feedback · 14/13/12 send/oLEFT plus audio, unity feedback before limit | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/oRIGHT plus audio, unity feedback before limit · 7/6/5 send/oSIDE plus audio, unity feedback before limit · 8/9/10 hands/sBASS plus wiper, minus E, drive B · 14/13/12 hands/sAIR plus wiper, minus E, drive B | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | 1/2/3 hands/kSPLIT unity wiper buffer | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| handsamp1 | 1/2/3 BASS from + BASS wiper and − BASS unity feedback · 7/6/5 AIR from + AIR wiper and − AIR unity feedback · 8/9/10 TRIM from + TRIM tap and − TRIM unity feedback · 14/13/12 LEAN from + LEAN tap and − LEAN unity feedback | — | handsamp1VCC, handsamp1VEE |
| timenand1 | 1/2/3 MONO = NAND(MONORC, MONORC) · 4/5/6 notspreadStableRC = NAND(spreadStableRC, spreadStableRC) · 9/10/8 spreadStable = NAND(notspreadStableRC, notspreadStableRC) · 12/13/11 notMONO = NAND(MONO, MONO) | — | timenand15V |
| timenand2 | 1/2/3 notspreadStable = NAND(spreadStable, spreadStable) · 4/5/6 N6 = NAND(notMONO, notspreadStable) · 9/10/8 notN6 = NAND(N6, N6) · 12/13/11 N8 = NAND(MONO, spreadStable) | — | timenand25V |
| timenand3 | 1/2/3 notN8 = NAND(N8, N8) | 4/5/6 Both inputs grounded, Y open · 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand35V |
| pathamp1 | 1/2/3 mid from + mid star and − mid unity feedback · 7/6/5 negMid from + GND and − negMid virtual ground · 8/9/10 negR from + GND and − negR virtual ground · 14/13/12 rawSide from + rawSide star and − rawSide unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 error from + error+ and − error− · 7/6/5 high from + GND and − high virtual ground · 8/9/10 cut from + GND and − cut virtual ground · 14/13/12 low from + GND and − low node | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 BASSVC from + GND and − BASSVC virtual ground · 7/6/5 AIRVC from + GND and − AIRVC virtual ground · 8/9/10 bands from + GND and − bands node · 14/13/12 sideMix from + GND and − sideMix virtual ground | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 widthCV from + widthCV tap and − widthCV unity feedback · 7/6/5 minusSide from + GND and − minusSide node · 8/9/10 SIDE from + GND and − SIDE virtual ground · 14/13/12 negativeSpread from + GND and − negativeSpread virtual ground | — | pathamp4VCC, pathamp4VEE |
| pathamp5 | 1/2/3 spread from + spread tap and − spread unity feedback · 7/6/5 LEFT from + GND and − LEFT virtual ground · 8/9/10 reverse from + GND and − reverse virtual ground · 14/13/12 RIGHT from + GND and − RIGHT virtual ground | — | pathamp5VCC, pathamp5VEE |
| pathquad1 | 2/3/4 pole current input, VC cut, current into low node · 7/6/5 bottom current input, VC BASSVC, current into bands node · 10/11/12 top current input, VC AIRVC, current into bands node · 15/14/13 minusSide current input, VC widthCV, current into minusSide node | — | pathquad1VCC, pathquad1VEE |
| pathmux1 | 3/1/2 protected spreadLo through switch high on notN6 to spread tap · 14/16/15 protected spreadHi through switch high on notN8 to spread tap | 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux1VCC, pathmux1VEE |
