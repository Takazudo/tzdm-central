# P053-Core · Held-time Release

Alternate staccato and long notes at a common peak. Advance EXTRA while keeping BASE set.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p053) · [Grouped population](P053-Core-bom.md) · [Per-instance CSV](P053-Core.csv)

## Playing states

The key drives ENV upward while AGE charges toward 5 V. On release, stop measuring and read a capped combination of BASE and EXTRA. The measured age itself sets extra time.

| Condition | Response |
| --- | --- |
| Timing | Use gates ≥40 ms and gaps ≥20 ms. A fresh gate attacks from the remaining level. The timer clears age even for short notes. |
| Startup | Hold inputs low until both rails settle and RUN rises. STOP clears the stores. Allow 300 ms before playing. |
| Reset | RESET drains the envelope and all age stores. |
| Simultaneous | RESET overrides the key. Return GATE low before rearming. Changing LIMIT or EXTRA on a tail changes its remaining slope. |
| Clipping | Above the ceiling, additional age has no effect. At LIMIT zero the release uses the fastest command. |
| Inactive | AGE retains the last duration through the tail, subject to leakage. ENV tends toward zero. |
| Failure | Hold leakage can erase a long-note tail. |
| Recovery | Unpatch a fault, mute downstream, remove power and allow complete discharge. Check both rails, RUN and the initial state on restart. |
| Impedance | Front buffers all raw wipers and jack inputs. Keep timing capacitors, comparator inputs and virtual grounds local to the rear engine. |
| Depth with cable | 10 mm shoulder and 12 mm posts. About 43.3 mm through the plug, reserve 53…58 mm with bend. Cable and stack tolerance unverified. |

## Signal flow

```text
GATE → age clear → 1 MΩ charge while held → AGE
BASE + scaled age → half sum → min with LIMIT → release rate
GATE → RISE or release rate → ENV
AGE → EXTRA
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
  hands -->|"BASE · buffered CV"| path
  hands -->|"EXTRA · buffered CV"| path
  hands -->|"LIMIT · buffered CV"| path
  hands -->|"GATE · conditioned logic"| time
  hands -->|"RESET · conditioned logic"| time
  path -->|"effectiveAge · buffered track ends"| hands
  path -->|"ENV · CV or gate to matching driver"| send
  path -->|"AGE · CV or gate to matching driver"| send
  time -->|"RUN STOP ZERO count GATE · 5 V control"| path
  path -->|"limited · collector status"| time
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Protect the bus and make two separate 5 V domains | Shrouded 10-pin entry, REF5050 and inverter, filtered UA78L05 and gate threshold | 28 |
| hands | Read the gesture and patch | Gate hysteresis, CV clamps, buffered dividers and local indicator loops | 37 |
| send | Drive the cable | OPA4197 with 1.5 kΩ isolation, tip feedback via 100 kΩ and 1 nF local feedback | 12 |
| time | Remember elapsed key time | Edge timer, gate-qualified integration and release ceiling selector | 23 |
| path | Use held time to steer the tail | TMUX-gated RC age with buffered scaled return, LM393B time ceiling and LM13700 envelope follower. | 78 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate6 | mate6.plug ↔ mate6.socket | 5V, CREF, GND |
| mate12 | mate12.plug ↔ mate12.socket | RISE, BASE, EXTRA |
| mate15 | mate15.plug ↔ mate15.socket | LIMIT, NC, NC |
| mate16 | mate16.plug ↔ mate16.socket | GATE, RESET, NC |
| mate18 | mate18.plug ↔ mate18.socket | effectiveAge, NC, NC |
| mate19 | mate19.plug ↔ mate19.socket | ENV, AGE, NC |

## Surface and normals

Legends retain their source text. Only centre clicks are signed. Switch legends are ordered open then grounded.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sRISE | RISE | unipolar fader | live | Attack time | 0…5 V | Up or clockwise increases | Local high impedance follower | Red indicates manual setting, independent of modulation | frontsRISE.panel |
| sBASE | BASE | unipolar fader | live | Release at zero effective age | 0…5 V | Up or clockwise increases | Local high impedance follower | Red indicates manual setting, independent of modulation | frontsBASE.panel |
| sEXTRA | EXTRA | unipolar fader | live | Depth of age contribution | 0…100% between GND and effectiveAge | Up or clockwise increases | Local high impedance follower | Red follows actual EXTRA contribution, dark when its source is zero | partsEXTRA |
| kLIMIT | LIMIT | continuous | secondary | Cap the combined time command | 0…5 V | Up or clockwise increases | Local high impedance follower | — | frontkLIMIT.panel |
| iGATE | GATE | input | patch | Measure held duration | 0/5 V detection target ≥5 ms each level. Allow ≥40 ms high and ≥20 ms low to measure each note | 0 V | 100 kΩ tip, 100 kΩ sense | — | frontiGATE.panel |
| iRESET | RESET | input | patch | Clear age, selection memory and envelope | 0/5 V detection target ≥5 ms each level. Hold high ≥20 ms, release with GATE low | 0 V | 100 kΩ tip, 100 kΩ sense | — | frontiRESET.panel |
| oENV | ENV | output | patch | Level with age-dependent decay | 0…5 V | Zero inactive after settling | ≥100 kΩ, ≤1 nF | — | frontoENV.panel |
| oAGE | AGE | output | patch | Current age, retained during release | 0…5 V | Retained during tail, zero after reset | ≥100 kΩ, ≤1 nF | — | frontoAGE.panel |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Tail after 0.05 s | 0.5 / (5 − 10 × 1.0884 / 12) | 0.12216 s | Full swing slope estimate, AGE 0.177 V, BASE 2 V, EXTRA full, LIMIT 3 V |
| Tail after 0.5 s | 0.5 / (5 − 10 × 1.9623 / 12) | 0.1486 s | Full swing slope estimate, AGE 1.925 V, BASE 2 V, EXTRA full, LIMIT 3 V |
| Tail after 5 s | 0.5 / (5 − 10 × 3.0000 / 12) | 0.2 s | Full swing slope estimate, AGE 4.966 V, BASE 2 V, EXTRA full, LIMIT 3 V |
| End of reset | 5 × exp(−14 / (1.865 × 1.05)) | 3.9273 mV | Nominal 14 ms reset. Verify timer dielectric at 5 V and minimum pulse before accepting short notes |
| Mid-travel envelope current | (5 − 10 × 2.5 / 12) / 100 kΩ | 29.16667 µA | Zero modulation, ideal emitter transfer and no attack boost |
| Slowest neutral leg | 5 × 1 µF / 8.333 µA | 0.6 s | Full travel 5 V, slope approximation. End curvature and switch loss excluded |
| Dual supply packages | 3 × 6 + 4 × 1 + 1 × 5 + 3 × 0.05 | 27.15 mA | Per rail, in order of populated types from OPA4197, OPA4191, LM13700, TMUX6112, SSI2164, AD633 |
| Track and reference screen | 3 × 0.625 + 1 × 0.063 + 0 × 1.25 + 1.6 | 3.538 mA | Includes signal dividers as full reference loads and 1.6 mA for bias, detectors and inverter |
| Red lamps | 3 × 2.31 | 6.93 mA | 5.01 V on minimum 2.178 kΩ, all tracks high |
| Logic feed | 7 + 3 + 1.13 × 2 + 0.54 × 1 | 12.8 mA | Regulator IQ, HC switching and threshold reserve, gate pulls, detector and toggle pulls |
| Regulator input | 11.3 − 0.101 × feed | 10.0072 V | 100 Ω +1%, steady state |
| Driver headroom | 11.3 − 5 × (1 + 1.515/100) | 6.22425 V | 100 kΩ destination. Check actual swing and stability |
| Positive rail | 27.15 + 2 + 6.93 + 3.538 + 1.2 + 12.80 + 6 | 59.618 mA | Dual ICs, comparators, lamps, tracks, reference IQ, logic, drive reserve |
| Negative rail | 27.15 + 8 | 35.15 mA | Dual ICs and sink reserve |
| Continuous margin | 96 − higher rail | 36.382 mA | 50 °C fuse screen, excludes faults and inrush |

## Rejection experiment

Hold leakage can erase a long-note tail.

After reset, compare 50 ms, 500 ms and 5 s gates at fastest attack. Also compare 10 s. Check equal crests to 50 mV before comparing 90–10% release slopes.

Proposed pass condition. Equivalent full-swing times increase to LIMIT. Five and ten seconds differ by under 5%. A 50 ms gate changes by under 10% between EXTRA stops at BASE 2 V.

## Package audit

178 proposed fitted instances across 143 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| buslogic.ic | 1 logic | — | buslogic.ic.input, buslogic.ic.output |
| busreference.ic | 1 reference | — | busreference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/busreference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontsRISE plus wiper, minus E, drive B · 7/6/5 hands/frontsBASE plus wiper, minus E, drive B · 8/9/10 hands/frontkLIMIT unity wiper buffer · 14/13/12 send/frontoENV plus CV, split feedback at tip and driver | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/frontoAGE plus CV, split feedback at tip and driver | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | 1/2/3 hands/frontiGATE plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 hands/frontiRESET plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| rearSlow1 | 1/2/3 AGE from + ageStore and − AGE unity feedback · 7/6/5 effectiveAge from + AGE and − effectiveAge unity feedback · 8/9/10 total from + totaltap and − total unity feedback · 14/13/12 release from + releasetap and − release unity feedback | — | rearSlow1VCC, rearSlow1VEE |
| rearSlow2 | 1/2/3 goal from + goaltap and − goal unity feedback · 7/6/5 speed from + speedtap and − speed unity feedback · 8/9/10 ENVcmd from + ENVcmdtap and − ENVcmd unity feedback · 14/13/12 ENVdrive from + ENVcmd and − ENVE | — | rearSlow2VCC, rearSlow2VEE |
| rearSlow3 | 1/2/3 ENV from + ENVcap and − ENV unity feedback | 7/6/5 Ground plus, minus follows isolated output · 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | rearSlow3VCC, rearSlow3VEE |
| handsslow1 | 1/2/3 RISE from + RISE wiper and − RISE unity feedback · 7/6/5 BASE from + BASE wiper and − BASE unity feedback · 8/9/10 EXTRA from + EXTRA wiper and − EXTRA unity feedback · 14/13/12 EXTRAB from + EXTRA and − EXTRAE | — | handsslow1VCC, handsslow1VEE |
| timenand1 | 1/2/3 notRESET = NAND(RESET, RESET) · 4/5/6 STOP = NAND(POR, notRESET) · 9/10/8 RUN = NAND(STOP, STOP) · 12/13/11 N4 = NAND(RUN, GATE) | — | timenand15V |
| timenand2 | 1/2/3 notN4 = NAND(N4, N4) · 4/5/6 N6 = NAND(notN4, notZERO) · 9/10/8 notN6 = NAND(N6, N6) · 12/13/11 count = NAND(N6, 5V) | — | timenand25V |
| timenand3 | 1/2/3 N9 = NAND(RUN, notZERO) · 4/5/6 notlimited = NAND(limited, limited) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand35V |
| timetime1 | 13/1/2/3/14/15 ZERO on notN4 rise at B, A low, /CLR RUN, inverse notZERO | 5/9/10/11/6/7 A, B, clear low. Outputs and RC pins isolated | timetime15V |
| pathmux1 | 3/1/2 ageInput through switch high on count to ageStore · 14/16/15 agedump through switch high on N9 to GND · 11/9/10 releaseleg0 through switch high on limited to releasetap · 6/8/7 releaseleg1 through switch high on notlimited to releasetap | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 goalleg0 through switch high on notN4 to goaltap · 14/16/15 goalleg1 through switch high on N4 to goaltap · 11/9/10 speedleg0 through switch high on notN4 to speedtap · 6/8/7 speedleg1 through switch high on N4 to speedtap | — | pathmux2VCC, pathmux2VEE |
| pathmux3 | 3/1/2 ENVdump through switch high on STOP to GND · 14/16/15 fastRise through switch high on notN4 to ENVE | 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux3VCC, pathmux3VEE |
| pathcmp1 | 1/2/3 limited open collector, + limitedA and − limitedB | 7/6/5 plus ground, minus +REF, output isolated | pathcmp1VCC |
| pathota1 | 1/2/3/4/5/7/8 ENVI, diode open, + ENVgoal, − ENVsense, I to ENVcap, buffer input grounded, output open | 16/15/14/13/12/10/9 Inputs at ground, bias, diode, buffers and output open | pathota1VCC, pathota1VEE |

## Open evidence

| MPN | Field | Consequence | Next check |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| BAT54S,215 | suffix | Packing variant only in listing | Check 12NC against manufacturer |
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
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 1 |
| finish | Black jack nuts | 2 |
| finish | Red jack nuts | 2 |
| finish | Silver 6 × 9 × 0.5 mm washers | 4 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
