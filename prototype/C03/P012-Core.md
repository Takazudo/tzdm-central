# P012-Core · Clock Flywheel

Clap a 4 Hz reference into REF. Listen to LOCAL and watch ERROR while changing inertia.

**Physical hold · hardware tests NOT RUN.** [Electrical assumptions and source review](evidence.md) · [Grouped parts](P012-Core-bom.md) · [Expanded CSV](P012-Core.csv)

## Playing states

Independent change from Core · original control set

| Condition | Response |
| --- | --- |
| Timing | Track reference rises at 4…5 Hz. Wait for acquisition before selecting HOLD. Switch filter time constant 10 ms. |
| Startup | Allow the loop to precharge from RATE. Hold RESET for 1 s at a central setting before enabling the divider. |
| Reset | RESET inhibits VCO, clears dividers and connects RATE to storage even in HOLD. Hold for at least 1 s. |
| Simultaneous | Reset overrides HOLD. HOLD isolates corrections after debounce. Coincident phase edges should shorten the correction pulse. |
| Clipping | Control is limited by detector rails. End settings can stall the oscillator. ERROR can approach either 5 V polarity. |
| Inactive | Without REF the detector can pull low. Enter HOLD before interrupting the reference. |
| Failure | Tuning spread or loop oscillation can prevent capture. Ignore signals under rail loss or overdrive. |
| Recovery | Remove the fault, discharge both supplies, restore both rails and wait 1 s. Repeat reset and the first experiment. |
| Impedance | Keep wipers on front and timing, summing and storage nodes on engine. Check return currents and crossing capacitance. |
| Depth with cable | 10 mm front offset and 12 mm posts. Estimate 53 mm behind panel with bend. Reserve 5 mm extra pending cable and mate trials. |

## Signal flow

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  time["engine · time · mixed"]
  path["engine · path · analog"]
  send["front · send · analog"]
  rack -->|"VCC, VEE, 5V, GND, +REF, −REF · supply"| path
  rack -->|"VCC, GND, 5V · supply"| time
  hands -->|"COASTRC · filtered switch sense"| time
  rack -->|"GND, VCC, VEE, 5V, CREF, +REF · supply"| hands
  hands -->|"VCC, VEE, GND · supply"| send
  hands -->|"REF, RESET · 5 V receiver"| time
  hands -->|"RATE · buffered settings"| path
  time -->|"LOCAL, HALF · 5 V logic"| send
  path -->|"ERROR · analog voltage"| send
  time -->|"pcFeed · correction current"| hands
  hands -->|"INERT return · variable resistance return"| path
  time -->|"STOP, tracking enable · 5 V gates"| path
  path -->|"tune · VCO control"| time
```

| Block | Purpose | Behavior | Topology | Parts |
| --- | --- | --- | --- | --- |
| rack | Protect and distribute rack power | Generate logic and bipolar references | Shrouded header, diodes, fuses, filtering, regulator and precision reference | 27 |
| hands | Read COAST, RATE, INERT, REF, RESET | Condition patch inputs and isolate wipers | Track followers, red level lamps and hysteretic receivers | 37 |
| time | Compare rising edges and divide the oscillator | Track reference rises at 4…5 Hz. Wait for acquisition before selecting HOLD. Switch filter time constant 10 ms. | Phase II detector, VCO and toggle chain | 25 |
| path | Pull a square wave toward a reference and hold its tuning | Phase II drives a series resistance into storage. A follower isolates the oscillator. ERROR subtracts the rate setting. | Switched loop memory, follower and differential error buffer | 19 |
| send | Drive LOCAL, HALF, ERROR | Isolate each patch load | Dual feedback for CV, local unity feedback for pulses, independent tip limits | 10 |

| Crossing | Plug and socket | Contacts in order |
| --- | --- | --- |
| mate2 | mate2.plug ↔ mate2.socket | COASTRC, NC, NC |
| mate3 | mate3.plug ↔ mate3.socket | GND, VCC, VEE |
| mate6 | mate6.plug ↔ mate6.socket | 5V, CREF, +REF |
| mate10 | mate10.plug ↔ mate10.socket | REF, RESET, NC |
| mate12 | mate12.plug ↔ mate12.socket | RATE, NC, NC |
| mate13 | mate13.plug ↔ mate13.socket | LOCAL, HALF, NC |
| mate15 | mate15.plug ↔ mate15.socket | ERROR, NC, NC |
| mate16 | mate16.plug ↔ mate16.socket | pcFeed, NC, NC |
| mate17 | mate17.plug ↔ mate17.socket | INERT return, NC, NC |

## Controls and ports

Switch legends run from open to grounded sense. Test lever direction before committing artwork.

| Source | Legend | Role | Priority | Action | Range | Normal | Load | Lamp or throws | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| tCOAST | COAST | two-state toggle | live | Follow the drummer or isolate the loop capacitor | Maintained two-way | Physical setting | 10 kΩ pull-up | TRACK / HOLD | parttCOAST |
| sRATE | RATE | unipolar fader | secondary | Set reset tuning and ERROR origin | 0…5 V, central acquisition zone only | As set, upward increases | High impedance follower | Red tracks wiper level, dark near zero. L open | sRATE.panel |
| sINERT | INERT | unipolar fader | live | Slow correction by adding resistance | 0…10 kΩ nominal | As set, upward increases | Loop current through 4.7 kΩ minimum plus switch | Red in TRACK, dark in HOLD, L open | partsINERT |
| iREF | REF | input | patch | Supply rising phase references | 0…5 V, low ≤0.8 and high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ series | — | iREF.panel |
| iRESET | RESET | input | patch | Inhibit events and reinitialise while high | 0…5 V, low ≤0.8 and high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ series | — | iRESET.panel |
| oLOCAL | LOCAL | output | patch | Play the local square wave | 0/5 V before output resistor | Low when inactive | ≥100 kΩ, 0…10 nF | — | oLOCAL.panel |
| oHALF | HALF | output | patch | Play every second local cycle | 0/5 V before output resistor | Low when inactive | ≥100 kΩ, 0…10 nF | — | oHALF.panel |
| oERROR | ERROR | output | patch | Read tuning correction relative to the live RATE setting | −5…+5 V | Approaches zero in reset | ≥100 kΩ, 0…10 nF | — | oERROR.panel |

## Signal path and limiting case

Use phase comparator II at 5 V. Connect 100 kΩ from R1 to ground, leave R2 open and use 10 nF C0G between the timing pins. Read the 5 V centre curve as an order-of-magnitude estimate around 500 Hz. Six positive-edge toggles divide by 64, then one more gives HALF. Feeding 4…5 Hz straight into the VCO tuning problem would require a much larger timing product. Here the loop asks for 256…320 Hz at the oscillator. In the absence of offset or a direct feed from RATE during tracking, the fader sets the initial frequency on reset. ERROR reports control displacement relative to RATE.

Pin 13 sources or sinks through 4.7 kΩ, the strapped 10 kΩ track and the isolation switch to sense. Put another 4.7 kΩ from sense to the four parallel 10 µF reservoirs. The follower reads sense, giving immediate correction I × 4.7 kΩ as well as the integrated change. At assumed 350 Ω switch resistance and zero detector resistance the driven time constants are 390 and 790 ms. When floating, sense follows the stored voltage. HOLD disconnects the detector and retains this slower term. Engaging during correction drops the instantaneous step. Engage at settled phase before losing REF.

A 2.2 kΩ preset path with 350 Ω switch needs about 705 ms for 0.1% at nominal capacitance. At 44 µF, 2.222 kΩ plus 350 Ω needs 782 ms. A 1 µA leak loses 25 mV/s at 40 µF and 50 mV/s at 20 µF. At 4 Hz and ÷64 that latter loss gives 3.91% drift at 200 Hz/V and 5.86% at 300 Hz/V. See [loop evidence](evidence.md#flywheel-loop) for the simulated edge states and failed tuning corners. Capture, float leakage and HOLD remain conditional.

A 50% lower centre frequency would put 320 Hz above centre. Do not extrapolate a linear 5 V characteristic from the 10 V curves. Map tuning before interpreting settling. A static reference can drive the control to an endpoint.

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| VCO request | 5 × 64 | 320 Hz | ONE feedback at the faster endpoint |
| Lamp allowance | 2 × 2.42 | 4.84 mA | 5.25 V / 2.178 kΩ rounded up, includes tracking indicator |
| Reference load | 2 × 0.625 + 0 × 0.063 + 1.1 | 2.35 mA | All tracks included even when driven by followers, plus inverter and bias reserve |
| Logic feed | 7 + 2 × 1.13 + 1 × 0.54 + 4 | 13.8 mA | Regulator overhead, input collectors, local collector and contact pulls, divider and switching allowance |
| Positive rail | 24.05 + 1 + 13.8 + 2.35 + 4.84 + 0 + 1.2 + 6 | 53.24 mA | Dual-rail ICs including any divider, comparator packages, logic, reference load, lamps, processor input, reference IQ and remaining signal loads |
| Negative rail | 24.05 + 8 | 32.05 mA | Dual-supply packages plus inversion and sinking allowance |

## Rejection experiment

Tuning spread or loop oscillation can prevent capture.

Step 4 to 5 Hz at both inertia ends. Enter HOLD before a 1 s gap, then restore tracking.

Proposed pass condition · Require 1:1 within 1% for eight periods by 15 s, faster settling at minimum inertia, and less than 5% drift in HOLD.

## Physical package ledger

118 proposed parts, 87 groups with open assembly, 9 mate pairs. Revisit these codes and open qualification items · C151161, C17590043, C2500, C2651240, C41417360, C47546, C541850, C56407603, C7501626, C908280, capture. See CSV for exact fields and resolutions.

| Instance | Allocated sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/sRATE plus wiper, minus E, drive B · 7/6/5 send/oLOCAL plus audio, unity feedback before limit · 8/9/10 send/oHALF plus audio, unity feedback before limit · 14/13/12 send/oERROR plus CV, split feedback at tip and driver | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iREF plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 hands/iRESET plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| pll | 1 VCO and phase II, phase I parked | — | pllBypass |
| timenand1 | 1/2/3 COAST = NAND(COASTRC, COASTRC) · 4/5/6 notPOR = NAND(POR, POR) · 9/10/8 notRESET = NAND(RESET, RESET) · 12/13/11 STOP = NAND(POR, notRESET) | — | timenand15V |
| timenand2 | 1/2/3 RUN = NAND(STOP, STOP) · 4/5/6 notREF = NAND(REF, REF) · 9/10/8 clean REF = NAND(notREF, notREF) · 12/13/11 feedback = NAND(notLOCAL, notLOCAL) | — | timenand25V |
| timenand3 | 1/2/3 notCOAST = NAND(COAST, COAST) · 4/5/6 N10 = NAND(RUN, notCOAST) · 9/10/8 notN10 = NAND(N10, N10) | 12/13/11 Both inputs grounded, Y open | timenand35V |
| handsamp1 | 1/2/3 RATE from + RATE wiper and − RATE unity feedback · 7/6/5 tracking buffer from + COAST contact and − tracking buffer unity feedback | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsamp1VCC, handsamp1VEE |
| timeff1 | 1/2/3/4/5/6 d2 samples notd2 on VCO rise. /CLR RUN, /PRE high, complement notd2 · 13/12/11/10/9/8 d4 samples notd4 on d2 rise. /CLR RUN, /PRE high, complement notd4 | — | timeff15V |
| timeff2 | 1/2/3/4/5/6 d8 samples notd8 on d4 rise. /CLR RUN, /PRE high, complement notd8 · 13/12/11/10/9/8 d16 samples notd16 on d8 rise. /CLR RUN, /PRE high, complement notd16 | — | timeff25V |
| timeff3 | 1/2/3/4/5/6 d32 samples notd32 on d16 rise. /CLR RUN, /PRE high, complement notd32 · 13/12/11/10/9/8 LOCAL samples notLOCAL on d32 rise. /CLR RUN, /PRE high, complement notLOCAL | — | timeff35V |
| timeff4 | 1/2/3/4/5/6 HALF samples notHALF on LOCAL rise. /CLR RUN, /PRE high, complement notHALF | 13/12/11/10/9/8 D and clock grounded, preset and clear high, outputs open | timeff45V |
| pathmux1 | 3/1/2 INERT return through switch high on notN10 to sense · 14/16/15 preset source through switch high on STOP to loop | 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux1VCC, pathmux1VEE |
| pathamp1 | 1/2/3 tune from + sense and − tune unity feedback · 7/6/5 ERROR from + ERRORhalf and − ERROR minus | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp1VCC, pathamp1VEE |
