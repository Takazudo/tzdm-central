# P151-Core · Open Triad

**Proposal on physical hold. Hardware tests NOT RUN.** [Engineering notes](engineering.md#p151) · [BOM](P151-Core-bom.md) · [Every part](P151-Core.csv)

## Try this patch

Patch a slow bass line to IN and the same clock to TRIG. Send ONE, THREE and FIVE to three oscillators. Raise SPREAD during a long note to open the chord without changing its name.

## What the instrument decides

Round IN to the scale. Take the second and fourth scale note above it. Each border of SPREAD then lifts exactly one voice by one octave and leaves the others where they are. Three voices and five zones: close, third up, fifth up, third up again, fifth up again.

| Case | Behaviour |
| --- | --- |
| Timing | With a cable in TRIG a rising edge starts a 1 ms wait, a 0.4 ms reading and one common update. Tips are within 0.2 mV after 4 ms. Without a cable the chord follows IN in about 3 ms. |
| Startup | All tips rest at 0 V until the reference and the converter pass their checks. The first chord is built from IN at once, without a trigger. |
| Reset | No reset input. Power-up starts with no held note. |
| Simultaneous | A pitch step up to 1 ms after its trigger still belongs to that trigger. SPREAD, ROOT and MINOR changes wait for the next trigger while TRIG is patched. |
| Clipping | IN below 0 V plays the lowest scale note, above 5 V the highest. The widest chord ends at 7.67 V, far from the 11 V limit of the driver. |
| Inactive | Without triggers the last chord stays in the converter without droop. With nothing patched ONE sits on the lowest scale note. |
| Recovery | After an overload at IN the next reading is right again, since nothing integrates. |
| Processing | One root search over 37 scale notes and four table reads. Estimate 6,000 cycles, 0.13 ms at 48 MHz, and under 200 bytes of state. |
| Failure | A fader at a zone border could make one voice flip by an octave. If the reference reading leaves 2.4…2.6 V or a register reads back wrong, the voices keep their last voltage and no new choice is made. A dead processor also leaves the last voltages standing. |
| Impedance | Jacks, wipers and tip feedback stay on the front board. Only follower outputs, driver inputs, references and logic cross between the boards. |
| Depth with cable | Two boards with 12 mm posts, planned 53…58 mm with the bent rack cable. Not fitted. |

## Controls and jacks

| ID | Role | Use | Function | Range | Unplugged or at rest | Load | Switch or lamp | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sSPREAD | unipolar fader | live | Open the chord by one octave jump of one voice at a time | 5 zones, close to open | Stays where it is left, up increases | Buffered track | Integral red lamp, brighter as the fader goes up | frontsSPREAD.panel |
| kROOT | continuous | setup | Choose the note that the scale starts on | 12 zones C…B | Stays where it is left, clockwise increases | Buffered track | — | frontkROOT.panel |
| tMINOR | two-state toggle | setup | Change the scale between major and natural minor | MINOR or MAJOR | Up is MINOR | 10 kΩ to 3V2 | MINOR / MAJOR | fronttMINOR.panel |
| iIN | input | patch | Set the chord root, rounded to the scale | 0…5 V, 1 V/oct | 0 V | 1 MΩ | — | frontiIN.panel |
| iTRIG | input | patch | Take a new chord at each rising edge. Empty, the chord follows IN | 0…5 V, high above 1.83 V, low below 1.33 V | PLUGtn, a sense line that reads low while the jack is empty | 100 kΩ | — | frontiTRIG.panel |
| oONE | output | patch | Root of the chord. SPREAD never moves it | 0…5.08 V, 1 V/oct | Always driven | 100 kΩ or more, up to 10 nF | — | frontoONE.panel |
| oTHREE | output | patch | Third of the chord, one or two octaves up when spread | 0.25…7.42 V, 1 V/oct | Always driven | 100 kΩ or more, up to 10 nF | — | frontoTHREE.panel |
| oFIVE | output | patch | Fifth of the chord, one or two octaves up when spread | 0.5…7.67 V, 1 V/oct | Always driven | 100 kΩ or more, up to 10 nF | — | frontoFIVE.panel |

## Signal flow

IN and +REF → matched dividers → ADC → chord root → thirds of the key → octave lifts from SPREAD → converter → gain of four → ONE, THREE, FIVE

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  send["front · send · analog"]
  path["engine · path · mixed"]
  rack -->|"VCC · supply"| hands
  rack -->|"VEE · supply"| hands
  rack -->|"GND · supply"| hands
  rack -->|"+REF · supply"| hands
  rack -->|"GND · supply"| hands
  rack -->|"5V · supply"| hands
  rack -->|"CREF · supply"| hands
  path -->|"3V2 · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC VEE GND +REF · supply"| path
  hands -->|"IN · pitch or CV"| path
  hands -->|"TRIG · gate"| path
  hands -->|"PLUG · gate"| path
  hands -->|"SPREAD · buffered track"| path
  hands -->|"ROOT · buffered track"| path
  hands -->|"MINOR · contact"| path
  path -->|"ONE · pitch"| send
  path -->|"THREE · pitch"| send
  path -->|"FIVE · pitch"| send
```

| Block | Board | Purpose | Topology | Parts |
| --- | --- | --- | --- | --- |
| rack | engine | Protect the rails and make 5 V references | Shrouded bus, Schottky and PTC per rail, REF5050, UA78L05 and gate threshold | 28 |
| hands | front | Take the patch and the hand movements | Input followers, buffered tracks, lamp current servo per fader | 34 |
| send | front | Drive one cable per output | Split feedback with 100 kΩ and 1 nF at each jack | 16 |
| path | engine | Stack a chord on one note and open it voice by voice | IN and +REF → matched dividers → ADC → chord root → thirds of the key → octave lifts from SPREAD → converter → gain of four → ONE, THREE, FIVE | 116 |

| Connector | Plug and socket | Pins 1 to 3 |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, GND, 5V |
| mate6 | mate6.plug ↔ mate6.socket | CREF, NC, NC |
| mate7 | mate7.plug ↔ mate7.socket | 3V2, NC, NC |
| mate10 | mate10.plug ↔ mate10.socket | IN, NC, NC |
| mate11 | mate11.plug ↔ mate11.socket | TRIG, PLUG, NC |
| mate13 | mate13.plug ↔ mate13.socket | SPREAD, ROOT, NC |
| mate15 | mate15.plug ↔ mate15.socket | MINOR, NC, NC |
| mate16 | mate16.plug ↔ mate16.socket | ONE, THREE, FIVE |

## Numbers

| Quantity | Calculation | Result | Conditions |
| --- | --- | --- | --- |
| Highest note | 92 / 12 | 7.667 V | Largest output over all 24 keys, inputs and positions of the note model |
| Pitch error at the highest note, ±10 K | (1452 + 1000) / 833.3 | 2.943 cent | Linear sum: converter, array, amplifiers, 5 ppm/K reference, and 1 mV left by a warm calibration. Array ageing excluded |
| Two outputs against each other, ±10 K | 2 × 1069 / 833.3 | 2.565 cent | The reference moves both and drops out. Both outputs calibrated to the same meter reading |
| Converter step at the tip | 4 × 2.5 / 65536 | 152.6 µV | 0…10 V range, 16 bits |
| Input reading error against half a semitone | (2 × 1.8 + 5) / 41.67 | 0.2064 of the way | 9.0 bit ENOB as 1.8 mV RMS at the pin, plus 5 mV allowed for ADC linearity, which its maker does not specify yet |
| Tip settling to 0.2 mV | 0.1 ms × ln(1 V / 0.2 mV) | 0.8517 ms | 100 kΩ and 1 nF at the cable driver, 1 V step. The 2 ms wait before a pulse covers 10 V steps as well |
| Fader travel per zone | 30 / 5 | 6 mm | Equal zones |
| Overlap at a border | 30 / 5 × 0.24 | 1.44 mm | The zone in use reaches 12% of a zone past both borders |
| Span of the widest C chord | (55 − 24) / 12 | 2.583 V | Root on C at 2 V: 24, 52, 55 semitones |
| Trigger to settled chord | 1 + 1 + 1 + 0.85 | 3.85 ms | Edge to frame, wait, reading and choice, settling |
| Quad amplifiers | 5 × 6 + 1 × 1 | 31 mA | 1.3 mA and 0.25 mA maximum per channel, rounded up per package, both rails |
| Lamps, tracks and reference | 2.31 + 2.39 | 4.698 mA | 5 V over 2178 Ω per lamp, 8 kΩ worst track, inverter, ADC networks and chip |
| 5 V feed | 9 + 1.13 × 1 | 10.13 mA | Regulator, threshold divider and one collector per gate |
| Processor and converter feed | 4.5 × 45 / (11.3 × 0.8) + 3 | 25.4 mA | 45 mA at 4.5 V in total: up to 3.6 mA for the pitch converter, the rest allowed for the processor. 80% efficiency assumed |
| Positive rail | 31 + 2.31 + 2.39 + 10.13 + 25.40 + 1 + 8 | 80.23 mA | Sum of the lines above, comparators and 8 mA for output loads |
| Negative rail | 31 + 10 | 41 mA | Quads and output loads |
| Hot margin | 96 − 80.23 | 15.77 mA | Rail fuse hold current at 50 °C with 20% reserve. Inrush not included |

## Test that can reject it

**Risk.** A fader at a zone border could make one voice flip by an octave.

**Procedure.** Play C at 2 V with an empty TRIG jack. Move SPREAD up and down in 0.5 mm steps over each border and log the three tips.

**Pass.** Exactly four jumps upward and four downward, each 1 V ±3 mV on one voice. Each border must return at least 1 mm lower than it left.

## Sections of every IC

194 fitted parts on 136 BOM lines, the same for both fronts.

| IC | Used | Parked | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontsSPREAD plus wiper, minus E, drive B · 7/6/5 hands/frontkROOT unity wiper buffer · 8/9/10 hands/frontiIN sense follower, local feedback · 14/13/12 send/frontoONE plus CV, split feedback at tip and driver | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/frontoTHREE plus CV, split feedback at tip and driver · 7/6/5 send/frontoFIVE plus CV, split feedback at tip and driver | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | 1/2/3 hands/frontiTRIG plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| dac | OUT0 ONEdac · OUT1 THREEdac · OUT2 FIVEdac | OUT3 Powered down by register, pin open | dacVDD, dacbulk, dacVREF |
| handsQuad1 | 1/2/3 SPREAD from + SPREAD wiper and − SPREAD unity feedback · 7/6/5 PLUG from + PLUGtn and − PLUG unity feedback | 8/9/10 Plus at ground, minus on its own output, output isolated · 14/13/12 Plus at ground, minus on its own output, output isolated | handsQuad1VCC, handsQuad1VEE |
| pathQuad1 | 1/2/3 REFMONbuf from + REFMONhalf and − REFMONbuf unity feedback · 7/6/5 INbuf from + INhalf and − INbuf unity feedback · 8/9/10 ONE from + ONEref and − ONEsum · 14/13/12 THREE from + THREEref and − THREEsum | — | pathQuad1VCC, pathQuad1VEE |
| pathQuad2 | 1/2/3 FIVE from + FIVEref and − FIVEsum | 7/6/5 Plus at ground, minus on its own output, output isolated · 8/9/10 Plus at ground, minus on its own output, output isolated · 14/13/12 Plus at ground, minus on its own output, output isolated | pathQuad2VCC, pathQuad2VEE |

## Open evidence

| Part | Field | Consequence | Next check |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| 2MS1T1B1M2QES-5 | contacts | State may be reversed | Measure each throw at logic current |
| 2MS1T1B1M2QES-5 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 2MS1T1B1M2QES-5 |
| ACASA1002U1002P1AT | load life | Ratio can move 0.05% in 1000 h at rated power, 4.8 cents at 8 V | Recalibrate after burn-in and measure the ratio at this 0.6 mW load |
| BAT54S,215 | suffix | Packing variant only in listing | Check 12NC against manufacturer |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| DAC80504RTET | typical drift | Offset and gain drift have no maximum | Log all outputs from 15 to 45 °C before pitch accuracy is promised |
| FNR4030S100MT | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for FNR4030S100MT |
| FNR4030S4R7MT | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for FNR4030S4R7MT |
| HX PZ2.54-1x3P TP-YQ | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B |
| HYCW-PJ301CM-146B | model | Drawing lacks listing cross-reference | Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | key | Shifted or reversed cable | Confirm pin 1 and shroud with keyed cable |
| IDC2.54-01-05PZS | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| OPA4191IPWR | loop stability | 2.5 MHz typical bandwidth changes loop phase | Measure settling and peaking at maximum pole frequency and cable capacitance |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
| RP2354B | programming | Unprogrammed control | Verify SWD access, reset and image readback |
| TS-1187A-B-A-B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for TS-1187A-B-A-B |

## Not counted as fitted

| Category | Item | Quantity |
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
