# P054-Core · Breathing Sustain

Hold a drone and bring DIP gradually to zero while adjusting RETURN.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p054) · [Grouped population](P054-Core-bom.md) · [Per-instance CSV](P054-Core.csv)

## Playing states

Reach the crest, descend toward REST minus the DIP contribution, recover to REST and stay there. A released key chooses TAIL immediately after synchronization. One low visit leads to a single sustained level.

| Condition | Response |
| --- | --- |
| Timing | Allow two samples to synchronize each event. Hold the low decision for at least one clock. Retrigger attacks from the remaining level. |
| Startup | Hold inputs low until both rails settle and RUN rises. STOP clears the stores. Allow 300 ms before playing. |
| Reset | Release returns the sequencer to attack-ready with a tail toward zero. |
| Simultaneous | Key release cancels any low wait and every loop. DIP equal to zero still allows the first recovery. REST zero requests a silent plateau. |
| Clipping | With an excessive BEND the timing servo can run out of current. Restore the signed click, release and key again. |
| Inactive | After release LOW is low. The idle target is ground, independent of REST. |
| Failure | Equal targets could prevent a return transition. |
| Recovery | Unpatch a fault, mute downstream, remove power and allow complete discharge. Check both rails, RUN and the initial state on restart. |
| Impedance | Front buffers all raw wipers and jack inputs. Keep timing capacitors, comparator inputs and virtual grounds local to the rear engine. |
| Depth with cable | 10 mm shoulder and 12 mm posts. About 43.3 mm through the plug, reserve 53…58 mm with bend. Cable and stack tolerance unverified. |

## Signal flow

```text
GATE → climb to crest → FALL to REST − DIP → LOW → RETURN to REST
BEND × AMT → duration bias → OTA → ENV → state detectors
Release from any state → TAIL to zero
REST reached → sustain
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
  hands -->|"FALL · buffered CV"| path
  hands -->|"AMT · buffered CV"| path
  hands -->|"RISE · buffered CV"| path
  hands -->|"DIP · buffered CV"| path
  hands -->|"RETURN · buffered CV"| path
  hands -->|"REST · buffered CV"| path
  hands -->|"TAIL · buffered CV"| path
  hands -->|"BEND · buffered CV"| path
  hands -->|"GATE · conditioned logic"| time
  path -->|"ENV · CV or gate to matching driver"| send
  path -->|"LOW · CV or gate to matching driver"| send
  time -->|"STOP climb descend returnMode sustain released LOW · 5 V control"| path
  path -->|"peak below recovered separated · collector status"| time
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Protect the bus and make two separate 5 V domains | Shrouded 10-pin entry, REF5050 and inverter, filtered UA78L05 and gate threshold | 28 |
| hands | Read the gesture and patch | Gate hysteresis, CV clamps, buffered dividers and local indicator loops | 48 |
| send | Drive the cable | OPA4197 with 1.5 kΩ isolation, tip feedback via 100 kΩ and 1 nF local feedback | 12 |
| time | Track five envelope phases | Synchronized comparators, two state bits and a low-point register | 58 |
| path | Guide a key through five phases | Two-bit sequencer and registered arrival tests switch target and duration independently. BEND scales speed through a four-quadrant product. | 105 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate6 | mate6.plug ↔ mate6.socket | 5V, CREF, GND |
| mate12 | mate12.plug ↔ mate12.socket | FALL, AMT, RISE |
| mate15 | mate15.plug ↔ mate15.socket | DIP, RETURN, REST |
| mate18 | mate18.plug ↔ mate18.socket | TAIL, BEND, NC |
| mate20 | mate20.plug ↔ mate20.socket | GATE, NC, NC |
| mate21 | mate21.plug ↔ mate21.socket | ENV, LOW, NC |

## Surface and normals

Legends retain their source text. Only centre clicks are signed. Switch legends are ordered open then grounded.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kFALL | FALL | continuous | secondary | Lengthen descent to the dip | 0…5 V | Up or clockwise increases | Local high impedance follower | — | frontkFALL.panel |
| bAMT | AMT | centre click | live | Signed BEND influence on stage time | −1…+1 via ±5 V track | Click targets zero | Local high impedance follower | — | frontbAMT.panel |
| sRISE | RISE | unipolar fader | live | Time to crest | 0…5 V | Up or clockwise increases | Local high impedance follower | Red indicates manual setting, independent of modulation | frontsRISE.panel |
| sDIP | DIP | unipolar fader | live | Depth below REST | 0…100% between GND and REST | Up or clockwise increases | Local high impedance follower | Red follows actual DIP contribution, dark when its source is zero | partsDIP |
| sRETURN | RETURN | unipolar fader | live | Time to recover | 0…5 V | Up or clockwise increases | Local high impedance follower | Red indicates manual setting, independent of modulation | frontsRETURN.panel |
| sREST | REST | unipolar fader | live | Settled level | 0…5 V | Up or clockwise increases | Local high impedance follower | Red indicates manual setting, independent of modulation | frontsREST.panel |
| sTAIL | TAIL | unipolar fader | live | Release time from any stage | 0…5 V | Up or clockwise increases | Local high impedance follower | Red indicates manual setting, independent of modulation | frontsTAIL.panel |
| iGATE | GATE | input | patch | Hold through the dip and recovery | 0/5 V detection target ≥5 ms each level. Hold through the descent to reach LOW | 0 V | 100 kΩ tip, 100 kΩ sense | — | frontiGATE.panel |
| iBEND | BEND | input | patch | Stretch active slews at positive AMT | −5…+5 V | 0 V | 1 MΩ, 4.7 kΩ series | — | frontiBEND.panel |
| oENV | ENV | output | patch | Complete breathing contour | 0…5 V | Zero inactive after settling | ≥100 kΩ, ≤1 nF | — | frontoENV.panel |
| oLOW | LOW | output | patch | At the low turnaround | 0/5 V gate | Zero inactive after settling | ≥100 kΩ, ≤1 nF | — | frontoLOW.panel |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| State clock | 1 / (2 ln(2) × 37.4 kΩ × 10 nF) | 1928.8 Hz | Example Schmitt trip points 1/3 and 2/3 supply. Qualify 1…5 kHz over parts and temperature |
| Dip target | 4 × (1 − 0.75) | 1 V | REST 4 V, DIP 75%, effective fall from crest 4 V |
| Fall slope time | 4 × 0.1 / (5 − 25/12) | 0.13714 s | FALL 2.5 V with no external bend, ignore endpoint curvature |
| Equal-target window | 5 × 2.2 / 102.2 | 0.10763 V | Nonzero comparator allowance even at REST zero |
| Mid-travel envelope current | (5 − 10 × 2.5 / 12) / 100 kΩ | 29.16667 µA | Zero modulation, ideal emitter transfer and no attack boost |
| Slowest neutral leg | 5 × 1 µF / 8.333 µA | 0.6 s | Full travel 5 V, slope approximation. End curvature and switch loss excluded |
| Dual supply packages | 4 × 6 + 5 × 1 + 1 × 5 + 3 × 0.05 + 1 × 6 | 40.15 mA | Per rail, in order of populated types from OPA4197, OPA4191, LM13700, TMUX6112, SSI2164, AD633 |
| Track and reference screen | 5 × 0.625 + 1 × 0.063 + 1 × 1.25 + 1.6 | 6.038 mA | Includes signal dividers as full reference loads and 1.6 mA for bias, detectors and inverter |
| Red lamps | 5 × 2.31 | 11.55 mA | 5.01 V on minimum 2.178 kΩ, all tracks high |
| Logic feed | 7 + 3 + 1.13 × 1 + 0.54 × 4 | 13.29 mA | Regulator IQ, HC switching and threshold reserve, gate pulls, detector and toggle pulls |
| Regulator input | 11.3 − 0.101 × feed | 9.95771 V | 100 Ω +1%, steady state |
| Driver headroom | 11.3 − 5 × (1 + 1.515/100) | 6.22425 V | 100 kΩ destination. Check actual swing and stability |
| Positive rail | 40.15 + 3 + 11.55 + 6.038 + 1.2 + 13.29 + 6 | 81.228 mA | Dual ICs, comparators, lamps, tracks, reference IQ, logic, drive reserve |
| Negative rail | 40.15 + 8 | 48.15 mA | Dual ICs and sink reserve |
| Continuous margin | 96 − higher rail | 14.772 mA | 50 °C fuse screen, excludes faults and inrush |

## Rejection experiment

Equal targets could prevent a return transition.

Step DIP through 100%, 5% and zero at REST 4 V. Release separately during climb, descent, recovery and sustain.

Proposed pass condition. Exactly one LOW visit per held cycle, settle within 150 mV of REST in 2 s and reach below 40 mV in 2 s after release.

## Package audit

251 proposed fitted instances across 212 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| buslogic.ic | 1 logic | — | buslogic.ic.input, buslogic.ic.output |
| busreference.ic | 1 reference | — | busreference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/busreference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontkFALL unity wiper buffer · 7/6/5 hands/frontbAMT unity wiper buffer · 8/9/10 hands/frontsRISE plus wiper, minus E, drive B · 14/13/12 hands/frontsRETURN plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/frontsREST plus wiper, minus E, drive B · 7/6/5 hands/frontsTAIL plus wiper, minus E, drive B · 8/9/10 hands/frontiBEND sense follower, local feedback · 14/13/12 send/frontoENV plus CV, split feedback at tip and driver | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | 1/2/3 send/frontoLOW plus CV, split feedback at tip and driver | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| pool.front.cmp.1 | 1/2/3 hands/frontiGATE plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| rearSlow1 | 1/2/3 valley from + valleyhalf and − valleysense · 7/6/5 tol from + toltap and − tol unity feedback · 8/9/10 top from + toptap and − top unity feedback · 14/13/12 nearRest from + nearResthalf and − nearRestsense | — | rearSlow1VCC, rearSlow1VEE |
| rearSlow2 | 1/2/3 negLow from + GND and − negLow virtual ground · 7/6/5 lowBound from + GND and − lowBound virtual ground · 8/9/10 target from + targettap and − target unity feedback · 14/13/12 slew from + slewtap and − slew unity feedback | — | rearSlow2VCC, rearSlow2VEE |
| rearSlow3 | 1/2/3 ENVcmd from + ENVcmdtap and − ENVcmd unity feedback · 7/6/5 ENVdrive from + ENVcmd and − ENVE · 8/9/10 ENV from + ENVcap and − ENV unity feedback | 14/13/12 Ground plus, minus follows isolated output | rearSlow3VCC, rearSlow3VEE |
| handsslow1 | 1/2/3 RISE from + RISE wiper and − RISE unity feedback · 7/6/5 DIP from + DIP wiper and − DIP unity feedback · 8/9/10 DIPB from + DIP and − DIPE · 14/13/12 RETURN from + RETURN wiper and − RETURN unity feedback | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 REST from + REST wiper and − REST unity feedback · 7/6/5 TAIL from + TAIL wiper and − TAIL unity feedback | 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow2VCC, handsslow2VEE |
| timenand1 | 1/2/3 STOP = NAND(POR, 5V) · 4/5/6 RUN = NAND(STOP, STOP) · 9/10/8 osc = NAND(tickRC, tickRC) · 12/13/11 tick = NAND(osc, osc) | — | timenand15V |
| timenand2 | 1/2/3 N5 = NAND(notM, notN) · 4/5/6 notN5 = NAND(N5, N5) · 9/10/8 attack = NAND(N5, 5V) · 12/13/11 N8 = NAND(notM, N) | — | timenand25V |
| timenand3 | 1/2/3 notN8 = NAND(N8, N8) · 4/5/6 fall = NAND(N8, 5V) · 9/10/8 N11 = NAND(M, N) · 12/13/11 notN11 = NAND(N11, N11) | — | timenand35V |
| timenand4 | 1/2/3 recover = NAND(N11, 5V) · 4/5/6 N14 = NAND(M, notN) · 9/10/8 notN14 = NAND(N14, N14) · 12/13/11 resting = NAND(N14, 5V) | — | timenand45V |
| timenand5 | 1/2/3 N17 = NAND(fall, fallOld) · 4/5/6 notN17 = NAND(N17, N17) · 9/10/8 N19 = NAND(notatLow, notbottom) · 12/13/11 N20 = NAND(notN17, N19) | — | timenand55V |
| timenand6 | 1/2/3 notN20 = NAND(N20, N20) · 4/5/6 N22 = NAND(fall, atLow) · 9/10/8 notN22 = NAND(N22, N22) · 12/13/11 N24 = NAND(held, notN22) | — | timenand65V |
| timenand7 | 1/2/3 notN24 = NAND(N24, N24) · 4/5/6 LOW = NAND(N24, 5V) · 9/10/8 N27 = NAND(fall, atLow) · 12/13/11 notN27 = NAND(N27, N27) | — | timenand75V |
| timenand8 | 1/2/3 setM = NAND(N27, 5V) · 4/5/6 notGND = NAND(GND, GND) · 9/10/8 N31 = NAND(resting, notGND) · 12/13/11 notN31 = NAND(N31, N31) | — | timenand85V |
| timenand9 | 1/2/3 keepM = NAND(N31, 5V) · 4/5/6 N34 = NAND(recover, recoverOld) · 9/10/8 notN34 = NAND(N34, N34) · 12/13/11 N36 = NAND(notN34, back) | — | timenand95V |
| timenand10 | 1/2/3 notN36 = NAND(N36, N36) · 4/5/6 N38 = NAND(recover, N36) · 9/10/8 notN38 = NAND(N38, N38) · 12/13/11 notkeepM = NAND(keepM, keepM) | — | timenand105V |
| timenand11 | 1/2/3 notrecover = NAND(recover, recover) · 4/5/6 N42 = NAND(notkeepM, notrecover) · 9/10/8 notsetM = NAND(setM, setM) · 12/13/11 notN42 = NAND(N42, N42) | — | timenand115V |
| timenand12 | 1/2/3 N45 = NAND(notsetM, notN42) · 4/5/6 N46 = NAND(attack, crest) · 9/10/8 notN46 = NAND(N46, N46) · 12/13/11 notfall = NAND(fall, fall) | — | timenand125V |
| timenand13 | 1/2/3 N49 = NAND(N46, notfall) · 4/5/6 N50 = NAND(N38, notGND) · 9/10/8 notN49 = NAND(N49, N49) · 12/13/11 notN50 = NAND(N50, N50) | — | timenand135V |
| timenand14 | 1/2/3 N53 = NAND(notN49, notN50) · 4/5/6 released = NAND(held, 5V) · 9/10/8 N55 = NAND(held, attack) · 12/13/11 notN55 = NAND(N55, N55) | — | timenand145V |
| timenand15 | 1/2/3 climb = NAND(N55, 5V) · 4/5/6 N58 = NAND(held, fall) · 9/10/8 notN58 = NAND(N58, N58) · 12/13/11 descend = NAND(N58, 5V) | — | timenand155V |
| timenand16 | 1/2/3 N61 = NAND(held, recover) · 4/5/6 notN61 = NAND(N61, N61) · 9/10/8 returnMode = NAND(N61, 5V) · 12/13/11 N64 = NAND(held, resting) | — | timenand165V |
| timenand17 | 1/2/3 notN64 = NAND(N64, N64) · 4/5/6 sustain = NAND(N64, 5V) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand175V |
| timeff1 | 1/2/3/4/5/6 heldMeta samples GATE on tick rise. /CLR RUN, /PRE high, complement notheldMeta · 13/12/11/10/9/8 held samples heldMeta on tick rise. /CLR RUN, /PRE high, complement notheld | — | timeff15V |
| timeff2 | 1/2/3/4/5/6 crestMeta samples peak on tick rise. /CLR RUN, /PRE high, complement notcrestMeta · 13/12/11/10/9/8 crest samples crestMeta on tick rise. /CLR RUN, /PRE high, complement notcrest | — | timeff25V |
| timeff3 | 1/2/3/4/5/6 bottomMeta samples below on tick rise. /CLR RUN, /PRE high, complement notbottomMeta · 13/12/11/10/9/8 bottom samples bottomMeta on tick rise. /CLR RUN, /PRE high, complement notbottom | — | timeff35V |
| timeff4 | 1/2/3/4/5/6 backMeta samples recovered on tick rise. /CLR RUN, /PRE high, complement notbackMeta · 13/12/11/10/9/8 back samples backMeta on tick rise. /CLR RUN, /PRE high, complement notback | — | timeff45V |
| timeff5 | 1/2/3/4/5/6 distinctMeta samples separated on tick rise. /CLR RUN, /PRE high, complement notdistinctMeta · 13/12/11/10/9/8 distinct samples distinctMeta on tick rise. /CLR RUN, /PRE high, complement notdistinct | — | timeff55V |
| timeff6 | 1/2/3/4/5/6 fallPrev samples fall on tick rise. /CLR RUN, /PRE high, complement notfallPrev · 13/12/11/10/9/8 fallOld samples fallPrev on tick rise. /CLR RUN, /PRE high, complement notfallOld | — | timeff65V |
| timeff7 | 1/2/3/4/5/6 atLow samples notN20 on tick rise. /CLR held, /PRE high, complement notatLow · 13/12/11/10/9/8 recoverPrev samples recover on tick rise. /CLR RUN, /PRE high, complement notrecoverPrev | — | timeff75V |
| timeff8 | 1/2/3/4/5/6 recoverOld samples recoverPrev on tick rise. /CLR RUN, /PRE high, complement notrecoverOld · 13/12/11/10/9/8 M samples N45 on tick rise. /CLR held, /PRE high, complement notM | — | timeff85V |
| timeff9 | 1/2/3/4/5/6 N samples N53 on tick rise. /CLR held, /PRE high, complement notN | 13/12/11/10/9/8 D and clock grounded, preset and clear high, outputs open | timeff95V |
| pathcmp1 | 1/2/3 peak open collector, + peakA and − peakB · 7/6/5 below open collector, + belowA and − belowB | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 recovered open collector, + recoveredA and − recoveredB · 7/6/5 separated open collector, + separatedA and − separatedB | — | pathcmp2VCC |
| pathmux1 | 3/1/2 targetleg0 through switch high on climb to targettap · 14/16/15 targetleg1 through switch high on descend to targettap · 11/9/10 targetleg2 through switch high on returnMode to targettap · 6/8/7 targetleg3 through switch high on sustain to targettap | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 targetleg4 through switch high on released to targettap · 14/16/15 slewleg0 through switch high on climb to slewtap · 11/9/10 slewleg1 through switch high on descend to slewtap · 6/8/7 slewleg2 through switch high on returnMode to slewtap | — | pathmux2VCC, pathmux2VEE |
| pathmux3 | 3/1/2 slewleg3 through switch high on sustain to slewtap · 14/16/15 slewleg4 through switch high on released to slewtap · 11/9/10 ENVdump through switch high on STOP to GND | 6/8/7 S, SEL and D grounded | pathmux3VCC, pathmux3VEE |
| pathota1 | 1/2/3/4/5/7/8 ENVI, diode open, + ENVgoal, − ENVsense, I to ENVcap, buffer input grounded, output open | 16/15/14/13/12/10/9 Inputs at ground, bias, diode, buffers and output open | pathota1VCC, pathota1VEE |
| product1 | 7/8/1/2/4/5 bendTime = (AMT − GND) × (BEND − GND) / 10 V + GND | — | product1VCC, product1VEE |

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
