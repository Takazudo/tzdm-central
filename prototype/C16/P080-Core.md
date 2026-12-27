# P080-Core · Clap Room

Set ONE and THREE high and mute the others. Listen to BURST before bringing up the room decay in CLAP.

**Physical hold · hardware NOT RUN**

[Signal calculations and evidence](engineering.md#p080) · [Grouped parts](P080-Core-bom.md) · [Individual parts and terminals](P080-Core.csv)

## Operating states

Restart discards old contours. The diffuse gate occurs one spacing after FOUR even if FOUR is silent.

| Condition | Response |
| --- | --- |
| Timing | HIT ≥1 ms with ≥10 ms between retriggers. Start and tap strobes about 1.54 ms. Clock runs until the fourth crossing. |
| Reset | CUT high or startup clears active, clock, counter and all stores. A fresh start clears previous strokes and restarts at ONE. |
| Startup | Bring up both rails with gates low. Mute externally for one second and confirm idle levels and stable references before playing. |
| Simultaneous | CUT has priority. Keep HIT low across CUT release and reset recovery. A new HIT during the start strobe is ignored. Fader movement during a strobe changes its sampled peak. Restart discards old contours. The diffuse gate occurs one spacing after FOUR even if FOUR is silent. |
| Clipping | At full contour and close spacing, peaks can sum. Leave headroom on the receiving mixer. Excess FLAM can violate recovery time. |
| Inactive | Q4 inhibits further counting. A muted tap still consumes its interval. The room dies independently after the last attack. |
| Failure | Retriggering a decoded count could lose tap one or replay the tail. |
| Recovery | Remove the offending patch and lower levels. After a short or supply loss let both reservoirs discharge, check rails, restart and repeat the experiment. |
| Impedance | Wipers, jack clamps and lamp loops stay on front. Timing charge, resonant feedback and virtual grounds stay on engine. Only driven tracks, buffered returns, logic and contact sense cross. |
| Depth with cable | 10 mm shoulder + 3.2 mm boards + 12 mm gap + 18.1 mm plug allowance + 10…15 mm bend gives 53.3…58.3 mm. Check actual key, post and cable. |

## Signal flow

```mermaid
flowchart LR
  rack["rack · engine · power"]
  hands["hands · front · mixed"]
  time["time · engine · mixed"]
  path["path · engine · mixed"]
  send["send · front · analog"]
  rack -->|"supply · VCC, VEE, GND, 5V, CREF"| hands
  hands -->|"supply · VCC VEE GND"| send
  hands -->|"reference · +REF, -REF, GND"| path
  rack -->|"supply · VCC VEE GND 5V CREF"| path
  rack -->|"supply · VCC VEE GND 5V CREF"| time
  time -->|"5 V controls · start, clear, dump, tap strobes, tail strobe"| path
  path -->|"5 V comparator · cross"| time
  hands -->|"buffered track · GAP, TAIL, GND, AIR, ONE, TWO, THREE, FOUR"| path
  path -->|"driven track · room, white, GND"| hands
  hands -->|"5 V gate · HIT, CUT, GND"| time
  path -->|"audio · CLAP, BURST, GND"| send
```

| Block | Purpose | Topology | Instances |
| --- | --- | --- | --- |
| rack | Protect both rails and establish local references | Keyed feed, separate fuses and diodes, reservoirs and filtered supplies | 19 |
| hands | Read the playing surface | Hysteretic gate receiver, protected followers, lamp feedback and wiper buffers | 58 |
| time | Decode the four taps and cancel in flight | Schmitt qualification, fixed logic and timed windows | 40 |
| path | Colour one source and sum independent contours | Shared filter, four fast gain cells, fifth room contour and weighted buses | 144 |
| send | Drive each cable independently | Unity feedback before each series limit | 5 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC · VEE · GND |
| mate3 | mate3.plug ↔ mate3.socket | 5V · CREF · GND |
| mate7 | mate7.plug ↔ mate7.socket | +REF · -REF · GND |
| mate14 | mate14.plug ↔ mate14.socket | GAP · TAIL · GND |
| mate17 | mate17.plug ↔ mate17.socket | AIR · ONE · GND |
| mate20 | mate20.plug ↔ mate20.socket | TWO · THREE · GND |
| mate23 | mate23.plug ↔ mate23.socket | FOUR · GND · NC |
| mate25 | mate25.plug ↔ mate25.socket | room · white · GND |
| mate28 | mate28.plug ↔ mate28.socket | HIT · CUT · GND |
| mate31 | mate31.plug ↔ mate31.socket | CLAP · BURST · GND |

## Front roles

Switch order runs from open to grounded. Continuous knobs have no detent. Both fronts use this exact set.

| Key | Print | Priority | Function | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kGAP | GAP | live | Spread all four attacks | GND → +REF continuous | As set, clockwise increases, no detent | High impedance wiper follower | — | partkGAP |
| kTAIL | TAIL | secondary | Extend the diffuse decay after tap four | GND → +REF continuous | As set, clockwise increases, no detent | High impedance wiper follower | — | partkTAIL |
| kAIR | AIR | secondary | Brighten the common noise | room → white continuous | As set, clockwise increases, no detent | High impedance wiper follower | — | partkAIR |
| sONE | ONE | live | Set the peak of tap 1 independently | 0…5 V continuous | As set, upward increases | High impedance wiper follower | Red tracks manual setting from dark to 2.3 mA, independent of patch offsets | sONE.panel |
| sTWO | TWO | live | Set the peak of tap 2 independently | 0…5 V continuous | As set, upward increases | High impedance wiper follower | Red tracks manual setting from dark to 2.3 mA, independent of patch offsets | sTWO.panel |
| sTHREE | THREE | live | Set the peak of tap 3 independently | 0…5 V continuous | As set, upward increases | High impedance wiper follower | Red tracks manual setting from dark to 2.3 mA, independent of patch offsets | sTHREE.panel |
| sFOUR | FOUR | live | Set the peak of tap 4 independently | 0…5 V continuous | As set, upward increases | High impedance wiper follower | Red tracks manual setting from dark to 2.3 mA, independent of patch offsets | sFOUR.panel |
| iHIT | HIT | patch | Restart at tap one | 0/5 V, low ≤0.8 V, high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ receiver arm | — | iHIT.panel |
| iCUT | CUT | patch | Cancel the sequence and dump every contour while high | 0/5 V, low ≤0.8 V, high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ receiver arm | — | iCUT.panel |
| oCLAP | CLAP | patch | Hear taps plus trailing room | ±5 V peak design ceiling | Decay to silence, TN isolated | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — | oCLAP.panel |
| oBURST | BURST | patch | Hear just the four early attacks | ±5 V peak design ceiling | Decay to silence, TN isolated | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — | oBURST.panel |

## Calculated examples

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Tap spacing | 1.54 − 50 ln(1 − 1.7008/5) | 22.328193 ms | Mid GAP, full FLAM when fitted, timing starts after recycle. First interval lacks the recycle term |
| Muted tap gain | −2.55/.033 | -77.272727 dB | Ideal gain at zero sampled peak. Verify switching feedthrough separately |
| Room decay constant | 100/(1 − 37.4/51) | 375.0 ms | Maximum TAIL, before exponential VC conversion |
| Tap residual | 10^(−.51 × 5 × (1 − exp(−10/10))/.66) | 0.003612 ratio | 10 ms after a full sample ends, other contours excluded |
| Dual supply packages | 6 × 2 + 8 + 8 × 2 + .1 × 3 + 5 × 0 | 36.3 mA | Per rail, wideband quads, low-current quads, VCA, switches and OTA respectively |
| Reference load | .625 × 4 + .063 × 3 + 1.2 | 3.889 mA | Include 20% track tolerance and reserve for bias and inverter |
| Red lamps | 4 × 2.31 | 9.24 mA | 5.01 V over 2.178 kΩ per fully raised lamp |
| Logic feed | 16.680 + 9 | 25.68 mA | 5 V loads plus regulator allowance, see engineering notes |
| Regulator minimum input | 11.3 − 25.680 × .0505 | 10.00316 V | Parallel 100 Ω arms at +1% |
| Regulator junction screen | 50 + 115 × .012 × 25.680 | 85.4384 °C | Assume full 12 V input dissipated locally. Verify assembly thermal impedance |
| Positive rail | 36.3 + 1.6 + 3.889 + 1.2 + 9.24 + 25.68 + 0.00000 + 6 | 83.909 mA | Packages, comparators, reference load and IQ, lamps, logic, processor and signal drive. Excludes inrush and faults |
| Negative rail | 36.3 + 8 | 44.3 mA | Dual packages and sink reserve |
| Hot margin | 96 − 83.90900 | 12.091 mA | Against provisional hot hold screen. Stop if measured current consumes this reserve |

## Rejection test

Retriggering a decoded count could lose tap one or replay the tail.

Trigger every 300 ms then add a hit between taps two and three. Compare individual contours, BURST and CLAP. Assert CUT during the last run.

Proposed pass condition. Two high early contours per uninterrupted burst. Restart at ONE without an old THREE. CUT suppresses all five within 2 ms and release alone is quiet.

## Allocation

266 individual parts, 225 groups. All assembly routes await confirmation.

| Package | Active channels | Parked channels | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.front.amp.1 | 1/2/3 hands/reference invert +REF to −REF, plus grounded · 7/6/5 hands/sONE plus wiper, minus E, drive B · 8/9/10 hands/sTWO plus wiper, minus E, drive B · 14/13/12 hands/sTHREE plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/sFOUR plus wiper, minus E, drive B · 7/6/5 send/oCLAP plus audio, unity feedback before limit · 8/9/10 send/oBURST plus audio, unity feedback before limit | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iHIT plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 hands/iCUT plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| handsbuffer1 | 1/2/3 GAP from + GAP wiper and − GAP unity feedback · 7/6/5 TAIL from + TAIL wiper and − TAIL unity feedback · 8/9/10 AIR from + AIR wiper and − AIR unity feedback · 14/13/12 ONE from + ONE wiper and − ONE unity feedback | — | handsbuffer1VCC, handsbuffer1VEE |
| handsbuffer2 | 1/2/3 TWO from + TWO wiper and − TWO unity feedback · 7/6/5 THREE from + THREE wiper and − THREE unity feedback · 8/9/10 FOUR from + FOUR wiper and − FOUR unity feedback | 14/13/12 Ground plus, feedback minus, output isolated | handsbuffer2VCC, handsbuffer2VEE |
| pathbuffer1 | 1/2/3 lower from + lower tap and − lower unity feedback · 7/6/5 spacing from + spacing tap and − spacing unity feedback · 8/9/10 raw from + raw tap and − raw unity feedback · 14/13/12 white from + white tap and − white unity feedback | — | pathbuffer1VCC, pathbuffer1VEE |
| pathbuffer2 | 1/2/3 room from + room tap and − room unity feedback · 7/6/5 paper from + paper tap and − paper unity feedback · 8/9/10 ONEpeak from + ONEpeak node and − ONEpeak unity feedback · 14/13/12 ONEVC from + ONEVC positive tap and − ONEVC negative tap | — | pathbuffer2VCC, pathbuffer2VEE |
| pathbuffer3 | 1/2/3 TWOpeak from + TWOpeak node and − TWOpeak unity feedback · 7/6/5 TWOVC from + TWOVC positive tap and − TWOVC negative tap · 8/9/10 THREEpeak from + THREEpeak node and − THREEpeak unity feedback · 14/13/12 THREEVC from + THREEVC positive tap and − THREEVC negative tap | — | pathbuffer3VCC, pathbuffer3VEE |
| pathbuffer4 | 1/2/3 FOURpeak from + FOURpeak node and − FOURpeak unity feedback · 7/6/5 FOURVC from + FOURVC positive tap and − FOURVC negative tap · 8/9/10 odd from + GND and − odd sum · 14/13/12 even from + GND and − even sum | — | pathbuffer4VCC, pathbuffer4VEE |
| pathbuffer5 | 1/2/3 airEnv from + airEnv node and − airEnv unity feedback · 7/6/5 roomVC from + roomVC positive tap and − roomVC negative tap · 8/9/10 timeVC from + timeVC positive tap and − timeVC negative tap · 14/13/12 back from + GND and − back sum | — | pathbuffer5VCC, pathbuffer5VEE |
| pathbuffer6 | 1/2/3 returnAir from + GND and − returnAir virtual ground · 7/6/5 tail from + GND and − tail sum · 8/9/10 BURST from + GND and − BURST virtual ground · 14/13/12 CLAP from + GND and − CLAP virtual ground | — | pathbuffer6VCC, pathbuffer6VEE |
| timenand1 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 STOP = NAND(POR, 5V) · 9/10/8 RUN = NAND(STOP, STOP) · 12/13/11 notCUT = NAND(CUT, CUT) | — | timenand15V |
| timenand2 | 1/2/3 N5 = NAND(RUN, notCUT) · 4/5/6 notN5 = NAND(N5, N5) · 9/10/8 notpermitRC = NAND(permitRC, permitRC) · 12/13/11 permit = NAND(notpermitRC, notpermitRC) | — | timenand25V |
| timenand3 | 1/2/3 N9 = NAND(notstart, active) · 4/5/6 N10 = NAND(active, notstart) · 9/10/8 notN10 = NAND(N10, N10) · 12/13/11 notQ4 = NAND(Q4, Q4) | — | timenand35V |
| timenand4 | 1/2/3 N13 = NAND(notrecycle, notQ4) · 4/5/6 notN9 = NAND(N9, N9) · 9/10/8 notN13 = NAND(N13, N13) · 12/13/11 N16 = NAND(notN9, notN13) | — | timenand45V |
| timetime1 | 13/1/2/3/14/15 start on HIT rising at B, A low, /CLR notN5, complement notstart · 5/9/10/11/6/7 recycle on cross rising at B, A low, /CLR notN10, complement notrecycle | — | timetime15V |
| timetime2 | 13/1/2/3/14/15 tap1 on notN10 rising at B, A low, /CLR notN5, complement nottap1 · 5/9/10/11/6/7 tap2 on Q1 rising at B, A low, /CLR notN10, complement nottap2 | — | timetime25V |
| timetime3 | 13/1/2/3/14/15 tap3 on Q2 rising at B, A low, /CLR notN10, complement nottap3 · 5/9/10/11/6/7 tap4 on Q3 rising at B, A low, /CLR notN10, complement nottap4 | — | timetime35V |
| timetime4 | 13/1/2/3/14/15 roomOpen on Q4 rising at B, A low, /CLR notN10, complement notroomOpen | 5/9/10/11/6/7 A, B, clear low. Outputs and RC pins isolated | timetime45V |
| timeff1 | 1/2/3/4/5/6 active samples 5V on permit rise. /CLR notN5, /PRE high, complement notactive | 13/12/11/10/9/8 D and clock grounded, preset and clear high, outputs open | timeff15V |
| timecount1 | 14/13/15/3/2/4 CD4017B. 14 clock cross, 13 Q4 inhibit, 15 N9. 3 Q0 open, 2 Q1, 4 Q2, 7 Q3, 10 Q4. Other outputs isolated | — | timecount15V |
| pathmux1 | 3/1/2 clock capacitor through switch high on N16 to clock brake · 14/16/15 ONEpeak charge through switch high on tap1 to ONEpeak node · 11/9/10 ONEpeak node through switch high on N9 to ONEpeak sink · 6/8/7 TWOpeak charge through switch high on tap2 to TWOpeak node | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 TWOpeak node through switch high on N9 to TWOpeak sink · 14/16/15 THREEpeak charge through switch high on tap3 to THREEpeak node · 11/9/10 THREEpeak node through switch high on N9 to THREEpeak sink · 6/8/7 FOURpeak charge through switch high on tap4 to FOURpeak node | — | pathmux2VCC, pathmux2VEE |
| pathmux3 | 3/1/2 FOURpeak node through switch high on N9 to FOURpeak sink · 14/16/15 airEnv charge through switch high on roomOpen to airEnv node · 11/9/10 airEnv node through switch high on N9 to airEnv sink | 6/8/7 S, SEL and D grounded | pathmux3VCC, pathmux3VEE |
| pathcmp1 | 1/2/3 cross open collector, + clock capacitor and − spacing | 7/6/5 plus ground, minus +REF, output isolated | pathcmp1VCC |
| pathnoise1 | source White pulse stream to anti-alias filter, pink isolated | — | pathnoise15V |
| pathquad1 | 2/3/4 ONEtap current input, VC ONEVC, current into oddsum · 7/6/5 TWOtap current input, VC TWOVC, current into evensum · 10/11/12 THREEtap current input, VC THREEVC, current into oddsum · 15/14/13 FOURtap current input, VC FOURVC, current into evensum | — | pathquad1VCC, pathquad1VEE |
| pathquad2 | 2/3/4 follow current input, VC timeVC, current into backsum · 7/6/5 cloud current input, VC roomVC, current into tailsum | 10/11/12 All three pins grounded · 15/14/13 All three pins grounded | pathquad2VCC, pathquad2VEE |

## Open fields beyond assembly

| Candidate | Field | Consequence | Next test |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| BAT54S,215 | suffix | Packing variant only in listing | Check 12NC against manufacturer |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| CGA5L2C0G1H104J160AA | warm insulation | Unqualified one-second hold | Verify ≥5 GΩ at operating voltage and hot soak, including surface leakage |
| DS1001-01-08BT1NSF6X-JKB | manufacturer evidence | Package or stress approval outstanding | Confirm DS1001-01-08BT1NSF6X-JKB drawing, ratings and limits at design temperature against manufacturer sheet |
| HX PZ2.54-1x3P TP-YQ | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B |
| HYCW-PJ301CM-146B | model | Drawing lacks listing cross-reference | Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | key | Shifted or reversed cable | Confirm pin 1 and shroud with keyed cable |
| IDC2.54-01-05PZS | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| NOISE2 | programmed device identity | Product SKU is explicit but the shop brand differs from the generator author | Confirm programmed DIP-8 label, version and current with Electric Druid before insertion |
| OPA4191IPWR | loop stability | 2.5 MHz typical bandwidth changes loop phase | Measure settling and peaking at maximum pole frequency and cable capacitance |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
