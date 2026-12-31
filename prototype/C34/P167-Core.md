# P167-Core · Fuzzy Note

Slow random voltage into IN, clock into TRIG, OUT to an oscillator, UPPER to its accent. Open FUZZ until the tune starts to wander.

Independent draws weighted by the distance to both neighbours.

**On paper only. Physical work is on hold, hardware tests are NOT RUN.** [How this study works](engineering.md#p167) · [Compared with real modules](research.md) · [Grouped parts](P167-Core-bom.md) · [Every part](P167-Core.csv)

## Controls

| ID | What it does | Range | Without a cable, or at rest | Load | Priority | Lamp or positions | Part |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sFUZZ | Width of the zone in which chance decides | 0…100% of the gap between two notes | Stays where it is put | Own follower | live | Red, brighter as the lever goes up | PTL30-10R0-103B2 |
| kROOT | Key of the scale | 12 zones C…B, 10% of a zone as hysteresis | Stays where it is put | Own follower | secondary | — | PTV09A-4025F-B104 |
| tMINOR | Major or natural minor | 2 states, read every 1 ms, accepted after 8 equal reads | Two fixed positions | 10 kΩ to 3.2 V | setup | MINOR / MAJOR | 2MS1T1B1M2QES-5 |
| iIN | Pitch to place on the scale | 0…5 V, survives ±12 V | 0 V | 1 MΩ, 4.7 kΩ in series, clamped to the rails | patch | — | HYCW-PJ301CM-146B |
| iTRIG | A rising edge asks for one decision | rises at 1.83 V, falls at 1.33 V | Plug test pattern. No cable: follows IN and draws 8 times per second | About 90 kΩ, clamped to 0 V and VCC | patch | — | HYCW-PJ301CM-146B |
| oOUT | The chosen note | 0…5 V, 1 V/oct, 0 V = C | Always driven | 10 kΩ or more, up to 10 nF | patch | — | HYCW-PJ301CM-146B |
| oUPPER | The note above won | 0/5 V, 2 ms | Always driven | 10 kΩ or more, up to 10 nF | patch | — | HYCW-PJ301CM-146B |
| oLOWER | The note below won | 0/5 V, 2 ms | Always driven | 10 kΩ or more, up to 10 nF | patch | — | HYCW-PJ301CM-146B |

## Signal path

```mermaid
flowchart LR
  rack["rack<br/>engine board, power"]
  hands["hands<br/>front board, mixed"]
  send["send<br/>front board, analog"]
  path["path<br/>engine board, analog"]
  brain["brain<br/>engine board, mixed"]
  rack -->|"VCC · supply"| hands
  rack -->|"VEE · supply"| hands
  rack -->|"GND · supply"| hands
  rack -->|"+REF · supply"| hands
  rack -->|"GND · supply"| hands
  rack -->|"5V · supply"| hands
  rack -->|"GND · supply"| hands
  rack -->|"CREF · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC VEE GND +REF 5V · supply"| path
  rack -->|"VCC GND +REF 5V CREF · supply"| brain
  brain -->|"3V2 · lever supply"| hands
  brain -->|"GND · lever supply"| hands
  hands -->|"FUZZ · setting or voltage"| brain
  hands -->|"ROOT · setting or voltage"| brain
  hands -->|"IN · signal"| path
  hands -->|"MINOR · 3V2 lever"| brain
  hands -->|"TRIG · 5 V gate"| brain
  path -->|"bucket REF4 · input and reference of the converter"| brain
  brain -->|"DA · note 0…2.5 V"| path
  path -->|"PITCHLEVEL · pitch"| send
  brain -->|"UPPER · 0/5 V event"| send
  brain -->|"LOWER · 0/5 V event"| send
  brain -->|"PROBE · plug test"| hands
```

| Block | Job | How | Parts in order | Fitted |
| --- | --- | --- | --- | --- |
| rack | Protect the bus and make the references | Both rails rise through a Schottky and a PTC. The 5 V reference feeds every track and every decision level | Shrouded bus header, REF5050 with inverter, 5 V regulator, CREF divider | 28 |
| hands | Read what the player touches and patches | Each wiper has its own follower beside it. Tips are clamped before anything else sees them | Lit faders, dials, levers and switched jacks | 31 |
| send | Drive the cables | Every output has its own driver behind 1.5 kΩ | Pitch and level outputs sense the tip, gate outputs do not | 14 |
| path | Read IN finely and turn a note number into volts | IN reaches a 16 bit converter through eight equal arms, so no level between ±12 V overloads it. OUT can only be one of 61 calibrated notes. | IN → eight-arm average → SAR. DA → gain 2.086 with a 135 mV pedestal → PITCHLEVEL → driver that senses the tip | 28 |
| brain | Weigh the two neighbours and draw | Find the notes below and above IN. Give the upper one a chance that grows from 0 to 1 across the FUZZ zone. Draw, write the note, wait 1 ms, then raise UPPER or LOWER. | SPI0 reads the SAR, SPI1 writes the DAC. GP40… read the dials. GP14 drives the plug test, GP8 reads TRIG. GP12 is UPPER, GP13 is LOWER. | 103 |

## States

| Case | What happens |
| --- | --- |
| Timing | With a cable in TRIG one choice per rising edge, OUT within 0.1 ms, UPPER or LOWER 1.1 ms after the edge. Without a cable the pitch is read every 1 ms and redrawn every 125 ms inside the random zone. |
| Startup | OUT rests 0.14 V below C until the first choice, about 60 ms after power. With a cable in TRIG it goes to the nearest note and waits for the first edge. |
| Reset | Power off or the service button. The random generator takes a new seed from the ring oscillator. |
| Simultaneous | ROOT and MINOR are read before IN in the same frame, so a trigger always meets the new scale. A second edge within 3 ms is dropped, because its pulse could not be told from the first. |
| Clipping | IN below 0 V gives the lowest note of the scale, above 5 V the highest. Exactly on a note counts as LOWER. |
| Inactive | TRIG with a cable but no edges: OUT holds the last note for as long as power is on, without droop. A new ROOT or MINOR waits for the next edge. Without a cable it acts at once if the note is no longer in the scale. |
| Failure | Noise at IN or a biased generator could pull the halfway point to one side. A stopped processor leaves the last voltage at the output. |
| Recovery | Cut the power for a second. Outputs are safe to patch while the rails come up. |
| Impedance | Sources up to 1 kΩ. Pitch sources up to 100 Ω, because 1 kΩ into 1 MΩ costs 1.2 cents per volt. |
| Depth with cable | Front board 10 mm behind the panel, 12 mm posts, about 43 mm with the bus plug and 58 mm with the bend of the ribbon. Not measured. |
| Processing | RP2354B, internal flash. 1 ms frame: 8 SAR readings of 12 µs, 5 dial readings, two table lookups. Tables of 24 scales need 1.5 KB, the state 32 bytes. No firmware exists. |

## Numbers

Calculated from data sheet limits. None of them was measured.

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Setting resolution | 3208 mV / 4096 × 4.2 | 3.28945 mV | One internal converter step at a ±5 V source. Tracks use half of the 3.2 V span and are twice as fine |
| Track settling | 5 kΩ × 10 nF × ln(8192) | 0.45054 ms | Down to half a step after a full jump. Shorter than the 1 ms frame that reads it |
| Input step | 8 × 4 V / 65536 × 1200 | 0.58594 cent | One converter code at IN |
| Decision line error | 2 + 0.5 codes, 0.1% arms at 5 V | 7.46484 cent | Before calibration. It moves the point where the choice is made. OUT itself is always a scale note |
| Pitch step | 2.5 V / 65536 × 2.0861 × 1200 | 0.09549 cent | One DAC code at the tip. The finest correction the calibration can make |
| Pitch error, worst sum | 0.10 + 0.05 + 0.31 + 0.06 + 0.05 + 0.09 + 1.60 + 0.34 | 2.59665 cent | At 5 V, 10 K from the calibration temperature. INL, rounding, DAC reference, gain, offset, amplifiers, resistor tracking, pedestal. Every term at its limit and with the same sign |
| Pitch error, root sum square | √Σ term² | 1.67565 cent | Same terms taken as independent. Typical values stand where the maker gives no limit |
| Pitch range | 2.5 × 2.0861 − 0.135 | 5.08025 V | Top code. The highest note used is 5 V, so 80 mV remain for gain calibration |
| Settling before an event | 100 µs × ln(6000 / 1) | 0.86995 ms | 100 kΩ and 1 nF at the tip, a 5 V jump down to one cent. Events wait 1 ms |
| TRIG logic high | 5 × 30/(4.7 + 20 + 30) | 2.74223 V | At the GPIO, from the collector pull-up. The RP2350 needs 0.625 × 3.208 = 2.0 V |
| Plug test level | 3.208 × 100/(100 + 10) | 2.91636 V | At the open jack. The receiver switches at about 1.83 V up and 1.33 V down |
| Halfway spread | √(1000 × 0.25) / 1000 × 100 | 1.58114 % | One standard deviation of the UPPER share in 1000 RANDOM draws. The stated bound is ±5%, 3.2 deviations |
| Free draw rate | 1 / 125 ms | 8 draws/s | No cable in TRIG and IN inside the random zone |
| Trigger to event | 0.05 + 0.02 + 1.0 | 1.07 ms | Read IN eight times, write the DAC, wait. UPPER or LOWER rises after the pitch has settled |
| Packages on both rails | 6 × 4 + 8 × 0 + 0.05 × 0 | 24 mA | Quad op amps at 1.5 mA per section, gain cells at their maximum, switches |
| Fader lamps | 1 × 2.31 | 2.31 mA | All levers at the top |
| Reference load | 0.625 × 1 + 0.063 × 1 + 1.25 × 0 + 2.5 | 3.188 mA | Tracks 20% low, dividers, inverter. The REF5050 may give 10 mA |
| 5 V load | 9 + 0.54 × 2 | 10.08 mA | Regulator, logic and every 10 kΩ pull-up low at once |
| Processor feed from +12 V | 4.5 × 45/(11.3 × 0.8) + 3 | 25.4004 mA | 45 mA at the converter output for processor and converters, 80% efficiency, 3 mA reserve |
| Positive rail | 24.00 + 2.31 + 3.19 + 1.2 + 10.08 + 25.40 + 2 + 6 | 74.1784 mA | Everything above plus reference chip, comparators and 6 mA for cables |
| Negative rail | 24.00 + 1.25 × 0 + 8 | 32 mA | Packages, negative track end, cables |
| Margin on the worse rail | 96 − rail | 21.8216 mA | 96 mA is 80% of the PTC hold current at 50 °C. Start-up current is not included |

## The test that can sink it

Risk: Noise at IN or a biased generator could pull the halfway point to one side.

Do: Hold IN halfway between C and D in C major. Send 1000 triggers at 50 Hz with FUZZ fully open. Count both pulses. Repeat with FUZZ at 0 and IN 20 cents above and below halfway.

Pass: UPPER 45…55% and exactly one pulse per trigger. With FUZZ at 0 the higher setting gives 1000 UPPER, the lower one none. OUT is within 3 cents of the note 0.5 ms before each pulse.

## Chips

| Package | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontsFUZZ plus wiper, minus E, drive B · 7/6/5 hands/frontkROOT unity wiper buffer · 8/9/10 hands/frontiIN sense follower, local feedback · 14/13/12 send/frontoOUT plus CV, split feedback at tip and driver | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/frontoUPPER plus audio, unity feedback before limit · 7/6/5 send/frontoLOWER plus audio, unity feedback before limit | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | 1/2/3 hands/frontiTRIG plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| sar | 1 Pitch input through the averaging network | — | sarAVDD, sarDVDD, refHold0, refHold1 |
| pair | 1 OUT note | 2 Code zero, output open | pairVDD, pairbulk, pairVREFIO |
| pathamp1 | 1/2/3 REF4B from + refTap4 and − REF4B unity feedback · 7/6/5 MEANB from + MEAN and − MEANB unity feedback · 8/9/10 PITCHLEVEL from + pitchPlus and − pitchMinus | 14/13/12 Ground plus, feedback minus, output isolated | pathamp1VCC, pathamp1VEE |
| braincmp1 | 1/2/3 UPPER open collector, + GP12 and − CREF · 7/6/5 LOWER open collector, + GP13 and − CREF | — | braincmp1VCC |

## Board links

| Link | Plug | Socket | Contacts |
| --- | --- | --- | --- |
| mate0 | mate0.plug | mate0.socket | VCC / VEE / GND |
| mate3 | mate3.plug | mate3.socket | +REF / GND / NC |
| mate5 | mate5.plug | mate5.socket | 5V / GND / CREF |
| mate11 | mate11.plug | mate11.socket | 3V2 / GND / NC |
| mate13 | mate13.plug | mate13.socket | FUZZ / ROOT / NC |
| mate15 | mate15.plug | mate15.socket | IN / NC / NC |
| mate16 | mate16.plug | mate16.socket | MINOR / NC / NC |
| mate17 | mate17.plug | mate17.socket | TRIG / NC / NC |
| mate20 | mate20.plug | mate20.socket | PITCHLEVEL / NC / NC |
| mate21 | mate21.plug | mate21.socket | UPPER / NC / NC |
| mate22 | mate22.plug | mate22.socket | LOWER / NC / NC |
| mate23 | mate23.plug | mate23.socket | PROBE / NC / NC |

## Open questions about parts

Assembly is open for every line. These questions come on top.

| MPN | What | If it goes wrong | How to close it |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| 2MS1T1B1M2QES-5 | contacts | State may be reversed | Measure each throw at logic current |
| 2MS1T1B1M2QES-5 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 2MS1T1B1M2QES-5 |
| ADS8866IDGSR | dynamic accuracy | Unverified conversion during reference and lamp transients | Log code residual during full steps, boot and hot operation |
| BAT54S,215 | suffix | Packing variant only in listing | Check 12NC against manufacturer |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| DAC80502DRXT | dynamic accuracy | Unverified conversion during reference and lamp transients | Log code residual during full steps, boot and hot operation |
| FNR4030S100MT | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for FNR4030S100MT |
| FNR4030S4R7MT | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for FNR4030S4R7MT |
| HX PZ2.54-1x3P TP-YQ | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B |
| HYCW-PJ301CM-146B | model | Drawing lacks listing cross-reference | Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | key | Shifted or reversed cable | Confirm pin 1 and shroud with keyed cable |
| IDC2.54-01-05PZS | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
| RP2354B | programming | Unprogrammed control | Verify SWD access, reset and image readback |
| TS-1187A-B-A-B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for TS-1187A-B-A-B |

## Not counted as fitted

| Kind | Item | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 1 |
| finish | Black jack nuts | 2 |
| finish | Red jack nuts | 3 |
| finish | Silver 6 × 9 × 0.5 mm washers | 5 |
| finish | Toggle nut sets | 1 |
| finish | Toggle washers | 1 |
| finish | 1.4 mm toggle spacers | 1 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
| lead | Removable target-compatible SWD lead | 1 |
