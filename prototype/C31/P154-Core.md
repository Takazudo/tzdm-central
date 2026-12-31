# P154-Core · Parallel Degrees

**Proposal on physical hold. Hardware tests NOT RUN.** [Engineering notes](engineering.md#p154) · [BOM](P154-Core-bom.md) · [Every part](P154-Core.csv)

## Try this patch

Patch a simple melody to IN and four oscillators to the outputs. Set ADD1 to 2, ADD2 to 4 and ADD3 to 7 for triads with an octave. Then lift one fader while the melody runs to change one voice only.

## What the instrument decides

Round IN to the scale and count scale steps from there. A third is therefore major on some degrees and minor on others. Three equal faders give a unison, three rising ones a chord that never leaves the key. Each fader has ten zones from unison to a tenth. Every voice counts from the same root.

| Case | Behaviour |
| --- | --- |
| Timing | No clock. A new note is on all tips within 4 ms, at the same moment. Faders are read every frame and switch at ten zones with a small overlap. |
| Startup | Tips rest at 0 V until the reference check passes, then all voices appear together. |
| Reset | No reset input. Power-up starts with no held note. |
| Simultaneous | A note and a fader that change within 1 ms give one update. All converter channels change on one edge, so no wrong chord sounds in between. |
| Clipping | IN is limited to 0…5 V. A voice that would pass 8 V drops by octaves, so it keeps its note name. |
| Inactive | Constant inputs give constant outputs. With IN empty the chord stands on the lowest scale note. |
| Recovery | Each frame is computed from the inputs alone, except for the overlaps. A disturbance is gone after the next frame. |
| Processing | One root search, then three additions and table reads. Estimate 7,000 cycles, 0.15 ms at 48 MHz, and under 200 bytes of state. |
| Failure | Different output errors could turn a unison into a slow beat. If the reference reading leaves 2.4…2.6 V or a register reads back wrong, the voices keep their last voltage and no new choice is made. A dead processor also leaves the last voltages standing. |
| Impedance | Jacks, wipers and tip feedback stay on the front board. Only follower outputs, driver inputs, references and logic cross between the boards. |
| Depth with cable | Two boards with 12 mm posts, planned 53…58 mm with the bent rack cable. Not fitted. |

## Controls and jacks

| ID | Role | Use | Function | Range | Unplugged or at rest | Load | Switch or lamp | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sADD1 | unipolar fader | live | Set the scale steps from the root to V1 | 10 zones, 0…9 steps | Stays where it is left, up increases | Buffered track | Integral red lamp, brighter as the fader goes up | frontsADD1.panel |
| sADD2 | unipolar fader | live | Set the scale steps from the root to V2 | 10 zones, 0…9 steps | Stays where it is left, up increases | Buffered track | Integral red lamp, brighter as the fader goes up | frontsADD2.panel |
| sADD3 | unipolar fader | live | Set the scale steps from the root to V3 | 10 zones, 0…9 steps | Stays where it is left, up increases | Buffered track | Integral red lamp, brighter as the fader goes up | frontsADD3.panel |
| kROOT | continuous | setup | Choose the note that the scale starts on | 12 zones C…B | Stays where it is left, clockwise increases | Buffered track | — | frontkROOT.panel |
| tMINOR | two-state toggle | setup | Change the scale between major and natural minor | MINOR or MAJOR | Up is MINOR | 10 kΩ to 3V2 | MINOR / MAJOR | fronttMINOR.panel |
| iIN | input | patch | Set the root note, rounded to the scale | 0…5 V, 1 V/oct | 0 V | 1 MΩ | — | frontiIN.panel |
| oROOTV | output | patch | The root note itself | 0…8 V, 1 V/oct | Always driven | 100 kΩ or more, up to 10 nF | — | frontoROOTV.panel |
| oV1 | output | patch | Root plus ADD1 scale steps | 0…8 V, 1 V/oct | Always driven | 100 kΩ or more, up to 10 nF | — | frontoV1.panel |
| oV2 | output | patch | Root plus ADD2 scale steps | 0…8 V, 1 V/oct | Always driven | 100 kΩ or more, up to 10 nF | — | frontoV2.panel |
| oV3 | output | patch | Root plus ADD3 scale steps | 0…8 V, 1 V/oct | Always driven | 100 kΩ or more, up to 10 nF | — | frontoV3.panel |

## Signal flow

IN and +REF → matched dividers → ADC → root degree → plus ADD1, ADD2 and ADD3 → scale table → converter → gain of four → ROOTV, V1, V2, V3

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
  path -->|"3V2 · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC VEE GND +REF · supply"| path
  hands -->|"IN · pitch or CV"| path
  hands -->|"ADD1 · buffered track"| path
  hands -->|"ADD2 · buffered track"| path
  hands -->|"ADD3 · buffered track"| path
  hands -->|"ROOT · buffered track"| path
  hands -->|"MINOR · contact"| path
  path -->|"ROOTV · pitch"| send
  path -->|"V1 · pitch"| send
  path -->|"V2 · pitch"| send
  path -->|"V3 · pitch"| send
```

| Block | Board | Purpose | Topology | Parts |
| --- | --- | --- | --- | --- |
| rack | engine | Protect the rails and make 5 V references | Shrouded bus, Schottky and PTC per rail, REF5050 | 20 |
| hands | front | Take the patch and the hand movements | Input followers, buffered tracks, lamp current servo per fader | 33 |
| send | front | Drive one cable per output | Split feedback with 100 kΩ and 1 nF at each jack | 21 |
| path | engine | Follow one melody with three voices at fixed scale distances | IN and +REF → matched dividers → ADC → root degree → plus ADD1, ADD2 and ADD3 → scale table → converter → gain of four → ROOTV, V1, V2, V3 | 124 |

| Connector | Plug and socket | Pins 1 to 3 |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, GND, NC |
| mate5 | mate5.plug ↔ mate5.socket | 3V2, NC, NC |
| mate8 | mate8.plug ↔ mate8.socket | IN, NC, NC |
| mate9 | mate9.plug ↔ mate9.socket | ADD1, ADD2, ADD3 |
| mate12 | mate12.plug ↔ mate12.socket | ROOT, NC, NC |
| mate13 | mate13.plug ↔ mate13.socket | MINOR, NC, NC |
| mate14 | mate14.plug ↔ mate14.socket | ROOTV, V1, V2 |
| mate17 | mate17.plug ↔ mate17.socket | V3, NC, NC |

## Numbers

| Quantity | Calculation | Result | Conditions |
| --- | --- | --- | --- |
| Highest note | 77 / 12 | 6.417 V | Largest output over all 24 keys, inputs and positions of the note model |
| Pitch error at the highest note, ±10 K | (1296 + 1000) / 833.3 | 2.755 cent | Linear sum: converter, array, amplifiers, 5 ppm/K reference, and 1 mV left by a warm calibration. Array ageing excluded |
| Two outputs against each other, ±10 K | 2 × 975 / 833.3 | 2.34 cent | The reference moves both and drops out. Both outputs calibrated to the same meter reading |
| Converter step at the tip | 4 × 2.5 / 65536 | 152.6 µV | 0…10 V range, 16 bits |
| Input reading error against half a semitone | (2 × 1.8 + 5) / 41.67 | 0.2064 of the way | 9.0 bit ENOB as 1.8 mV RMS at the pin, plus 5 mV allowed for ADC linearity, which its maker does not specify yet |
| Tip settling to 0.2 mV | 0.1 ms × ln(1 V / 0.2 mV) | 0.8517 ms | 100 kΩ and 1 nF at the cable driver, 1 V step. The 2 ms wait before a pulse covers 10 V steps as well |
| Fader travel per scale step | 30 / 10 | 3 mm | Ten zones |
| Overlap at a border | 3 × 0.24 | 0.72 mm | The zone in use reaches 12% of a zone past both borders |
| Major thirds with ADD at 2 | count of 4 in 4, 3, 3, 4, 4, 3, 3 | 3 of 7 degrees | The chord changes its colour with the melody |
| Input step to four settled tips | 1 + 2 + 0.85 | 3.85 ms | Frame phase, two equal frames, settling |
| Quad amplifiers | 6 × 6 + 1 × 1 | 37 mA | 1.3 mA and 0.25 mA maximum per channel, rounded up per package, both rails |
| Lamps, tracks and reference | 6.93 + 3.64 | 10.57 mA | 5 V over 2178 Ω per lamp, 8 kΩ worst track, inverter, ADC networks and chip |
| Processor and converter feed | 4.5 × 45 / (11.3 × 0.8) + 3 | 25.4 mA | 45 mA at 4.5 V in total: up to 3.6 mA for the pitch converter, the rest allowed for the processor. 80% efficiency assumed |
| Positive rail | 37 + 6.93 + 3.64 + 0.00 + 25.40 + 0 + 8 | 80.97 mA | Sum of the lines above, comparators and 8 mA for output loads |
| Negative rail | 37 + 10 | 47 mA | Quads and output loads |
| Hot margin | 96 − 80.97 | 15.03 mA | Rail fuse hold current at 50 °C with 20% reserve. Inrush not included |

## Test that can reject it

**Risk.** Different output errors could turn a unison into a slow beat.

**Procedure.** Set all faders to zero and play the scale of C over five octaves. Compare the four tips with each other.

**Pass.** All four within 2.2 mV of each other on each note. With ADD1 at 2 the thirds read 4, 3, 3, 4, 4, 3, 3 semitones.

## Sections of every IC

198 fitted parts on 130 BOM lines, the same for both fronts.

| IC | Used | Parked | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontsADD1 plus wiper, minus E, drive B · 7/6/5 hands/frontsADD2 plus wiper, minus E, drive B · 8/9/10 hands/frontsADD3 plus wiper, minus E, drive B · 14/13/12 hands/frontkROOT unity wiper buffer | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/frontiIN sense follower, local feedback · 7/6/5 send/frontoROOTV plus CV, split feedback at tip and driver · 8/9/10 send/frontoV1 plus CV, split feedback at tip and driver · 14/13/12 send/frontoV2 plus CV, split feedback at tip and driver | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | 1/2/3 send/frontoV3 plus CV, split feedback at tip and driver | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| dac | OUT0 ROOTVdac · OUT1 V1dac · OUT2 V2dac · OUT3 V3dac | — | dacVDD, dacbulk, dacVREF |
| handsQuad1 | 1/2/3 ADD1 from + ADD1 wiper and − ADD1 unity feedback · 7/6/5 ADD2 from + ADD2 wiper and − ADD2 unity feedback · 8/9/10 ADD3 from + ADD3 wiper and − ADD3 unity feedback | 14/13/12 Plus at ground, minus on its own output, output isolated | handsQuad1VCC, handsQuad1VEE |
| pathQuad1 | 1/2/3 REFMONbuf from + REFMONhalf and − REFMONbuf unity feedback · 7/6/5 INbuf from + INhalf and − INbuf unity feedback · 8/9/10 ROOTV from + ROOTVref and − ROOTVsum · 14/13/12 V1 from + V1ref and − V1sum | — | pathQuad1VCC, pathQuad1VEE |
| pathQuad2 | 1/2/3 V2 from + V2ref and − V2sum · 7/6/5 V3 from + V3ref and − V3sum | 8/9/10 Plus at ground, minus on its own output, output isolated · 14/13/12 Plus at ground, minus on its own output, output isolated | pathQuad2VCC, pathQuad2VEE |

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
| finish | Black jack nuts | 1 |
| finish | Red jack nuts | 4 |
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
