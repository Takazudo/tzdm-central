# P019-Core · Rest Punctuation

Use GAP to mark the missing beat, QUIET to hold an effect and BACK to accent the return. Sweep EDIT around a centred DEPTH.

**Physical hold. Hardware tests NOT RUN.** [Transfer, timing and evidence](engineering.md#p019) · [Grouped parts](P019-Core-bom.md) · [Single-instance ledger](P019-Core.csv)

## Playing states

| Condition | Behavior |
| --- | --- |
| Timing | TRIG clocks one 7 ms blank. Sample prior QUIET on its rising edge, delay the quiet clear by a Schmitt stage, then restart the ramp. Latch QUIET and emit GAP once when the ramp exceeds (WAIT + DEPTH × EDIT + CREF)/3. Gate the current to ground until the next attack. BACK requires a sampled high quiet state. Keep trigger spacing at least 20 ms and allow 0.5 ms low. The first post-rest attack also clocks an independent reply shaper. WIDTH remains live until each cue ends. A closed window cannot reopen before another start. |
| Startup | Start disarmed. Hold silence ramp discharged until a fresh TRIG and suppress pulse outputs until RUN. Disregard the first 0.5 s. Ignore initial outputs for at least 500 ms. |
| Reset | Each accepted attack resets the silence timer. The first returning attack also removes QUIET and starts BACK. Power-cycle for full clear. |
| Simultaneous | An already established QUIET produces BACK even if GAP is still high. Inside ±50 µs around the threshold the quiet transition and capture can race. Either ordering needs bench review. Reject double responses. |
| Clipping | Continuous WAIT and EDIT move the threshold during a rest, even across the current ramp. A latched rest persists if the threshold rises. Outside ±1 V EDIT the minimum threshold can vanish. |
| Inactive | No trigger since power-up means no quiet output. Open EDIT leaves the signed control ineffective. |
| Failure | Sampling QUIET during its clear can duplicate or suppress BACK. Disregard output on rail loss, overload or timing violation. |
| Recovery | Remove the fault, discharge supplies, restore both rails and verify idle and the first new transition before repatching. |
| Impedance | Wipers and input protection stay on front. Sensitive timing nodes and summing junctions stay on engine. Cross buffered controls and logic. Check common return at peak lamp current. |
| Depth with cable | Two boards. 10 mm front offset and 12 mm stack. Estimate 43.3 mm plugged, about 53 mm including bend. Allow 5 mm more pending cable and engagement checks. |

## Playing surface

Legends preserve the source labels. Toggle captions run from open to grounded sense. Verify lever orientation before printing.

| Source | Legend | Role | Priority | Action | Span | Normal | Load | Lamp or throws | Part | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iTRIG | TRIG | input | patch | Restart silence timing and acknowledge QUIET | 0…5 V, ≤0.8 low, ≥2.2 high | 0 V | 100 kΩ shunt plus 100 kΩ receiver leg | — | HYCW-PJ301CM-146B | iTRIG.panel |
| iEDIT | EDIT | input | patch | Modulate the silence threshold via DEPTH | −1…+1 V | 0 V | 1 MΩ | — | HYCW-PJ301CM-146B | iEDIT.panel |
| oGAP | GAP | output | patch | First silence crossing | 0/5 V source | Low until asserted | ≥100 kΩ with ≤10 nF | — | HYCW-PJ301CM-146B | oGAP.panel |
| oQUIET | QUIET | output | patch | Hold throughout a detected rest | 0/5 V source | Low until asserted | ≥100 kΩ with ≤10 nF | — | HYCW-PJ301CM-146B | oQUIET.panel |
| oBACK | BACK | output | patch | First returning attack | 0/5 V source | Low until asserted | ≥100 kΩ with ≤10 nF | — | HYCW-PJ301CM-146B | oBACK.panel |
| sWAIT | WAIT | unipolar fader | live | Silence threshold at zero edit | ≈58…209 ms | As set, upward increases | Buffered wiper | Integral red follows wiper, L open | PTL30-10R0-103B2 | sWAIT.panel |
| sWIDTH | WIDTH | unipolar fader | secondary | Pulse length | ≈3.1…14.1 ms | As set, upward increases | Buffered wiper | Integral red follows wiper, L open | PTL30-10R0-103B2 | sWIDTH.panel |
| bDEPTH | DEPTH | centre click | live | Scale and invert EDIT | −1…0…+1 | Centre detent nominal zero | Buffered wiper | — | PTV09A-4225F-B103 | partbDEPTH |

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
  hands -->|"TRIG · 5 V edge"| time
  hands -->|"WAIT, WIDTH, DEPTH · buffered control"| path
  time -->|"GAP, QUIET, BACK · logic"| send
  time -->|"ramp reset, steering and pulse starts · 5 V logic"| path
  path -->|"silenceTrip, width windows · 5 V comparator"| time
```

| Block | Responsibility | Implementation | Parts |
| --- | --- | --- | --- |
| rack | Derive protected rails | Shrouded input, two diode/PTC paths, logic regulator and precision reference | 27 |
| hands | Read TRIG, EDIT, WAIT, WIDTH, DEPTH | Ground normals, buffered tracks, lamp servos and hysteretic edge receivers | 35 |
| path | Measure silence and shape each reply | Mirror-biased OTA ramp, window comparators and reset switches | 46 |
| time | Store quiet until the next hit | Schmitt gates, positive-edge registers and non-retriggerable dual timers | 52 |
| send | Drive GAP, QUIET, BACK | Unity gate buffers | 7 |

| Pair | Ends | Contacts |
| --- | --- | --- |
| mate2 | mate2.plug ↔ mate2.socket | VCC, VEE, GND |
| mate5 | mate5.plug ↔ mate5.socket | 5V, CREF, +REF |
| mate9 | mate9.plug ↔ mate9.socket | TRIG, NC, NC |
| mate10 | mate10.plug ↔ mate10.socket | WAIT, WIDTH, DEPTH |
| mate13 | mate13.plug ↔ mate13.socket | GAP, QUIET, BACK |

## Calculated limits

| Quantity | Calculation | Prediction | Assumptions |
| --- | --- | --- | --- |
| Quiet interval | 450 − 200 | 250 ms | Nominal calibrated WAIT |
| Lamp ceiling | 2 × 2.31 | 4.62 mA | All faders at full voltage |
| Reference output | 2 × 0.626 + 0 × 0.063 + 1.3 | 2.552 mA | Allow all tracks, inverter and auxiliary loads even if a follower supplies a track |
| Logic feed | 7 + 1 × 1.13 + 4 × 0.54 + 2 | 12.29 mA | Regulator overhead, gate and other pull-ups, divider and switching reserve |
| Bipolar devices | 6 × 6 + 2 × 0.05 + 1 × 5 | 41.1 mA | Per rail for quad amplifiers, switches and dual OTAs |
| Positive rail | 41.1 + 3 + 2.552 + 1.2 + 4.62 + 12.29 + 0 + 6 | 70.762 mA | Bipolar devices, comparators, reference load and overhead, lamps, logic, processor input and signal reserve |
| Negative rail magnitude | 41.1 + 8 | 49.1 mA | Bipolar devices plus return reserve |

## Rejection experiment

Sampling QUIET during its clear can duplicate or suppress BACK.

Calibrate WAIT to 200 ms. Strike every 100 ms, leave 450 ms after the last and resume. Sweep a return across timeout in 10 µs increments.

Pass condition. One GAP at 200 ±5 ms, QUIET until 450 ms, one BACK on return. No startup or continuing-hit accents. Document the collision aperture.

## Channel allocation

167 proposed fitted parts. Assembly route unresolved on all 143 groups. Further sourcing or qualification gaps on C105887, C151161, C155248, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626. See ledger for specific limits and resolution.

| Package | MPN | Allocated pin groups | Parked pin groups | Bypass |
| --- | --- | --- | --- | --- |
| logic.ic | UA78L05ACDR | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | REF5050AIDGKR | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | OPA4197IPWR | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.cmp.1 | LM393BIPWR | 1/2/3 hands/iTRIG plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| pool.front.amp.1 | OPA4197IPWR | 1/2/3 hands/iEDIT sense follower, local feedback · 7/6/5 send/oGAP plus audio, unity feedback before limit · 8/9/10 send/oQUIET plus audio, unity feedback before limit · 14/13/12 send/oBACK plus audio, unity feedback before limit | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | OPA4197IPWR | 1/2/3 hands/sWAIT plus wiper, minus E, drive B · 7/6/5 hands/sWIDTH plus wiper, minus E, drive B | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsamp1 | OPA4197IPWR | 1/2/3 WAIT from + WAIT wiper and − WAIT unity feedback · 7/6/5 WIDTH from + WIDTH wiper and − WIDTH unity feedback · 8/9/10 inverseEdit from + GND and − editNull · 14/13/12 DEPTH from + DEPTH wiper and − DEPTH unity feedback | — | handsamp1VCC, handsamp1VEE |
| timenand1 | SN74HC132PWR | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 STOP = NAND(POR, 5V) · 9/10/8 RUN = NAND(STOP, STOP) · 12/13/11 N4 = NAND(TRIG, TRIG) | — | timenand15V |
| timenand2 | SN74HC132PWR | 1/2/3 TRIGClean = NAND(N4, N4) · 4/5/6 nothitackRC = NAND(hitackRC, hitackRC) · 9/10/8 hitack = NAND(nothitackRC, nothitackRC) · 12/13/11 nothitack = NAND(hitack, hitack) | — | timenand25V |
| timenand3 | SN74HC132PWR | 1/2/3 N9 = NAND(RUN, nothitack) · 4/5/6 notN9 = NAND(N9, N9) · 9/10/8 N11 = NAND(armed, nothit) · 12/13/11 notlateHitRC = NAND(lateHitRC, lateHitRC) | — | timenand35V |
| timenand4 | SN74HC132PWR | 1/2/3 lateHit = NAND(notlateHitRC, notlateHitRC) · 4/5/6 notlateHit = NAND(lateHit, lateHit) · 9/10/8 N15 = NAND(RUN, notlateHit) · 12/13/11 notN15 = NAND(N15, N15) | — | timenand45V |
| timenand5 | SN74HC132PWR | 1/2/3 notN11 = NAND(N11, N11) · 4/5/6 N18 = NAND(notQUIET, notN11) · 9/10/8 notN18 = NAND(N18, N18) · 12/13/11 N20 = NAND(silenceTrip, silenceTrip) | — | timenand55V |
| timenand6 | SN74HC132PWR | 1/2/3 silenceTripClean = NAND(N20, N20) · 4/5/6 notGAPwide = NAND(GAPwide, GAPwide) · 9/10/8 N23 = NAND(notGAPstart, notGAPwide) · 12/13/11 notGAParmRC = NAND(GAParmRC, GAParmRC) | — | timenand65V |
| timenand7 | SN74HC132PWR | 1/2/3 GAParm = NAND(notGAParmRC, notGAParmRC) · 4/5/6 N26 = NAND(N23, RUN) · 9/10/8 notN26 = NAND(N26, N26) · 12/13/11 noGAP = NAND(GAPwide, GAPactive) | — | timenand75V |
| timenand8 | SN74HC132PWR | 1/2/3 GAP = NAND(noGAP, noGAP) · 4/5/6 notreadAnswerRC = NAND(readAnswerRC, readAnswerRC) · 9/10/8 readAnswer = NAND(notreadAnswerRC, notreadAnswerRC) · 12/13/11 N32 = NAND(answer, readAnswer) | — | timenand85V |
| timenand9 | SN74HC132PWR | 1/2/3 notN32 = NAND(N32, N32) · 4/5/6 notBACKwide = NAND(BACKwide, BACKwide) · 9/10/8 N35 = NAND(notBACKstart, notBACKwide) · 12/13/11 notBACKarmRC = NAND(BACKarmRC, BACKarmRC) | — | timenand95V |
| timenand10 | SN74HC132PWR | 1/2/3 BACKarm = NAND(notBACKarmRC, notBACKarmRC) · 4/5/6 N38 = NAND(N35, RUN) · 9/10/8 notN38 = NAND(N38, N38) · 12/13/11 noBACK = NAND(BACKwide, BACKactive) | — | timenand105V |
| timenand11 | SN74HC132PWR | 1/2/3 BACK = NAND(noBACK, noBACK) | 4/5/6 Both inputs grounded, Y open · 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand115V |
| timeff1 | SN74HC74PWR | 1/2/3/4/5/6 hitReq samples 5V on TRIGClean rise. /CLR notN9, /PRE high, complement nothitReq · 13/12/11/10/9/8 armed samples 5V on hit rise. /CLR RUN, /PRE high, complement notarmed | — | timeff15V |
| timeff2 | SN74HC74PWR | 1/2/3/4/5/6 answer samples QUIET on hit rise. /CLR RUN, /PRE high, complement notanswer · 13/12/11/10/9/8 QUIET samples armed on silenceTripClean rise. /CLR notN15, /PRE high, complement notQUIET | — | timeff25V |
| timeff3 | SN74HC74PWR | 1/2/3/4/5/6 GAPactive samples 5V on GAParm rise. /CLR notN26, /PRE high, complement notGAPactive · 13/12/11/10/9/8 BACKactive samples 5V on BACKarm rise. /CLR notN38, /PRE high, complement notBACKactive | — | timeff35V |
| timetime1 | CD74HC221M96 | 13/1/2/3/14/15 hit on hitReq rise at B, A low, /CLR RUN, inverse nothit · 5/9/10/11/6/7 GAPstart on QUIET rise at B, A low, /CLR RUN, inverse notGAPstart | — | timetime15V |
| timetime2 | CD74HC221M96 | 13/1/2/3/14/15 BACKstart on notN32 rise at B, A low, /CLR RUN, inverse notBACKstart | 5/9/10/11/6/7 A, B, clear low. Outputs and RC pins isolated | timetime25V |
| pathamp1 | OPA4197IPWR | 1/2/3 half from + halfNode and − half unity feedback · 7/6/5 duration from + durationNode and − duration unity feedback · 8/9/10 floorRef from + CREF and − floorRef unity feedback · 14/13/12 waitLevel from + waitLevelNode and − waitLevel unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | OPA4197IPWR | 1/2/3 silence from + GND and − silenceSum | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp2VCC, pathamp2VEE |
| pathota1 | LM13700MX/NOPB | 1/2/3/4/5/7/8 silence Iabc from mirror, diode and buffers open, silenceplus and silenceminus to silenceCurrent | 16/15/14/13/12/10/9 Inputs at ground, bias, diode, buffers and output open | pathota1VCC, pathota1VEE |
| pathmux1 | TMUX6112PWR | 3/1/2 silencereset through switch high on N11 to silenceSum · 14/16/15 silenceCurrent through switch high on notN18 to silenceSum · 11/9/10 silenceCurrent through switch high on N18 to GND · 6/8/7 GAPlow through switch high on GAPstart to GND | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | TMUX6112PWR | 3/1/2 BACKlow through switch high on BACKstart to GND | 14/16/15 S, SEL and D grounded · 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux2VCC, pathmux2VEE |
| pathcmp1 | LM393BIPWR | 1/2/3 silenceTrip open collector, + silence and − waitLevel · 7/6/5 GAPwide open collector, + duration and − GAPRC | — | pathcmp1VCC |
| pathcmp2 | LM393BIPWR | 1/2/3 BACKwide open collector, + duration and − BACKRC | 7/6/5 plus ground, minus +REF, output isolated | pathcmp2VCC |

## Separate finishing obligations

| Category | Item | Quantity | Controls |
| --- | --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 1 | bDEPTH |
| finish | Black jack nuts | 2 | iTRIG, iEDIT |
| finish | Red jack nuts | 3 | oGAP, oQUIET, oBACK |
| finish | Silver 6 × 9 × 0.5 mm washers | 5 | iTRIG, iEDIT, oGAP, oQUIET, oBACK |
| mechanical | Grounded 3U panel, selected alternative only | 1 | — |
| mechanical | 12 mm M3 loose stack posts | 4 | — |
| mechanical | M3 stack fasteners | 8 | — |
| mechanical | Rack fasteners, two diagonal | 2 | — |
| lead | Keyed rack power ribbon | 1 | — |
