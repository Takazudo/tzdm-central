# P158-Core · Phrase Stamp

Hold WRITE high for one bar while a keyboard feeds IN, let go, and the bar loops. Then play MOVE like a chord lever over a bass line.

**Proposal on physical hold. Hardware and listening tests NOT RUN.** [Shared circuit and error budget](engineering.md) · [Comparison with real quantizers](research.md) · [Grouped BOM](P158-Core-bom.md) · [Instance CSV](P158-Core.csv)

## From gesture to note

Store the scale degree under IN per clocked slot, read slots back with MOVE added, look the note up in the key of the moment.

```text
CLK → 1 ms window ← RESET, WRITE → slot 1…LENGTH
IN → nearest degree → slot → + MOVE
degree → ROOT, MINOR → note → 16 bit DAC → × 4 − 2.5 V → OUT
OUT + 1.5 ms → HIT
```

## Controls

| id | label | function | range | normal | load | priority | States or lamp |
| --- | --- | --- | --- | --- | --- | --- | --- |
| iIN | IN | Line to stamp | 0…5 V, clipped outside | 0 V | 1 MΩ, 4.7 kΩ series | patch | — |
| iCLK | CLK | Next slot | 0…5 V, rise at 1.8 V | 0 V | 100 kΩ to ground, 100 kΩ to the comparator | patch | — |
| iWRITE | WRITE | High stores IN in the slot that this clock reaches | 0…5 V, high above 1.8 V | 0 V | 100 kΩ to ground, 100 kΩ to the comparator | patch | — |
| iRESET | RESET | Make the next clock play the first slot | 0…5 V, rise at 1.8 V | 0 V | 100 kΩ to ground, 100 kΩ to the comparator | patch | — |
| kLENGTH | LENGTH | Slots in the loop | 1…8, eight zones | Clockwise increases | 10 kΩ track on 3V2 | secondary | — |
| sMOVE | MOVE | Lift the phrase by scale degrees | 0…7 degrees, eight zones | Up increases | 10 kΩ track, lamp servo beside it | live | Red grows with travel, dark at the foot |
| kROOT | ROOT | Root note, twelve zones from C to B clockwise. The stored degrees are read in the new key | 12 zones, C…B | Where it was left | 10 kΩ track on 3V2 | secondary | — |
| tMINOR | MINOR | Third, sixth and seventh of the scale | major or natural minor | Lever position | 10 kΩ pull-up, open then grounded | setup | MAJOR / MINOR |
| oOUT | OUT | The slot that plays, 1 V per octave | 0…+6.1 V | Holds the last note, TN open | 1.5 kΩ, use ≥100 kΩ and ≤10 nF | patch | — |
| oHIT | HIT | One pulse per filled slot | 0/5 V, 5 ms | Low, TN open | 1.5 kΩ, use ≥100 kΩ and ≤10 nF | patch | — |

## Behaviour

| Case | What happens |
| --- | --- |
| Timing | CLK rise, 1 ms to collect other events, OUT, 1.5 ms to settle, HIT. 2.5…3 ms in total, equal for every clock. Pulses ≥0.5 ms, up to 100 clocks/s. IN is averaged for 0.4 ms at the end of the collecting time. |
| Startup | OUT rests near −2.5 V during reset, then at the root without a HIT. All slots are empty. The phrase is lost at power-off. |
| Reset | RESET alone is silent. It arms the first slot for the next clock, or for a clock up to 1 ms earlier. Stored notes stay. |
| Simultaneous | RESET with CLK plays the first slot. WRITE is read after the collecting time, so a WRITE that rises with CLK counts. |
| Clipping | IN is read within 0…5 V. MOVE and M-CV are summed before the lookup. |
| Inactive | An empty slot is a rest: OUT holds and HIT stays low. No clock, no change. |
| Recovery | LENGTH shortened below the present slot: the next clock starts the loop again. Slots beyond LENGTH keep their notes. |
| Failure | Without 3V2 the reference and DACA fall to 0 V, so OUT goes to about 0 V and the triggers stay low. Without the negative rail OUT cannot reach low notes, so the rail needs its own check. |
| Impedance | Drive inputs from ≤1 kΩ. Load OUT with ≥100 kΩ and ≤10 nF. A shorted output carries at most 8 mA and may stay shorted. |
| Depth with cable | Front parts 10 mm, stack gap 12 mm, rear parts 21.3 mm, ribbon bend 15 mm. 58.3 mm with cable, to be measured. |
| Processing | 48 MHz, one 4 kHz tick of 12000 cycles. Longest tick one lookup and one slot, estimated 700 cycles. State 140 bytes, tables 28 bytes. Estimates, no firmware exists. |

## Boards

```mermaid
flowchart LR
  rack["engine · rack"]
  hands["front · hands"]
  send["front · send"]
  brain["engine · brain"]
  scan["engine · scan"]
  rack -->|"supply: VCC GND"| brain
  rack -->|"supply: VCC VEE GND"| hands
  hands -->|"supply: VCC VEE GND 3V2"| send
  brain -->|"logic supply: 3V2 GND"| hands
  brain -->|"logic supply: 3V2 GND"| scan
  hands -->|"voltage: INbuf LENGTHwip MOVEwip ROOTwip"| scan
  hands -->|"3.2 V state: CLKQ WRITEQ RESETQ MINOR"| brain
  brain -->|"serial pitch: TX DCLK SYNC"| send
  brain -->|"3.2 V event: HIT"| send
  send -->|"reference copy: VREFfar"| scan
  scan -->|"0…3.2 V: INadc LENGTHadc MOVEadc ROOTadc VREFadc"| brain
```

| Block | Board | Purpose | Construction | Parts |
| --- | --- | --- | --- | --- |
| rack | engine | Protect both rails | Keyed bus, Schottky and PTC per rail, 10 µF each | 8 |
| hands | front | Read cables and hands | Followers, lamp servos and event comparators on ±12 V, dials on 3V2 | 46 |
| send | front | Make volts from the chosen note | 16 bit DAC, matched gain of four that senses the tip, triggers at gain two | 21 |
| brain | engine | Choose the note and the moment | RP2354B at 48 MHz, 4 kHz tick, integral flash | 61 |
| scan | engine | Fit every voltage to 0…3.2 V | RC per pin, Schottky clamp where a cable can reach it | 15 |

| Connector | Plug | Socket | Pins 1 / 2 / 3 |
| --- | --- | --- | --- |
| mate1 | mate1.plug | mate1.socket | VCC / VEE / GND |
| mate5 | mate5.plug | mate5.socket | 3V2 / GND / NC |
| mate8 | mate8.plug | mate8.socket | INbuf / LENGTHwip / MOVEwip |
| mate11 | mate11.plug | mate11.socket | ROOTwip / NC / NC |
| mate12 | mate12.plug | mate12.socket | CLKQ / WRITEQ / RESETQ |
| mate15 | mate15.plug | mate15.socket | MINOR / NC / NC |
| mate16 | mate16.plug | mate16.socket | TX / DCLK / SYNC |
| mate19 | mate19.plug | mate19.socket | HIT / NC / NC |
| mate20 | mate20.plug | mate20.socket | VREFfar / NC / NC |

Processor pins: GP12 HIT, GP16 CLKQ, GP17 WRITEQ, GP18 RESETQ, GP19 MINOR, GP40 INadc, GP41 LENGTHadc, GP42 MOVEadc, GP43 ROOTadc, GP44 VREFadc, GP9 SYNC, GP10 DCLK, GP11 TX.

## Calculations

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Output law | 4 × DACA − VREF, highest note | 6.1 V | Lowest 0 V. DAC full scale 2.5 V gives −2.5…+7.5 V. Array pins 1-8 feedback, 2-7 and 3-6 ground, 4-5 VREF |
| Pitch error sum | 0.153 + 0.076 + 0.305 + 0.430 + 0.540 + 0.100 + 0.100 + 0.500 | 2.2039 mV | converter INL, 1 LSB × 4; code rounding, half LSB × 4; reference drift, 5 ppm/K; array tracking, 5 ppm/K each; DAC gain and offset drift, 3 × typical; amplifier drift, 2.5 µV/K × 4; bias current, 1 nA × 100 kΩ; calibration meter |
| Pitch error in cents | 2.204 mV × 1.2 | 2.6447 cent | Worst sum within ±10 °C of the calibration, 0…6.1 V. Limit ±3. Ageing excluded, recalibrate yearly |
| Settling left at the trigger | 5 V × exp(−1.5 ms / 105 µs) | 0.00312 mV | 100 kΩ × 1 nF +5%. OUT is written 1.5 ms before HIT rises |
| Trigger level | 3.208 × 37.4/47.4 × 2 | 5.0624 V | No load. 4.99 V into 100 kΩ behind 1.5 kΩ |
| Note choice error | 6.27 + 6.27 + 9.40 + 5.00 | 26.931 mV | converter, 4 LSB for 9 effective bits; reference reading, 4 LSB of 3192 at 5 V; clamp leakage, 2 µA in 2.35 kΩ × 2; divider tracking, 200 ppm/K at 5 V. Worst sum at 5 V. A semitone border is 41.67 mV away from the note |
| Event rise | 1.604 × 1.1 | 1.7644 V | Tip voltage, collector low |
| Event fall | 1.604 × 1.099 − 3.208 × 0.099 | 1.4452 V | Collector pulled to 3V2 through 10 kΩ |
| Event threshold shift | 2 µA × 100 kΩ × 1010 kΩ / 1110 kΩ | 0.18198 V | Hot limit of the clamp leakage, lowers both levels. Low ≤0.8 V and high ≥2.2 V stay valid |
| Converter pins | 8 − 5 | 3 spare | GP12 HIT, GP16 CLKQ, GP17 WRITEQ, GP18 RESETQ, GP19 MINOR, GP40 INadc, GP41 LENGTHadc, GP42 MOVEadc, GP43 ROOTadc, GP44 VREFadc |
| Positive rail | 6 + 1.46 + 27.89 + 2 + 6 | 43.348 mA | Amplifiers 1.5 mA per section, lamps at full travel, 50 mA at 4.5 V through an 80% buck, comparators, cable drive |
| Negative rail | 6 + 3 | 9 mA | Amplifiers and cable drive |
| Hot margin | 96 − larger rail | 52.652 mA | PTC hold 120 mA at 50 °C, 80% used. Inrush and shorts excluded |

## A test that could reject this

**Risk.** Stored degrees sound right only if the player set the key before stamping.

**Do.** Stamp C D E G in C major, then select A minor with MOVE 0, then MOVE 2 in C major.

**Pass.** A B C E after the key change, E F G B with MOVE 2. No slot is rewritten by a key change.

## Parts: 151 fitted, assembly route open for all

| Package | Used sections | Parked | Bypass |
| --- | --- | --- | --- |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pitchDAC | 2 A, pitch DACA | 9 B, zero code, output open | nearDAC, bulkDAC, storeREF |
| quad1 | 1/2/3 INbuf from + INsense and − INbuf unity feedback · 7/6/5 MOVEanode from + MOVEwip and − MOVElamp · 8/9/10 OUTdrv from + DACA and − MINUS · 14/13/12 HITdrv from + HITdiv and − HITfb | — | quad1VCC, quad1VEE |
| pair1 | 1/2/3 CLKQ open collector, minus TRIP, plus CLKplus · 7/6/5 WRITEQ open collector, minus TRIP, plus WRITEplus | — | pair1VCC |
| pair2 | 1/2/3 RESETQ open collector, minus TRIP, plus RESETplus | 7/6/5 plus ground, minus TRIP, output isolated | pair2VCC |

| MPN | Open | Consequence | How to close |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| 2MS1T1B1M2QES-5 | contacts | State may be reversed | Measure each throw at logic current |
| 2MS1T1B1M2QES-5 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 2MS1T1B1M2QES-5 |
| ACASA1003U1003P1AT | stock | Listing showed no stock on 2026-12-18 | Recheck, else buy the same part number elsewhere |
| BAT54S,215 | suffix | Packing variant only in listing | Check 12NC against manufacturer |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| DAC80502DRXT | current supplier evidence | Order code comes from a listing read on 2026-12-27 | Reopen the DigiKey page before ordering |
| DAC80502DRXT | gain drift | The sheet gives gain and offset drift as typical values only | Log three notes from 15 to 35 °C against the budget |
| FNR4030S100MT | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for FNR4030S100MT |
| FNR4030S4R7MT | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for FNR4030S4R7MT |
| HX PZ2.54-1x3P TP-YQ | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B |
| HYCW-PJ301CM-146B | model | Drawing lacks listing cross-reference | Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | key | Shifted or reversed cable | Confirm pin 1 and shroud with keyed cable |
| IDC2.54-01-05PZS | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
| PTV09A-4025F-B103 | track law | Zone borders shift with a 20% track and end resistance | Measure both stops and the middle |
| RP2354B | programming | Unprogrammed control | Verify SWD access, reset and image readback |
| TS-1187A-B-A-B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for TS-1187A-B-A-B |

| Not in the fitted count | Item | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 |
| finish | Black jack nuts | 4 |
| finish | Red jack nuts | 2 |
| finish | Silver 6 × 9 × 0.5 mm washers | 6 |
| finish | Toggle nut sets | 1 |
| finish | Toggle washers | 1 |
| finish | 1.4 mm toggle spacers | 1 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
| lead | Removable target-compatible SWD lead | 1 |
