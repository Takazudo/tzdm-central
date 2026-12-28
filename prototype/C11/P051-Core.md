# P051-Core · Voice Handover

Patch HIT and BOW to two gain controls and hold a note. Move HAND with RISE and TAIL halfway.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p051) · [Grouped population](P051-Core-bom.md) · [Per-instance CSV](P051-Core.csv)

## Playing states

A key raises E. SHAPE chooses the level at which transfer can start. A release freezes the split while E decays. The first qualifying crossing starts the transfer without a cue.

| Condition | Response |
| --- | --- |
| Timing | A fresh held key starts from the remaining E. Allow ≥20 ms low for the transfer store to settle. Quiet both destinations during power recovery. |
| Startup | Hold inputs low until both rails settle and RUN rises. STOP clears the stores. Allow 300 ms before playing. |
| Reset | Release holds the last split. With the key low the active steering ramps discharge. |
| Simultaneous | Release wins over a new onset. Moving SHAPE after admission cannot take the struck share back. |
| Clipping | A command beyond either end can leave the VCA servo at its limit. Return MOVE to zero and give the next full key cycle time to settle. |
| Inactive | Inactive transfer aims at zero. Both tips should approach zero after release. |
| Failure | A gain mismatch leaves a second attack in the tail. |
| Recovery | Unpatch a fault, mute downstream, remove power and allow complete discharge. Check both rails, RUN and the initial state on restart. |
| Impedance | Front buffers all raw wipers and jack inputs. Keep timing capacitors, comparator inputs and virtual grounds local to the rear engine. |
| Depth with cable | 10 mm shoulder and 12 mm posts. About 43.3 mm through the plug, reserve 53…58 mm with bend. Cable and stack tolerance unverified. |

## Signal flow

```text
GATE → key register → rise/tail selector → E
E versus SHAPE → sticky start → HAND + DEPTH × MOVE → X → held x
E − E·x → HIT
Held x × E → BOW. HIT + BOW → BOTH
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
  hands -->|"RISE · buffered CV"| path
  hands -->|"HAND · buffered CV"| path
  hands -->|"TAIL · buffered CV"| path
  hands -->|"SHAPE · buffered CV"| path
  hands -->|"DEPTH · buffered CV"| path
  hands -->|"GATE · conditioned logic"| time
  path -->|"BOW · CV or gate to matching driver"| send
  path -->|"HIT · CV or gate to matching driver"| send
  path -->|"BOTH · CV or gate to matching driver"| send
  time -->|"KEY START STOP · 5 V control"| path
  path -->|"SHAPED · collector status"| time
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Protect the bus and make two separate 5 V domains | Shrouded 10-pin entry, REF5050 and inverter, filtered UA78L05 and gate threshold | 28 |
| hands | Read the gesture and patch | Gate hysteresis, CV clamps, buffered dividers and local indicator loops | 44 |
| send | Drive the cable | OPA4197 with 1.5 kΩ isolation, tip feedback via 100 kΩ and 1 nF local feedback | 13 |
| time | Admit the first handoff | Synchronized event register and sticky crossing | 18 |
| path | Share one contour between two destinations | LM13700 target followers and a held steering voltage drive paired SSI2164 cells. Subtract the first product and sum the actual branches. | 129 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate6 | mate6.plug ↔ mate6.socket | 5V, CREF, GND |
| mate12 | mate12.plug ↔ mate12.socket | RISE, HAND, TAIL |
| mate15 | mate15.plug ↔ mate15.socket | SHAPE, DEPTH, NC |
| mate17 | mate17.plug ↔ mate17.socket | GATE, NC, NC |
| mate18 | mate18.plug ↔ mate18.socket | BOW, HIT, BOTH |

## Surface and normals

Legends retain their source text. Only centre clicks are signed. Switch legends are ordered open then grounded.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sRISE | RISE | unipolar fader | live | Time to the common crest | 0…5 V | Up or clockwise increases | Local high impedance follower | Red indicates manual setting, independent of modulation | frontsRISE.panel |
| sHAND | HAND | unipolar fader | live | Lengthen the handoff | 0…5 V | Up or clockwise increases | Local high impedance follower | Red indicates manual setting, independent of modulation | frontsHAND.panel |
| sTAIL | TAIL | unipolar fader | live | Return the shared level to silence | 0…5 V | Up or clockwise increases | Local high impedance follower | Red indicates manual setting, independent of modulation | frontsTAIL.panel |
| kSHAPE | SHAPE | continuous | secondary | Move transfer onset later on the rising contour | 0…5 V | Up or clockwise increases | Local high impedance follower | — | frontkSHAPE.panel |
| bDEPTH | DEPTH | centre click | live | Signed MOVE contribution to hand time | −1…+1 times MOVE | Click targets zero | Local high impedance follower | — | partbDEPTH |
| iGATE | GATE | input | patch | Hold both voices under one key | 0/5 V detection target ≥5 ms each level. Allow ≥20 ms low to clear steering before the next key | 0 V | 100 kΩ tip, 100 kΩ sense | — | frontiGATE.panel |
| iMOVE | MOVE | input | patch | Stretch HAND with positive CV at positive depth | −5…+5 V | 0 V | 1 MΩ, 4.7 kΩ series | — | frontiMOVE.panel |
| oBOW | BOW | output | patch | Bowed share | 0…5 V | Zero inactive after settling | ≥100 kΩ, ≤1 nF | — | frontoBOW.panel |
| oHIT | HIT | output | patch | Struck share | 0…5 V | Zero inactive after settling | ≥100 kΩ, ≤1 nF | — | frontoHIT.panel |
| oBOTH | BOTH | output | patch | Sum of the two actual shares | 0…5 V | Zero inactive after settling | ≥100 kΩ, ≤1 nF | — | frontoBOTH.panel |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| State clock | 1 / (2 ln(2) × 37.4 kΩ × 10 nF) | 1928.8 Hz | Example Schmitt trip points 1/3 and 2/3 supply. Qualify 1…5 kHz over parts and temperature |
| Steering equilibrium | 5 × 1000 / (1000 + 1.5 + 0.35) × 0.5 / 0.5 | 4.99077 V | Equal 10 kΩ input and feedback dividers, 350 Ω assumed switch. Ideal track and hold before leakage |
| HIT | 4 × (1 − 3/5) | 1.6 V | 4 V shared level and 3 V first command |
| BOTH | 1.6 + 4 × 0.6 | 4 V | Common transfer |
| Cell input | 5 / 50.949 | 0.09814 mA | One input at full command, 0.1% feed minimum |
| Split drift | 2 nA × 1 s / 95 nF | 21.05263 mV | Assumed total leakage, reject a ghost after the longest release |
| Mid-travel envelope current | (5 − 10 × 2.5 / 12) / 100 kΩ | 29.16667 µA | Zero modulation, ideal emitter transfer and no attack boost |
| Slowest neutral leg | 5 × 1 µF / 8.333 µA | 0.6 s | Full travel 5 V, slope approximation. End curvature and switch loss excluded |
| Dual supply packages | 4 × 6 + 7 × 1 + 1 × 5 + 3 × 0.05 + 1 × 8 | 44.15 mA | Per rail, in order of populated types from OPA4197, OPA4191, LM13700, TMUX6112, SSI2164, AD633 |
| Track and reference screen | 3 × 0.625 + 1 × 0.063 + 1 × 1.25 + 1.6 | 4.788 mA | Includes signal dividers as full reference loads and 1.6 mA for bias, detectors and inverter |
| Red lamps | 3 × 2.31 | 6.93 mA | 5.01 V on minimum 2.178 kΩ, all tracks high |
| Logic feed | 7 + 3 + 1.13 × 1 + 0.54 × 1 | 11.67 mA | Regulator IQ, HC switching and threshold reserve, gate pulls, detector and toggle pulls |
| Regulator input | 11.3 − 0.101 × feed | 10.12133 V | 100 Ω +1%, steady state |
| Driver headroom | 11.3 − 5 × (1 + 1.515/100) | 6.22425 V | 100 kΩ destination. Check actual swing and stability |
| Positive rail | 44.15 + 2 + 6.93 + 4.788 + 1.2 + 11.67 + 6 | 76.738 mA | Dual ICs, comparators, lamps, tracks, reference IQ, logic, drive reserve |
| Negative rail | 44.15 + 8 | 52.15 mA | Dual ICs and sink reserve |
| Continuous margin | 96 − higher rail | 19.262 mA | 50 °C fuse screen, excludes faults and inrush |

## Rejection experiment

A gain mismatch leaves a second attack in the tail.

Capture a 2 s hold and a 50 ms tap at fast and slow HAND. Subtract BOTH from HIT plus BOW.

Proposed pass condition. After 2 ms settling keep residual below 50 mV and each tip under 40 mV two seconds after release.

## Package audit

232 proposed fitted instances across 197 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| buslogic.ic | 1 logic | — | buslogic.ic.input, buslogic.ic.output |
| busreference.ic | 1 reference | — | busreference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/busreference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontsRISE plus wiper, minus E, drive B · 7/6/5 hands/frontsHAND plus wiper, minus E, drive B · 8/9/10 hands/frontsTAIL plus wiper, minus E, drive B · 14/13/12 hands/frontkSHAPE unity wiper buffer | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/frontiMOVE sense follower, local feedback · 7/6/5 send/frontoBOW plus CV, split feedback at tip and driver · 8/9/10 send/frontoHIT plus CV, split feedback at tip and driver · 14/13/12 send/frontoBOTH plus CV, split feedback at tip and driver | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | 1/2/3 hands/frontiGATE plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| rearSlow1 | 1/2/3 level from + leveltap and − level unity feedback · 7/6/5 duration from + durationtap and − duration unity feedback · 8/9/10 Ecmd from + Ecmdtap and − Ecmd unity feedback · 14/13/12 Edrive from + Ecmd and − EE | — | rearSlow1VCC, rearSlow1VEE |
| rearSlow2 | 1/2/3 E from + Ecap and − E unity feedback · 7/6/5 onset from + onsettap and − onset unity feedback · 8/9/10 movement from + movementtap and − movement unity feedback · 14/13/12 Xtarget from + Xtargettap and − Xtarget unity feedback | — | rearSlow2VCC, rearSlow2VEE |
| rearSlow3 | 1/2/3 Xcmd from + Xcmdtap and − Xcmd unity feedback · 7/6/5 Xdrive from + Xcmd and − XE · 8/9/10 X from + Xcap and − X unity feedback · 14/13/12 XHeld from + XHeld memory and − XHeld unity feedback | — | rearSlow3VCC, rearSlow3VEE |
| rearSlow4 | 1/2/3 taken from + GND and − taken virtual ground · 7/6/5 HIT from + HIThalf and − HITsense · 8/9/10 BOW from + taken and − BOW unity feedback · 14/13/12 negativeSum from + GND and − negativeSum virtual ground | — | rearSlow4VCC, rearSlow4VEE |
| rearSlow5 | 1/2/3 BOTH from + GND and − BOTH virtual ground | 7/6/5 Ground plus, minus follows isolated output · 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | rearSlow5VCC, rearSlow5VEE |
| handsslow1 | 1/2/3 RISE from + RISE wiper and − RISE unity feedback · 7/6/5 HAND from + HAND wiper and − HAND unity feedback · 8/9/10 TAIL from + TAIL wiper and − TAIL unity feedback · 14/13/12 DEPTH from + DEPTH wiper and − DEPTH unity feedback | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 negMove from + GND and − moveNull | 7/6/5 Ground plus, minus follows isolated output · 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow2VCC, handsslow2VEE |
| timenand1 | 1/2/3 STOP = NAND(POR, 5V) · 4/5/6 RUN = NAND(STOP, STOP) · 9/10/8 osc = NAND(tickRC, tickRC) · 12/13/11 tick = NAND(osc, osc) | — | timenand15V |
| timenand2 | 1/2/3 N5 = NAND(RUN, KEY) · 4/5/6 notN5 = NAND(N5, N5) · 9/10/8 N7 = NAND(notSTART, notpassed) · 12/13/11 N8 = NAND(KEY, N7) | — | timenand25V |
| timenand3 | 1/2/3 notN8 = NAND(N8, N8) | 4/5/6 Both inputs grounded, Y open · 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand35V |
| timeff1 | 1/2/3/4/5/6 KEYMeta samples GATE on tick rise. /CLR RUN, /PRE high, complement notKEYMeta · 13/12/11/10/9/8 KEY samples KEYMeta on tick rise. /CLR RUN, /PRE high, complement notKEY | — | timeff15V |
| timeff2 | 1/2/3/4/5/6 passedMeta samples SHAPED on tick rise. /CLR RUN, /PRE high, complement notpassedMeta · 13/12/11/10/9/8 passed samples passedMeta on tick rise. /CLR RUN, /PRE high, complement notpassed | — | timeff25V |
| timeff3 | 1/2/3/4/5/6 START samples notN8 on tick rise. /CLR RUN, /PRE high, complement notSTART | 13/12/11/10/9/8 D and clock grounded, preset and clear high, outputs open | timeff35V |
| pathmux1 | 3/1/2 levelleg0 through switch high on notN5 to leveltap · 14/16/15 levelleg1 through switch high on N5 to leveltap · 11/9/10 durationleg0 through switch high on notN5 to durationtap · 6/8/7 durationleg1 through switch high on N5 to durationtap | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 Edump through switch high on STOP to GND · 14/16/15 Xtargetleg0 through switch high on START to Xtargettap · 11/9/10 Xtargetleg1 through switch high on notSTART to Xtargettap · 6/8/7 Xdump through switch high on notKEY to GND | — | pathmux2VCC, pathmux2VEE |
| pathmux3 | 3/1/2 XHeld source through switch high on notN5 to XHeld memory · 14/16/15 XHeld initial source through switch high on STOP to XHeld memory | 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux3VCC, pathmux3VEE |
| pathamp1 | 1/2/3 firstdrive from + GND and − firstnull · 7/6/5 negFirst from + GND and − negFirstsum | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp1VCC, pathamp1VEE |
| pathota1 | 1/2/3/4/5/7/8 EI, diode open, + Egoal, − Esense, I to Ecap, buffer input grounded, output open · 16/15/14/13/12/10/9 XI, diode open, + Xgoal, − Xsense, I to Xcap, buffer input grounded, output open | — | pathota1VCC, pathota1VEE |
| pathcmp1 | 1/2/3 SHAPED open collector, + SHAPEDA and − SHAPEDB | 7/6/5 plus ground, minus +REF, output isolated | pathcmp1VCC |
| cell1 | 2/3/4 firstsenseI, control firstvc, current into firstnull · 7/6/5 firstvoiceI, control firstvc, current into negFirstsum | 10/11/12 Ground I, VC and O · 15/14/13 Ground I, VC and O | cell1VCC, cell1VEE |

## Open evidence

| MPN | Field | Consequence | Next check |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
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
| SSI2164S-TU | order_code | Listing does not distinguish TU from RT | Match sealed packing label and exact tube suffix before consignment |

## Outside the fitted total

| Category | Item | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 |
| finish | Black jack nuts | 2 |
| finish | Red jack nuts | 3 |
| finish | Silver 6 × 9 × 0.5 mm washers | 5 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
