# P170-Core · Scale Sweep

Noise or a chord into IN, LFO into F-CV, PITCH to an oscillator. The sweep plays a tune and the oscillator plays along.

PITCH is an exact voltage. The filter follows it as well as a heated analog loop can.

**On paper only. Physical work is on hold, hardware tests are NOT RUN.** [How this study works](engineering.md#p170) · [Compared with real modules](research.md) · [Grouped parts](P170-Core-bom.md) · [Every part](P170-Core.csv)

## Controls

| ID | What it does | Range | Without a cable, or at rest | Load | Priority | Lamp or positions | Part |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sSWEEP | Filter note, snapped to the scale | C2…C7 | Stays where it is put | Own follower | live | Red, brighter as the lever goes up | PTL30-10R0-103B2 |
| sRING | How long the filter rings | Q 1…47 nominal | Stays where it is put | Own follower | live | Red, brighter as the lever goes up | PTL30-10R0-103B2 |
| kROOT | Key of the scale | 12 zones C…B, 10% of a zone as hysteresis | Stays where it is put | Own follower | secondary | — | PTV09A-4025F-B104 |
| tMINOR | Major or natural minor | 2 states, read every 1 ms, accepted after 8 equal reads | Two fixed positions | 10 kΩ to 3.2 V | setup | MINOR / MAJOR | 2MS1T1B1M2QES-5 |
| iIN | Audio into the filter | ±5 V, survives ±12 V | 0 V | 1 MΩ, 4.7 kΩ in series, clamped to the rails | patch | — | HYCW-PJ301CM-146B |
| iF-CV | Adds to SWEEP before the scale | −5…+5 V, 1 V/oct | 0 V | 1 MΩ, 4.7 kΩ in series, clamped to the rails | patch | — | HYCW-PJ301CM-146B |
| oOUT | Band around the note | ±5 V | Always driven | 10 kΩ or more, up to 10 nF | patch | — | HYCW-PJ301CM-146B |
| oPITCH | The note as a voltage | 0…5 V, 1 V/oct, 0 V = C2 | Always driven | 10 kΩ or more, up to 10 nF | patch | — | HYCW-PJ301CM-146B |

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
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC VEE GND +REF · supply"| path
  rack -->|"VCC GND +REF · supply"| brain
  brain -->|"3V2 · lever supply"| hands
  brain -->|"GND · lever supply"| hands
  hands -->|"SWEEP · setting or voltage"| brain
  hands -->|"ROOT · setting or voltage"| brain
  hands -->|"F-CV · setting or voltage"| brain
  hands -->|"IN · signal"| path
  hands -->|"RING · signal"| path
  hands -->|"MINOR · 3V2 lever"| brain
  brain -->|"DA DB · note and frequency"| path
  path -->|"PITCHLEVEL · pitch"| send
  path -->|"BP · filtered audio"| send
```

| Block | Job | How | Parts in order | Fitted |
| --- | --- | --- | --- | --- |
| rack | Protect the bus and make the references | Both rails rise through a Schottky and a PTC. The 5 V reference feeds every track and every decision level | Shrouded bus header, REF5050 with inverter | 21 |
| hands | Read what the player touches and patches | Each wiper has its own follower beside it. Tips are clamped before anything else sees them | Lit faders, dials, levers and switched jacks | 30 |
| send | Drive the cables | Every output has its own driver behind 1.5 kΩ | Pitch and level outputs sense the tip, gate outputs do not | 8 |
| path | Ring at the frequency of the note | Two integrators and one summing stage form a band-pass. RING sets the loss of the loop and the feed of IN together, so the peak stays as loud as IN. | IN − BP → loss cell and 3 MΩ floor → HP. HP → cell → BP → cell → LP → HP. OUT takes BP. DB → stage with a temperature resistor → VCF of both cells. DA → PITCH | 55 |
| brain | Snap the sweep to the scale and steer the filter | Every 1 ms: add SWEEP and F-CV, take the nearest note of the scale, write PITCH, look up the filter code for that note in a table of 61 points. | GP40… read SWEEP, ROOT, F-CV, the reference and GLIDE. SPI1 writes both DAC channels in one frame. | 84 |

## States

| Case | What happens |
| --- | --- |
| Timing | SWEEP and F-CV are read every 1 ms. PITCH and the filter change in the same DAC frame and settle within 1 ms. |
| Startup | PITCH rests 0.14 V below C2 and the filter at its highest frequency for about 60 ms. Then both go to the note. |
| Reset | Power off or the service button. The analog loop keeps ringing by itself and dies away. |
| Simultaneous | ROOT and MINOR are read before SWEEP. If the present note is not in the new scale the filter moves at once. |
| Clipping | SWEEP + F-CV outside 0…5 V stays on the lowest or highest note of the scale. Loud peaks clip in the loop amplifiers near ±10.5 V, which shortens the ring. |
| Inactive | Nothing in IN: only hiss. RING at the top does not start by itself. |
| Failure | The filter may drift away from PITCH, or the loop may start to howl with RING at the top. A stopped processor leaves the last voltage at the output. |
| Recovery | Cut the power for a second. Outputs are safe to patch while the rails come up. |
| Impedance | Sources up to 1 kΩ. Pitch sources up to 100 Ω, because 1 kΩ into 1 MΩ costs 1.2 cents per volt. |
| Depth with cable | Front board 10 mm behind the panel, 12 mm posts, about 43 mm with the bus plug and 58 mm with the bend of the ribbon. Not measured. |
| Processing | RP2354B, internal flash. 1 ms frame: 5 inputs, one search in 24 scales, two DAC words. The tuning table has 61 entries of 2 bytes, interpolated during a glide. No firmware exists. |

## Numbers

Calculated from data sheet limits. None of them was measured.

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Setting resolution | 3208 mV / 4096 × 4.2 | 3.28945 mV | One internal converter step at a ±5 V source. Tracks use half of the 3.2 V span and are twice as fine |
| Track settling | 5 kΩ × 10 nF × ln(8192) | 0.45054 ms | Down to half a step after a full jump. Shorter than the 1 ms frame that reads it |
| Pitch step | 2.5 V / 65536 × 2.0861 × 1200 | 0.09549 cent | One DAC code at the tip. The finest correction the calibration can make |
| Pitch error, worst sum | 0.10 + 0.05 + 0.31 + 0.06 + 0.05 + 0.09 + 1.60 + 0.34 | 2.59665 cent | At 5 V, 10 K from the calibration temperature. INL, rounding, DAC reference, gain, offset, amplifiers, resistor tracking, pedestal. Every term at its limit and with the same sign |
| Pitch error, root sum square | √Σ term² | 1.67565 cent | Same terms taken as independent. Typical values stand where the maker gives no limit |
| Pitch range | 2.5 × 2.0861 − 0.135 | 5.08025 V | Top code. The highest note used is 5 V, so 80 mV remain for gain calibration |
| Settling before an event | 100 µs × ln(6000 / 1) | 0.86995 ms | 100 kΩ and 1 nF at the tip, a 5 V jump down to one cent. Events wait 1 ms |
| Frequency at 0 V control | 1/(2π × 51 kΩ × 1 nF) | 3120.69 Hz | Both cells at unity gain. The range ends below it |
| Control per octave | 33 mV/dB × 6.02 dB | 198.68 mV | At VCF. 0.166 mV is one cent |
| Control at the lowest note | 33 mV × 20 log10(3121/65.41) | 1.10788 V | 0 V at PITCH is C2, 65.41 Hz. 5 V is C7, 2093 Hz |
| Filter step | 2.5/65536 × 1300/6020 × 151/51 / 0.1987 × 1200 | 0.14731 cent | One code of DB |
| Filter drift, compensated | 6692 cent × (3300 − 3161 ± 308) ppm/K | 2.9915 cent/K | Worst case at C2. At C7 it is 0.31 |
| Resistor share of the drift | 6692 cent × 100 ppm/K | 0.66924 cent/K | Four 25 ppm/K parts in the control path, all against each other, at C2 |
| PTC self-heating | (0.33 mA)² × 1 kΩ × 250 K/W × 0.41%/K × 6692 cent | 0.74702 cent | At C2. It comes and goes within seconds after a jump between far notes |
| Filter drift without the PTC | 6692 cent × 3300 ppm/K | 22.0849 cent/K | At C2, for comparison |
| Smallest loss | 51/3000 + 0.004 | 0.0213 1/Q | RING fully up: 0.0170 from three 1 MΩ and 0.0043 from the cell at 47 dB. Nominal Q 47 |
| Phase margin of the loss | 0.0213 − 2π × 2093 × 0.5 µs | 0.01472 1/Q | At C7 with 0.5 µs of delay that the two 1 kΩ leads do not cancel. Above zero the ring dies away |
| Packages on both rails | 6 × 5 + 8 × 1 + 0.05 × 0 | 38 mA | Quad op amps at 1.5 mA per section, gain cells at their maximum, switches |
| Fader lamps | 2 × 2.31 | 4.62 mA | All levers at the top |
| Reference load | 0.625 × 2 + 0.063 × 1 + 1.25 × 0 + 2.5 | 3.813 mA | Tracks 20% low, dividers, inverter. The REF5050 may give 10 mA |
| Processor feed from +12 V | 4.5 × 45/(11.3 × 0.8) + 3 | 25.4004 mA | 45 mA at the converter output for processor and converters, 80% efficiency, 3 mA reserve |
| Positive rail | 38.00 + 4.62 + 3.81 + 1.2 + 0.00 + 25.40 + 0 + 6 | 79.0334 mA | Everything above plus reference chip, comparators and 6 mA for cables |
| Negative rail | 38.00 + 1.25 × 0 + 8 | 46 mA | Packages, negative track end, cables |
| Margin on the worse rail | 96 − rail | 16.9666 mA | 96 mA is 80% of the PTC hold current at 50 °C. Start-up current is not included |

## The test that can sink it

Risk: The filter may drift away from PITCH, or the loop may start to howl with RING at the top.

Do: Strike the filter with a short pulse at IN at all 61 notes and measure the ring. Repeat 10 K warmer and at ±0.5 and ±5 V. Then leave IN open for 10 minutes at RING maximum on C2, C5 and C7.

Pass: PITCH within 3 cents. Filter within 10 cents at the calibration temperature and 40 cents after 10 K. OUT stays below 20 mV with nothing in IN.

## Chips

| Package | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontsSWEEP plus wiper, minus E, drive B · 7/6/5 hands/frontsRING plus wiper, minus E, drive B · 8/9/10 hands/frontkROOT unity wiper buffer · 14/13/12 hands/frontiIN sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/frontiF-CV sense follower, local feedback · 7/6/5 send/frontoPITCH plus CV, split feedback at tip and driver · 8/9/10 send/frontoOUT plus audio, unity feedback before limit | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pair | 1 PITCH note · 2 Filter frequency | — | pairVDD, pairbulk, pairVREFIO |
| pathamp1 | 1/2/3 PITCHLEVEL from + pitchPlus and − pitchMinus · 7/6/5 LAW from + GND and − tuneMinus · 8/9/10 VCF from + GND and − scaleMinus · 14/13/12 VCR from + ringTap and − VCR unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 LOSS from + LOSShalf and − LOSSsense · 7/6/5 HP from + GND and − HPsum · 8/9/10 BP from + GND and − BPsum · 14/13/12 LP from + GND and − LPsum | — | pathamp2VCC, pathamp2VEE |
| cell1 | 2/3/4 dampI, control VCR, current into HPsum · 7/6/5 tuneBPI, control VCF, current into BPsum · 10/11/12 tuneLPI, control VCF, current into LPsum | 15/14/13 Ground I, VC and O | cell1VCC, cell1VEE |

## Board links

| Link | Plug | Socket | Contacts |
| --- | --- | --- | --- |
| mate0 | mate0.plug | mate0.socket | VCC / VEE / GND |
| mate3 | mate3.plug | mate3.socket | +REF / GND / NC |
| mate8 | mate8.plug | mate8.socket | 3V2 / GND / NC |
| mate10 | mate10.plug | mate10.socket | SWEEP / ROOT / F-CV |
| mate13 | mate13.plug | mate13.socket | IN / RING / NC |
| mate15 | mate15.plug | mate15.socket | MINOR / NC / NC |
| mate17 | mate17.plug | mate17.socket | PITCHLEVEL / NC / NC |
| mate18 | mate18.plug | mate18.socket | BP / NC / NC |

## Open questions about parts

Assembly is open for every line. These questions come on top.

| MPN | What | If it goes wrong | How to close it |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| 2MS1T1B1M2QES-5 | contacts | State may be reversed | Measure each throw at logic current |
| 2MS1T1B1M2QES-5 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 2MS1T1B1M2QES-5 |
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
| RT0603BRD07300RL | manufacturer evidence | Rating taken from the owner bundle of another module | Copy the YAGEO RT record into the hub before an order |
| SSI2164S-TU | order_code | Listing does not distinguish TU from RT | Match sealed packing label and exact tube suffix before consignment |
| TS-1187A-B-A-B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for TS-1187A-B-A-B |

## Not counted as fitted

| Kind | Item | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 1 |
| finish | Black jack nuts | 2 |
| finish | Red jack nuts | 2 |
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
