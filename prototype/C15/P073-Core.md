# P073-Core · Shared Weather

Pan two voices with A and B. Cross the LINK click from shared motion to opposition while leaving SPAN high.

**Physical hold · tests NOT RUN.** One instrument with either panel. [Electrical assumptions](engineering.md#p073) · [Proposed parts](P073-Core-bom.md) · [Expanded CSV](P073-Core.csv)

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
  time -->|"First and second apertures, reset, optional save and release · logic"| path
  path -->|"LOCAL, GND · switched normal"| hands
  hands -->|"TRIG, GND · gate"| time
  path -->|"A, B, GND · CV"| send
  hands -->|"PACE, SPAN, GND, SMOOTH, LINK · control"| path
```

| Block | Purpose | Topology | Parts |
| --- | --- | --- | --- |
| rack | Supply the two boards | Series Schottky and PTC, reservoirs, 5 V regulator, precision positive reference and inverter | 28 |
| hands | Read TRIG, PACE, SPAN, SMOOTH, LINK | Protected followers, metered sliders and switch conditioning as listed | 29 |
| path | Pair a shared draw with a later independent draw | Relaxation oscillator, staggered stores, signed multiplier and complementary private gain followed by two tracking loops | 116 |
| time | Arbitrate First and second apertures, reset, optional save and release | RC power clear and Schmitt NAND logic with registered decisions and timed events | 35 |
| send | Drive A, B | Split DC feedback on CV and simple series isolation on logic | 12 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | 5V, +REF, -REF |
| mate6 | mate6.plug ↔ mate6.socket | CREF, NC, NC |
| mate11 | mate11.plug ↔ mate11.socket | LOCAL, GND, NC |
| mate13 | mate13.plug ↔ mate13.socket | TRIG, GND, NC |
| mate15 | mate15.plug ↔ mate15.socket | A, B, GND |
| mate18 | mate18.plug ↔ mate18.socket | PACE, SPAN, GND |
| mate21 | mate21.plug ↔ mate21.socket | SMOOTH, LINK, GND |

## Playing states

A plugged TRIG opens the oscillator feed. The shared aperture closes before the private sample starts.

| Condition | Response |
| --- | --- |
| Timing | First and second apertures each last about 2.618 ms. External ceiling 10 Hz or 4 Hz with delayed transfer. Drop busy edges, including B discharge guard until time and voltage qualify. |
| Startup | Apply both rails with gates low. Allow 5 s for bias and initial state. Discard partial cycles. |
| Reset | Empty both draw capacitors on power clear. Discard any partial oscillator cycle and wait for a rising edge. |
| Simultaneous | A plugged TRIG opens the oscillator feed. The shared aperture closes before the private sample starts. |
| Clipping | SPAN scales the mix after weighting. Keep WIND within ±5 V. Beyond this, reduce SPAN and reacquire. |
| Inactive | The free oscillator continues behind a plug. At the LINK click the common contribution to B ideally vanishes. |
| Failure | Aperture overlap can leave correlation at the click. A rail dip invalidates the state. |
| Recovery | Remove the offending input or load. Discharge both rails and POR before restart. Verify the initial state and repeat the test. |
| Impedance | Keep capacitors, summing nodes and thresholds on engine, raw wipers and jack protection on front. Only conditioned signals and named normals cross. |
| Depth with cable | Two boards. Allow 53 mm with cable plus 5 mm provisional clearance. Confirm bend, shroud, internal height and 12 mm mate engagement. |

## Panel interface

Original legend retained for each ID. Toggle order is open then grounded.

| ID | Legend | Role | Priority | Action | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iTRIG | TRIG | input | patch | Replace the free clock. A rising edge starts the pair | 0/5 V, ≤0.8 low and ≥2.2 high | LOCAL | 100 kΩ shunt and 100 kΩ series to detector | — | iTRIG.panel |
| oA | A | output | patch | First sample after range and smoothing | ±5 V nominal | Driven, TN open | ≥100 kΩ and ≤10 nF, DC feedback | — | oA.panel |
| oB | B | output | patch | Signed common and private mix after any delay and smoothing | ±5 V nominal | Driven, TN open | ≥100 kΩ and ≤10 nF, DC feedback | — | oB.panel |
| sPACE | PACE | unipolar fader | live | Increase the internal update rate when TRIG is empty | 0…5 V | As set, up increases | Buffered wiper | Red meter follows travel, dark to 2.3 mA. No CV or event indication | sPACE.panel |
| sSPAN | SPAN | unipolar fader | live | Scale both target excursions from zero to unity | 0…5 V | As set, up increases | Buffered wiper | Red meter follows travel, dark to 2.3 mA. No CV or event indication | sSPAN.panel |
| kSMOOTH | SMOOTH | continuous | secondary | Reduce the steering current of both channels | 0…5 V | As set, clockwise increases | Buffered wiper | — | kSMOOTH.panel |
| bLINK | LINK | centre click | live | Blend B from inverted shared to private at the click to shared | ±5 V, centre nominal zero | As set, clockwise increases | Buffered wiper | — | bLINK.panel |

## Calculated limits

[Review calculations and rejection limits](review.md#p073)

| Quantity | Expression | Result | Assumption |
| --- | --- | --- | --- |
| Half-link B target | 0.5 × 2 + 0.5 × (−1) | 0.5 V | Stored pair +2 and −1 V, full SPAN, ideal weights |
| Half-link RMS loss | 20 log10(sqrt(0.5)) | -3.0103 dB | Equal independent inputs and ideal weighting, no loudness correction |
| Red meters | 2 × 2.31 | 4.62 mA | 5.01 V and 2.178 kΩ, rounded upward |
| Positive reference | 2 × 0.63 + 1 × 0.064 + 1 × 1.26 + 0 × 0.68 + 1.3 | 3.884 mA | Track minimums, bipolar trims and divider allowance |
| Package reserve | 3 × 6 + 7 × 0.64 + 1 × 5.4 + 4 × 6 + 2 × 0.05 + 2 × 1 | 53.98 mA | Each rail, conservative mirrored comparator allowance. OPA4197IPWR, OPA4990IPWR, LM13700MX/NOPB, AD633ARZ-R7, TMUX6112PWR, LM393BIPWR |
| Regulator input | 7 + 2 + 1 × 5 + 1 × 1.14 + 2 × 0.54 | 16.22 mA | Quiescence, logic and threshold allowance, provisional source, gate and collector or toggle pulls |
| 5 V heat | 7 × 12 + (input − 7) × 7 | 148.54 mW | 12 V upper rail ignoring feed loss |
| Positive rail | Packages + regulator + meters + reference + 1.2 + 7 | 86.904 mA | Active estimate. Verify 7 mA network and tip allocation plus reference quiescence |
| Negative rail | Packages + reference + 7 | 64.864 mA | Mirror full reference load to cover inverter and bipolar returns |

## Rejection test

Aperture overlap can leave correlation at the click.

Acquire 1,000 settled pairs at each endpoint and centre at 2 Hz. Repeat at half link.

Pass if the following holds. Pearson r exceeds +0.9 on the right, falls below −0.9 on the left and stays within ±0.1 at centre. Half-link RMS ratio is 0.60…0.82.

## Package audit

220 proposed instances across 191 groups. Assembly remains unconfirmed for every group. Open manufacturer or suffix evidence covers 1206L016WR, BAT54S,215, BAV99,215, DS1001-01-08BT1NSF6X-JKB, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, NOISE2, PM254V-11-03-H85. See CSV for the consequence and next check per line.

| IC | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iTRIG plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| pool.front.amp.1 | 1/2/3 send/oA plus CV, split feedback at tip and driver · 7/6/5 send/oB plus CV, split feedback at tip and driver · 8/9/10 hands/sPACE plus wiper, minus E, drive B · 14/13/12 hands/sSPAN plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/kSMOOTH unity wiper buffer · 7/6/5 hands/bLINK unity wiper buffer | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsamp1 | 1/2/3 PACE from + PACE wiper and − PACE unity feedback · 7/6/5 SPAN from + SPAN wiper and − SPAN unity feedback | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsamp1VCC, handsamp1VEE |
| timenand1 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 STOP = NAND(POR, 5V) · 9/10/8 RUN = NAND(STOP, STOP) · 12/13/11 notosc = NAND(osc, osc) | — | timenand15V |
| timenand2 | 1/2/3 N5 = NAND(RUN, notdone) · 4/5/6 notN5 = NAND(N5, N5) · 9/10/8 notdoneack = NAND(doneack, doneack) · 12/13/11 N8 = NAND(RUN, notdoneack) | — | timenand25V |
| timenand3 | 1/2/3 notN8 = NAND(N8, N8) · 4/5/6 notdoneackRC = NAND(doneackRC, doneackRC) · 9/10/8 doneack = NAND(notdoneackRC, notdoneackRC) · 12/13/11 notfirstack = NAND(firstack, firstack) | — | timenand35V |
| timenand4 | 1/2/3 N13 = NAND(RUN, notfirstack) · 4/5/6 notN13 = NAND(N13, N13) · 9/10/8 notfirstackRC = NAND(firstackRC, firstackRC) · 12/13/11 firstack = NAND(notfirstackRC, notfirstackRC) | — | timenand45V |
| timenand5 | 1/2/3 notsecondack = NAND(secondack, secondack) · 4/5/6 N18 = NAND(RUN, notsecondack) · 9/10/8 notN18 = NAND(N18, N18) · 12/13/11 notsecondackRC = NAND(secondackRC, secondackRC) | — | timenand55V |
| timenand6 | 1/2/3 secondack = NAND(notsecondackRC, notsecondackRC) · 4/5/6 notdirect = NAND(direct, direct) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand65V |
| pathnoise1 | source White pulses into WHITEband, pink unused | — | pathnoise15V |
| pathamp1 | 1/2/3 WHITEband from + WHITEband tap and − WHITEband unity feedback · 7/6/5 WHITE from + WHITE tap and − WHITE unity feedback · 8/9/10 loBase from + loBase tap and − loBase unity feedback · 14/13/12 lo from + lo tap and − lo unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 hi from + hi plus and − hi minus · 7/6/5 threshold from + threshold tap and − threshold unity feedback · 8/9/10 ramp from + clock cap and − ramp unity feedback · 14/13/12 private from + private cap and − private unity feedback | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 shared from + shared cap and − shared unity feedback · 7/6/5 reverse from + GND and − reverse virtual ground · 8/9/10 absolute from + absolute tap and − absolute unity feedback · 14/13/12 residual from + residual plus and − residual minus | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 blend from + mix and − blend feedback divider · 7/6/5 goalA from + rawA and − goalA feedback divider · 8/9/10 goalB from + rawB and − goalB feedback divider · 14/13/12 smoothBias from + GND and − smoothBias virtual ground | — | pathamp4VCC, pathamp4VEE |
| pathamp5 | 1/2/3 Asense from + A damping and − Asense unity feedback · 7/6/5 Asteer from + goalA and − A feedback · 8/9/10 A from + A node and − A unity feedback · 14/13/12 Bsense from + B damping and − Bsense unity feedback | — | pathamp5VCC, pathamp5VEE |
| pathamp6 | 1/2/3 Bsteer from + goalB and − B feedback · 7/6/5 B from + B node and − B unity feedback | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp6VCC, pathamp6VEE |
| pathmux1 | 3/1/2 threshold low branch through switch high on notosc to threshold tap · 14/16/15 threshold high branch through switch high on osc to threshold tap · 11/9/10 privatewrite source through switch high on second to private cap · 6/8/7 privateclear source through switch high on STOP to private cap | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 sharedwrite source through switch high on first to shared cap · 14/16/15 sharedclear source through switch high on STOP to shared cap · 11/9/10 absolute low branch through switch high on notdirect to absolute tap · 6/8/7 absolute high branch through switch high on direct to absolute tap | — | pathmux2VCC, pathmux2VEE |
| pathcmp1 | 1/2/3 osc open collector, + threshold and − ramp · 7/6/5 direct open collector, + directP and − directN | — | pathcmp1VCC |
| timeff1 | 1/2/3/4/5/6 busy samples 5V on TRIG rise. /CLR notN5, /PRE high, complement notbusy · 13/12/11/10/9/8 donerequest samples 5V on notsecond rise. /CLR notN8, /PRE high, complement notdonerequest | — | timeff15V |
| timeff2 | 1/2/3/4/5/6 firstrequest samples 5V on busy rise. /CLR notN13, /PRE high, complement notfirstrequest · 13/12/11/10/9/8 secondrequest samples 5V on notfirst rise. /CLR notN18, /PRE high, complement notsecondrequest | — | timeff25V |
| timetime1 | 13/1/2/3/14/15 done on donerequest rise at B, A low, /CLR RUN, inverse notdone · 5/9/10/11/6/7 first on firstrequest rise at B, A low, /CLR RUN, inverse notfirst | — | timetime15V |
| timetime2 | 13/1/2/3/14/15 second on secondrequest rise at B, A low, /CLR RUN, inverse notsecond | 5/9/10/11/6/7 A, B, clear low. Outputs and RC pins isolated | timetime25V |
| pathmul1 | product common = (shared − GND) × (LINK − GND) / 10 V + GND | — | pathmul1VCC, pathmul1VEE |
| pathmul2 | product mix = (private − GND) × (residual − GND) / 10 V + common | — | pathmul2VCC, pathmul2VEE |
| pathmul3 | product rawA = (shared − GND) × (SPAN − GND) / 10 V + GND | — | pathmul3VCC, pathmul3VEE |
| pathmul4 | product rawB = (blend − GND) × (SPAN − GND) / 10 V + GND | — | pathmul4VCC, pathmul4VEE |
| pathota1 | 1/2/3/4/5/7/8 A IABC, diode open, + positive and − negative of A, current to A damping, both buffer pins open · 16/15/14/13/12/10/9 B IABC, diode open, + positive and − negative of B, current to B damping, both buffer pins open | — | pathota1VCC, pathota1VEE |
