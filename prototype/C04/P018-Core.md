# P018-Core · Charge Beats

Feed unrelated clocks to A and B. Set LEAK low and weigh B until it completes two A packets.

**Physical hold. Hardware tests NOT RUN.** [Transfer, timing and evidence](engineering.md#p018) · [Grouped parts](P018-Core-bom.md) · [Single-instance ledger](P018-Core.csv)

## Playing states

| Condition | Behavior |
| --- | --- |
| Timing | Each fresh rising edge starts a nominal 700 µs current packet. Equal timing values on two independent sections allow overlap. A and B add at a virtual ground. LEVEL rises until the buffered mean of LINE and +5 V is crossed. FIRE then runs about 7 ms, dumps both currents and discharges the common store. Require ≥10 ms between hits on one lane, low ≥0.5 ms. No queued hits. Both current cells sink during their own packet. Use two positive weights and a common trip. |
| Startup | RC power-on clear holds LEVEL near zero. Wait for both inputs low before testing. A high through clear cannot clock an edge register. Ignore initial outputs for at least 500 ms. |
| Reset | RESET holds clear and discharge. New requests stay blocked through FIRE. Clear any packet already started on external reset. |
| Simultaneous | RESET wins over FIRE, then active discharge wins over new edges. Otherwise add currents algebraically. Coincidence inside propagation delay can deliver a partial packet. Measure overshoot. |
| Clipping | At zero LEAK only parasitics remain. At full LEAK the LEVEL follower drives 1 MΩ back to virtual ground. A comparator fault can rail the integrator. Reset before reuse. |
| Inactive | With no inputs LEVEL decays or holds. An already high lane cannot fire twice. |
| Failure | A held B or residual charge might cross twice. Disregard output on rail loss, overload or timing violation. |
| Recovery | Remove the fault, discharge supplies, restore both rails and verify idle and the first new transition before repatching. |
| Impedance | Wipers and input protection stay on front. Sensitive timing nodes and summing junctions stay on engine. Cross buffered controls and logic. Check common return at peak lamp current. |
| Depth with cable | Two boards. 10 mm front offset and 12 mm stack. Estimate 43.3 mm plugged, about 53 mm including bend. Allow 5 mm more pending cable and engagement checks. |

## Playing surface

Legends preserve the source labels. Toggle captions run from open to grounded sense. Verify lever orientation before printing.

| Source | Legend | Role | Priority | Action | Span | Normal | Load | Lamp or throws | Part | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kLINE | LINE | continuous | live | Fire threshold | 2.5…5 V | As set, clockwise increases | Buffered wiper | — | PTV09A-4025F-B104 | kLINE.panel |
| sAMTA | AMTA | unipolar fader | live | Weight lane A | 0…≈1.71 V per hit | As set, upward increases | Buffered wiper | Integral red follows wiper, L open | PTL30-10R0-103B2 | sAMTA.panel |
| sAMTB | AMTB | unipolar fader | live | Weight lane B | 0…≈1.71 V per hit | As set, upward increases | Buffered wiper | Integral red follows wiper, L open | PTL30-10R0-103B2 | sAMTB.panel |
| sLEAK | LEAK | unipolar fader | live | Drain stored charge | off…100 ms nominal time constant | As set, upward increases | Buffered wiper | Red shows drainage demand | PTL30-10R0-103B2 | partsLEAK |
| iA | A | input | patch | Deliver one A packet | 0…5 V, ≤0.8 low, ≥2.2 high | 0 V | 100 kΩ shunt plus 100 kΩ receiver leg | — | HYCW-PJ301CM-146B | iA.panel |
| iB | B | input | patch | Deliver one B packet | 0…5 V, ≤0.8 low, ≥2.2 high | 0 V | 100 kΩ shunt plus 100 kΩ receiver leg | — | HYCW-PJ301CM-146B | iB.panel |
| iRESET | RESET | input | patch | Discharge and inhibit counting | 0…5 V, ≤0.8 low, ≥2.2 high | 0 V | 100 kΩ shunt plus 100 kΩ receiver leg | — | HYCW-PJ301CM-146B | iRESET.panel |
| oLEVEL | LEVEL | output | patch | Buffered capacitor voltage | 0…5 V nominal | Zero on clear, then analog state | ≥100 kΩ with ≤10 nF | — | HYCW-PJ301CM-146B | oLEVEL.panel |
| oFIRE | FIRE | output | patch | Mark crossing and blank both lanes | 0/5 V source | Low until asserted | ≥100 kΩ with ≤10 nF | — | HYCW-PJ301CM-146B | oFIRE.panel |

## Signal flow

```mermaid
flowchart LR
  rack["engine · power · rack"]
  hands["front · mixed · hands"]
  path["engine · analog · path"]
  time["engine · mixed · time"]
  send["front · analog · send"]
  rack -->|"VCC, GND, 5V · power"| time
  rack -->|"VCC, VEE, GND, 5V, +REF, CREF · supply and bias"| path
  rack -->|"VCC, VEE, GND, 5V, CREF, +REF · supply"| hands
  hands -->|"VCC, VEE, GND · supply"| send
  hands -->|"A, B, RESET · 5 V edge"| time
  hands -->|"LINE, AMTA, AMTB, LEAK · buffered control"| path
  path -->|"LEVEL · DC"| send
  time -->|"FIRE · logic"| send
  send -->|"LEVEL before tip stage · track drive"| hands
  path -->|"above · 5 V comparator"| time
  time -->|"charge, dump, reset · 5 V enables"| path
```

| Block | Responsibility | Implementation | Parts |
| --- | --- | --- | --- |
| rack | Derive protected rails | Shrouded input, two diode/PTC paths, logic regulator and precision reference | 27 |
| hands | Read LINE, AMTA, AMTB, LEAK, A, B, RESET | Ground normals, buffered tracks, lamp servos and hysteretic edge receivers | 43 |
| path | Sum signed currents and bleed stored charge | OTA pair with dump switches, virtual ground store and threshold detection | 35 |
| time | Admit edge packets outside reset | Schmitt gates, positive-edge registers and non-retriggerable dual timers | 42 |
| send | Drive LEVEL, FIRE | Unity gate buffers and split feedback DC driver | 11 |

| Pair | Ends | Contacts |
| --- | --- | --- |
| mate2 | mate2.plug ↔ mate2.socket | VCC, VEE, GND |
| mate5 | mate5.plug ↔ mate5.socket | 5V, CREF, +REF |
| mate9 | mate9.plug ↔ mate9.socket | A, B, RESET |
| mate12 | mate12.plug ↔ mate12.socket | LINE, AMTA, AMTB |
| mate15 | mate15.plug ↔ mate15.socket | LEAK, NC, NC |
| mate16 | mate16.plug ↔ mate16.socket | LEVEL, NC, NC |
| mate17 | mate17.plug ↔ mate17.socket | FIRE, NC, NC |

## Calculated limits

| Quantity | Calculation | Prediction | Assumptions |
| --- | --- | --- | --- |
| Unreset trial | 0.75 + 0.75 + 1.25 | 2.75 V | Calibrated packet sizes, no leak |
| Lamp ceiling | 3 × 2.31 | 6.93 mA | All faders at full voltage |
| Reference output | 3 × 0.626 + 1 × 0.063 + 1.3 | 3.241 mA | Allow all tracks, inverter and auxiliary loads even if a follower supplies a track |
| Logic feed | 7 + 3 × 1.13 + 2 × 0.54 + 2 | 13.47 mA | Regulator overhead, gate and other pull-ups, divider and switching reserve |
| Bipolar devices | 5 × 6 + 2 × 0.05 + 1 × 5 | 35.1 mA | Per rail for quad amplifiers, switches and dual OTAs |
| Positive rail | 35.1 + 3 + 3.241 + 1.2 + 6.93 + 13.47 + 0 + 6 | 68.941 mA | Bipolar devices, comparators, reference load and overhead, lamps, logic, processor input and signal reserve |
| Negative rail magnitude | 35.1 + 8 | 43.1 mA | Bipolar devices plus return reserve |

## Rejection experiment

A held B or residual charge might cross twice.

Trim LINE to 2.5 V, A packets to 0.75 V and B to 1.25 V by measured steps. Send A, A, B 20 ms apart. Hold B 1 s.

Pass condition. One FIRE during B. LEVEL below 50 mV by the end of blanking. No second FIRE until a new rising edge.

## Channel allocation

158 proposed fitted parts. Assembly route unresolved on all 119 groups. Further sourcing or qualification gaps on C151161, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626. See ledger for specific limits and resolution.

| Package | MPN | Allocated pin groups | Parked pin groups | Bypass |
| --- | --- | --- | --- | --- |
| logic.ic | UA78L05ACDR | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | REF5050AIDGKR | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | OPA4197IPWR | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | OPA4197IPWR | 1/2/3 hands/kLINE unity wiper buffer · 7/6/5 hands/sAMTA plus wiper, minus E, drive B · 8/9/10 hands/sAMTB plus wiper, minus E, drive B · 14/13/12 send/oLEVEL plus CV, split feedback at tip and driver | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | OPA4197IPWR | 1/2/3 send/oFIRE plus audio, unity feedback before limit | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | LM393BIPWR | 1/2/3 hands/iA plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 hands/iB plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| pool.front.cmp.2 | LM393BIPWR | 1/2/3 hands/iRESET plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.2.VCC |
| handsamp1 | OPA4197IPWR | 1/2/3 AMTA from + AMTA wiper and − AMTA unity feedback · 7/6/5 AMTB from + AMTB wiper and − AMTB unity feedback · 8/9/10 LEAK B from + LEAK wiper and − LEAK E · 14/13/12 LEAK from + LEAK wiper and − LEAK unity feedback | — | handsamp1VCC, handsamp1VEE |
| timenand1 | SN74HC132PWR | 1/2/3 notRESET = NAND(RESET, RESET) · 4/5/6 STOP = NAND(POR, notRESET) · 9/10/8 RUN = NAND(STOP, STOP) · 12/13/11 N4 = NAND(RUN, notFIRE) | — | timenand15V |
| timenand2 | SN74HC132PWR | 1/2/3 N5 = NAND(above, above) · 4/5/6 aboveClean = NAND(N5, N5) · 9/10/8 notFIREackRC = NAND(FIREackRC, FIREackRC) · 12/13/11 FIREack = NAND(notFIREackRC, notFIREackRC) | — | timenand25V |
| timenand3 | SN74HC132PWR | 1/2/3 notFIREack = NAND(FIREack, FIREack) · 4/5/6 N10 = NAND(RUN, notFIREack) · 9/10/8 notN10 = NAND(N10, N10) · 12/13/11 N12 = NAND(A, A) | — | timenand35V |
| timenand4 | SN74HC132PWR | 1/2/3 AClean = NAND(N12, N12) · 4/5/6 notpacketAackRC = NAND(packetAackRC, packetAackRC) · 9/10/8 packetAack = NAND(notpacketAackRC, notpacketAackRC) · 12/13/11 notN4 = NAND(N4, N4) | — | timenand45V |
| timenand5 | SN74HC132PWR | 1/2/3 notpacketAack = NAND(packetAack, packetAack) · 4/5/6 N18 = NAND(notN4, notpacketAack) · 9/10/8 notN18 = NAND(N18, N18) · 12/13/11 N20 = NAND(RUN, notN18) | — | timenand55V |
| timenand6 | SN74HC132PWR | 1/2/3 notN20 = NAND(N20, N20) · 4/5/6 N22 = NAND(packetA, notN4) · 9/10/8 notN22 = NAND(N22, N22) · 12/13/11 N24 = NAND(B, B) | — | timenand65V |
| timenand7 | SN74HC132PWR | 1/2/3 BClean = NAND(N24, N24) · 4/5/6 notpacketBackRC = NAND(packetBackRC, packetBackRC) · 9/10/8 packetBack = NAND(notpacketBackRC, notpacketBackRC) · 12/13/11 notpacketBack = NAND(packetBack, packetBack) | — | timenand75V |
| timenand8 | SN74HC132PWR | 1/2/3 N29 = NAND(notN4, notpacketBack) · 4/5/6 notN29 = NAND(N29, N29) · 9/10/8 N31 = NAND(RUN, notN29) · 12/13/11 notN31 = NAND(N31, N31) | — | timenand85V |
| timenand9 | SN74HC132PWR | 1/2/3 N33 = NAND(packetB, notN4) · 4/5/6 notN33 = NAND(N33, N33) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand95V |
| pathamp1 | OPA4197IPWR | 1/2/3 tripDrive from + tripDriveNode and − tripDrive unity feedback · 7/6/5 LEVEL from + GND and − LEVELSum | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp1VCC, pathamp1VEE |
| pathcmp1 | LM393BIPWR | 1/2/3 above open collector, + LEVEL and − tripDrive | 7/6/5 plus ground, minus +REF, output isolated | pathcmp1VCC |
| timeff1 | SN74HC74PWR | 1/2/3/4/5/6 FIREReq samples 5V on aboveClean rise. /CLR notN10, /PRE high, complement notFIREReq · 13/12/11/10/9/8 packetAReq samples 5V on AClean rise. /CLR notN20, /PRE high, complement notpacketAReq | — | timeff15V |
| timeff2 | SN74HC74PWR | 1/2/3/4/5/6 packetBReq samples 5V on BClean rise. /CLR notN31, /PRE high, complement notpacketBReq | 13/12/11/10/9/8 D and clock grounded, preset and clear high, outputs open | timeff25V |
| timetime1 | CD74HC221M96 | 13/1/2/3/14/15 FIRE on FIREReq rise at B, A low, /CLR RUN, inverse notFIRE · 5/9/10/11/6/7 packetA on packetAReq rise at B, A low, /CLR RUN, inverse notpacketA | — | timetime15V |
| timetime2 | CD74HC221M96 | 13/1/2/3/14/15 packetB on packetBReq rise at B, A low, /CLR RUN, inverse notpacketB | 5/9/10/11/6/7 A, B, clear low. Outputs and RC pins isolated | timetime25V |
| pathmux1 | TMUX6112PWR | 3/1/2 LEVELreset through switch high on N4 to LEVELSum · 14/16/15 ACurrent through switch high on notN22 to LEVELSum · 11/9/10 ACurrent through switch high on N22 to GND · 6/8/7 BCurrent through switch high on notN33 to LEVELSum | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | TMUX6112PWR | 3/1/2 BCurrent through switch high on N33 to GND | 14/16/15 S, SEL and D grounded · 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux2VCC, pathmux2VEE |
| pathota1 | LM13700MX/NOPB | 1/2/3/4/5/7/8 A Iabc, diode and buffers open, Aplus and Aminus to ACurrent · 16/15/14/13/12/10/9 B Iabc, diode and buffers open, Bplus and Bminus to BCurrent | — | pathota1VCC, pathota1VEE |

## Separate finishing obligations

| Category | Item | Quantity | Controls |
| --- | --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 1 | kLINE |
| finish | Black jack nuts | 3 | iA, iB, iRESET |
| finish | Red jack nuts | 2 | oLEVEL, oFIRE |
| finish | Silver 6 × 9 × 0.5 mm washers | 5 | iA, iB, iRESET, oLEVEL, oFIRE |
| mechanical | Grounded 3U panel, selected alternative only | 1 | — |
| mechanical | 12 mm M3 loose stack posts | 4 | — |
| mechanical | M3 stack fasteners | 8 | — |
| mechanical | Rack fasteners, two diagonal | 2 | — |
| lead | Keyed rack power ribbon | 1 | — |
