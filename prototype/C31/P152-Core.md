# P152-Core · Chord Magnet

**Proposal on physical hold. Hardware tests NOT RUN.** [Engineering notes](engineering.md#p152) · [BOM](P152-Core-bom.md) · [Every part](P152-Core.csv)

## Try this patch

Patch a random voltage to NOTE and a four-chord bass to CHORD. Send OUT to a lead voice, BASS to a bass and MOVE to the lead envelope. Raise STRICT towards the end of each phrase.

## What the instrument decides

Every scale note has a price in semitones that is added to its distance. Chord notes are free. STRICT raises the price of the other notes, then of the ninth. The cheapest note wins, and a note that sounds keeps 0.1 semitone of credit on each side. At the bottom OUT is a plain scale quantizer. At half it plays chord notes and the ninth, at the top chord notes only.

| Case | Behaviour |
| --- | --- |
| Timing | No clock. A new choice must be the same in two frames of 1 ms, or it is taken after 5 ms while the input keeps moving. MOVE rises 2 ms after the new voltage and stays high for 5 ms. |
| Startup | Tips rest at 0 V until the reference check passes. The first choice is taken without a MOVE pulse. |
| Reset | No reset input. Power-up forgets the held note. |
| Simultaneous | NOTE and CHORD steps within 1 ms of each other give one new note and one MOVE pulse. If the chord changes under a held melody note, OUT moves only when another note has become cheaper by more than the credit. |
| Clipping | NOTE and CHORD are limited to 0…5 V. Chord notes above 5 V remain available, so OUT can reach 5.25 V. |
| Inactive | Constant inputs give constant outputs and no MOVE. An empty CHORD jack means the chord on the lowest scale note. |
| Recovery | Prices are computed fresh in each frame. A disturbed reading can cost one wrong note, not a wrong state. |
| Processing | Prices for 38 scale notes in each 1 ms frame. Estimate 9,000 cycles, 0.19 ms at 48 MHz, and under 300 bytes of state. |
| Failure | Two notes can cost nearly the same, and noise could make MOVE chatter. If the reference reading leaves 2.4…2.6 V or a register reads back wrong, the voices keep their last voltage and no new choice is made. A dead processor also leaves the last voltages standing. |
| Impedance | Jacks, wipers and tip feedback stay on the front board. Only follower outputs, driver inputs, references and logic cross between the boards. |
| Depth with cable | Two boards with 12 mm posts, planned 53…58 mm with the bent rack cable. Not fitted. |

## Controls and jacks

| ID | Role | Use | Function | Range | Unplugged or at rest | Load | Switch or lamp | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sSTRICT | unipolar fader | live | Pull the melody harder towards the chord | Scale, chord plus ninth, chord only | Stays where it is left, up increases | Buffered track | Integral red lamp, brighter as the fader goes up | frontsSTRICT.panel |
| kROOT | continuous | setup | Choose the note that the scale starts on | 12 zones C…B | Stays where it is left, clockwise increases | Buffered track | — | frontkROOT.panel |
| tMINOR | two-state toggle | setup | Change the scale between major and natural minor | MINOR or MAJOR | Up is MINOR | 10 kΩ to 3V2 | MINOR / MAJOR | fronttMINOR.panel |
| iNOTE | input | patch | Melody before it is pulled | 0…5 V, 1 V/oct | 0 V | 1 MΩ | — | frontiNOTE.panel |
| iCHORD | input | patch | Set the chord root, rounded to the scale | 0…5 V, 1 V/oct | 0 V | 1 MΩ | — | frontiCHORD.panel |
| oOUT | output | patch | Melody after the pull | 0…5.25 V, 1 V/oct | Always driven | 100 kΩ or more, up to 10 nF | — | frontoOUT.panel |
| oBASS | output | patch | Root of the present chord | 0…5.08 V, 1 V/oct | Always driven | 100 kΩ or more, up to 10 nF | — | frontoBASS.panel |
| oMOVE | output | patch | One pulse when OUT has changed to another note | 0/5 V, 5 ms | Always driven | 100 kΩ or more, up to 10 nF | — | frontoMOVE.panel |

## Signal flow

NOTE, CHORD and +REF → matched dividers → ADC → chord root → price list → cheapest note → converter → gain of four → OUT, BASS. A changed OUT note fires MOVE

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
  hands -->|"NOTE · pitch or CV"| path
  hands -->|"CHORD · pitch or CV"| path
  hands -->|"STRICT · buffered track"| path
  hands -->|"ROOT · buffered track"| path
  hands -->|"MINOR · contact"| path
  path -->|"OUT · pitch"| send
  path -->|"BASS · pitch"| send
  path -->|"MOVE · gate"| send
```

| Block | Board | Purpose | Topology | Parts |
| --- | --- | --- | --- | --- |
| rack | engine | Protect the rails and make 5 V references | Shrouded bus, Schottky and PTC per rail, REF5050 | 20 |
| hands | front | Take the patch and the hand movements | Input followers, buffered tracks, lamp current servo per fader | 27 |
| send | front | Drive one cable per output | Split feedback with 100 kΩ and 1 nF at each jack | 17 |
| path | engine | Pull a melody towards the present chord | NOTE, CHORD and +REF → matched dividers → ADC → chord root → price list → cheapest note → converter → gain of four → OUT, BASS. A changed OUT note fires MOVE | 113 |

| Connector | Plug and socket | Pins 1 to 3 |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, GND, NC |
| mate5 | mate5.plug ↔ mate5.socket | 3V2, NC, NC |
| mate8 | mate8.plug ↔ mate8.socket | NOTE, CHORD, NC |
| mate10 | mate10.plug ↔ mate10.socket | STRICT, ROOT, NC |
| mate12 | mate12.plug ↔ mate12.socket | MINOR, NC, NC |
| mate13 | mate13.plug ↔ mate13.socket | OUT, BASS, NC |
| mate15 | mate15.plug ↔ mate15.socket | MOVE, NC, NC |

## Numbers

| Quantity | Calculation | Result | Conditions |
| --- | --- | --- | --- |
| Highest note | 63 / 12 | 5.25 V | Largest output over all 24 keys, inputs and positions of the note model |
| Pitch error at the highest note, ±10 K | (1150 + 1000) / 833.3 | 2.58 cent | Linear sum: converter, array, amplifiers, 5 ppm/K reference, and 1 mV left by a warm calibration. Array ageing excluded |
| Two outputs against each other, ±10 K | 2 × 888 / 833.3 | 2.13 cent | The reference moves both and drops out. Both outputs calibrated to the same meter reading |
| Converter step at the tip | 4 × 2.5 / 65536 | 152.6 µV | 0…10 V range, 16 bits |
| Input reading error against half a semitone | (2 × 1.8 + 5) / 41.67 | 0.2064 of the way | 9.0 bit ENOB as 1.8 mV RMS at the pin, plus 5 mV allowed for ADC linearity, which its maker does not specify yet |
| Tip settling to 0.2 mV | 0.1 ms × ln(1 V / 0.2 mV) | 0.8517 ms | 100 kΩ and 1 nF at the cable driver, 1 V step. The 2 ms wait before a pulse covers 10 V steps as well |
| Full price of a note | 2.5 against 2 | 2.5 semitone | A scale note lies at most 2 semitones from a chord note, so the chord note then always wins |
| Travel between free and full price | (0.46 − 0.04) × 30 | 12.6 mm | Other scale notes over the lower half, the ninth over the upper half |
| Difference between rising and falling border | 2 × 0.1 / 12 | 16.67 mV | Credit of the held note, enough for the reading error above |
| NOTE step to MOVE | 1 + 2 + 2 | 5 ms | Frame phase, two equal frames, settling wait |
| Quad amplifiers | 5 × 6 + 1 × 1 | 31 mA | 1.3 mA and 0.25 mA maximum per channel, rounded up per package, both rails |
| Lamps, tracks and reference | 2.31 + 2.39 | 4.698 mA | 5 V over 2178 Ω per lamp, 8 kΩ worst track, inverter, ADC networks and chip |
| Processor and converter feed | 4.5 × 45 / (11.3 × 0.8) + 3 | 25.4 mA | 45 mA at 4.5 V in total: up to 3.6 mA for the pitch converter, the rest allowed for the processor. 80% efficiency assumed |
| Positive rail | 31 + 2.31 + 2.39 + 0.00 + 25.40 + 0 + 8 | 69.1 mA | Sum of the lines above, comparators and 8 mA for output loads |
| Negative rail | 31 + 10 | 41 mA | Quads and output loads |
| Hot margin | 96 − 69.10 | 26.9 mA | Rail fuse hold current at 50 °C with 20% reserve. Inrush not included |

## Test that can reject it

**Risk.** Two notes can cost nearly the same, and noise could make MOVE chatter.

**Procedure.** Set C major and CHORD 0 V. Sweep NOTE from 1 to 2 V and back in 100 s at STRICT 0, 50 and 100%. Log every MOVE pulse with OUT.

**Pass.** 7, 4 and 3 new notes per direction at the three positions, one pulse per new note, and 16.7 mV ±4 mV between the two directions of each border.

## Sections of every IC

177 fitted parts on 120 BOM lines, the same for both fronts.

| IC | Used | Parked | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontsSTRICT plus wiper, minus E, drive B · 7/6/5 hands/frontkROOT unity wiper buffer · 8/9/10 hands/frontiNOTE sense follower, local feedback · 14/13/12 hands/frontiCHORD sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/frontoOUT plus CV, split feedback at tip and driver · 7/6/5 send/frontoBASS plus CV, split feedback at tip and driver · 8/9/10 send/frontoMOVE plus CV, split feedback at tip and driver | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| dac | OUT0 OUTdac · OUT1 BASSdac | OUT2 Powered down by register, pin open · OUT3 Powered down by register, pin open | dacVDD, dacbulk, dacVREF |
| handsQuad1 | 1/2/3 STRICT from + STRICT wiper and − STRICT unity feedback | 7/6/5 Plus at ground, minus on its own output, output isolated · 8/9/10 Plus at ground, minus on its own output, output isolated · 14/13/12 Plus at ground, minus on its own output, output isolated | handsQuad1VCC, handsQuad1VEE |
| pathQuad1 | 1/2/3 REFMONbuf from + REFMONhalf and − REFMONbuf unity feedback · 7/6/5 NOTEbuf from + NOTEhalf and − NOTEbuf unity feedback · 8/9/10 CHORDbuf from + CHORDhalf and − CHORDbuf unity feedback · 14/13/12 OUT from + OUTref and − OUTsum | — | pathQuad1VCC, pathQuad1VEE |
| pathQuad2 | 1/2/3 BASS from + BASSref and − BASSsum · 7/6/5 MOVE from + GP18 and − MOVEsum | 8/9/10 Plus at ground, minus on its own output, output isolated · 14/13/12 Plus at ground, minus on its own output, output isolated | pathQuad2VCC, pathQuad2VEE |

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
