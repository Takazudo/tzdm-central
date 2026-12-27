# P072-Core · Selective Redraw

Clock +1 V then +4 V into SOURCE with the faders crossed at 2 and 0.5 V. Listen for the second note at SPARE.

**Physical hold · tests NOT RUN.** One instrument with either panel. [Electrical assumptions](engineering.md#p072) · [Proposed parts](P072-Core-bom.md) · [Expanded CSV](P072-Core.csv)

## Signal flow

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  path["engine · path · mixed"]
  time["engine · time · logic"]
  send["front · send · analog"]
  rack -->|"VCC, VEE, GND, 5V, +REF, -REF, CREF · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC, VEE, GND, 5V, +REF, -REF, CREF · supply"| path
  rack -->|"5V GND · supply"| time
  time -->|"Capture, guard, copy, selection, clear · logic"| path
  path -->|"window decisions, sign and optional age · collector logic"| time
  hands -->|"SLEW, MIN, GND, MAX · control"| path
  hands -->|"TRIG, GND · gate"| time
  path -->|"DRAW, GND · switched normal"| hands
  hands -->|"SOURCE, GND · input"| path
  path -->|"KEPT, SPARE, GND · CV"| send
  time -->|"MISS, GND · logic"| send
```

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Supply the two boards | Series Schottky and PTC, reservoirs, 5 V regulator, precision positive reference and inverter | 28 |
| hands | Read SLEW, MIN, MAX, TRIG, SOURCE | Protected followers, metered sliders and switch conditioning as listed | 33 |
| path | Separate the accepted stream from its rejected complement | Three isolated voltage stores, signed subtractor, polarity steering, two threshold decisions and a separate current follower | 86 |
| time | Arbitrate Capture, guard, copy, selection, clear | RC power clear and Schmitt NAND logic with registered decisions and timed events | 60 |
| send | Drive KEPT, SPARE, MISS | Split DC feedback on CV and simple series isolation on logic | 15 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | 5V, +REF, -REF |
| mate6 | mate6.plug ↔ mate6.socket | CREF, NC, NC |
| mate12 | mate12.plug ↔ mate12.socket | SLEW, MIN, GND |
| mate15 | mate15.plug ↔ mate15.socket | MAX, GND, NC |
| mate17 | mate17.plug ↔ mate17.socket | TRIG, GND, NC |
| mate19 | mate19.plug ↔ mate19.socket | DRAW, GND, NC |
| mate21 | mate21.plug ↔ mate21.socket | SOURCE, GND, NC |
| mate23 | mate23.plug ↔ mate23.socket | KEPT, SPARE, GND |
| mate26 | mate26.plug ↔ mate26.socket | MISS, GND, NC |

## Playing states

Read against the old retained cell. Latch the decision before opening either destination. Require stable endpoints during the read.

| Condition | Response |
| --- | --- |
| Timing | Rising edges up to 20 Hz. Nominal 2.618 ms capture, 262 µs wait, 262 µs decision guard and 2.618 ms copy. Ignore busy clocks. |
| Startup | Apply both rails with gates low. Allow 5 s for bias and initial state. Discard partial cycles. |
| Reset | Clear the candidate, retained and spare cells. Start from a zero comparison. Allow the moving output to settle. |
| Simultaneous | Read against the old retained cell. Latch the decision before opening either destination. Require stable endpoints during the read. |
| Clipping | Use ±4 V candidates. An 8 V jump cannot fit a 5 V window. Inside 50 mV of either endpoint repeatability is open. |
| Inactive | A rejection leaves the accepted cell isolated. A success leaves SPARE floating on its own buffered capacitor. |
| Failure | A write could erase its own comparison. A rail dip invalidates the state. |
| Recovery | Remove the offending input or load. Discharge both rails and POR before restart. Verify the initial state and repeat the test. |
| Impedance | Keep capacitors, summing nodes and thresholds on engine, raw wipers and jack protection on front. Only conditioned signals and named normals cross. |
| Depth with cable | Two boards. Allow 53 mm with cable plus 5 mm provisional clearance. Confirm bend, shroud, internal height and 12 mm mate engagement. |

## Panel interface

Original legend retained for each ID. Toggle order is open then grounded.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kSLEW | SLEW | continuous | secondary | Slow KEPT after its comparison memory updates | 0…5 V | As set, clockwise increases | Buffered wiper | — | kSLEW.panel |
| sMIN | MIN | unipolar fader | live | First endpoint of the permitted jump, either endpoint can be lower | 0…5 V | As set, up increases | Buffered wiper | Red meter follows travel, dark to 2.3 mA. No CV or event indication | sMIN.panel |
| sMAX | MAX | unipolar fader | live | Second endpoint of the permitted jump, either endpoint can be higher | 0…5 V | As set, up increases | Buffered wiper | Red meter follows travel, dark to 2.3 mA. No CV or event indication | sMAX.panel |
| iTRIG | TRIG | input | patch | Request one new candidate on a rising edge | 0/5 V, ≤0.8 low and ≥2.2 high | 0 V | 100 kΩ shunt and 100 kΩ series to detector | — | iTRIG.panel |
| iSOURCE | SOURCE | input | patch | Replace internal white voltage even with a grounded plug | ±4 V | DRAW | 1 MΩ shunt | — | iSOURCE.panel |
| oKEPT | KEPT | output | patch | Glide to the last accepted voltage | ±4 V nominal | Driven, TN open | ≥100 kΩ and ≤10 nF, DC feedback | — | oKEPT.panel |
| oSPARE | SPARE | output | patch | Hold the last rejected voltage without glide | ±4 V nominal | Driven, TN open | ≥100 kΩ and ≤10 nF, DC feedback | — | oSPARE.panel |
| oMISS | MISS | output | patch | Pulse for the rejected write aperture only | 0/5 V nominal | Driven, TN open | ≥100 kΩ and ≤1 nF, 1.5 kΩ isolated | — | oMISS.panel |

## Calculated limits

[Review calculations and rejection limits](review.md#p072)

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Rejected magnitude | (4 − 1) × 1000 / 1001.62 | 2.9951479 V | First step accepted from zero, nominal switch and 1 MΩ bleed |
| Residual on 8 V step | 8000 exp(−1700 / ((1.515 + 0.36) × 105)) | 1.422 mV | 1.7 ms minimum required aperture, 105 nF and conditional 360 Ω switch |
| Red meters | 2 × 2.31 | 4.62 mA | 5.01 V and 2.178 kΩ, rounded upward |
| Positive reference | 2 × 0.63 + 1 × 0.064 + 0 × 1.26 + 0 × 0.68 + 1.3 | 2.624 mA | Track minimums, bipolar trims and divider allowance |
| Package reserve | 7 × 6 + 1 × 5.4 + 2 × 0.05 + 3 × 1 | 50.5 mA | Each rail, conservative mirrored comparator allowance. OPA4197IPWR, LM13700MX/NOPB, TMUX6112PWR, LM393BIPWR |
| Regulator input | 7 + 2 + 1 × 5 + 1 × 1.14 + 3 × 0.54 | 16.76 mA | Quiescence, logic and threshold allowance, provisional source, gate and collector or toggle pulls |
| 5 V heat | 7 × 12 + (input − 7) × 7 | 152.32 mW | 12 V upper rail ignoring feed loss |
| Positive rail | Packages + regulator + meters + reference + 1.2 + 7 | 82.704 mA | Active estimate. Verify 7 mA network and tip allocation plus reference quiescence |
| Negative rail | Packages + reference + 7 | 60.124 mA | Mirror full reference load to cover inverter and bipolar returns |

## Rejection test

A write could erase its own comparison.

Step every 100 ms through 1, 4, 2 and −2 V. Swap the fader heights and repeat from clear.

Pass if the following holds. KEPT memory takes 1 and 2 V only. SPARE takes 4 and −2 V with exactly two MISS pulses.

## Package audit

222 proposed instances across 186 groups. Assembly remains unconfirmed for every group. Open manufacturer or suffix evidence covers 1206L016WR, BAT54S,215, BAV99,215, DS1001-01-08BT1NSF6X-JKB, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, NOISE2, PM254V-11-03-H85. See CSV for the consequence and next check per line.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/kSLEW unity wiper buffer · 7/6/5 hands/sMIN plus wiper, minus E, drive B · 8/9/10 hands/sMAX plus wiper, minus E, drive B · 14/13/12 hands/iSOURCE sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/oKEPT plus CV, split feedback at tip and driver · 7/6/5 send/oSPARE plus CV, split feedback at tip and driver · 8/9/10 send/oMISS plus audio, unity feedback before limit | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iTRIG plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| handsamp1 | 1/2/3 MIN from + MIN wiper and − MIN unity feedback · 7/6/5 MAX from + MAX wiper and − MAX unity feedback | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsamp1VCC, handsamp1VEE |
| timenand1 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 STOP = NAND(POR, 5V) · 9/10/8 RUN = NAND(STOP, STOP) · 12/13/11 N4 = NAND(RUN, notdone) | — | timenand15V |
| timenand2 | 1/2/3 notN4 = NAND(N4, N4) · 4/5/6 notdoneack = NAND(doneack, doneack) · 9/10/8 N7 = NAND(RUN, notdoneack) · 12/13/11 notN7 = NAND(N7, N7) | — | timenand25V |
| timenand3 | 1/2/3 notdoneackRC = NAND(doneackRC, doneackRC) · 4/5/6 doneack = NAND(notdoneackRC, notdoneackRC) · 9/10/8 notcaptureack = NAND(captureack, captureack) · 12/13/11 N12 = NAND(RUN, notcaptureack) | — | timenand35V |
| timenand4 | 1/2/3 notN12 = NAND(N12, N12) · 4/5/6 notcaptureackRC = NAND(captureackRC, captureackRC) · 9/10/8 captureack = NAND(notcaptureackRC, notcaptureackRC) · 12/13/11 notsettleack = NAND(settleack, settleack) | — | timenand45V |
| timenand5 | 1/2/3 N17 = NAND(RUN, notsettleack) · 4/5/6 notN17 = NAND(N17, N17) · 9/10/8 notsettleackRC = NAND(settleackRC, settleackRC) · 12/13/11 settleack = NAND(notsettleackRC, notsettleackRC) | — | timenand55V |
| timenand6 | 1/2/3 notguardack = NAND(guardack, guardack) · 4/5/6 N22 = NAND(RUN, notguardack) · 9/10/8 notN22 = NAND(N22, N22) · 12/13/11 notguardackRC = NAND(guardackRC, guardackRC) | — | timenand65V |
| timenand7 | 1/2/3 guardack = NAND(notguardackRC, notguardackRC) · 4/5/6 notcopyack = NAND(copyack, copyack) · 9/10/8 N27 = NAND(RUN, notcopyack) · 12/13/11 notN27 = NAND(N27, N27) | — | timenand75V |
| timenand8 | 1/2/3 notcopyackRC = NAND(copyackRC, copyackRC) · 4/5/6 copyack = NAND(notcopyackRC, notcopyackRC) · 9/10/8 notpositive = NAND(positive, positive) · 12/13/11 notpastMax = NAND(pastMax, pastMax) | — | timenand85V |
| timenand9 | 1/2/3 N33 = NAND(pastMin, notpastMax) · 4/5/6 notN33 = NAND(N33, N33) · 9/10/8 notpastMin = NAND(pastMin, pastMin) · 12/13/11 N36 = NAND(pastMax, notpastMin) | — | timenand95V |
| timenand10 | 1/2/3 notN36 = NAND(N36, N36) · 4/5/6 N38 = NAND(N33, N36) · 9/10/8 N39 = NAND(copy, accept) · 12/13/11 notN39 = NAND(N39, N39) | — | timenand105V |
| timenand11 | 1/2/3 N41 = NAND(copy, notaccept) · 4/5/6 notN41 = NAND(N41, N41) · 9/10/8 MISS = NAND(N41, N41) | 12/13/11 Both inputs grounded, Y open | timenand115V |
| pathnoise1 | source White pulses into WHITEband, pink unused | — | pathnoise15V |
| pathamp1 | 1/2/3 WHITEband from + WHITEband tap and − WHITEband unity feedback · 7/6/5 WHITE from + WHITE tap and − WHITE unity feedback · 8/9/10 trial from + trial cap and − trial unity feedback · 14/13/12 difference from + difference plus and − difference minus | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 opposite from + GND and − opposite virtual ground · 7/6/5 magnitude from + magnitude tap and − magnitude unity feedback · 8/9/10 last from + last cap and − last unity feedback · 14/13/12 SPARE from + SPARE cap and − SPARE unity feedback | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 negativeSlew from + GND and − negativeSlew virtual ground · 7/6/5 KEPTsense from + KEPT damping and − KEPTsense unity feedback · 8/9/10 KEPTsteer from + last and − KEPT feedback · 14/13/12 KEPT from + KEPT node and − KEPT unity feedback | — | pathamp3VCC, pathamp3VEE |
| timeff1 | 1/2/3/4/5/6 busy samples 5V on TRIG rise. /CLR notN4, /PRE high, complement notbusy · 13/12/11/10/9/8 donerequest samples 5V on notcopy rise. /CLR notN7, /PRE high, complement notdonerequest | — | timeff15V |
| timeff2 | 1/2/3/4/5/6 capturerequest samples 5V on busy rise. /CLR notN12, /PRE high, complement notcapturerequest · 13/12/11/10/9/8 settlerequest samples 5V on notcapture rise. /CLR notN17, /PRE high, complement notsettlerequest | — | timeff25V |
| timeff3 | 1/2/3/4/5/6 guardrequest samples 5V on notsettle rise. /CLR notN22, /PRE high, complement notguardrequest · 13/12/11/10/9/8 copyrequest samples 5V on notguard rise. /CLR notN27, /PRE high, complement notcopyrequest | — | timeff35V |
| timeff4 | 1/2/3/4/5/6 accept samples N38 on guard rise. /CLR RUN, /PRE high, complement notaccept | 13/12/11/10/9/8 D and clock grounded, preset and clear high, outputs open | timeff45V |
| timetime1 | 13/1/2/3/14/15 done on donerequest rise at B, A low, /CLR RUN, inverse notdone · 5/9/10/11/6/7 capture on capturerequest rise at B, A low, /CLR RUN, inverse notcapture | — | timetime15V |
| timetime2 | 13/1/2/3/14/15 settle on settlerequest rise at B, A low, /CLR RUN, inverse notsettle · 5/9/10/11/6/7 guard on guardrequest rise at B, A low, /CLR RUN, inverse notguard | — | timetime25V |
| timetime3 | 13/1/2/3/14/15 copy on copyrequest rise at B, A low, /CLR RUN, inverse notcopy | 5/9/10/11/6/7 A, B, clear low. Outputs and RC pins isolated | timetime35V |
| pathmux1 | 3/1/2 trialwrite source through switch high on capture to trial cap · 14/16/15 trialclear source through switch high on STOP to trial cap · 11/9/10 magnitude low branch through switch high on notpositive to magnitude tap · 6/8/7 magnitude high branch through switch high on positive to magnitude tap | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 lastwrite source through switch high on notN39 to last cap · 14/16/15 lastclear source through switch high on STOP to last cap · 11/9/10 SPAREwrite source through switch high on notN41 to SPARE cap · 6/8/7 SPAREclear source through switch high on STOP to SPARE cap | — | pathmux2VCC, pathmux2VEE |
| pathcmp1 | 1/2/3 positive open collector, + positiveP and − positiveN · 7/6/5 pastMin open collector, + pastMinP and − pastMinN | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 pastMax open collector, + pastMaxP and − pastMaxN | 7/6/5 plus ground, minus +REF, output isolated | pathcmp2VCC |
| pathota1 | 1/2/3/4/5/7/8 KEPT IABC, diode open, + positive and − negative of KEPT, current to KEPT damping, both buffer pins open | 16/15/14/13/12/10/9 Inputs at ground, bias, diode, buffers and output open | pathota1VCC, pathota1VEE |
