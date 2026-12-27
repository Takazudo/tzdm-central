# P089-Core · Spectral Balance

Patch HIGH and LOW to two modulation depths. With WIN connected, centre TILT and sweep a sine across SPLIT.

**Physical hold · hardware tests NOT RUN.** [Engineering notes](engineering.md#p089) · [Grouped population](P089-Core-bom.md) · [Per-instance CSV](P089-Core.csv)

## Playing states

Derive a complementary pair before taking magnitudes. Tilt the comparison, keep both measurement outputs unweighted and veto small levels. Both band averages stay continuous when the weighted winner changes.

| Condition | Response |
| --- | --- |
| Timing | SMOOTH crosses one-third and two-thirds of travel with hysteresis. Wait five averaging constants at each frequency. |
| Startup | RUN inhibits WIN while the RC logic starts. Allow 0.7 s with an empty jack for both averaging stores to discharge. |
| Reset | RUN low overrides both decision states. Full reset requires both rails off and capacitors discharged. |
| Simultaneous | Veto wins over a positive tilt. At equality hysteresis retains the last sign. The click is an approximation to equal weighting. |
| Clipping | Out-of-range peaks may saturate a rectifier and misreport the ratio. Return to a known mid-band tone and wait for settling. |
| Inactive | WIN is low below the veto even when one rectifier has a residual DC error. No automatic level normalization. |
| Failure | Click error and low-level hysteresis could overwhelm the intended frequency comparison. |
| Recovery | Remove fault and mute the downstream patch. Verify both rails, then repeat startup and the rejection test before use. |
| Impedance | Raw track ends and knob timing capacitors stay on the front. Summing, gain and sample nodes stay on their own board. Only buffered signals, logic and rails cross. |
| Depth with cable | 10 mm shoulder + two 1.6 mm boards + 12 mm spacer + assumed 18 mm plug = 43.2 mm behind plate. Allow 10…15 mm extra bend pending cable measurement. |

| Prior condition | Event | Proposed response |
| --- | --- | --- |
| STOP or both below veto | Any tilt | WIN low |
| Audible | Weighted sign above positive trip | WIN high |
| Audible | Weighted sign below negative trip | WIN low |
| Audible | Between sign trips | Keep the prior sign |

## Signal flow

```text
IN → SPLIT high-pass and complementary subtraction → two rectifiers → SMOOTH
band means → HIGH and LOW
weighted sign TILT and max level vs SENSE → RUN-qualified WIN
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
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC VEE GND ±REF 5V · supply"| path
  rack -->|"5V GND · supply"| time
  hands -->|"IN · audio and weighted control"| path
  hands -->|"treble · audio and weighted control"| path
  hands -->|"SENSE · audio and weighted control"| path
  hands -->|"SMOOTH · audio and weighted control"| path
  hands -->|"TILT · audio and weighted control"| path
  path -->|"HIGH · level"| send
  path -->|"LOW · level"| send
  path -->|"HIGH · signed comparison endpoints"| hands
  path -->|"negativeLow · signed comparison endpoints"| hands
  path -->|"BRIGHT AUDIBLE · 5 V collectors"| time
  time -->|"WIN · gate"| send
```

| Block | Purpose | Topology | Count |
| --- | --- | --- | --- |
| rack | Protect and condition rack power | Keyed entry, series Schottkys, PTCs, reservoirs, REF5050 and inverter, UA78L05 | 24 |
| hands | Read the playing controls and tips | Switched inputs, clamps, RC networks and wiper followers | 25 |
| send | Drive each cable independently | 1.5 kΩ isolation with remote DC feedback on contour outputs | 15 |
| time | Qualify changes before sending gates | Schmitt NAND logic and RC start inhibit | 7 |
| path | Compare relative energy without a false idle gate | Buffered high-pass and subtraction, independent precision rectifiers, common three-speed switches, weighted sign and veto tests | 115 |

| Link | Ends | Contact order |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, GND |
| mate9 | mate9.plug ↔ mate9.socket | IN, treble, SENSE |
| mate12 | mate12.plug ↔ mate12.socket | SMOOTH, TILT, NC |
| mate14 | mate14.plug ↔ mate14.socket | HIGH, LOW, NC |
| mate16 | mate16.plug ↔ mate16.socket | HIGH, negativeLow, NC |
| mate19 | mate19.plug ↔ mate19.socket | WIN, NC, NC |

## Surface and normals

Source IDs retain their kind and label. Only centre clicks are signed. Switch legends follow contact 1 then contact 3.

| ID | Legend | Role | Priority | Function | Range | Normal | Load | Lamp or states | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sSMOOTH | SMOOTH | unipolar fader | live | Lengthen averaging in three steps | 0.90 / 9.09 / 100 ms | Live, up increases | Local high impedance follower | Red follows the manual fraction | portsSMOOTH.panel |
| sSENSE | SENSE | unipolar fader | live | Lower the silence veto | 0.974…0.089 V | Live, up increases | Local high impedance follower | Red follows the manual fraction | portsSENSE.panel |
| kSPLIT | SPLIT | continuous | live | Raise the crossover | 152…3386 Hz | Live, clockwise increases | 100 kΩ variable resistance, wiper strapped | — | partkSPLIT |
| bTILT | TILT | centre click | live | Weight HIGH against LOW for WIN | −1…+1 | Centre click for neutral, check offset | Local high impedance follower | — | partbTILT |
| iIN | IN | input | patch | Supply the waveform | ±3 V peak, DC coupled | 0 V | 1 MΩ tip, 4.7 kΩ series | — | portiIN.panel |
| oHIGH | HIGH | output | patch | Upper level | 0…4 V | Unpatched tip driven, TN isolated | ≥100 kΩ, ≤1 nF. 1.5 kΩ in split feedback | — | portoHIGH.panel |
| oLOW | LOW | output | patch | Lower level | 0…4 V | Unpatched tip driven, TN isolated | ≥100 kΩ, ≤1 nF. 1.5 kΩ in split feedback | — | portoLOW.panel |
| oWIN | WIN | output | patch | Upper weight wins above inhibit | 0/5 V | Unpatched tip driven, TN isolated | ≥100 kΩ, ≤1 nF. 1.5 kΩ outside feedback | — | portoWIN.panel |

## Transfer and limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Crossover | 1 / (2π × 54700 × 10 nF) | 290.95968 Hz | Mid travel, low = input − high. At equality each mean is 0.450 V per peak volt |
| Rising bias | 2 × 4.7/1000 × 2.5 | 0.0235 V | At electrical centre HIGH must beat LOW by about 23.5 mV. Mechanical click may differ |
| Veto minimum | 5 / (1+1000/22+1000/100) | 0.08857 V | Max sensitivity. Held pair also feeds both comparators |
| Cable divider | 100 / (100 + 1.5) | 0.98522 ratio | 100 kΩ receiver. Capacitive pole at 1 nF is above 106 kHz. DC contour outputs sense the tip |
| Opposed fault | 24²/1485 | 0.38788 W | 1% low 1206 limit. Single 12 V ground short draws ≤8.09 mA in this model |
| Dual rail packages | 7 × 6 + 3 × 1 + 0 × 8 + 1 × 0.05 | 45.05 mA per rail | OPA4197, OPA4191, SSI2164, TMUX6112 package allowances in order. No signal current included |
| Reference upper estimate | 2 × 0.625 + 1 × .063 + 1 × 1.25 + 1.1 | 3.663 mA | Count every pot as a load even on audio, add inverter and 1 mA reserve. Target <10 mA |
| Lamp allowance | 2 × 2.45 | 4.9 mA | 5.3 V / 2.178 kΩ rounded up. Reserve reverse current too |
| Logic feed | 9 + 4 × .54 + 0 × 1.35 | 11.16 mA | 7 regulator, 2 switching reserve, collectors, external gate and threshold. Screen below 20 mA |
| Positive rail | 45.05 + 4.9 + 3.663 + 1.2 + 11.16 + 2 + 14 | 81.973 mA | Dual packages, lamps, tracks, reference quiescent, logic, comparator packages and drive reserve |
| Negative rail | 45.05 + 14 + 1.25 × 1 + 4.9 | 65.2 mA | Dual packages, sink reserve, signed track and lamps |
| Hot rail margin | 96 − max(positive, negative) | 14.027 mA | 80% of 120 mA hold at 50 °C. Excludes faults, inrush and hot-spot coupling |

## Rejection experiment

Click error and low-level hysteresis could overwhelm the intended frequency comparison.

Set the electrical centre and slowest smoothing, maximum sensitivity. Sweep 0.5 and 2 V peak tones at 0.5…2 times SPLIT, then remove the tone.

Proposed pass condition. Require a single rising transition within 20% of SPLIT on both sweeps and WIN low within 0.7 s of silence. Repeat at the click and record drift.

## Package audit

186 proposed fitted instances across 158 groups for one instrument with either panel. Assembly remains open for every group. Use the CSV for terminal assignments, evidence locators and route checks.

| Instance | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| bias.ic | 1 reference | — | bias.ic.VCC |
| five.ic | 1 logic | — | five.ic.input, five.ic.output |
| pool.engine.amp.1 | 1/2/3 rack/bias invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/portsSMOOTH plus wiper, minus E, drive B · 7/6/5 hands/portsSENSE plus wiper, minus E, drive B · 8/9/10 hands/portiIN sense follower, local feedback · 14/13/12 send/portoHIGH plus CV, split feedback at tip and driver | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/portoLOW plus CV, split feedback at tip and driver · 7/6/5 send/portoWIN plus audio, unity feedback before limit | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| levels1 | 1/2/3 lift from + +REF and − lift unity feedback · 7/6/5 half from + halftap and − half unity feedback · 8/9/10 third from + thirdtap and − third unity feedback · 14/13/12 twoThird from + twoThirdtap and − twoThird unity feedback | — | levels1VCC, levels1VEE |
| levels2 | 1/2/3 HIGH from + HIGHstore and − HIGH unity feedback · 7/6/5 LOW from + LOWstore and − LOW unity feedback · 8/9/10 minimum from + veto and − minimum unity feedback | 14/13/12 Ground +, local unity feedback, output isolated | levels2VCC, levels2VEE |
| handsslow1 | 1/2/3 SMOOTH from + SMOOTH wiper and − SMOOTH unity feedback · 7/6/5 SENSE from + SENSE wiper and − SENSE unity feedback · 8/9/10 TILT from + TILT tap and − TILT unity feedback · 14/13/12 treble from + SPLITIn and − treble unity feedback | — | handsslow1VCC, handsslow1VEE |
| timenand1 | 1/2/3 STOP = NAND(POR, POR) · 4/5/6 RUN = NAND(STOP, STOP) · 9/10/8 N3 = NAND(BRIGHT, AUDIBLE) · 12/13/11 notN3 = NAND(N3, N3) | — | timenand15V |
| timenand2 | 1/2/3 N5 = NAND(notN3, RUN) · 4/5/6 WIN = NAND(N5, 5V) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand25V |
| pathamp1 | 1/2/3 bass from + basshalf and − basssense · 7/6/5 HIGHabsinv from + GND and − HIGHabsinvnull · 8/9/10 HIGHabsA from + treble and − HIGHabsAsense · 14/13/12 HIGHabsB from + HIGHabsinv and − HIGHabsBsense | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 HIGHabs from + HIGHabsbus and − HIGHabs unity feedback · 7/6/5 LOWabsinv from + GND and − LOWabsinvnull · 8/9/10 LOWabsA from + bass and − LOWabsAsense · 14/13/12 LOWabsB from + LOWabsinv and − LOWabsBsense | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 LOWabs from + LOWabsbus and − LOWabs unity feedback · 7/6/5 negativeLow from + GND and − negativeLownull · 8/9/10 louderA from + HIGH and − louderAsense · 14/13/12 louderB from + LOW and − louderBsense | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 louder from + louderbus and − louder unity feedback · 7/6/5 unsense from + unsensehalf and − unsensesense | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp4VCC, pathamp4VEE |
| pathcmp1 | 1/2/3 SHORT open collector, + SHORTP and − SHORTM · 7/6/5 MED open collector, + MEDP and − MEDM | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 AUDIBLE open collector, + AUDIBLEP and − AUDIBLEM · 7/6/5 BRIGHT open collector, + BRIGHTP and − BRIGHTM | — | pathcmp2VCC |
| pathmux1 | 3/1/2 HIGHMEDarm through switch high on MED to HIGHstore · 14/16/15 HIGHSHORTarm through switch high on SHORT to HIGHstore · 11/9/10 LOWMEDarm through switch high on MED to LOWstore · 6/8/7 LOWSHORTarm through switch high on SHORT to LOWstore | — | pathmux1VCC, pathmux1VEE |

## Open evidence

| MPN | Field | Consequence | Next check |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| HX PZ2.54-1x3P TP-YQ | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B |
| HYCW-PJ301CM-146B | model | Drawing lacks listing cross-reference | Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | key | Shifted or reversed cable | Confirm pin 1 and shroud with keyed cable |
| IDC2.54-01-05PZS | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| OPA4191IPWR | loop stability | 2.5 MHz typical bandwidth changes loop phase | Measure settling and peaking at maximum pole frequency and cable capacitance |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
| RC0603FR-074K7L | divider ratio | 1% arms alone can reverse a small decision | Screen AUDIBLEPin/Pup and AUDIBLEMin/Mup ratios within 0.1% of unity, then check both trips |
| RC0603FR-074K7L | divider ratio | 1% arms alone can reverse a small decision | Screen BRIGHTPin/Pup and BRIGHTMin/Mup ratios within 0.1% of unity, then check both trips |
| RC0603FR-074K7L | divider ratio | 1% arms alone can reverse a small decision | Screen MEDPin/Pup and MEDMin/Mup ratios within 0.1% of unity, then check both trips |
| RC0603FR-074K7L | divider ratio | 1% arms alone can reverse a small decision | Screen SHORTPin/Pup and SHORTMin/Mup ratios within 0.1% of unity, then check both trips |

## Outside the fitted total

| Category | Item | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 |
| finish | Black jack nuts | 1 |
| finish | Red jack nuts | 3 |
| finish | Silver 6 × 9 × 0.5 mm washers | 4 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
