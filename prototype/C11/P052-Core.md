# P052-Core · Accumulating Accent

Send six taps to a filter cutoff and listen for a higher crest when the taps bunch together.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p052) · [Grouped population](P052-Core-bom.md) · [Per-instance CSV](P052-Core.csv)

## Playing states

Successive edges add to the surviving voltage. CAP limits the store. KNEE changes the slope of the last approach. Only positive packets are admitted. LEAK raises discharge conductance.

| Condition | Response |
| --- | --- |
| Timing | A 20 ms trigger produces a nominal 2.62 ms packet. Use ≥10 ms edge spacing on each input. An edge during the shot is lost. |
| Startup | Hold inputs low until both rails settle and RUN rises. STOP clears the stores. Allow 300 ms before playing. |
| Reset | CLEAR pulls down the bucket and aborts active shots. |
| Simultaneous | CLEAR aborts a packet. Release it with trigger inputs low. Reducing CAP engages the catch resistor even between taps. |
| Clipping | Negative charge commands are inhibited below the floor. A falling CAP can briefly sit below the stored level. Let the catch settle. |
| Inactive | No taps leaves passive decay. LIMIT goes low near silence even at CAP zero. |
| Failure | The shot could count a held trigger twice or miss its next edge. |
| Recovery | Unpatch a fault, mute downstream, remove power and allow complete discharge. Check both rails, RUN and the initial state on restart. |
| Impedance | Front buffers all raw wipers and jack inputs. Keep timing capacitors, comparator inputs and virtual grounds local to the rear engine. |
| Depth with cable | 10 mm shoulder and 12 mm posts. About 43.3 mm through the plug, reserve 53…58 mm with bend. Cable and stack tolerance unverified. |

## Signal flow

```text
TRIG → add shot → gated current → bucket → ENV → bleed
CAP − ENV → KNEE → current taper
ENV versus CAP and floor → catch and LIMIT
STEP → packet current. LEAK → inverted bleed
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
  hands -->|"STEP · buffered CV"| path
  hands -->|"LEAK · buffered CV"| path
  hands -->|"CAP · buffered CV"| path
  hands -->|"KNEE · buffered CV"| path
  hands -->|"TRIG · conditioned logic"| time
  hands -->|"CLEAR · conditioned logic"| time
  path -->|"ENV · buffered track ends"| hands
  path -->|"error · buffered track ends"| hands
  path -->|"soft · buffered track ends"| hands
  path -->|"ENV · CV or gate to matching driver"| send
  path -->|"LIMIT · CV or gate to matching driver"| send
  time -->|"RUN STOP add LIMIT · 5 V control"| path
  path -->|"near above zero · collector status"| time
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Protect the bus and make two separate 5 V domains | Shrouded 10-pin entry, REF5050 and inverter, filtered UA78L05 and gate threshold | 28 |
| hands | Read the gesture and patch | Gate hysteresis, CV clamps, buffered dividers and local indicator loops | 40 |
| send | Drive the cable | OPA4197 with 1.5 kΩ isolation, tip feedback via 100 kΩ and 1 nF local feedback | 9 |
| time | Count fixed packets | One non-retriggerable section per trigger input | 16 |
| path | Build and leak finite charge packets | HC221 gates an OTA current through a dump switch. Buffered store drives the two leakage arms and the ceiling detector. | 68 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate6 | mate6.plug ↔ mate6.socket | 5V, CREF, GND |
| mate12 | mate12.plug ↔ mate12.socket | STEP, LEAK, CAP |
| mate15 | mate15.plug ↔ mate15.socket | KNEE, NC, NC |
| mate16 | mate16.plug ↔ mate16.socket | TRIG, CLEAR, NC |
| mate18 | mate18.plug ↔ mate18.socket | ENV, error, soft |
| mate21 | mate21.plug ↔ mate21.socket | ENV, LIMIT, NC |

## Surface and normals

Legends retain their source text. Only centre clicks are signed. Switch legends are ordered open then grounded.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sSTEP | STEP | unipolar fader | live | Charge per accepted edge | 0…5 V | Up or clockwise increases | Local high impedance follower | Red indicates manual setting, independent of modulation | frontsSTEP.panel |
| sLEAK | LEAK | unipolar fader | live | Raise the bleed conductance | 0…100% between GND and ENV | Up or clockwise increases | Local high impedance follower | Red follows actual LEAK contribution, dark when its source is zero | partsLEAK |
| sCAP | CAP | unipolar fader | live | Upper level | 0…5 V | Up or clockwise increases | Local high impedance follower | Red indicates manual setting, independent of modulation | frontsCAP.panel |
| kKNEE | KNEE | continuous | secondary | Widen the soft approach to CAP | 0…100% between error and soft | Up or clockwise increases | Local high impedance follower | — | partkKNEE |
| iTRIG | TRIG | input | patch | Add one packet | 0/5 V detection target ≥5 ms each level. Space successive rises ≥10 ms, low when CLEAR lifts | 0 V | 100 kΩ tip, 100 kΩ sense | — | frontiTRIG.panel |
| iCLEAR | CLEAR | input | patch | Drain the store and inhibit packets | 0/5 V detection target ≥5 ms each level. Hold high ≥5 ms to drain the bucket | 0 V | 100 kΩ tip, 100 kΩ sense | — | frontiCLEAR.panel |
| oENV | ENV | output | patch | Leaking accent | 0…5 V | Zero inactive after settling | ≥100 kΩ, ≤1 nF | — | frontoENV.panel |
| oLIMIT | LIMIT | output | patch | High near the ceiling | 0/5 V gate | Zero inactive after settling | ≥100 kΩ, ≤1 nF | — | frontoLIMIT.panel |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Six taps at 2 Hz | 0.32725 × Σ exp(−n / (2 × 0.1)), n=0…5 | 0.32947 V | STEP 2.5 V, LEAK zero, CAP 5 V, hard knee. Instantaneous packet approximation |
| Six taps at 10 Hz | 0.32725 × Σ exp(−n / (10 × 0.1)), n=0…5 | 0.51642 V | STEP 2.5 V, LEAK zero, CAP 5 V, hard knee. Instantaneous packet approximation |
| Clear residual | 5 × exp(−5 ms / (1.865 kΩ × 210 nF)) | 0.01427 mV | Assume 350 Ω closed switch, 1% resistor and 5% capacitor maxima, no injection |
| Dual supply packages | 2 × 6 + 5 × 1 + 1 × 5 + 1 × 0.05 | 22.05 mA | Per rail, in order of populated types from OPA4197, OPA4191, LM13700, TMUX6112, SSI2164, AD633 |
| Track and reference screen | 3 × 0.625 + 1 × 0.063 + 0 × 1.25 + 1.6 | 3.538 mA | Includes signal dividers as full reference loads and 1.6 mA for bias, detectors and inverter |
| Red lamps | 3 × 2.31 | 6.93 mA | 5.01 V on minimum 2.178 kΩ, all tracks high |
| Logic feed | 7 + 3 + 1.13 × 2 + 0.54 × 3 | 13.88 mA | Regulator IQ, HC switching and threshold reserve, gate pulls, detector and toggle pulls |
| Regulator input | 11.3 − 0.101 × feed | 9.89812 V | 100 Ω +1%, steady state |
| Driver headroom | 11.3 − 5 × (1 + 1.515/100) | 6.22425 V | 100 kΩ destination. Check actual swing and stability |
| Positive rail | 22.05 + 3 + 6.93 + 3.538 + 1.2 + 13.88 + 6 | 56.598 mA | Dual ICs, comparators, lamps, tracks, reference IQ, logic, drive reserve |
| Negative rail | 22.05 + 8 | 30.05 mA | Dual ICs and sink reserve |
| Continuous margin | 96 − higher rail | 39.402 mA | 50 °C fuse screen, excludes faults and inrush |

## Rejection experiment

The shot could count a held trigger twice or miss its next edge.

Compare six 20 ms pulses at 2 and 10 Hz after clear. Use STEP halfway, LEAK zero, CAP full and KNEE minimum. Then lower CAP and clear.

Proposed pass condition. Faster crest at least 20% higher. No sustained overshoot above CAP by 30 mV after 3 ms. Below 10 mV after 5 ms clear.

## Package audit

161 proposed fitted instances across 129 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| buslogic.ic | 1 logic | — | buslogic.ic.input, buslogic.ic.output |
| busreference.ic | 1 reference | — | busreference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/busreference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontsSTEP plus wiper, minus E, drive B · 7/6/5 hands/frontsCAP plus wiper, minus E, drive B · 8/9/10 send/frontoENV plus CV, split feedback at tip and driver · 14/13/12 send/frontoLIMIT plus CV, split feedback at tip and driver | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.cmp.1 | 1/2/3 hands/frontiTRIG plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 hands/frontiCLEAR plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| rearSlow1 | 1/2/3 error from + errorhalf and − errorsense · 7/6/5 soft from + softtap and − soft unity feedback · 8/9/10 charge from + chargetap and − charge unity feedback · 14/13/12 stepInv from + stepInvhalf and − stepInvsense | — | rearSlow1VCC, rearSlow1VEE |
| rearSlow2 | 1/2/3 packetdrive from + stepInv and − packetE · 7/6/5 floor from + floortap and − floor unity feedback · 8/9/10 nearRef from + nearReftap and − nearRef unity feedback · 14/13/12 ENV from + bucket and − ENV unity feedback | — | rearSlow2VCC, rearSlow2VEE |
| rearSlow3 | 1/2/3 negativeLeak from + GND and − negativeLeak virtual ground | 7/6/5 Ground plus, minus follows isolated output · 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | rearSlow3VCC, rearSlow3VEE |
| handsslow1 | 1/2/3 STEP from + STEP wiper and − STEP unity feedback · 7/6/5 LEAK from + LEAK wiper and − LEAK unity feedback · 8/9/10 LEAKB from + LEAK and − LEAKE · 14/13/12 CAP from + CAP wiper and − CAP unity feedback | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 KNEE from + KNEE wiper and − KNEE unity feedback | 7/6/5 Ground plus, minus follows isolated output · 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow2VCC, handsslow2VEE |
| timenand1 | 1/2/3 notCLEAR = NAND(CLEAR, CLEAR) · 4/5/6 STOP = NAND(POR, notCLEAR) · 9/10/8 RUN = NAND(STOP, STOP) · 12/13/11 notzero = NAND(zero, zero) | — | timenand15V |
| timenand2 | 1/2/3 N5 = NAND(near, notzero) · 4/5/6 notN5 = NAND(N5, N5) · 9/10/8 N7 = NAND(RUN, notN5) · 12/13/11 notN7 = NAND(N7, N7) | — | timenand25V |
| timenand3 | 1/2/3 LIMIT = NAND(N7, 5V) · 4/5/6 notabove = NAND(above, above) · 9/10/8 N11 = NAND(add, notabove) · 12/13/11 notN11 = NAND(N11, N11) | — | timenand35V |
| timenand4 | 1/2/3 N13 = NAND(RUN, notN11) · 4/5/6 notN13 = NAND(N13, N13) · 9/10/8 N15 = NAND(RUN, above) · 12/13/11 notN15 = NAND(N15, N15) | — | timenand45V |
| timetime1 | 13/1/2/3/14/15 add on TRIG rise at B, A low, /CLR RUN, inverse notadd | 5/9/10/11/6/7 A, B, clear low. Outputs and RC pins isolated | timetime15V |
| pathota1 | 1/2/3/4/5/7/8 packetI, diode open, + charge, − GND, I to source, buffer input grounded, output open | 16/15/14/13/12/10/9 Inputs at ground, bias, diode, buffers and output open | pathota1VCC, pathota1VEE |
| pathcmp1 | 1/2/3 above open collector, + aboveA and − aboveB · 7/6/5 zero open collector, + zeroA and − zeroB | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 near open collector, + nearA and − nearB | 7/6/5 plus ground, minus +REF, output isolated | pathcmp2VCC |
| pathmux1 | 3/1/2 sourcelimited through switch high on notN13 to bucket · 14/16/15 source through switch high on N13 to GND · 11/9/10 zeroStoredump through switch high on STOP to GND · 6/8/7 catchIn through switch high on notN15 to bucket | — | pathmux1VCC, pathmux1VEE |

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
