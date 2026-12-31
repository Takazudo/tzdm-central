# P162-Core · Swung Catch

**On paper only. No board, firmware, hardware test or listening test exists.**

Collect hits between two lines of a swung grid and fire one trigger on the later line.

The same swung lines feed GRID and release HIT, so the two outputs share every edge.

## Try this patch

Send a random trigger to HIT and the drum clock to CLK. OUT plays the hat and GRID the ride. Raise SWING slowly: both move together from straight to a hard shuffle and the random hits stay in the pocket.

## Controls

| Control | Does | Range | Unpatched or at rest | Load | Priority |
| --- | --- | --- | --- | --- | --- |
| iHIT | Ask for a trigger on the next line | 0…5 V, high for ≥1 ms | 0 V | 100 kΩ to ground, 100 kΩ to the comparator | patch |
| iCLK | Set the tempo with one rise per beat | 0…5 V, high for ≥1 ms, every 20 ms…4 s | 0 V | 100 kΩ to ground, 100 kΩ to the comparator | patch |
| iRESET | Drop a waiting hit and call the next clock line 0 | 0…5 V, high for ≥1 ms | 0 V | 100 kΩ to ground, 100 kΩ to the comparator | patch |
| sSWING | Move every second line later | 50…75 % of a pair | Up increases | Buffered, 10 kΩ track | live |
| kDIV | Choose how many lines fall in one clock | 4 zones: 1, 2, 4, 8 | Clockwise increases | Buffered, 100 kΩ track | secondary |
| kWIDTH | Set how long OUT stays high | 1…250 ms, ends 2 ms before the next line | Clockwise increases | Buffered, 100 kΩ track | secondary |
| oOUT | Fire once for all hits that waited for this line | 0/5 V | Low until fired | 1.5 kΩ, for 100 kΩ or more | patch |
| oGRID | Tick on every swung line | 0/5 V, 5 ms or half a gap | Low until fired | 1.5 kΩ, for 100 kΩ or more | patch |

## How it behaves

| Situation | Answer |
| --- | --- |
| Timing | A hit leaves on the next swung line. It is never early. A hit within 5 ms after a free line leaves at once. |
| Startup | All sends low for 100 ms. Hits pass at once and GRID rests until two clocks have given a period. An input that is high at power-up counts only after it has been low. |
| Reset | RESET drops a waiting hit and starts the pair again with the next clock. |
| Simultaneous | RESET, clock, line, hit. A hit on the tick of a line plays on that line. Hits that wait for one line give one OUT. |
| Clipping | WIDTH ends 2 ms before the next line. DIV 8 needs clocks of 32 ms or more. |
| Inactive | No hit: GRID still ticks. No clock: hits pass at once. |
| Failure | Processor stopped: a 100 ms watchdog restarts it and the 4.7 kΩ resistors hold the sends low. Clock lost: after 2.5 periods a waiting hit leaves and GRID stops. |
| Recovery | Two clocks bring the grid back, first line on the second clock. |
| Processing | One line and one waiting flag, estimated 500 of 4800 cycles. RP2354B at 48 MHz, 10 kHz tick, 1 kHz scan of dials and switches with eight equal readings. State below 4 KiB of 520 KiB. No firmware exists. |
| Impedance | Events 50 kΩ or more, voltages 1 MΩ. Sends 1.5 kΩ, meant for 100 kΩ or more. Survives ±12 V on any jack by calculation. |
| Depth with cable | 10 mm in front of the panel for plugs plus cable bend, about 35 mm behind it for two boards. Not measured. |

The rule as pseudocode is in [engineering.md](engineering.md#p162).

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
  hands -->|"HITQ, CLKQ, RESETQ"| clock
  hands -->|"SWING, DIV, WIDTH"| path
  clock -->|"OUTcmd, GRIDcmd"| send
```

| Block | Board | Job | Parts | Placed |
| --- | --- | --- | --- | --- |
| rack | engine | Protect both rails and make the 5 V reference | Shrouded bus header, 1206L016WR, SS14 and REF5050 with 1 µF noise filter | 15 |
| clock | engine | Run the timing rule | RP2354B with buck, 3.2 V regulator, crystal, RUN, BOOT and SWD | 56 |
| path | engine | Bring the hands into the processor | 10 kΩ pair, 10 nF and BAT54S per channel | 13 |
| hands | front | Receive cables and hands | LM393B with hysteresis, OPA4191 followers, fader lamp servo | 38 |
| send | front | Drive one cable per section | OPA4191 with gain 1.55, 1.5 kΩ behind it | 16 |

Processor pins: GP12 HITQ, GP13 CLKQ, GP14 RESETQ, GP20 OUTcmd, GP21 GRIDcmd, GP40 SWINGadc, GP41 DIVadc, GP42 WIDTHadc.

| Connector pair | Plug | Socket | Contacts |
| --- | --- | --- | --- |
| mate4 | mate4.plug | mate4.socket | VCC, VEE, GND |
| mate7 | mate7.plug | mate7.socket | +REF, GND, open |
| mate9 | mate9.plug | mate9.socket | 3V2, GND, open |
| mate11 | mate11.plug | mate11.socket | HITQ, CLKQ, RESETQ |
| mate14 | mate14.plug | mate14.socket | SWING, DIV, WIDTH |
| mate17 | mate17.plug | mate17.socket | OUTcmd, GRIDcmd, open |

## Numbers

| Quantity | Formula | Result | Conditions |
| --- | --- | --- | --- |
| Late line at 75 % | 0.75 × 2 × 500 / 2 | 375 ms | DIV 2. The even line is at 0, the next pair at 500 ms. |
| Shortest gap at 75 % | 0.25 × 2 × 32 / 8 | 2 ms | DIV 8 with a 32 ms clock. Below this OUT and GRID would run together. |
| SWING step | 25 / 512 × 500 / 100 | 0.24414 ms | Nine effective bits over 25 points of a 500 ms pair. |
| Input delay | 2 agreeing samples + 1 output tick, 0.1 ms each | 0.3 ms | Largest delay of an edge. The smallest is 0.2 ms. It is the same for every input, so relations between inputs stay within one tick. |
| +12 V load | 4.00 + 2.07 + 2.31 + 25.22 + 0.30 + 1 | 34.8979 mA | Amplifiers and comparators, reference with pots, lamps at full travel, processor, gates, 1 mA reserve. Processor side assumed 48 mA at 4.75 V through a buck at 80 %. Not measured. |
| −12 V load | 4.00 + 1 | 5 mA | Quad amplifiers and 1 mA reserve. |
| Fuse margin | 0.80 × 120 − 34.90 | 61.1021 mA | 120 mA hold current derated to 50 °C. Start-up surge not included. |

## Rejected

Delaying a finished even grid with an analog one-shot changes the swing with tempo and cannot know that a clock will come early.

## Test that could prove it wrong

**Risk.** The late line of the last pair may still be ahead when an early clock arrives. A catch-up burst or a missing downbeat would break the groove at every tempo change.

**Do.** SWING 75 %, DIV 2, clock 500 ms then 350 ms. Send a hit 100 ms after each clock for 100 clocks across the step.

**Pass.** One GRID pulse and one OUT per line, never two within 2 ms. The waiting hit leaves on the early clock. No line is replayed.

Status: NOT RUN.

## Parts

138 parts for this version alone: [every part](P162-Core.csv), [grouped list](P162-Core-bom.md).

| Package | Used sections | Parked sections |
| --- | --- | --- |
| cpu.buck | 1 buck | none |
| cpu.ldo | 1 ldo | none |
| cpu.processor | 1 processor | none |
| standard | 1 5 V reference | none |
| frontQuad1 | 1/2/3 hands: SWINGanode from + SWINGwiper and − SWINGlamp · 7/6/5 hands: SWING from + SWINGwiper and − SWING · 8/9/10 hands: DIV from + DIVwiper and − DIV · 14/13/12 hands: WIDTH from + WIDTHwiper and − WIDTH | none |
| frontQuad2 | 1/2/3 send: OUTdrive from + OUTcmd and − OUTneg · 7/6/5 send: GRIDdrive from + GRIDcmd and − GRIDneg | 8/9/10 Unity feedback, + to GND, output isolated · 14/13/12 Unity feedback, + to GND, output isolated |
| events1 | 1/2/3 HITQ open collector from + HITplus and − EDGE · 7/6/5 CLKQ open collector from + CLKplus and − EDGE | none |
| events2 | 1/2/3 RESETQ open collector from + RESETplus and − EDGE | 7/6/5 + to GND, − to EDGE, collector isolated |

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
