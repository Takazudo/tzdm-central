# P166-Core · Rounded Stairs

Slow LFO into IN, OUT to pitch or cutoff, EDGE to an envelope. Few STEPS give big jumps, ROUND turns them into waves.

Counts from 2 to 16, a signed OFFSET and one EDGE per stair.

**On paper only. Physical work is on hold, hardware tests are NOT RUN.** [How this study works](engineering.md#p166) · [Compared with real modules](research.md) · [Grouped parts](P166-Core-bom.md) · [Every part](P166-Core.csv)

## Controls

| ID | What it does | Range | Without a cable, or at rest | Load | Priority | Lamp or positions | Part |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sSTEPS | Number of stairs between −5 and +5 V | 2…16 in 15 zones | Stays where it is put | Own follower | live | Red, brighter as the lever goes up | PTL30-10R0-103B2 |
| sROUND | Time in which one stair bends into the next | 0…250 ms | Stays where it is put | Own follower | live | Red, brighter as the lever goes up | PTL30-10R0-103B2 |
| bOFFSET | Slides the input under the stairs. With nothing in IN it climbs them by hand | −5…+5 V | 0 V at the centre click | Own follower | live | — | PTV09A-4225F-B103 |
| iIN | Voltage to cut into stairs | −5…+5 V, survives ±12 V | 0 V | 1 MΩ, 4.7 kΩ in series, clamped to the rails | patch | — | HYCW-PJ301CM-146B |
| iS-CV | Adds to STEPS | −5…+5 V, 3 stairs per volt | 0 V | 1 MΩ, 4.7 kΩ in series, clamped to the rails | patch | — | HYCW-PJ301CM-146B |
| oOUT | The stairs | −5…+5 V | Always driven | 10 kΩ or more, up to 10 nF | patch | — | HYCW-PJ301CM-146B |
| oEDGE | One pulse 1 ms after a stair begins | 0/5 V, 2 ms | Always driven | 10 kΩ or more, up to 10 nF | patch | — | HYCW-PJ301CM-146B |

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
  rack -->|"-REF · supply"| hands
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"VCC VEE GND +REF 5V · supply"| path
  rack -->|"VCC GND +REF 5V CREF · supply"| brain
  hands -->|"STEPS · setting or voltage"| brain
  hands -->|"ROUND · setting or voltage"| brain
  hands -->|"OFFSET · setting or voltage"| brain
  hands -->|"IN · setting or voltage"| brain
  hands -->|"S-CV · setting or voltage"| brain
  brain -->|"DA · level 0…2.5 V"| path
  brain -->|"ARM · output enable"| path
  path -->|"OUTB · stairs"| send
  brain -->|"EDGE · 0/5 V event"| send
```

| Block | Job | How | Parts in order | Fitted |
| --- | --- | --- | --- | --- |
| rack | Protect the bus and make the references | Both rails rise through a Schottky and a PTC. The 5 V reference feeds every track and every decision level | Shrouded bus header, REF5050 with inverter, 5 V regulator, CREF divider | 27 |
| hands | Read what the player touches and patches | Each wiper has its own follower beside it. Tips are clamped before anything else sees them | Lit faders, dials, levers and switched jacks | 25 |
| send | Drive the cables | Every output has its own driver behind 1.5 kΩ | Pitch and level outputs sense the tip, gate outputs do not | 8 |
| path | Turn a level command into stairs at the tip | OUT = 4 DA − 5 V. A switch holds OUT at 0 V until the converters have been read back. | DA → 10 µs filter → four equal 51 kΩ arms → LEVEL → switch → OUTB → driver that senses the tip | 14 |
| brain | Choose the stair and bend its corners | Every 1 ms: average 64 readings of IN, add OFFSET, find the stair, start a new S curve if the stair changed. Every 100 µs: write the sum of all running curves. | GP40…45 read STEPS, ROUND, OFFSET, IN, S-CV and the reference. SPI1 writes the DAC. GP12 is EDGE. | 102 |

## States

| Case | What happens |
| --- | --- |
| Timing | IN is read every 1 ms. A stair starts within 2 ms, EDGE follows 1 ms later and lasts 2 ms. OUT is written every 100 µs while a corner is being bent. |
| Startup | OUT rests at 0 V for about 60 ms. Then it jumps to the stair under IN without an EDGE. |
| Reset | Power off or the service button. All running corners are forgotten and the start-up order runs again. |
| Simultaneous | STEPS, OFFSET and IN are read in one frame and decide together. If the voltage crosses several stairs in one frame OUT makes one move and EDGE one pulse. |
| Clipping | IN + OFFSET beyond ±5 V stays on the outermost stair. IN itself may reach ±12 V. |
| Inactive | Nothing in IN: OFFSET alone climbs the stairs. ROUND at 0: hard steps. |
| Failure | A corner that is still bending when the next stair begins would never reach the flat part. A stopped processor leaves the last voltage at the output. |
| Recovery | Cut the power for a second. Outputs are safe to patch while the rails come up. |
| Impedance | Sources up to 1 kΩ at every input. |
| Depth with cable | Front board 10 mm behind the panel, 12 mm posts, about 43 mm with the bus plug and 58 mm with the bend of the ribbon. Not measured. |
| Processing | RP2354B, internal flash. 1 ms decision frame needs 64 readings of IN and 5 other inputs, about 0.2 ms. Up to 256 running corners at 100 µs per write: 30 µs. 4 KB for the corners. No firmware exists. |

## Numbers

Calculated from data sheet limits. None of them was measured.

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Setting resolution | 3208 mV / 4096 × 4.2 | 3.28945 mV | One internal converter step at a ±5 V source. Tracks use half of the 3.2 V span and are twice as fine |
| Track settling | 5 kΩ × 10 nF × ln(8192) | 0.45054 ms | Down to half a step after a full jump. Shorter than the 1 ms frame that reads it |
| Output step | 4 × 2.5 / 65536 | 152.588 µV | One code at OUT = 4 DA − 5 V |
| Smallest stair | 10 / 15 | 0.66667 V | N = 16. N = 2 gives one stair of 10 V |
| Decision error | 1/2 code + 0.1% arms + 20 mV band | 31.7 mV | Where a stair begins. It moves the edge of a tread and never its height |
| Top speed with full rounding | 1 / 0.25 s | 4 steps/s | Slower than this every corner is finished before the next. At N = 16 that is a ramp of 2.67 V/s |
| Top speed without rounding | 1 / 3 ms | 333.333 steps/s | 2 ms EDGE and 1 ms rest. Faster steps still reach OUT but share one EDGE |
| Packages on both rails | 6 × 4 + 8 × 0 + 0.05 × 1 | 24.05 mA | Quad op amps at 1.5 mA per section, gain cells at their maximum, switches |
| Fader lamps | 2 × 2.31 | 4.62 mA | All levers at the top |
| Reference load | 0.625 × 2 + 0.063 × 0 + 1.25 × 1 + 2.5 | 5 mA | Tracks 20% low, dividers, inverter. The REF5050 may give 10 mA |
| 5 V load | 9 + 0.54 × 1 | 9.54 mA | Regulator, logic and every 10 kΩ pull-up low at once |
| Processor feed from +12 V | 4.5 × 45/(11.3 × 0.8) + 3 | 25.4004 mA | 45 mA at the converter output for processor and converters, 80% efficiency, 3 mA reserve |
| Positive rail | 24.05 + 4.62 + 5.00 + 1.2 + 9.54 + 25.40 + 1 + 6 | 76.8104 mA | Everything above plus reference chip, comparators and 6 mA for cables |
| Negative rail | 24.05 + 1.25 × 1 + 8 | 33.3 mA | Packages, negative track end, cables |
| Margin on the worse rail | 96 − rail | 19.1896 mA | 96 mA is 80% of the PTC hold current at 50 °C. Start-up current is not included |

## The test that can sink it

Risk: A corner that is still bending when the next stair begins would never reach the flat part.

Do: Ramp IN from −5 to +5 V in 4, 3 and 2 s with STEPS 16 and ROUND at 250 ms. Log OUT at 10 kHz.

Pass: At 4 s each of the 16 treads is flat within 5 mV for at least 10 ms. At 2 s it must not be. OUT never leaves the span between the stairs in play.

## Chips

| Package | Used sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/frontsSTEPS plus wiper, minus E, drive B · 7/6/5 hands/frontsROUND plus wiper, minus E, drive B · 8/9/10 hands/frontbOFFSET unity wiper buffer · 14/13/12 hands/frontiIN sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/frontiS-CV sense follower, local feedback · 7/6/5 send/frontoOUT plus CV, split feedback at tip and driver · 8/9/10 send/frontoEDGE plus audio, unity feedback before limit | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pair | 1 OUT level | 2 Code zero, output open | pairVDD, pairbulk, pairVREFIO |
| pathamp1 | 1/2/3 LEVEL from + levelPlus and − levelMinus · 7/6/5 OUTB from + STAIR and − OUTB unity feedback | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp1VCC, pathamp1VEE |
| pathmux1 | 3/1/2 LEVEL through switch high on ARM to STAIR | 14/16/15 S, SEL and D grounded · 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux1VCC, pathmux1VEE |
| braincmp1 | 1/2/3 EDGE open collector, + GP12 and − CREF | 7/6/5 plus ground, minus +REF, output isolated | braincmp1VCC |

## Board links

| Link | Plug | Socket | Contacts |
| --- | --- | --- | --- |
| mate0 | mate0.plug | mate0.socket | VCC / VEE / GND |
| mate3 | mate3.plug | mate3.socket | +REF / GND / -REF |
| mate9 | mate9.plug | mate9.socket | STEPS / ROUND / OFFSET |
| mate12 | mate12.plug | mate12.socket | IN / S-CV / NC |
| mate16 | mate16.plug | mate16.socket | OUTB / NC / NC |
| mate17 | mate17.plug | mate17.socket | EDGE / NC / NC |

## Open questions about parts

Assembly is open for every line. These questions come on top.

| MPN | What | If it goes wrong | How to close it |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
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
| finish | Red jack nuts | 2 |
| finish | Silver 6 × 9 × 0.5 mm washers | 4 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
| lead | Removable target-compatible SWD lead | 1 |
