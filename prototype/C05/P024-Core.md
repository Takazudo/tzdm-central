# P024-Core · Ordered Key

Set A–B–A and use PASS to open a fill, with MISS marking broken attempts. Change only KEY2 between phrases.

**Physical hold · hardware tests NOT RUN.** One proposed instrument for either Compact or Play. [Calculation basis and exact candidate review](engineering.md) · [Expanded parts](P024-Core.csv) · [Interfaces](interfaces.csv)

## Front and playing states

Stable IDs retain the original role. Switch positions read up then down. Unlisted functions from the other alternative are absent.

| ID | Legend | Action | Range or positions | Idle or default | Load | Lamp |
|---|---|---|---|---|---|---|
| iA | A | Enter A on rise | Low 0–0.5 V, high 3–8 V | 0 V | 100 kΩ shunt plus 100 kΩ series and 1 MΩ feedback, source ≤100 Ω | — |
| iB | B | Enter B on rise | Low 0–0.5 V, high 3–8 V | 0 V | 100 kΩ shunt plus 100 kΩ series and 1 MΩ feedback, source ≤100 Ω | — |
| iRESET | RESET | Hold matcher and outputs clear | Low 0–0.5 V, high 3–8 V | 0 V | 100 kΩ shunt plus 100 kΩ series and 1 MΩ feedback, source ≤100 Ω | — |
| sLIMIT | LIMIT | Sequence deadline | 50–1500 ms upward, continuous without detent | Physical position, start at minimum | 10 kΩ track with integral lamp | Red intensity follows upward setting, independent of event state |
| sOPEN | OPEN | PASS duration | 5–500 ms upward, continuous without detent | Physical position, start at minimum | 10 kΩ track with integral lamp | Red intensity follows upward setting, independent of event state |
| tKEY1 | KEY1 | Required symbol 1 | A / B | Read stable contact, down selects B | 10 kΩ pull to 3V2 | — |
| tKEY2 | KEY2 | Required symbol 2 | A / B | Read stable contact, down selects B | 10 kΩ pull to 3V2 | — |
| tKEY3 | KEY3 | Required symbol 3 | A / B | Read stable contact, down selects B | 10 kΩ pull to 3V2 | — |
| oPASS | PASS | Timed gate after the third correct symbol | 0 / 3.2 V before 1.5 kΩ | 0 V | One ≥100 kΩ load, cable ≤500 pF | — |
| oMISS | MISS | 2 ms error or timeout pulse | 0 / 3.2 V before 1.5 kΩ | 0 V | One ≥100 kΩ load, cable ≤500 pF | — |
| oBUSY | BUSY | High during partial progress | 0 / 3.2 V before 1.5 kΩ | 0 V | One ≥100 kΩ load, cable ≤500 pF | — |

| Condition | Response |
|---|---|
| Idle | Test first symbol against stable levers. Snapshot keys and LIMIT on success. Start BUSY. |
| Partial | Advance one per correct edge. Ignore mid-word lever changes. Wrong input or elapsed deadline drops BUSY, consumes the edge and emits MISS. |
| Deadline | Without RESET, issue one MISS and discard all symbols at equality. Only later edges may start a fresh word. |
| Third correct | Require strictly earlier than the deadline and sample OPEN. Drop BUSY, open PASS and inhibit entry until it ends. |

| Boundary | Contract |
|---|---|
| Timing | Inputs ≥1 ms high and low. MISS pulses union on overlap. Latest valid tick is LIMIT minus 100 µs. Keep the 150 µs input-to-command requirement. Conditional screen 140 µs at 48 MHz. Design HOLD until the receiver, fixed write phase and worst execution times are verified. Event examples specify logical ticks. |
| Startup | Ignore outputs during rail rise. Arm after 20 ms stable power, debounced controls and valid ADC scan. Sample initial levels without inventing edges. Require documented A3/A4 RP2354B silicon. With isolation active, inhibit outputs, clear PDE and PUE, then enable Schmitt gate inputs and remove isolation. Keep ADC digital inputs off. Read back pad controls and prime the first complete decision table before arming. |
| Reset | RESET high cancels PASS, MISS and progress and ignores entry. |
| Simultaneous | Reset first. RESET suppresses a coincident timeout and all symbols. Ignore symbols during PASS. Timeout wins at equality. Consume the entire deadline tick once. Simultaneous symbols otherwise count as a single miss. |
| Clipping | Only use stated jack ranges. Held highs cannot produce repeated rises. Excess voltage can inject rail current or saturate buffers. Clamp ADC codes to calibrated endpoints and reject persistent overrange. |
| Inactive | Ground-normal inputs, unloaded unused outputs. Inactive outputs target zero. |
| Failure | On overrun, bad ADC scan or watchdog timeout discard state and request reset. Pull-downs cannot defeat a stuck-high output. Unknown silicon, bad pad readback or invalid rails inhibit arming. A missing, stale or incomplete table commands mute and invalidates pending starts. Fault recovery has no bounded latency guarantee. |
| Recovery | Remove the fault, mute downstream, power down until storage is empty, restore both rails with inputs low and check startup. Repeat the test before use. |
| Impedance | Keep wipers, ramps, collector feedback and current inputs on Front. Protected rails and returns, buffered logic and conditioned samples cross. Return each link via its own GND contact. |
| Depth with cable | Two boards. Estimate 10 + 1.6 + 12 + 1.6 + 18.1 = 43.3 mm behind panel with mated power. Allow another 10 mm nominal bend. Cable stiffness, post tolerance and actual stack depth unverified. |
| Processing | RP2354B at proposed 48 MHz from 12 MHz crystal. Sample GPIO together each 100 µs. Reserve 16 KiB state and 256 KiB image. Scan 2 ADC inputs every ms at 48 MHz / 96 cycles. RUN, BOOT and rack-powered 3V2 SWD only. Binary drives only, no DAC. Prepare tick T from the single committed result of T−1. Resolve timeout and PASS inhibition before forming symbol alternatives. Select by A rise + 2 × B rise + 4 × RESET level. Row indices in address order [0 1 2 3 4 4 4 4]. Row 4 handles RESET before every musical decision. Commit exactly one row, then prepare T+1. See the command deadline in engineering.md. |

## Paths and board roles

```mermaid
flowchart LR
  power["Rear · Accept rack power"]
  receive["Front · Recognize A, B, RESET"]
  hand["Front · Set LIMIT, OPEN"]
  drive["Front · Drive PASS, MISS, BUSY"]
  engine["Rear · Remember three ordered symbols"]
  inputJ["A, B, RESET"] -->|gate levels| receive
  manual["LIMIT, OPEN KEY1, KEY2, KEY3"] -->|movement| hand
  drive -->|limited outputs| outputJ["PASS, MISS, BUSY"]
  power -->|"VCC · protected rail"| receive
  power -->|"VEE · protected rail"| receive
  receive -->|"supplies · VCC, VEE and GND"| hand
  receive -->|"supplies · VCC, VEE and GND"| drive
  power -->|"rack feed · VCC and GND"| engine
  engine -->|"3V2 · toggle pull-up supply"| hand
  receive -->|"A · conditioned edge or level, 2.74 V nominal high, both pulls off"| engine
  receive -->|"B · conditioned edge or level, 2.74 V nominal high, both pulls off"| engine
  receive -->|"RESET · conditioned edge or level, 2.74 V nominal high, both pulls off"| engine
  hand -->|"LIMIT · filtered ADC 0–2.5 V"| engine
  hand -->|"OPEN · filtered ADC 0–2.5 V"| engine
  hand -->|"KEY1 · active-low GPIO"| engine
  hand -->|"KEY2 · active-low GPIO"| engine
  hand -->|"KEY3 · active-low GPIO"| engine
  engine -->|"PASS · 0 / 3.2 V"| drive
  engine -->|"MISS · 0 / 3.2 V"| drive
  engine -->|"BUSY · 0 / 3.2 V"| drive
```

| Block | Board | Domain | Purpose | Behavior | Implementation |
|---|---|---|---|---|---|
| power | Rear | power | Accept rack power | Separate protected rails with local storage | Keyed 10-pin, two series barriers and two resettable fuses |
| receive | Front | mixed | Recognize A, B, RESET | Compare against a shared filtered threshold | Ground normal, BAT54S clamp, LM393B positive feedback and local 5 V |
| hand | Front | mixed | Set LIMIT, OPEN | Separate manual changes from incoming triggers | Buffered timing tracks, REF5050, integral current feedback lamps and maintained contacts |
| drive | Front | analog | Drive PASS, MISS, BUSY | Isolate each patch lead | OPA4197 local feedback followed by individual 1.5 kΩ limits |
| engine | Rear | logic | Remember three ordered symbols | Capture the whole key on first success and keep one absolute deadline | RP2354B timers, input snapshots and separate output bits |

| Plug | Socket | Signals in contact order |
|---|---|---|
| pair1.plug | pair1.socket | VCC, VEE, GND |
| pair2.plug | pair2.socket | 3V2, A, GND |
| pair3.plug | pair3.socket | B, RESET, GND |
| pair4.plug | pair4.socket | LIMIT, OPEN, GND |
| pair5.plug | pair5.socket | KEY1, KEY2, GND |
| pair6.plug | pair6.socket | KEY3, PASS, GND |
| pair7.plug | pair7.socket | MISS, BUSY, GND |

| GPIO | Signal | Function |
|---|---|---|
| 0 | A | A3/A4 only · Schmitt input, output disabled, no pulls after reset |
| 1 | B | A3/A4 only · Schmitt input, output disabled, no pulls after reset |
| 2 | RESET | A3/A4 only · Schmitt input, output disabled, no pulls after reset |
| 4 | KEY1 | up low, down high |
| 5 | KEY2 | up low, down high |
| 6 | KEY3 | up low, down high |
| 12 | PASS | push-pull |
| 13 | MISS | push-pull |
| 14 | BUSY | push-pull |
| 40 | LIMIT | ADC0 |
| 41 | OPEN | ADC1 |

## Calculated limits

| Quantity | Expression | Result | Basis |
|---|---|---|---|
| First word slack | 300 − 250 | 50 ms | Deadline starts at first accepted A |
| Rising gate | 5 × 10/30 × 1.1 | 1.83333 V | Low collector ideal, source resistance negligible |
| Load ratio | 100 / (100 + 1.5) | 0.98522 V/V | Single 100 kΩ destination |
| Lamp bank | 2 × 5 / 2.2 | 4.54545 mA | All faders up, nominal current resistors |
| Positive rail | 3 × 6 + 2 × 0.8 + 2 × 3 + 20 + 6 + 0 + 21 | 72.6 mA | Quads, dual comparators, lamps with tracks, local 5 V branch, auxiliary, cell, processor |
| Negative rail magnitude | 3 × 6 + 6 + 0 | 24 mA | Quads, auxiliary and cell |
| Remaining positive budget | 96 − 72.6 | 23.4 mA | Provisional hot PTC screen at 50 °C, no fault |
| ADC top | 4096 × 2.5 / 3.2 | 3200 codes | 12-bit ideal, reference nominal |
| Tick capacity | 48 MHz × 100 µs | 4800 cycles | Include worst-case simultaneous events |
| Decision alternatives | 4 input combinations + 1 veto | 5 rows | Control snapshot and previous levels fixed for this tick |
| Decision storage | 2 × (16 + 5 × 64) + 64 | 736 bytes | Two banks with index map, commands and deltas plus one independent mute row |
| Sample through final write | 96 + 96 + 144 + 224 + 400 | 960 cycles | Capture, readiness, selection, front stall reserve, fixed output phase |
| Next tick preparation | 0 × 60 + 128 + 192 + 96 × 5 + 400 + 176 | 1376 cycles | Scan, controls, common state, each alternative, pack commands, back stall reserve |
| Allocated cycles | 960 + 1376 | 2336 cycles | Include every alternative even when only one can be used |
| Frame spare | 4800 − 2336 | 2464 cycles | No work from this tick may spill into the next sample |
| Conditional input to command | 20 + (4800 + 960)/48 | 140.0 µs | Receiver and synchronization, worst phase, selection through last write. Unverified limits |
| Conditional command margin | 150 − 20 − (4800 + 960)/48 | 10.0 µs | Nominal clock only. No timing qualification |
| High margin | 2.515 − 2.0 | 0.515 V | A3 or A4, no pulls. Conditional 3.3 V table screen pending verification at 3V2 |
| Low margin | 0.8 − 0.369 | 0.431 V | Conditional sink and leakage limits, no pulls |

A continuously evaluated switch bank would rewrite the word in flight.

## Test to reject the proposal

**Principal risk** · An edit might reinterpret partial progress.

LIMIT 300 ms and OPEN 50 ms. Try A–B–A at 0,100,250 ms, A–A at 500,600 and A–B–A at 1000,1100,1400. Flip KEY2 twice during the first word, returning it before the next attempt. Observe through 1750 ms. Separately try A–B at 0 and 100 ms. At 300 ms apply A, B, both, or RESET with A. Observe through 601 ms. Repeat with the last A one tick early and one tick late.

**Pass condition** · PASS at 250 only. MISS at 600 and 1300. The A at 1400 starts a fresh word. Expect another MISS at 1700 ms. Edits do not disturb the snapshot. At equality expect one MISS and no restart, or no MISS under RESET. An early A passes. A late A starts a new word after timeout and times out at 600.1 ms.

## Physical packages and local support

Follow each named slot to the package terminals and bypass parts. The CSV also gives every passive terminal pair and the evidence for its selection.

| Package | Capacity | Used | Parked | Bypass |
|---|---|---|---|---|
| reg.ic | 1 | 1 logic | — | reg.ic.input, reg.ic.output |
| ref.ic | 1 | 1 reference | — | ref.ic.VCC |
| clock.buck | 1 | 1 buck | — | clock.buck.VIN, clock.buck.bulk |
| clock.ldo | 1 | 1 ldo | — | clock.ldo.input, clock.ldo.output |
| clock.processor | 1 | 1 processor | — | clock.processor.IO5, clock.processor.IO15, clock.processor.IO24, clock.processor.IO29, clock.processor.IO41, clock.processor.IO50, clock.processor.IO60, clock.processor.IO76, clock.processor.DV10, clock.processor.DV32, clock.processor.DV51, clock.processor.ADC59, clock.processor.USB_OTP68, clock.processor.QSPI69, clock.processor.VIN64, clock.processor.DVnear, clock.processor.DVfar, clock.processor.VREG61 |
| pool.Front.amp.1 | 4 | 1/2/3 hand/ref invert +REF to −REF, plus grounded, 7/6/5 hand/sLIMIT plus wiper, minus E, drive B, 8/9/10 hand/sOPEN plus wiper, minus E, drive B, 14/13/12 drive/oPASS plus audio, unity feedback before limit | — | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE |
| pool.Front.amp.2 | 4 | 1/2/3 drive/oMISS plus audio, unity feedback before limit, 7/6/5 drive/oBUSY plus audio, unity feedback before limit | 8/9/10 unity feedback to minus, plus at ground, output isolated, 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.Front.amp.2.VCC, pool.Front.amp.2.VEE |
| pool.Front.cmp.1 | 2 | 1/2/3 receive/iA plus conditioned tip, minus CREF, collector 5 V logic, 7/6/5 receive/iB plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.1.VCC |
| pool.Front.cmp.2 | 2 | 1/2/3 receive/iRESET plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.Front.cmp.2.VCC |
| hand_amp1 | 4 | 1/2/3 LIMIT wiper unity follower, separate from lamp, 7/6/5 OPEN wiper unity follower, separate from lamp | 8/9/10 plus grounded, local unity, unloaded, 14/13/12 plus grounded, local unity, unloaded | hand_amp1_VCC, hand_amp1_VEE |

## P024-Core · proposed population

Physical hold. Hardware tests NOT RUN. One instrument, either front.

| Board | Role | Value | Tolerance | Rating | Manufacturer | MPN | Package | Code | Route | Qty | Instances | Open fields |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rear | shrouded power | IDC2.54-01-05PZS | See limits, no nominal passive tolerance | 3 A family, key and exact drawing open | XUNPU | IDC2.54-01-05PZS | 2x5 shrouded header, 2.54 mm (THT) | C7501626 | unresolved | 1 | rack.bus | assembly, manufacturer evidence, key |
| Rear | series protection | SS14 | See limits, no nominal passive tolerance | 40 V VRRM, 1 A average subject to thermal conditions | Vishay | SS14-E3/61T | SMA (DO-214AC) | C47460 | unresolved | 2 | rack.VCCD, rack.VEED | assembly |
| Rear | PTC | 160mA 30V PTC | See limits, no nominal passive tolerance | 30 V, hold 120 mA at 50 C still air (mirror) | Littelfuse | 1206L016WR | 1206 | C151161 | unresolved | 2 | rack.VCCF, rack.VEEF | assembly, manufacturer evidence |
| Rear | bulk | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 2 | rack.VCCC, rack.VEEC | assembly |
| Front | regulator filter | 100 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100RL | 0603 | C105588 | unresolved | 1 | reg.filter | assembly |
| Front | logic | UA78L05ACDR | 4.75 to 5.25 V under rated conditions | 7 to 20 V in, 100 mA ceiling before thermal limits | Texas Instruments | UA78L05ACDR | SOIC-8 (D) | C87360 | unresolved | 1 | reg.ic | assembly |
| Front | local bypass | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | reg.ic.input | assembly |
| Front | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 2 | reg.ic.output, ref.ic.VCC | assembly |
| Front | threshold upper | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | trip.top | assembly |
| Front | threshold lower | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | trip.foot | assembly |
| Front | threshold filter | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | trip.filter | assembly |
| Front | reference | REF5050AIDGKR | 0.1% initial | VIN 5.2 to 18 V, output C 1 to 50 uF, ESR ≤1.5 ohm | Texas Instruments | REF5050AIDGKR | VSSOP-8 (DGK) | C194571 | unresolved | 1 | ref.ic | assembly |
| Front | noise filter | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | ref.noise | assembly |
| Front | output ESR | 1.2 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071R2L | 0603 | C137771 | unresolved | 1 | ref.esr | assembly |
| Front | reference reservoir | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | ref.reservoir | assembly |
| Front | reference input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | ref.input | assembly |
| Front | reference feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | ref.feedback | assembly |
| Front | inverter compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | ref.comp | assembly |
| Rear | bus isolation | 10u 1.95A | 20% | 1.5 A RMS, 1.95 A saturation | Changjiang Microelectronics Tech | FNR4030S100MT | SMD,4x4mm | C167879 | unresolved | 1 | clock.filter | assembly, manufacturer evidence |
| Rear | enable upper | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | clock.en1 | assembly |
| Rear | enable lower | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | unresolved | 1 | clock.en2 | assembly |
| Rear | buck | TPS562208 | See limits, no nominal passive tolerance | VIN 4.5 to 17 V, TJ ≤125 C | Texas Instruments | TPS562208DDCR | SOT-6 | C91301 | unresolved | 1 | clock.buck | assembly |
| Rear | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | clock.buck.VIN | assembly |
| Rear | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 3 | clock.buck.bulk, clock.ldo.input, clock.ldo.output | assembly |
| Rear | bootstrap | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | clock.bootcap | assembly |
| Rear | buck energy | 4.7u 2.9A | 20% | 2.0 A RMS, 2.9 A saturation | Changjiang Microelectronics Tech | FNR4030S4R7MT | SMD,4x4mm | C167874 | unresolved | 1 | clock.coil | assembly, manufacturer evidence |
| Rear | buck reservoir | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 3 | clock.out0, clock.out1, clock.out2 | assembly |
| Rear | buck upper | 48.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0748K7L | 0603 | C165749 | unresolved | 1 | clock.fb1 | assembly |
| Rear | buck lower | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | clock.fb2 | assembly |
| Rear | reverse feed isolation | SS14 | See limits, no nominal passive tolerance | 40 V VRRM, 1 A average subject to thermal conditions | Vishay | SS14-E3/61T | SMA (DO-214AC) | C47460 | unresolved | 1 | clock.isolate | assembly |
| Rear | ldo | AP7365-ADJ | 2% reference | VIN 2 to 6 V, 600 mA ceiling before thermal limits | Diodes Incorporated | AP7365-WG-7 | SOT-25 | C264087 | unresolved | 1 | clock.ldo | assembly |
| Rear | LDO upper | 3.01k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD073K01L | 0603 | C705772 | unresolved | 1 | clock.adj1 | assembly |
| Rear | LDO lower | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | clock.adj2 | assembly |
| Rear | ADC isolation | 10 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710RL | 0603 | C109318 | unresolved | 1 | clock.adc | assembly |
| Rear | ADC reservoir | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 2 | clock.adc0, clock.adc1 | assembly |
| Rear | processor | RP2354B | See limits, no nominal passive tolerance | IOVDD 3.63 V and DVDD 1.21 V absolute maxima, ADC 0 to ADC_AVDD | Raspberry Pi | RP2354B | QFN-80-EP(10x10) | C39843328 | unresolved | 1 | clock.processor | assembly, programming |
| Rear | local bypass | 100n 16V X7R | 10% | 16 V | YAGEO | CC0402KRX7R7BB104 | 0402 | C60474 | unresolved | 14 | clock.processor.IO5, clock.processor.IO15, clock.processor.IO24, clock.processor.IO29, clock.processor.IO41, clock.processor.IO50, clock.processor.IO60, clock.processor.IO76, clock.processor.DV10, clock.processor.DV32, clock.processor.DV51, clock.processor.ADC59, clock.processor.USB_OTP68, clock.processor.QSPI69 | assembly |
| Rear | local bypass | 4.7u 10V X5R | 20% | 10 V | Samsung Electro-Mechanics | CL05A475MP5NRNC | 0402 | C23733 | unresolved | 4 | clock.processor.VIN64, clock.processor.DVnear, clock.processor.DVfar, clock.processor.VREG61 | assembly |
| Rear | core converter | 3.3u 2.4A | 20% | 2.1 A RMS, 2.4 A saturation | Abracon | AOTA-B201610S3R3-101-T | 0806 | C42411119 | unresolved | 1 | clock.core | assembly |
| Rear | VREG isolation | 33 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-0733RL | 0402 | C138002 | unresolved | 1 | clock.vreg | assembly |
| Rear | reference crystal | 12MHz 10pF | 30 ppm initial plus 30 ppm stability | 10 pF load, ESR ≤50 ohm, 200 uW max drive | Abracon | ABM8-272-T3 | SMD3225-4P | C20625731 | unresolved | 1 | clock.clock | assembly |
| Rear | crystal drive | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | clock.drive | assembly |
| Rear | crystal load | 15p 50V C0G | 5% | 50 V | YAGEO | CC0402JRNPO9BN150 | 0402 | C106997 | unresolved | 2 | clock.XIN, clock.XTAL | assembly |
| Rear | reset pull-up | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | clock.pull | assembly |
| Rear | button series | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 2 | clock.RUNR, clock.BOOTR | assembly |
| Rear | RUN service | TS-1187A | See limits, no nominal passive tolerance | 12 V 50 mA mirror | XKB Connection | TS-1187A-B-A-B | SMD-4P,5.1x5.1mm | C318884 | unresolved | 1 | clock.RUN | assembly, manufacturer evidence |
| Rear | BOOT service | TS-1187A | See limits, no nominal passive tolerance | 12 V 50 mA mirror | XKB Connection | TS-1187A-B-A-B | SMD-4P,5.1x5.1mm | C318884 | unresolved | 1 | clock.BOOT | assembly, manufacturer evidence |
| Rear | programming header | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 1 | clock.swd | assembly, manufacturer evidence |
| Front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 3 | iA.panel, iB.panel, iRESET.panel | assembly, manufacturer evidence, model |
| Front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 3 | iA.load, iB.load, iRESET.load | assembly |
| Front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 3 | iA.series, iB.series, iRESET.series | assembly |
| Front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 3 | iA.clamp, iB.clamp, iRESET.clamp | assembly, suffix |
| Front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 3 | iA.hyst, iB.hyst, iRESET.hyst | assembly |
| Front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 3 | iA.pull, iB.pull, iRESET.pull | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 2 | sLIMIT.panel, sOPEN.panel | assembly, lamp |
| Front | lamp current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 2 | sLIMIT.sense, sOPEN.sense | assembly |
| Front | lamp return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 2 | sLIMIT.reverse, sOPEN.reverse | assembly, manufacturer evidence |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 3 | tKEY1.panel, tKEY2.panel, tKEY3.panel | assembly, manufacturer evidence, contacts |
| Front | input pull-up | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 3 | tKEY1.pull, tKEY2.pull, tKEY3.pull | assembly |
| Front | GPIO isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 3 | tKEY1.series, tKEY2.series, tKEY3.series | assembly |
| Front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 3 | oPASS.panel, oMISS.panel, oBUSY.panel | assembly, manufacturer evidence, model |
| Front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 3 | oPASS.limit, oMISS.limit, oBUSY.limit | assembly |
| Rear | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 7 | pair1.plug, pair2.plug, pair3.plug, pair4.plug, pair5.plug, pair6.plug, pair7.plug | assembly, manufacturer evidence |
| Front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 7 | pair1.socket, pair2.socket, pair3.socket, pair4.socket, pair5.socket, pair6.socket, pair7.socket | assembly, manufacturer evidence |
| Front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 2 | pool.Front.amp.1, pool.Front.amp.2 | assembly |
| Front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 6 | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE, pool.Front.amp.2.VCC, pool.Front.amp.2.VEE, pool.Front.cmp.1.VCC, pool.Front.cmp.2.VCC | assembly |
| Front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 2 | pool.Front.cmp.1, pool.Front.cmp.2 | assembly |
| Front | 5 V logic attenuation | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | Atop | assembly |
| Front | 5 V logic attenuation | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | Amid | assembly |
| Front | 5 V logic attenuation | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Afoot | assembly |
| Rear | pad clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | AClamp | assembly, suffix |
| Front | 5 V logic attenuation | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | Btop | assembly |
| Front | 5 V logic attenuation | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | Bmid | assembly |
| Front | 5 V logic attenuation | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Bfoot | assembly |
| Rear | pad clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | BClamp | assembly, suffix |
| Front | 5 V logic attenuation | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | RESETtop | assembly |
| Front | 5 V logic attenuation | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | RESETmid | assembly |
| Front | 5 V logic attenuation | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | RESETfoot | assembly |
| Rear | pad clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | RESETClamp | assembly, suffix |
| Front | ADC divider | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | LIMITScale | assembly |
| Front | ADC divider | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | LIMITFoot | assembly |
| Rear | ADC reservoir | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | LIMITHold | assembly |
| Rear | ADC overrange | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | LIMITGuard | assembly, suffix |
| Front | ADC divider | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | OPENScale | assembly |
| Front | ADC divider | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | OPENFoot | assembly |
| Rear | ADC reservoir | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | OPENHold | assembly |
| Rear | ADC overrange | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | OPENGuard | assembly, suffix |
| Front | reset default | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | PASSIdle | assembly |
| Front | reset default | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | MISSIdle | assembly |
| Front | reset default | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | BUSYIdle | assembly |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | hand_amp1_VCC | assembly |
| Front | rail bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | hand_amp1_VEE | assembly |
| Front | hand amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | hand_amp1 | assembly |

Proposed fitted total 164

- Separate finish · 3 × Black nut and silver 6 × 9 × 0.5 washer
- Separate finish · 3 × Red nut and silver 6 × 9 × 0.5 washer
- Separate finish · 3 × Lever washer, nut and 1.4 mm spacer set
- Separate mechanical · 1 × Grounded 1.5 mm black 3U panel
- Separate mechanical · 4 × 12 mm removable insulating standoff
- Separate mechanical · 8 × Stack screw
- Separate mechanical · 2 × Rack screw and washer set
- Separate lead · 1 × Shrouded rack ribbon
- Separate lead · 1 × 3V2 SWD service lead
