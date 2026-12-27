# P015-Core · Divider Chords

Listen to BASE and HIT with equal full weights and a 1.875 V threshold.

**Physical hold · hardware tests NOT RUN.** [Electrical assumptions and source review](evidence.md) · [Grouped parts](P015-Core-bom.md) · [Expanded CSV](P015-Core.csv)

## Playing states

Independent change from Core · original control set

| Condition | Response |
| --- | --- |
| Timing | Accept 0.5…100 Hz with ≥1 ms high and low. Update flags within 10 µs, sample 200 µs later and emit 1 ms BASE and any hit together. |
| Startup | Hold all enables low through boot and reference settling. Initialise every residue to zero. |
| Reset | RESET clears residues, pending work, switches and gates at the next service tick. A new rising CLK is beat one. |
| Simultaneous | RESET beats CLK, including during settle. BASE marks a completed decision. A weight changing in the last 200 µs can affect either decision. |
| Clipping | Each term contributes at most 1.25 V nominal. The strict comparison is undefined inside the analog error band. |
| Inactive | ACC remains live under the last flag mask. Stopping CLK does not repeat the gates. |
| Failure | Transient sums at a mask change could add an extra beat. Ignore signals under rail loss or overdrive. |
| Recovery | Remove the fault, discharge both supplies, restore both rails and wait 1 s. Repeat reset and the first experiment. |
| Impedance | Keep wipers on front and timing, summing and storage nodes on engine. Check return currents and crossing capacitance. |
| Depth with cable | 10 mm front offset and 12 mm posts. Estimate 53 mm behind panel with bend. Reserve 5 mm extra pending cable and mate trials. |
| Processing | RP2354B on rack-derived 3.2 V. 12 MHz crystal, target 48 MHz system. Reserve 128 KiB of 2 MB flash and 8 KiB of 520 kB SRAM including a 32 × 16 byte event queue. Timestamp to 1 µs, allow 480 cycles per 10 µs tick. Overflow or missed decision mutes, flushes and requires reset. No ADC or DAC, conversion stays analog. Keep unused inputs pulled. GP4 CLK, GP5 RESET, GP8…11 SEL2/3/5/7, GP12 THRESHOK, GP14 BASE, GP15 HIT. Allow 0.5 s at boot. Use target-level SWD readback, RUN for reset, BOOT held through reset for recovery. No firmware supplied. |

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
  rack -->|"GND, VCC, VEE, 5V, CREF, +REF · supply"| hands
  hands -->|"VCC, VEE, GND · supply"| send
  hands -->|"CLK, RESET · 5 V receiver"| time
  hands -->|"DIV2, DIV3, DIV5, DIV7, THRESH · buffered settings"| path
  time -->|"HIT, BASE · 3.2 V logic"| send
  path -->|"ACC · analog voltage"| send
  time -->|"3V2, SEL2, SEL3, SEL5, SEL7 · synchronous flags and collector supply"| path
  path -->|"THRESHOK · sampled 3V2"| time
```

| Block | Purpose | Behavior | Topology | Parts |
| --- | --- | --- | --- | --- |
| rack | Protect and distribute rack power | Generate logic and bipolar references | Shrouded header, diodes, fuses, filtering, regulator and precision reference | 27 |
| hands | Read DIV2, DIV3, DIV5, DIV7, THRESH, CLK, RESET | Condition patch inputs and isolate wipers | Track followers, red level lamps and hysteretic receivers | 41 |
| time | Count residues and arbitrate decisions | Accept 0.5…100 Hz with ≥1 ms high and low. Update flags within 10 µs, sample 200 µs later and emit 1 ms BASE and any hit together. | Clocked controller and protected receivers | 67 |
| path | Turn coincident divisions into weighted accents | Advance four independent residues, present one flag word, average the live weights and read the settled comparator. | SPST voltage gates, virtual-earth mean, unity inverter and biased threshold detector | 28 |
| send | Drive ACC, HIT, BASE | Isolate each patch load | Dual feedback for CV, local unity feedback for pulses, independent tip limits | 10 |

| Crossing | Plug and socket | Contacts in order |
| --- | --- | --- |
| mate2 | mate2.plug ↔ mate2.socket | GND, VCC, VEE |
| mate5 | mate5.plug ↔ mate5.socket | 5V, CREF, +REF |
| mate9 | mate9.plug ↔ mate9.socket | CLK, RESET, NC |
| mate11 | mate11.plug ↔ mate11.socket | DIV2, DIV3, DIV5 |
| mate14 | mate14.plug ↔ mate14.socket | DIV7, THRESH, NC |
| mate16 | mate16.plug ↔ mate16.socket | HIT, BASE, NC |
| mate18 | mate18.plug ↔ mate18.socket | ACC, NC, NC |

## Controls and ports

Switch legends run from open to grounded sense. Test lever direction before committing artwork.

| Source | Legend | Role | Priority | Action | Range | Normal | Load | Lamp or throws | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sDIV2 | DIV2 | unipolar fader | live | Add weight on multiples of 2 | 0…1.25 V contribution | As set, upward increases | High impedance follower | Red tracks wiper level, dark near zero. L open | sDIV2.panel |
| sDIV3 | DIV3 | unipolar fader | live | Add weight on multiples of 3 | 0…1.25 V contribution | As set, upward increases | High impedance follower | Red tracks wiper level, dark near zero. L open | sDIV3.panel |
| sDIV5 | DIV5 | unipolar fader | live | Add weight on multiples of 5 | 0…1.25 V contribution | As set, upward increases | High impedance follower | Red tracks wiper level, dark near zero. L open | sDIV5.panel |
| sDIV7 | DIV7 | unipolar fader | live | Add weight on multiples of 7 | 0…1.25 V contribution | As set, upward increases | High impedance follower | Red tracks wiper level, dark near zero. L open | sDIV7.panel |
| kTHRESH | THRESH | continuous | live | Raise the hard accent trip | 0…5 V | As set, clockwise increases | High impedance follower | — | kTHRESH.panel |
| iCLK | CLK | input | patch | Advance all phases on a rise | 0…5 V, low ≤0.8 and high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ series | — | iCLK.panel |
| iRESET | RESET | input | patch | Inhibit events and reinitialise while high | 0…5 V, low ≤0.8 and high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ series | — | iRESET.panel |
| oACC | ACC | output | patch | Follow the mean of enabled weights with inactive terms zero | 0…5 V | Keep flags until next beat, all off on reset | ≥100 kΩ, 0…10 nF | — | oACC.panel |
| oHIT | HIT | output | patch | Strike above THRESH | 0/3.2 V before output resistor | Low when inactive | ≥100 kΩ, 0…10 nF | — | oHIT.panel |
| oBASE | BASE | output | patch | Mark every accepted clock | 0/3.2 V before output resistor | Low when inactive | ≥100 kΩ, 0…10 nF | — | oBASE.panel |

## Signal path and limiting case

Emit one latched 4-bit mask. Each high connects its buffered 0…5 V fader through a switch and 100 kΩ to the inverting summer. Four parallel 100 kΩ feedback resistors give 25 kΩ. A second inversion restores positive ACC. With 350 Ω on-resistance one full term becomes 1.246 V. The 22 pF feedback capacitors give 0.55 and 2.2 µs time constants. Nine slow time constants cost 19.8 µs before comparator delay. A 10 kΩ pull to 3.2 V into an assumed 50 pF adds about 2.3 µs to 99%. Scope both collectors before relying on the 200 µs sample.

Bias each comparator input toward +5 V through equal 100 kΩ legs. A ±5 mV comparator allowance becomes ±10 mV referred to ACC. Allocate another 15 mV for the two divider errors, 20 mV for two resistor ratios, 18 mV for switch loss and 10 mV for other offsets. Require ≥75 mV decision margin and avoid endpoints for silence or full-scale guarantees. Holding the flags until the next beat leaves the faders audible as a live ACC change without generating an extra HIT. The [controller budget](evidence.md#controller-startup) treats boot current and reservoir charging as separate physical holds.

The 210-beat cycle repeats only after all four residues return to zero. At beat 210 all weights contribute. At 100 Hz the 200 µs wait consumes 2% of the period. A 1 ms pulse still leaves 9 ms before the next decision.

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Beat six | (5 + 5 + 0 + 0) / 4 | 2.5 V | Residues for 2 and 3 both zero |
| Converter boot stress | 81.853 − 18 + 60 | 123.853 mA | 100 mA after conversion and 10 mA reserve at the rack. Above 96 mA and excludes capacitor charging |
| Lamp allowance | 4 × 2.42 | 9.68 mA | 5.25 V / 2.178 kΩ rounded up, includes tracking indicator |
| Reference load | 4 × 0.625 + 1 × 0.063 + 1.1 | 3.663 mA | All tracks included even when driven by followers, plus inverter and bias reserve |
| Logic feed | 7 + 2 × 1.13 + 0 × 0.54 + 2 | 11.26 mA | Regulator overhead, input collectors, local collector and contact pulls, divider and switching allowance |
| Positive rail | 30.05 + 2 + 11.26 + 3.663 + 9.68 + 18 + 1.2 + 6 | 81.853 mA | Dual-rail ICs including any divider, comparator packages, logic, reference load, lamps, processor input, reference IQ and remaining signal loads |
| Negative rail | 30.05 + 8 | 38.05 mA | Dual-supply packages plus inversion and sinking allowance |

## Rejection experiment

Transient sums at a mask change could add an extra beat.

Reset, count fifteen edges and compare ACC before and after the sampling point at 100 Hz.

Proposed pass condition · HIT only on 6, 10, 12, 14 and 15. Fifteen BASE pulses. No early decision during settling.

## Physical package ledger

173 proposed parts, 109 groups with open assembly, 7 mate pairs. Revisit these codes and open qualification items · C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626, boot current. See CSV for exact fields and resolutions.

| Instance | Allocated sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| counter.buck | 1 buck | — | counter.buck.VIN, counter.buck.bulk |
| counter.ldo | 1 ldo | — | counter.ldo.input, counter.ldo.output |
| counter.processor | 1 processor | — | counter.processor.IO5, counter.processor.IO15, counter.processor.IO24, counter.processor.IO29, counter.processor.IO41, counter.processor.IO50, counter.processor.IO60, counter.processor.IO76, counter.processor.DV10, counter.processor.DV32, counter.processor.DV51, counter.processor.ADC59, counter.processor.USB_OTP68, counter.processor.QSPI69, counter.processor.VIN64, counter.processor.DVnear, counter.processor.DVfar, counter.processor.VREG61 |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/sDIV2 plus wiper, minus E, drive B · 7/6/5 hands/sDIV3 plus wiper, minus E, drive B · 8/9/10 hands/sDIV5 plus wiper, minus E, drive B · 14/13/12 hands/sDIV7 plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/kTHRESH unity wiper buffer · 7/6/5 send/oACC plus CV, split feedback at tip and driver · 8/9/10 send/oHIT plus audio, unity feedback before limit · 14/13/12 send/oBASE plus audio, unity feedback before limit | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 hands/iRESET plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| handsamp1 | 1/2/3 DIV2 from + DIV2 wiper and − DIV2 unity feedback · 7/6/5 DIV3 from + DIV3 wiper and − DIV3 unity feedback · 8/9/10 DIV5 from + DIV5 wiper and − DIV5 unity feedback · 14/13/12 DIV7 from + DIV7 wiper and − DIV7 unity feedback | — | handsamp1VCC, handsamp1VEE |
| pathmux1 | 3/1/2 DIV2 through switch high on SEL2 to term2 · 14/16/15 DIV3 through switch high on SEL3 to term3 · 11/9/10 DIV5 through switch high on SEL5 to term5 · 6/8/7 DIV7 through switch high on SEL7 to term7 | — | pathmux1VCC, pathmux1VEE |
| pathamp1 | 1/2/3 minusACC from + GND and − summer · 7/6/5 ACC from + GND and − ACC virtual ground | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp1VCC, pathamp1VEE |
| pathcmp1 | 1/2/3 THRESHOK open collector, + aTHRESH and − tTHRESH | 7/6/5 plus ground, minus +REF, output isolated | pathcmp1VCC |
