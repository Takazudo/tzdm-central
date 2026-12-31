# P153-Core · Short Steps

**Proposal on physical hold. Hardware tests NOT RUN.** [Engineering notes](engineering.md#p153) · [BOM](P153-Core-bom.md) · [Every part](P153-Core.csv)

## Try this patch

Patch chord roots to CHORD and their clock to TRIG. Send V1, V2 and V3 to one timbre and MOVED to its envelope. Keep REACH low for a gliding choir, raise it when the lowest voice should play the bass.

## What the instrument decides

List every three-note voicing of the chord between 0 and 7 V that spans a tenth or less. Keep the ones whose mean lies within six semitones of the centre. Among them avoid jumps longer than REACH, then prefer the root in V1, then take the least total movement. At 2 semitones voices creep. From about 5 semitones the root is in V1 for most chords, at 10 for nearly all.

| Case | Behaviour |
| --- | --- |
| Timing | A rising TRIG edge starts a 1 ms wait, a reading, the search and one common update. MOVED rises 2 ms after the update. Without a TRIG cable a chord change that lasts two frames starts the move. |
| Startup | The first chord is the close root position nearest to the centre, without a MOVED pulse. A gate that is already high does not count as an edge. |
| Reset | No reset input. Power-up returns to the close root position. |
| Simultaneous | CHORD may arrive up to 1 ms after TRIG. Edges closer than 1 ms count as one. MOVED falls at each update, so two fast moves still give two edges. |
| Clipping | CHORD is limited to 0…5 V and only its note name matters. The register rule keeps every voice between 0 and 7 V. |
| Inactive | The same chord again gives no movement and no pulse, even after REACH was moved. Voices hold without droop. |
| Recovery | The start of each search is the chord in the converter. After a brown-out the power-up chord replaces it. |
| Processing | At most 32 voicings with seven price numbers each. Estimate 16,000 cycles, 0.33 ms at 48 MHz, and under 400 bytes of state. |
| Failure | A minimum-movement rule alone drifts upward when a progression repeats. If the reference reading leaves 2.4…2.6 V or a register reads back wrong, the voices keep their last voltage and no new choice is made. A dead processor also leaves the last voltages standing. |
| Impedance | Jacks, wipers and tip feedback stay on the front board. Only follower outputs, driver inputs, references and logic cross between the boards. |
| Depth with cable | Two boards with 12 mm posts, planned 53…58 mm with the bent rack cable. Not fitted. |

## Controls and jacks

| ID | Role | Use | Function | Range | Unplugged or at rest | Load | Switch or lamp | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iCHORD | input | patch | Set the chord root, rounded to the scale. The octave is ignored | 0…5 V, 1 V/oct | 0 V | 1 MΩ | — | frontiCHORD.panel |
| iTRIG | input | patch | Move to the chord at each rising edge. Empty, a new chord moves by itself | 0…5 V, high above 1.83 V, low below 1.33 V | PLUGtn, a sense line that reads low while the jack is empty | 100 kΩ | — | frontiTRIG.panel |
| kROOT | continuous | setup | Choose the note that the scale starts on | 12 zones C…B | Stays where it is left, clockwise increases | Buffered track | — | frontkROOT.panel |
| tMINOR | two-state toggle | setup | Change the scale between major and natural minor | MINOR or MAJOR | Up is MINOR | 10 kΩ to 3V2 | MINOR / MAJOR | fronttMINOR.panel |
| sREACH | unipolar fader | live | Let voices jump further so that the lowest voice can take the root | 2…10 semitones | Stays where it is left, up increases | Buffered track | Integral red lamp, brighter as the fader goes up | frontsREACH.panel |
| oV1 | output | patch | Lowest voice | 1.83…3.25 V, 1 V/oct | Always driven | 100 kΩ or more, up to 10 nF | — | frontoV1.panel |
| oV2 | output | patch | Middle voice | 2.42…3.58 V, 1 V/oct | Always driven | 100 kΩ or more, up to 10 nF | — | frontoV2.panel |
| oV3 | output | patch | Highest voice | 2.75…4.17 V, 1 V/oct | Always driven | 100 kΩ or more, up to 10 nF | — | frontoV3.panel |
| oMOVED | output | patch | One pulse when any voice has changed | 0/5 V, 5 ms | Always driven | 100 kΩ or more, up to 10 nF | — | frontoMOVED.panel |

## Signal flow

CHORD and +REF → matched dividers → ADC → chord notes → voicing search with the sounding chord as start → converter → gain of four → V1, V2, V3. Any changed voice fires MOVED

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
  hands -->|"CHORD · pitch or CV"| path
  hands -->|"TRIG · gate"| path
  hands -->|"PLUG · gate"| path
  hands -->|"ROOT · buffered track"| path
  hands -->|"REACH · buffered track"| path
  hands -->|"MINOR · contact"| path
  path -->|"V1 · pitch"| send
  path -->|"V2 · pitch"| send
  path -->|"V3 · pitch"| send
  path -->|"MOVED · gate"| send
```

| Block | Board | Purpose | Topology | Parts |
| --- | --- | --- | --- | --- |
| rack | engine | Protect the rails and make 5 V references | Shrouded bus, Schottky and PTC per rail, REF5050, UA78L05 and gate threshold | 28 |
| hands | front | Take the patch and the hand movements | Input followers, buffered tracks, lamp current servo per fader | 34 |
| send | front | Drive one cable per output | Split feedback with 100 kΩ and 1 nF at each jack | 21 |
| path | engine | Reach the next chord with small steps in every voice | CHORD and +REF → matched dividers → ADC → chord notes → voicing search with the sounding chord as start → converter → gain of four → V1, V2, V3. Any changed voice fires MOVED | 120 |

| Connector | Plug and socket | Pins 1 to 3 |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, GND, 5V |
| mate6 | mate6.plug ↔ mate6.socket | CREF, NC, NC |
| mate7 | mate7.plug ↔ mate7.socket | 3V2, NC, NC |
| mate10 | mate10.plug ↔ mate10.socket | CHORD, NC, NC |
| mate11 | mate11.plug ↔ mate11.socket | TRIG, PLUG, NC |
| mate13 | mate13.plug ↔ mate13.socket | ROOT, REACH, NC |
| mate15 | mate15.plug ↔ mate15.socket | MINOR, NC, NC |
| mate16 | mate16.plug ↔ mate16.socket | V1, V2, V3 |
| mate19 | mate19.plug ↔ mate19.socket | MOVED, NC, NC |

## Numbers

| Quantity | Calculation | Result | Conditions |
| --- | --- | --- | --- |
| Highest note | 50 / 12 | 4.167 V | Largest output over all 24 keys, inputs and positions of the note model |
| Pitch error at the highest note, ±10 K | (1015 + 1000) / 833.3 | 2.418 cent | Linear sum: converter, array, amplifiers, 5 ppm/K reference, and 1 mV left by a warm calibration. Array ageing excluded |
| Two outputs against each other, ±10 K | 2 × 806 / 833.3 | 1.935 cent | The reference moves both and drops out. Both outputs calibrated to the same meter reading |
| Converter step at the tip | 4 × 2.5 / 65536 | 152.6 µV | 0…10 V range, 16 bits |
| Input reading error against half a semitone | (2 × 1.8 + 5) / 41.67 | 0.2064 of the way | 9.0 bit ENOB as 1.8 mV RMS at the pin, plus 5 mV allowed for ADC linearity, which its maker does not specify yet |
| Tip settling to 0.2 mV | 0.1 ms × ln(1 V / 0.2 mV) | 0.8517 ms | 100 kΩ and 1 nF at the cable driver, 1 V step. The 2 ms wait before a pulse covers 10 V steps as well |
| Voicings to compare | V1 < V2 < V3, 0…84, span ≤ 16 | 32 chords | Largest count over all keys and degrees |
| REACH 2: total movement per chord | mean over 400 chords | 3.558 semitone | Root in V1 for 32% of the chords. Largest single jump 4 semitones |
| REACH 5: total movement per chord | mean over 400 chords | 6.902 semitone | Root in V1 for 80% of the chords. Largest single jump 6 semitones |
| REACH 10: total movement per chord | mean over 400 chords | 8.812 semitone | Root in V1 for 100% of the chords. Largest single jump 10 semitones |
| Movement with the root rule left out | same walk, REACH 4 to 10 | 4.54 semitone | Every REACH from 4 upward then gives the same chords. The fader would do nothing, so V1 now looks for the root |
| TRIG to MOVED | 1 + 1 + 1 + 2 | 5 ms | Edge to frame, wait, reading and search, settling wait |
| Quad amplifiers | 5 × 6 + 1 × 1 | 31 mA | 1.3 mA and 0.25 mA maximum per channel, rounded up per package, both rails |
| Lamps, tracks and reference | 2.31 + 2.39 | 4.698 mA | 5 V over 2178 Ω per lamp, 8 kΩ worst track, inverter, ADC networks and chip |
| 5 V feed | 9 + 1.13 × 1 | 10.13 mA | Regulator, threshold divider and one collector per gate |
| Processor and converter feed | 4.5 × 45 / (11.3 × 0.8) + 3 | 25.4 mA | 45 mA at 4.5 V in total: up to 3.6 mA for the pitch converter, the rest allowed for the processor. 80% efficiency assumed |
| Positive rail | 31 + 2.31 + 2.39 + 10.13 + 25.40 + 1 + 8 | 80.23 mA | Sum of the lines above, comparators and 8 mA for output loads |
| Negative rail | 31 + 10 | 41 mA | Quads and output loads |
| Hot margin | 96 − 80.23 | 15.77 mA | Rail fuse hold current at 50 °C with 20% reserve. Inrush not included |

## Test that can reject it

**Risk.** A minimum-movement rule alone drifts upward when a progression repeats.

**Procedure.** Loop C, F, G, C for 32 rounds at REACH 2, 5 and 10 and log all tips. Repeat with 1000 random roots.

**Pass.** The chord after each round is the same from the second round on, the mean of the voices stays within 3 V ±0.5 V, and three different chord notes always sound.

## Sections of every IC

203 fitted parts on 139 BOM lines, the same for both fronts.

| IC | Used | Parked | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontiCHORD sense follower, local feedback · 7/6/5 hands/frontkROOT unity wiper buffer · 8/9/10 hands/frontsREACH plus wiper, minus E, drive B · 14/13/12 send/frontoV1 plus CV, split feedback at tip and driver | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/frontoV2 plus CV, split feedback at tip and driver · 7/6/5 send/frontoV3 plus CV, split feedback at tip and driver · 8/9/10 send/frontoMOVED plus CV, split feedback at tip and driver | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | 1/2/3 hands/frontiTRIG plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| dac | OUT0 V1dac · OUT1 V2dac · OUT2 V3dac | OUT3 Powered down by register, pin open | dacVDD, dacbulk, dacVREF |
| handsQuad1 | 1/2/3 REACH from + REACH wiper and − REACH unity feedback · 7/6/5 PLUG from + PLUGtn and − PLUG unity feedback | 8/9/10 Plus at ground, minus on its own output, output isolated · 14/13/12 Plus at ground, minus on its own output, output isolated | handsQuad1VCC, handsQuad1VEE |
| pathQuad1 | 1/2/3 REFMONbuf from + REFMONhalf and − REFMONbuf unity feedback · 7/6/5 CHORDbuf from + CHORDhalf and − CHORDbuf unity feedback · 8/9/10 V1 from + V1ref and − V1sum · 14/13/12 V2 from + V2ref and − V2sum | — | pathQuad1VCC, pathQuad1VEE |
| pathQuad2 | 1/2/3 V3 from + V3ref and − V3sum · 7/6/5 MOVED from + GP18 and − MOVEDsum | 8/9/10 Plus at ground, minus on its own output, output isolated · 14/13/12 Plus at ground, minus on its own output, output isolated | pathQuad2VCC, pathQuad2VEE |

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
| finish | Red jack nuts | 4 |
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
