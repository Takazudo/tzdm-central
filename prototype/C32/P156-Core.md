# P156-Core · Slope Runner

Patch a slow triangle LFO to IN and HIT to an envelope. Raise SPAN until one swing covers two octaves, then lower SPEED until the runs start to lag behind the LFO.

**Proposal on physical hold. Hardware and listening tests NOT RUN.** [Shared circuit and error budget](engineering.md) · [Comparison with real quantizers](research.md) · [Grouped BOM](P156-Core-bom.md) · [Instance CSV](P156-Core.csv)

## From gesture to note

Track the note under IN, keep every turning point, visit all scale notes between them at SPEED.

```text
IN ±5 V → SPAN fader → buffer → converter → note under IN → turning points → next scale note
SPEED → take one waiting note
degree → ROOT, MINOR → note → 16 bit DAC → × 4 − 2.5 V → OUT
OUT + 1.5 ms → HIT, TURN
```

## Controls

| id | label | function | range | normal | load | priority | States or lamp |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sSPEED | SPEED | Notes per second, up is faster | 1…40 notes/s | Up increases | 10 kΩ track, lamp servo beside it | live | Red grows with travel, dark at the foot |
| sSPAN | SPAN | How much of IN reaches the scale, up is wider | 0…100% | Up increases | 10 kΩ track fed by the IN follower | live | Red follows IN after SPAN while it is positive, dark below 0 V |
| kROOT | ROOT | Root note, twelve zones from C to B clockwise. A turn starts one run into the new key | 12 zones, C…B | Where it was left | 10 kΩ track on 3V2 | secondary | — |
| tMINOR | MINOR | Third, sixth and seventh of the scale | major or natural minor | Lever position | 10 kΩ pull-up, open then grounded | setup | MAJOR / MINOR |
| iIN | IN | Slow voltage that draws the melody | ±5 V | 0 V | 1 MΩ, 4.7 kΩ series | patch | — |
| oOUT | OUT | The note of the run, 1 V per octave | −2…+5.1 V | Holds the last note, TN open | 1.5 kΩ, use ≥100 kΩ and ≤10 nF | patch | — |
| oHIT | HIT | One pulse per note | 0/5 V, 5 ms | Low, TN open | 1.5 kΩ, use ≥100 kΩ and ≤10 nF | patch | — |
| oTURN | TURN | Pulse with the first note after a change of direction | 0/5 V, 5 ms | Low, TN open | 1.5 kΩ, use ≥100 kΩ and ≤10 nF | patch | — |

## Behaviour

| Case | What happens |
| --- | --- |
| Timing | OUT moves 1.5 ms before each HIT. HIT lasts 5 ms, cut so that 1 ms of silence precedes the next. SPEED and SPAN are read on every note. |
| Startup | OUT rests near −2.5 V during reset, then goes to the note under IN without a HIT. The first HIT is the first note after that. |
| Reset | Loss of power forgets the queue. There is nothing to store. |
| Simultaneous | A move of IN and a due note in the same 250 µs: IN is read first, then the note leaves. |
| Clipping | IN is clamped at the rails and read within ±5 V. After SPAN the range is −2…+5 V, beyond that the end note holds. |
| Inactive | Steady IN gives a steady OUT and no HIT. Noise below 10 mV past a border changes nothing. |
| Recovery | After an overfill the detours are gone and one straight run follows. |
| Failure | Without 3V2 the reference and DACA fall to 0 V, so OUT goes to about 0 V and the triggers stay low. Without the negative rail OUT cannot reach low notes, so the rail needs its own check. |
| Impedance | Drive inputs from ≤1 kΩ. Load OUT with ≥100 kΩ and ≤10 nF. A shorted output carries at most 8 mA and may stay shorted. |
| Depth with cable | Front parts 10 mm, stack gap 12 mm, rear parts 21.3 mm, ribbon bend 15 mm. 58.3 mm with cable, to be measured. |
| Processing | 48 MHz, one 4 kHz tick of 12000 cycles. Longest tick one path rebuild over ≤64 + 49 notes, estimated 4500 cycles. State 420 bytes, tables 28 bytes. Estimates, no firmware exists. |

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
  hands -->|"voltage: SPEEDwip SPANbuf ROOTwip"| scan
  hands -->|"3.2 V state: MINOR"| brain
  brain -->|"serial pitch: TX DCLK SYNC"| send
  brain -->|"3.2 V event: HIT TURN"| send
  scan -->|"0…3.2 V: SPEEDadc SPANadc ROOTadc"| brain
```

| Block | Board | Purpose | Construction | Parts |
| --- | --- | --- | --- | --- |
| rack | engine | Protect both rails | Keyed bus, Schottky and PTC per rail, 10 µF each | 8 |
| hands | front | Read cables and hands | Followers, lamp servos and event comparators on ±12 V, dials on 3V2 | 24 |
| send | front | Make volts from the chosen note | 16 bit DAC, matched gain of four that senses the tip, triggers at gain two | 25 |
| brain | engine | Choose the note and the moment | RP2354B at 48 MHz, 4 kHz tick, integral flash | 60 |
| scan | engine | Fit every voltage to 0…3.2 V | RC per pin, Schottky clamp where a cable can reach it | 10 |

| Connector | Plug | Socket | Pins 1 / 2 / 3 |
| --- | --- | --- | --- |
| mate1 | mate1.plug | mate1.socket | VCC / VEE / GND |
| mate5 | mate5.plug | mate5.socket | 3V2 / GND / NC |
| mate8 | mate8.plug | mate8.socket | SPEEDwip / SPANbuf / ROOTwip |
| mate11 | mate11.plug | mate11.socket | MINOR / NC / NC |
| mate12 | mate12.plug | mate12.socket | TX / DCLK / SYNC |
| mate15 | mate15.plug | mate15.socket | HIT / TURN / NC |

Processor pins: GP12 HIT, GP13 TURN, GP16 MINOR, GP40 SPEEDadc, GP41 SPANadc, GP42 ROOTadc, GP9 SYNC, GP10 DCLK, GP11 TX.

## Calculations

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Output law | 4 × DACA − VREF, highest note | 5.1 V | Lowest −2 V. DAC full scale 2.5 V gives −2.5…+7.5 V. Array pins 1-8 feedback, 2-7 and 3-6 ground, 4-5 VREF |
| Pitch error sum | 0.153 + 0.076 + 0.255 + 0.380 + 0.540 + 0.100 + 0.100 + 0.500 | 2.1039 mV | converter INL, 1 LSB × 4; code rounding, half LSB × 4; reference drift, 5 ppm/K; array tracking, 5 ppm/K each; DAC gain and offset drift, 3 × typical; amplifier drift, 2.5 µV/K × 4; bias current, 1 nA × 100 kΩ; calibration meter |
| Pitch error in cents | 2.104 mV × 1.2 | 2.5247 cent | Worst sum within ±10 °C of the calibration, −2…5.1 V. Limit ±3. Ageing excluded, recalibrate yearly |
| Settling left at the trigger | 5 V × exp(−1.5 ms / 105 µs) | 0.00312 mV | 100 kΩ × 1 nF +5%. OUT is written 1.5 ms before HIT rises |
| Trigger level | 3.208 × 37.4/47.4 × 2 | 5.0624 V | No load. 4.99 V into 100 kΩ behind 1.5 kΩ |
| Converter pins | 8 − 3 | 5 spare | GP12 HIT, GP13 TURN, GP16 MINOR, GP40 SPEEDadc, GP41 SPANadc, GP42 ROOTadc |
| Positive rail | 12 + 3.73 + 27.89 + 0 + 6 | 49.62 mA | Amplifiers 1.5 mA per section, lamps at full travel, 50 mA at 4.5 V through an 80% buck, comparators, cable drive |
| Negative rail | 12 + 3 | 15 mA | Amplifiers and cable drive |
| Hot margin | 96 − larger rail | 46.38 mA | PTC hold 120 mA at 50 °C, 80% used. Inrush and shorts excluded |

## A test that could reject this

**Risk.** Catching up note by note may sound late instead of melodic when IN is faster than SPEED.

**Do.** Send 0→3 V in 1 ms at SPEED 5 notes/s, go back to 0 V after 0.5 s, count notes and turns. Repeat with 5 V. Then play a 0.3 Hz triangle by ear.

**Pass.** 3 V: 21 notes up and 21 down in C major, none left out, one TURN. 5 V overfills the queue, so OUT turns round where it is. Reject the idea if players cannot tell which LFO slope they hear at 10 notes/s.

## Parts: 127 fitted, assembly route open for all

| Package | Used sections | Parked | Bypass |
| --- | --- | --- | --- |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pitchDAC | 2 A, pitch DACA | 9 B, zero code, output open | nearDAC, bulkDAC, storeREF |
| quad1 | 1/2/3 SPEEDanode from + SPEEDwip and − SPEEDlamp · 7/6/5 SPANanode from + SPANwip and − SPANlamp · 8/9/10 SPANbuf from + SPANwip and − SPANbuf unity feedback · 14/13/12 INbuf from + INsense and − INbuf unity feedback | — | quad1VCC, quad1VEE |
| quad2 | 1/2/3 OUTdrv from + DACA and − MINUS · 7/6/5 HITdrv from + HITdiv and − HITfb · 8/9/10 TURNdrv from + TURNdiv and − TURNfb | 14/13/12 Ground plus, feedback minus, output isolated | quad2VCC, quad2VEE |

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
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 1 |
| finish | Black jack nuts | 1 |
| finish | Red jack nuts | 3 |
| finish | Silver 6 × 9 × 0.5 mm washers | 4 |
| finish | Toggle nut sets | 1 |
| finish | Toggle washers | 1 |
| finish | 1.4 mm toggle spacers | 1 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
| lead | Removable target-compatible SWD lead | 1 |
