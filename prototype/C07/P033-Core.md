# P033-Core · Crackle Field

Turn dense sparks into separated grains with REST. Extend WIDTH and brighten COLOR without disturbing the gaps.

**Physical hold · tests NOT RUN.** One instrument with either panel. [Electrical assumptions](engineering.md#p033) · [Proposed parts](P033-Core-bom.md) · [Expanded CSV](P033-Core.csv)

## Signal flow

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  path["engine · path · mixed"]
  send["front · send · analog"]
  time["engine · time · mixed"]
  rack -->|"VCC, VEE, GND, +REF, -REF, 5V · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC, VEE, GND, +REF, -REF, 5V · supply"| path
  rack -->|"VCC, VEE, GND, +REF, -REF, 5V · supply"| time
  path -->|"event, restLevel · analog and comparator decisions"| time
  time -->|"mute · logic 0/5 V"| path
  hands -->|"SPARKS, REST, GND, COLOR · buffered control"| path
  hands -->|"WIDTH, GND · buffered control"| time
  hands -->|"S-CV, R-CV, GND · buffered input"| path
  time -->|"TICKS, GND · logic"| send
  path -->|"GRAIN, GND · audio"| send
```

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Protect the bus and furnish VCC, VEE, GND, +REF, -REF, 5V | Shrouded entry, filtered precision reference and inverter, filtered local regulator | 24 |
| hands | Read SPARKS, REST, WIDTH, COLOR, S-CV, R-CV | Input followers, lamp feedback and debounced toggles where fitted | 35 |
| path | Convert fresh peaks into separated bursts | Positive threshold with hysteresis, edge capture, timed windows with independent clear stretching and a noise VCA. | 71 |
| send | Drive TICKS, GRAIN | Local unity feedback before series isolation | 6 |
| time | Accept one complete burst group | Schmitt NAND control and registers, ramp comparison and clear one-shots | 45 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, 5V |
| mate11 | mate11.plug ↔ mate11.socket | SPARKS, REST, GND |
| mate14 | mate14.plug ↔ mate14.socket | COLOR, GND, NC |
| mate16 | mate16.plug ↔ mate16.socket | WIDTH, GND, NC |
| mate18 | mate18.plug ↔ mate18.socket | S-CV, R-CV, GND |
| mate21 | mate21.plug ↔ mate21.socket | TICKS, GND, NC |
| mate23 | mate23.plug ↔ mate23.socket | GRAIN, GND, NC |

## Playing states

At 5 V a control u sets stop level (5+5u)/7 V. Q charges C through R until −RC ln(1−stop/5), then the 221 stretches asynchronous clear. Ramp returns through 1.5 kΩ and the switch. RC = 5.1 ms for WIDTH and 100 ms for REST, giving 0.79…9.92 ms and 15.4…194.6 ms nominal. Measure actual quiet time before counting. A separate 200 µs low-pass averages the white stream for detection. SPARKS reduces the threshold from 3.25 to 2.916 V with about 49 mV hysteresis at the sense node. Two Schmitt stages restore the rising edge before BUSY. Plugged SOURCE where fitted bypasses the averaging. Mute switches +REF to a buffered divider.

| Condition | Response |
| --- | --- |
| Timing | Every rising crossing clocks BUSY high. BUSY remains high through the final quiet ramp. Only a fresh crossing after clear can start again. |
| Startup | Bring up both rails together. Discard the first second and wait for stable outputs. |
| Reset | POR clears registers and one-shots. Allow an initial quiet cycle. No level retrigger on release. |
| Simultaneous | Changing WIDTH or REST moves a running threshold immediately. Decreasing below the active ramp ends that state. New events during busy do not queue. |
| Clipping | Out-of-range timing CV can prevent timeout. Remove it and reset. |
| Inactive | Detector listens before colour. With no threshold crossing TICKS remains low and GRAIN muted. |
| Failure | A busy gate can retrigger from an old high level. Discard output on rail loss or a sustained short. |
| Recovery | Remove the offending patch and reduce levels. If state persists, discharge both rails and restart, then repeat the witness. |
| Impedance | Keep raw wipers on front. Keep timing capacitors, virtual grounds and any stored charge on engine. Cross only buffered signals, logic and the listed contact filters. |
| Depth with cable | Front and engine, 10 mm shoulder, 12 mm stack. About 53 mm including rear plug and cable by two-board precedent, allow 5 mm extra pending bend and engagement tests. |

## Panel interface

Original legend retained for each ID. Toggle order is open then grounded.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sSPARKS | SPARKS | unipolar fader | live | Lower the peak threshold | 0…5 V, continuous | As set, up increases | High impedance follower | Red follows physical setting, 0…2.3 mA. External CV does not move the indication | sSPARKS.panel |
| sREST | REST | unipolar fader | live | Lengthen quiet time after the last burst | 0…5 V, continuous | As set, up increases | High impedance follower | Red follows physical setting, 0…2.3 mA. External CV does not move the indication | sREST.panel |
| sWIDTH | WIDTH | unipolar fader | live | Lengthen each open window | 0…5 V, continuous | As set, up increases | High impedance follower | Red follows physical setting, 0…2.3 mA. External CV does not move the indication | sWIDTH.panel |
| kCOLOR | COLOR | continuous | secondary | Move the burst from low-pass to bright noise | 0…5 V, continuous | As set, clockwise increases | High impedance follower | — | kCOLOR.panel |
| iS-CV | S-CV | input | patch | Average with SPARKS before threshold conversion | 0…5 V | SPARKS via 1 kΩ | 1 MΩ | — | iS-CV.panel |
| iR-CV | R-CV | input | patch | Average with REST before quiet timing | 0…5 V | REST via 1 kΩ | 1 MΩ | — | iR-CV.panel |
| oTICKS | TICKS | output | patch | One high gate per open window | 0 or 5 V target before series loss | Driven, TN open | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — | oTICKS.panel |
| oGRAIN | GRAIN | output | patch | Coloured noise within each window | ±2.5 V target before series loss | Driven, TN open | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — | oGRAIN.panel |

## Calculated limits

[Review calculations and rejection limits](review.md#p033)

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Quiet time | −100 ms × ln(1 − 2.5/5) | 69.315 ms | Half REST, nominal 5 V and fully discharged ramp |
| Lamp ceiling | 3 × 2.31 | 6.93 mA | 5.01 V on 2.178 kΩ, rounded up |
| Reference load | 0.625s + 0.063k + 1.25b + 1 + 0 | 2.938 mA | s, k, b are track counts at −20%, 1 mA for networks plus 0.67 per bipolar offset trim |
| Dual rail allowance | 8 × 6 + 1 × 8 + 1 × 6 + 2 × 0.05 | 62.1 mA | In order of fitted types only. OPA4197IPWR, SSI2164S-TU, AD633ARZ-R7, TMUX6112PWR |
| Regulator input | 7 + 3 + 1.2 per comparator pair + 0.54 per toggle + 5 per source IC on 5V | 17.4 mA | Quiescent allowance, logic, CREF, collector pulls, contacts and source. Verify transient loads |
| Regulator heat | 6.3 × (input − 7) + 11.3 × 7 | 144.62 mW | Ignore filter drop for heat estimate |
| Positive rail | dual + regulator + lamps + reference load + 1.2 + comparator packages + 8 | 100.568 mA | Continuous proposal including 8 mA signal and output allowance |
| Negative rail | dual + 7 per negative regulator + 5 per SSI2130 + 10 + 0 | 72.1 mA | Includes inverted reference loads and signal returns |

## Rejection test

A busy gate can retrigger from an old high level.

Hold REST and WIDTH halfway. Count starts for five 60 s windows per SPARKS setting at 0, 2.5 and 5 V. Record minimum end-to-start gap.

Pass if the following holds. Rising mean counts before saturation, no new start inside the calibrated quiet interval and one GRAIN window per tick.

## Package audit

181 proposed instances across 148 groups. Assembly remains unconfirmed for every group. Open manufacturer or suffix evidence covers 1206L016WR, BAV99,215, CC0603JRNPO9BN561, DS1001-01-08BT1NSF6X-JKB, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, NOISE2, PM254V-11-03-H85, RC0603FR-07499KL, RC0603FR-07499RL. See CSV for the consequence and next check per line.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/sSPARKS plus wiper, minus E, drive B · 7/6/5 hands/sREST plus wiper, minus E, drive B · 8/9/10 hands/sWIDTH plus wiper, minus E, drive B · 14/13/12 hands/kCOLOR unity wiper buffer | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/iS-CV sense follower, local feedback · 7/6/5 hands/iR-CV sense follower, local feedback · 8/9/10 send/oTICKS plus audio, unity feedback before limit · 14/13/12 send/oGRAIN plus audio, unity feedback before limit | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsamp1 | 1/2/3 SPARKS from + SPARKS wiper and − SPARKS unity feedback · 7/6/5 REST from + REST wiper and − REST unity feedback · 8/9/10 WIDTH from + WIDTH wiper and − WIDTH unity feedback | 14/13/12 Ground plus, feedback minus, output isolated | handsamp1VCC, handsamp1VEE |
| pathnoise1 | source Internal digital white stream to anti-alias RC | — | pathnoise15V |
| pathamp1 | 1/2/3 band from + band tap and − band unity feedback · 7/6/5 whiteAC from + whiteAC tap and − whiteAC unity feedback · 8/9/10 dark from + dark tap and − dark unity feedback · 14/13/12 colourCV from + COLOR and − colourCV feedback divider | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 density from + density tap and − density unity feedback · 7/6/5 peaks from + peaks tap and − peaks unity feedback · 8/9/10 amount from + amount tap and − amount unity feedback · 14/13/12 offset from + offset tap and − offset unity feedback | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 negThresh from + GND and − negThresh virtual ground · 7/6/5 threshold from + GND and − threshold virtual ground · 8/9/10 restLevel from + restLevel tap and − restLevel unity feedback · 14/13/12 muteV from + muteV tap and − muteV unity feedback | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 envelope from + envelope tap and − envelope unity feedback · 7/6/5 GRAIN from + GND and − audioSum | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp4VCC, pathamp4VEE |
| pathmul1 | product grainFeed = (whiteAC − dark) × (colourCV − GND) / 10 V + dark | — | pathmul1VCC, pathmul1VEE |
| pathcmp1 | 1/2/3 event open collector, + event comparator + and − threshold | 7/6/5 plus ground, minus +REF, output isolated | pathcmp1VCC |
| timenand1 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 STOP = NAND(POR, 5V) · 9/10/8 RUN = NAND(STOP, STOP) · 12/13/11 notEvent = NAND(event, 5V) | — | timenand15V |
| timenand2 | 1/2/3 fresh = NAND(notEvent, 5V) · 4/5/6 N6 = NAND(RUN, notrelease) · 9/10/8 notN6 = NAND(N6, N6) · 12/13/11 notfirstOK = NAND(firstOK, firstOK) | — | timenand25V |
| timenand3 | 1/2/3 N9 = NAND(RUN, notfirstend) · 4/5/6 notN9 = NAND(N9, N9) · 9/10/8 notquietOK = NAND(quietOK, quietOK) · 12/13/11 N12 = NAND(RUN, notquietend) | — | timenand35V |
| timenand4 | 1/2/3 notN12 = NAND(N12, N12) · 4/5/6 mute = NAND(first, first) · 9/10/8 TICKS = NAND(mute, mute) | 12/13/11 Both inputs grounded, Y open | timenand45V |
| timeff1 | 1/2/3/4/5/6 busy samples 5V on fresh rise. /CLR notN6, /PRE high, complement notbusy · 13/12/11/10/9/8 first samples 5V on busy rise. /CLR notN9, /PRE high, complement notfirst | — | timeff15V |
| timeff2 | 1/2/3/4/5/6 quiet samples 5V on notfirst rise. /CLR notN12, /PRE high, complement notquiet | 13/12/11/10/9/8 D and clock grounded, preset and clear high, outputs open | timeff25V |
| timemux1 | 3/1/2 first ramp to discharge when notfirst high · 14/16/15 quiet ramp to discharge when notquiet high | 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | timemux1VCC, timemux1VEE |
| timecmp1 | 1/2/3 firstOK high for + stop level above − ramp · 7/6/5 quietOK high for + stop level above − ramp | — | timecmp1VCC |
| timetime1 | 13/1/2/3/14/15 firstend on notfirstOK rise at B, A low, /CLR RUN, inverse notfirstend · 5/9/10/11/6/7 quietend on notquietOK rise at B, A low, /CLR RUN, inverse notquietend | — | timetime15V |
| timetime2 | 13/1/2/3/14/15 release on notquiet rise at B, A low, /CLR RUN, inverse notrelease | 5/9/10/11/6/7 A, B, clear low. Outputs and RC pins isolated | timetime25V |
| pathmux1 | 3/1/2 +REF through switch high on mute to muteReference | 14/16/15 S, SEL and D grounded · 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux1VCC, pathmux1VEE |
| pathquad1 | 2/3/4 gate current input, VC envelope, current into audioSum | 7/6/5 All three pins grounded · 10/11/12 All three pins grounded · 15/14/13 All three pins grounded | pathquad1VCC, pathquad1VEE |
