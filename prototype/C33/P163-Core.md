# P163-Core · Tight Loop

**On paper only. No board, firmware, hardware test or listening test exists.**

Record hits at their true position, then replay each one moved toward its nearest line.

A recorded hit can play earlier than it was played, because the loop already knows it. That is the one thing a live quantizer cannot do.

## Try this patch

Send sixteenths to CLK, CLEAR once and tap a beat into HIT for one bar. Your own playing loops. Raise TIGHT until it sits, stop before it sounds like a machine.

## Controls

| Control | Does | Range | Unpatched or at rest | Load | Priority |
| --- | --- | --- | --- | --- | --- |
| iHIT | Play and record until the loop has its length | 0…5 V, high for ≥1 ms | 0 V | 100 kΩ to ground, 100 kΩ to the comparator | patch |
| iCLK | Count sixteenths, 16 to a bar | 0…5 V, high for ≥1 ms, every 20 ms…4 s | 0 V | 100 kΩ to ground, 100 kΩ to the comparator | patch |
| iRESET | Restart the loop at its first line, keep the hits | 0…5 V, high for ≥1 ms | 0 V | 100 kΩ to ground, 100 kΩ to the comparator | patch |
| iCLEAR | Empty the loop. The next hit opens a new recording | 0…5 V, high for ≥1 ms | 0 V | 100 kΩ to ground, 100 kΩ to the comparator | patch |
| sTIGHT | Move playback from the recorded place to the nearest line | 0…100 % | Up increases | Buffered, 10 kΩ track | live |
| kBARS | Choose the loop length for the next pass | 4 zones: 1, 2, 3, 4 bars | Clockwise increases | Buffered, 100 kΩ track | secondary |
| oPLAY | Fire for live hits and for recorded hits | 0/5 V, 10 ms | Low until fired | 1.5 kΩ, for 100 kΩ or more | patch |
| oDOWN | Fire on the first line of the loop | 0/5 V, 10 ms | Low until fired | 1.5 kΩ, for 100 kΩ or more | patch |

## How it behaves

| Situation | Answer |
| --- | --- |
| Timing | Live hits pass in 0.2…0.3 ms. Replay may be up to half a sixteenth earlier or later than recorded. |
| Startup | Empty loop. Hits are heard but not stored until two clocks have given a period. An input that is high at power-up counts only after it has been low. |
| Reset | RESET goes to the first line and closes a running recording. The hits stay. CLEAR empties the memory. |
| Simultaneous | CLEAR, RESET, clock, replay, hit. CLEAR with a hit starts the new loop with that hit. Replayed and live hits closer than 11 ms give one PLAY. |
| Clipping | 128 hits. Later ones are heard but not stored. |
| Inactive | No hit: DOWN still marks the loop. No clock: the loop rests and keeps its hits. |
| Failure | Processor stopped: a 100 ms watchdog restarts it and the 4.7 kΩ resistors hold the sends low. Clock lost: after 2.5 periods the loop stops. Power lost: the loop is gone. |
| Recovery | Two clocks bring the count back at the place where it stopped. RESET puts it on the bar. |
| Processing | 128 comparisons per tick, estimated 2600 of 4800 cycles. RP2354B at 48 MHz, 10 kHz tick, 1 kHz scan of dials and switches with eight equal readings. State below 4 KiB of 520 KiB. No firmware exists. |
| Impedance | Events 50 kΩ or more, voltages 1 MΩ. Sends 1.5 kΩ, meant for 100 kΩ or more. Survives ±12 V on any jack by calculation. |
| Depth with cable | 10 mm in front of the panel for plugs plus cable bend, about 35 mm behind it for two boards. Not measured. |

The rule as pseudocode is in [engineering.md](engineering.md#p163).

## Blocks and boards

```mermaid
flowchart LR
  rack["engine: rack<br/>Shrouded bus header, 1206L016WR, SS14 and REF5050 with 1 µF noise filter"]
  clock["engine: clock<br/>RP2354B with buck, 3.2 V regulator, crystal, RUN, BOOT and SWD"]
  path["engine: path<br/>10 kΩ pair, 10 nF and BAT54S per channel"]
  hands["front: hands<br/>LM393B with hysteresis, OPA4191 followers, fader lamp servo"]
  send["front: send<br/>OPA4191 with gain 1.55, 1.5 kΩ behind it"]
  rack -->|"VCC GND"| clock
  clock -->|"3V2"| path
  path -->|"scan voltages"| clock
  hands -->|"VCC VEE GND"| send
  rack -->|"VCC, VEE, GND, +REF, GND"| hands
  clock -->|"3V2, GND"| hands
  hands -->|"HITQ, CLKQ, RESETQ, CLEARQ"| clock
  hands -->|"TIGHT, BARS"| path
  clock -->|"PLAYcmd, DOWNcmd"| send
```

| Block | Board | Job | Parts | Placed |
| --- | --- | --- | --- | --- |
| rack | engine | Protect both rails and make the 5 V reference | Shrouded bus header, 1206L016WR, SS14 and REF5050 with 1 µF noise filter | 15 |
| clock | engine | Run the timing rule | RP2354B with buck, 3.2 V regulator, crystal, RUN, BOOT and SWD | 57 |
| path | engine | Bring the hands into the processor | 10 kΩ pair, 10 nF and BAT54S per channel | 9 |
| hands | front | Receive cables and hands | LM393B with hysteresis, OPA4191 followers, fader lamp servo | 44 |
| send | front | Drive one cable per section | OPA4191 with gain 1.55, 1.5 kΩ behind it | 16 |

Processor pins: GP12 HITQ, GP13 CLKQ, GP14 RESETQ, GP15 CLEARQ, GP20 PLAYcmd, GP21 DOWNcmd, GP40 TIGHTadc, GP41 BARSadc.

| Connector pair | Plug | Socket | Contacts |
| --- | --- | --- | --- |
| mate4 | mate4.plug | mate4.socket | VCC, VEE, GND |
| mate7 | mate7.plug | mate7.socket | +REF, GND, open |
| mate9 | mate9.plug | mate9.socket | 3V2, GND, open |
| mate11 | mate11.plug | mate11.socket | HITQ, CLKQ, RESETQ |
| mate14 | mate14.plug | mate14.socket | CLEARQ, open, open |
| mate15 | mate15.plug | mate15.socket | TIGHT, BARS, open |
| mate17 | mate17.plug | mate17.socket | PLAYcmd, DOWNcmd, open |

## Numbers

| Quantity | Formula | Result | Conditions |
| --- | --- | --- | --- |
| Loop length | 4 × 16 × 125 | 8000 ms | Four bars at a 125 ms sixteenth, 120 BPM. |
| Largest move | 125 / 2 | 62.5 ms | Hit halfway between two sixteenths at TIGHT 100 %. It goes to the later one. |
| Closest stored hits | 125 / 8 | 15.625 ms | A closer hit counts as the same hit and is not stored. |
| Hit memory | 128 × 8 | 1024 bytes | Position as 32 bits, flags and order as 32 bits. |
| Input delay | 2 agreeing samples + 1 output tick, 0.1 ms each | 0.3 ms | Largest delay of an edge. The smallest is 0.2 ms. It is the same for every input, so relations between inputs stay within one tick. |
| +12 V load | 4.00 + 2.02 + 2.31 + 25.22 + 0.30 + 1 | 34.8479 mA | Amplifiers and comparators, reference with pots, lamps at full travel, processor, gates, 1 mA reserve. Processor side assumed 48 mA at 4.75 V through a buck at 80 %. Not measured. |
| −12 V load | 4.00 + 1 | 5 mA | Quad amplifiers and 1 mA reserve. |
| Fuse margin | 0.80 × 120 − 34.85 | 61.1521 mA | 120 mA hold current derated to 50 °C. Start-up surge not included. |

## Rejected

A shift register clocked in sixteenths is smaller but stores only the quantized place, so TIGHT would have nothing to return to.

## Test that could prove it wrong

**Risk.** A hit played just before the end of the loop belongs to the first line of the next pass. Moved there, it can be skipped or played twice.

**Do.** Clock 125 ms, one bar. Record hits at 0.99, 4.5, 8.0, 8.3 and 15.8 clocks. Loop 100 times while TIGHT runs from 0 to 100 % and back at 1 Hz.

**Pass.** Five hits in memory for all 100 passes. Every hit plays once per pass, the hits at 8.0 and 8.3 join to one pulse only when they are closer than 11 ms, and 15.8 plays on the first line at 100 %.

Status: NOT RUN.

## Parts

141 parts for this version alone: [every part](P163-Core.csv), [grouped list](P163-Core-bom.md).

| Package | Used sections | Parked sections |
| --- | --- | --- |
| cpu.buck | 1 buck | none |
| cpu.ldo | 1 ldo | none |
| cpu.processor | 1 processor | none |
| standard | 1 5 V reference | none |
| frontQuad1 | 1/2/3 hands: TIGHTanode from + TIGHTwiper and − TIGHTlamp · 7/6/5 hands: TIGHT from + TIGHTwiper and − TIGHT · 8/9/10 hands: BARS from + BARSwiper and − BARS · 14/13/12 send: PLAYdrive from + PLAYcmd and − PLAYneg | none |
| frontQuad2 | 1/2/3 send: DOWNdrive from + DOWNcmd and − DOWNneg | 7/6/5 Unity feedback, + to GND, output isolated · 8/9/10 Unity feedback, + to GND, output isolated · 14/13/12 Unity feedback, + to GND, output isolated |
| events1 | 1/2/3 HITQ open collector from + HITplus and − EDGE · 7/6/5 CLKQ open collector from + CLKplus and − EDGE | none |
| events2 | 1/2/3 RESETQ open collector from + RESETplus and − EDGE · 7/6/5 CLEARQ open collector from + CLEARplus and − EDGE | none |

Assembly is open for every part. Other open points:

| Part | Open point | Consequence | How to close it |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| BAT54S,215 | suffix | Packing variant only in listing | Check 12NC against manufacturer |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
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
