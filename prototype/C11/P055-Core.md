# P055-Core · Dwell Oscillator

Send WAVE to tremolo and stretch only the high rest while watching FLAT.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p055) · [Grouped population](P055-Core-bom.md) · [Per-instance CSV](P055-Core.csv)

## Playing states

An up slew reaches the top window. The visible signal locks high during its timer, descends, locks low and repeats. A shared PACE modulation moves both rest thresholds. SPEED changes the rest budget only.

| Condition | Response |
| --- | --- |
| Timing | Free running. Hold RESET ≥20 ms. The target goes to ground while the wave store and both timers drain. Check the first climb for a step. Each transition consumes one clock decision. |
| Startup | Hold inputs low until both rails settle and RUN rises. STOP clears the stores. Allow 300 ms before playing. |
| Reset | RESET forces code 00, grounds the slew target, drains the wave store and both timers, and mutes the tips. |
| Simultaneous | RESET dominates. Only the timer for the current plateau counts. Lowering its threshold past elapsed time ends that rest. |
| Clipping | An excessive time CV can put the threshold above the ramp asymptote. Remove CV and reset. Negative excess shortens the rest to the decision latency. |
| Inactive | Both ramp states suppress FLAT. During reset WAVE and FLAT are low. |
| Failure | A leaking dwell capacitor could alter the apparent ramp speed. |
| Recovery | Unpatch a fault, mute downstream, remove power and allow complete discharge. Check both rails, RUN and the initial state on restart. |
| Impedance | Front buffers all raw wipers and jack inputs. Keep timing capacitors, comparator inputs and virtual grounds local to the rear engine. |
| Depth with cable | 10 mm shoulder and 12 mm posts. About 43.3 mm through the plug, reserve 53…58 mm with bend. Cable and stack tolerance unverified. |

## Signal flow

```text
UP → high window → TOP timer → DOWN → low window → FLOOR timer → UP
State → endpoint or slew selector → WAVE
Either timed interval → FLAT
PACE × AMT → both timer thresholds
```

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  send["front · send · analog"]
  time["engine · time · logic"]
  path["engine · path · mixed"]
  rack -->|"VCC · supply"| hands
  rack -->|"VEE · supply"| hands
  rack -->|"GND · supply"| hands
  rack -->|"+REF · supply"| hands
  rack -->|"-REF · supply"| hands
  rack -->|"GND · supply"| hands
  rack -->|"5V · supply"| hands
  rack -->|"CREF · supply"| hands
  rack -->|"GND · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC VEE GND +REF -REF 5V · supply"| path
  rack -->|"5V GND · supply"| time
  hands -->|"UP · buffered CV"| path
  hands -->|"TOP · buffered CV"| path
  hands -->|"DOWN · buffered CV"| path
  hands -->|"FLOOR · buffered CV"| path
  hands -->|"SPEED · buffered CV"| path
  hands -->|"AMT · buffered CV"| path
  hands -->|"PACE · buffered CV"| path
  hands -->|"RESET · conditioned logic"| time
  path -->|"WAVE · CV or gate to matching driver"| send
  path -->|"FLAT · CV or gate to matching driver"| send
  time -->|"RUN STOP rising highRest falling lowRest FLAT · 5 V control"| path
  path -->|"high low highDone lowDone · collector status"| time
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Protect the bus and make two separate 5 V domains | Shrouded 10-pin entry, REF5050 and inverter, filtered UA78L05 and gate threshold | 28 |
| hands | Read the gesture and patch | Gate hysteresis, CV clamps, buffered dividers and local indicator loops | 42 |
| send | Drive the cable | OPA4197 with 1.5 kΩ isolation, tip feedback via 100 kΩ and 1 nF local feedback | 12 |
| time | Run a four-stage cycle | Two registered Gray bits with synchronized end decisions and one-step transition terms | 40 |
| path | Give the two ends independent lengths | Two synchronized endpoint detectors and two RC comparisons advance a Gray ring. A separate reference selector fixes the visible plateaux. | 134 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate6 | mate6.plug ↔ mate6.socket | 5V, CREF, GND |
| mate12 | mate12.plug ↔ mate12.socket | UP, TOP, DOWN |
| mate15 | mate15.plug ↔ mate15.socket | FLOOR, SPEED, AMT |
| mate18 | mate18.plug ↔ mate18.socket | PACE, NC, NC |
| mate19 | mate19.plug ↔ mate19.socket | RESET, NC, NC |
| mate20 | mate20.plug ↔ mate20.socket | WAVE, FLAT, NC |

## Surface and normals

Legends retain their source text. Only centre clicks are signed. Switch legends are ordered open then grounded.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sUP | UP | unipolar fader | live | Lengthen climb | 0…5 V | Up or clockwise increases | Local high impedance follower | Red indicates manual setting, independent of modulation | frontsUP.panel |
| sTOP | TOP | unipolar fader | live | Extend upper plateau | 0…5 V | Up or clockwise increases | Local high impedance follower | Red indicates manual setting, independent of modulation | frontsTOP.panel |
| sDOWN | DOWN | unipolar fader | live | Lengthen descent | 0…5 V | Up or clockwise increases | Local high impedance follower | Red indicates manual setting, independent of modulation | frontsDOWN.panel |
| sFLOOR | FLOOR | unipolar fader | live | Extend lower plateau | 0…5 V | Up or clockwise increases | Local high impedance follower | Red indicates manual setting, independent of modulation | frontsFLOOR.panel |
| kSPEED | SPEED | continuous | secondary | Shorten both dwell thresholds | 0…5 V | Up or clockwise increases | Local high impedance follower | — | frontkSPEED.panel |
| bAMT | AMT | centre click | live | Signed time modulation of the rests | −1…+1 via ±5 V track | Click targets zero | Local high impedance follower | — | frontbAMT.panel |
| iRESET | RESET | input | patch | Park at zero then climb | 0/5 V detection target ≥5 ms each level. Hold high ≥20 ms before restarting the climb | 0 V | 100 kΩ tip, 100 kΩ sense | — | frontiRESET.panel |
| iPACE | PACE | input | patch | Shift both dwell thresholds | −5…+5 V | 0 V | 1 MΩ, 4.7 kΩ series | — | frontiPACE.panel |
| oWAVE | WAVE | output | patch | Unipolar cycle | 0…5 V | Free running after reset | ≥100 kΩ, ≤1 nF | — | frontoWAVE.panel |
| oFLAT | FLAT | output | patch | High on either plateau | 0/5 V gate | Zero inactive after settling | ≥100 kΩ, ≤1 nF | — | frontoFLAT.panel |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| State clock | 1 / (2 ln(2) × 37.4 kΩ × 10 nF) | 1928.8 Hz | Example Schmitt trip points 1/3 and 2/3 supply. Qualify 1…5 kHz over parts and temperature |
| Wave reset residual | 5000 × exp(−20 / (1.865 × 1.05)) | 0.18341 mV | 20 ms STOP from 5 V, ground target. Passive decay bound excluding offsets and injection |
| High dwell | −ln(1 − (3 × 2.5 + 2.5 + 5)/35) | 0.55962 s | TOP and SPEED halfway, no PACE or local offset |
| Slowest rest | −ln(1 − 27.5/35) | 1.54045 s | Maximum positive contribution at minimum SPEED, before multiplier errors |
| Low reset pedestal | 5 × 1.865 / (990 + 1.865) | 9.40148 mV | Compare with minimum threshold 357 mV. Check switch and track tolerances |
| Controller packages | HC132 plus HC74 | 17 IC | 10 clock pins. Allow another 0.1 mA per package beyond the initial 17 within this option |
| Mid-travel envelope current | (5 − 10 × 2.5 / 12) / 100 kΩ | 29.16667 µA | Zero modulation, ideal emitter transfer and no attack boost |
| Slowest neutral leg | 5 × 1 µF / 8.333 µA | 0.6 s | Full travel 5 V, slope approximation. End curvature and switch loss excluded |
| Dual supply packages | 4 × 6 + 5 × 1 + 1 × 5 + 3 × 0.05 + 1 × 6 | 40.15 mA | Per rail, in order of populated types from OPA4197, OPA4191, LM13700, TMUX6112, SSI2164, AD633 |
| Track and reference screen | 4 × 0.625 + 1 × 0.063 + 1 × 1.25 + 1.6 | 5.413 mA | Includes signal dividers as full reference loads and 1.6 mA for bias, detectors and inverter |
| Red lamps | 4 × 2.31 | 9.24 mA | 5.01 V on minimum 2.178 kΩ, all tracks high |
| Logic feed | 7 + 3 + 1.13 × 1 + 0.54 × 4 | 13.29 mA | Regulator IQ, HC switching and threshold reserve, gate pulls, detector and toggle pulls |
| Regulator input | 11.3 − 0.101 × feed | 9.95771 V | 100 Ω +1%, steady state |
| Driver headroom | 11.3 − 5 × (1 + 1.515/100) | 6.22425 V | 100 kΩ destination. Check actual swing and stability |
| Positive rail | 40.15 + 3 + 9.24 + 5.413 + 1.2 + 13.29 + 6 | 78.293 mA | Dual ICs, comparators, lamps, tracks, reference IQ, logic, drive reserve |
| Negative rail | 40.15 + 8 | 48.15 mA | Dual ICs and sink reserve |
| Continuous margin | 96 − higher rail | 17.707 mA | 50 °C fuse screen, excludes faults and inrush |

## Rejection experiment

A leaking dwell capacitor could alter the apparent ramp speed.

At SPEED minimum, PACE zero, compare TOP zero and full. Record 10–90% ramp times, both FLAT widths and total cycle.

Proposed pass condition. High rest increase near ln(25/10) s within 15%. Low rest and each slope time change by under 3%.

## Package audit

256 proposed fitted instances across 217 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| buslogic.ic | 1 logic | — | buslogic.ic.input, buslogic.ic.output |
| busreference.ic | 1 reference | — | busreference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/busreference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontsUP plus wiper, minus E, drive B · 7/6/5 hands/frontsTOP plus wiper, minus E, drive B · 8/9/10 hands/frontsDOWN plus wiper, minus E, drive B · 14/13/12 hands/frontsFLOOR plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/frontkSPEED unity wiper buffer · 7/6/5 hands/frontbAMT unity wiper buffer · 8/9/10 hands/frontiPACE sense follower, local feedback · 14/13/12 send/frontoWAVE plus CV, split feedback at tip and driver | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | 1/2/3 send/frontoFLAT plus CV, split feedback at tip and driver | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| pool.front.cmp.1 | 1/2/3 hands/frontiRESET plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| rearSlow1 | 1/2/3 topRef from + topReftap and − topRef unity feedback · 7/6/5 bottomRef from + bottomReftap and − bottomRef unity feedback · 8/9/10 slow from + slowhalf and − slowsense · 14/13/12 aim from + aimtap and − aim unity feedback | — | rearSlow1VCC, rearSlow1VEE |
| rearSlow2 | 1/2/3 rate from + ratetap and − rate unity feedback · 7/6/5 waveCorecmd from + waveCorecmdtap and − waveCorecmd unity feedback · 8/9/10 waveCoredrive from + waveCorecmd and − waveCoreE · 14/13/12 waveCore from + waveCorecap and − waveCore unity feedback | — | rearSlow2VCC, rearSlow2VEE |
| rearSlow3 | 1/2/3 WAVE from + WAVEtap and − WAVE unity feedback · 7/6/5 highTimer from + highTimercap and − highTimer unity feedback · 8/9/10 highThreshold from + highThresholdtap and − highThreshold unity feedback · 14/13/12 lowTimer from + lowTimercap and − lowTimer unity feedback | — | rearSlow3VCC, rearSlow3VEE |
| rearSlow4 | 1/2/3 lowThreshold from + lowThresholdtap and − lowThreshold unity feedback | 7/6/5 Ground plus, minus follows isolated output · 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | rearSlow4VCC, rearSlow4VEE |
| handsslow1 | 1/2/3 UP from + UP wiper and − UP unity feedback · 7/6/5 TOP from + TOP wiper and − TOP unity feedback · 8/9/10 DOWN from + DOWN wiper and − DOWN unity feedback · 14/13/12 FLOOR from + FLOOR wiper and − FLOOR unity feedback | — | handsslow1VCC, handsslow1VEE |
| timenand1 | 1/2/3 notRESET = NAND(RESET, RESET) · 4/5/6 STOP = NAND(POR, notRESET) · 9/10/8 RUN = NAND(STOP, STOP) · 12/13/11 osc = NAND(tickRC, tickRC) | — | timenand15V |
| timenand2 | 1/2/3 tick = NAND(osc, osc) · 4/5/6 N6 = NAND(notM, notN) · 9/10/8 notN6 = NAND(N6, N6) · 12/13/11 rising = NAND(N6, 5V) | — | timenand25V |
| timenand3 | 1/2/3 N9 = NAND(notM, N) · 4/5/6 notN9 = NAND(N9, N9) · 9/10/8 highRest = NAND(N9, 5V) · 12/13/11 N12 = NAND(M, N) | — | timenand35V |
| timenand4 | 1/2/3 notN12 = NAND(N12, N12) · 4/5/6 falling = NAND(N12, 5V) · 9/10/8 N15 = NAND(M, notN) · 12/13/11 notN15 = NAND(N15, N15) | — | timenand45V |
| timenand5 | 1/2/3 lowRest = NAND(N15, 5V) · 4/5/6 nothighRest = NAND(highRest, highRest) · 9/10/8 notlowRest = NAND(lowRest, lowRest) · 12/13/11 N20 = NAND(nothighRest, notlowRest) | — | timenand55V |
| timenand6 | 1/2/3 N21 = NAND(RUN, N20) · 4/5/6 notN21 = NAND(N21, N21) · 9/10/8 FLAT = NAND(N21, 5V) · 12/13/11 N24 = NAND(RUN, notM) | — | timenand65V |
| timenand7 | 1/2/3 notN24 = NAND(N24, N24) · 4/5/6 notFLAT = NAND(FLAT, FLAT) · 9/10/8 N27 = NAND(RUN, notFLAT) · 12/13/11 notN27 = NAND(N27, N27) | — | timenand75V |
| timenand8 | 1/2/3 N29 = NAND(RUN, highRest) · 4/5/6 N30 = NAND(highRest, highElapsed) · 9/10/8 notN30 = NAND(N30, N30) · 12/13/11 N32 = NAND(RUN, lowRest) | — | timenand85V |
| timenand9 | 1/2/3 N33 = NAND(lowRest, lowElapsed) · 4/5/6 notN33 = NAND(N33, N33) · 9/10/8 N35 = NAND(lowRest, N33) · 12/13/11 notN35 = NAND(N35, N35) | — | timenand95V |
| timenand10 | 1/2/3 notfalling = NAND(falling, falling) · 4/5/6 N38 = NAND(notfalling, N35) · 9/10/8 notN38 = NAND(N38, N38) · 12/13/11 N40 = NAND(N30, notN38) | — | timenand105V |
| timenand11 | 1/2/3 N41 = NAND(rising, atTop) · 4/5/6 notN41 = NAND(N41, N41) · 9/10/8 N43 = NAND(falling, notatFloor) · 12/13/11 notN43 = NAND(N43, N43) | — | timenand115V |
| timenand12 | 1/2/3 N45 = NAND(nothighRest, N43) · 4/5/6 notN45 = NAND(N45, N45) · 9/10/8 N47 = NAND(N41, notN45) | 12/13/11 Both inputs grounded, Y open | timenand125V |
| pathmux1 | 3/1/2 aimleg0 through switch high on notN24 to aimtap · 14/16/15 aimleg1 through switch high on N24 to aimtap · 11/9/10 rateleg0 through switch high on notN24 to ratetap · 6/8/7 rateleg1 through switch high on N24 to ratetap | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 waveCoredump through switch high on STOP to GND · 14/16/15 WAVEleg0 through switch high on notN27 to WAVEtap · 11/9/10 WAVEleg1 through switch high on highRest to WAVEtap · 6/8/7 WAVEleg2 through switch high on lowRest to WAVEtap | — | pathmux2VCC, pathmux2VEE |
| pathmux3 | 3/1/2 WAVEleg3 through switch high on STOP to WAVEtap · 14/16/15 highTimerdump through switch high on N29 to GND · 11/9/10 lowTimerdump through switch high on N32 to GND | 6/8/7 S, SEL and D grounded | pathmux3VCC, pathmux3VEE |
| pathota1 | 1/2/3/4/5/7/8 waveCoreI, diode open, + waveCoregoal, − waveCoresense, I to waveCorecap, buffer input grounded, output open | 16/15/14/13/12/10/9 Inputs at ground, bias, diode, buffers and output open | pathota1VCC, pathota1VEE |
| pathcmp1 | 1/2/3 high open collector, + highA and − highB · 7/6/5 low open collector, + lowA and − lowB | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 highDone open collector, + highDoneA and − highDoneB · 7/6/5 lowDone open collector, + lowDoneA and − lowDoneB | — | pathcmp2VCC |
| timeff1 | 1/2/3/4/5/6 atTopMeta samples high on tick rise. /CLR RUN, /PRE high, complement notatTopMeta · 13/12/11/10/9/8 atTop samples atTopMeta on tick rise. /CLR RUN, /PRE high, complement notatTop | — | timeff15V |
| timeff2 | 1/2/3/4/5/6 atFloorMeta samples low on tick rise. /CLR RUN, /PRE high, complement notatFloorMeta · 13/12/11/10/9/8 atFloor samples atFloorMeta on tick rise. /CLR RUN, /PRE high, complement notatFloor | — | timeff25V |
| timeff3 | 1/2/3/4/5/6 highElapsedMeta samples highDone on tick rise. /CLR RUN, /PRE high, complement nothighElapsedMeta · 13/12/11/10/9/8 highElapsed samples highElapsedMeta on tick rise. /CLR RUN, /PRE high, complement nothighElapsed | — | timeff35V |
| timeff4 | 1/2/3/4/5/6 lowElapsedMeta samples lowDone on tick rise. /CLR RUN, /PRE high, complement notlowElapsedMeta · 13/12/11/10/9/8 lowElapsed samples lowElapsedMeta on tick rise. /CLR RUN, /PRE high, complement notlowElapsed | — | timeff45V |
| timeff5 | 1/2/3/4/5/6 M samples N40 on tick rise. /CLR RUN, /PRE high, complement notM · 13/12/11/10/9/8 N samples N47 on tick rise. /CLR RUN, /PRE high, complement notN | — | timeff55V |
| product1 | 7/8/1/2/4/5 offset = (AMT − GND) × (PACE − GND) / 10 V + GND | — | product1VCC, product1VEE |

## Open evidence

| MPN | Field | Consequence | Next check |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| AD633ARZ | rail transfer | Carrier residual and DC terms uncertain at ±11.3 V | Check all quadrants, feedthrough and swing on protected rails |
| BAT54S,215 | suffix | Packing variant only in listing | Check 12NC against manufacturer |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| BCM857BS,115 | collector transfer | The 2 mA match limit does not bound collector loss at 2 µA | Measure collector versus servo emitter current at 2–310 µA and 10–16 V over temperature |
| CGA5L2C0G1H104J160AA | warm insulation | Unqualified one-second hold | Verify ≥5 GΩ at operating voltage and hot soak, including surface leakage |
| HX PZ2.54-1x3P TP-YQ | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B |
| HYCW-PJ301CM-146B | model | Drawing lacks listing cross-reference | Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | key | Shifted or reversed cable | Confirm pin 1 and shroud with keyed cable |
| IDC2.54-01-05PZS | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| OPA4191IPWR | loop stability | 2.5 MHz typical bandwidth changes loop phase | Measure settling and peaking at maximum pole frequency and cable capacitance |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |

## Outside the fitted total

| Category | Item | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 |
| finish | Black jack nuts | 2 |
| finish | Red jack nuts | 2 |
| finish | Silver 6 × 9 × 0.5 mm washers | 4 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
