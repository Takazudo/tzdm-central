# P161-Core · Grid Pull

**On paper only. No board, firmware, hardware test or listening test exists.**

Hold a gate until the chosen share of its way to the next line has passed, then play it at full length.

One queue of four gates serves OUT. PULL is read all the time, so pulling the fader down releases a waiting gate at once.

## Try this patch

Play a finger drum into GATE and take CLK from the sequencer that drives the bass. Send OUT to the snare. Start with PULL at the top so every hit waits for the grid, then lower it until the player is back but the mistakes are not.

## Controls

| Control | Does | Range | Unpatched or at rest | Load | Priority |
| --- | --- | --- | --- | --- | --- |
| iGATE | Start and length of a note | 0…5 V, high for ≥1 ms | 0 V | 100 kΩ to ground, 100 kΩ to the comparator | patch |
| iCLK | Set the tempo with one rise per beat | 0…5 V, high for ≥1 ms, every 20 ms…4 s | 0 V | 100 kΩ to ground, 100 kΩ to the comparator | patch |
| iRESET | Forget what waits and call the next clock line 0 | 0…5 V, high for ≥1 ms | 0 V | 100 kΩ to ground, 100 kΩ to the comparator | patch |
| sPULL | Apply this share of the wait to the next line | 0…100 % | Up increases | Buffered, 10 kΩ track | live |
| kDIV | Choose how many lines fall in one clock | 6 zones: 1/4, 1/2, 1, 2, 3, 4 | Clockwise increases | Buffered, 100 kΩ track | secondary |
| oOUT | Play the moved gate at its original length | 0/5 V | Low until fired | 1.5 kΩ, for 100 kΩ or more | patch |
| oWAIT | Show that a gate is waiting | 0/5 V | Low until fired | 1.5 kΩ, for 100 kΩ or more | patch |

## How it behaves

| Situation | Answer |
| --- | --- |
| Timing | A gate leaves 0.2…0.3 ms after its rise, plus PULL × the way to the next line. A gate within 5 ms after a line still counts as on it. |
| Startup | All sends low for 100 ms. Gates pass without delay until two clocks have given a period. An input that is high at power-up counts only after it has been low. |
| Reset | RESET drops everything that waits or sounds. The next clock is line 0, or the clock of the last 5 ms. |
| Simultaneous | RESET first, then the clock, then the gate: a gate on the same tick as RESET is kept and waits for its line. |
| Clipping | Four gates at most wait. More are lost and WAIT stays high. |
| Inactive | No gate: OUT and WAIT stay low. |
| Failure | Processor stopped: a 100 ms watchdog restarts it and the 4.7 kΩ resistors hold the sends low. Clock lost: after 2.5 periods the waiting gates leave with their own spacing. |
| Recovery | Two clocks bring the grid back. The first gate after them waits again. |
| Processing | Queue of four and one comparison per tick, estimated 700 of 4800 cycles. RP2354B at 48 MHz, 10 kHz tick, 1 kHz scan of dials and switches with eight equal readings. State below 4 KiB of 520 KiB. No firmware exists. |
| Impedance | Events 50 kΩ or more, voltages 1 MΩ. Sends 1.5 kΩ, meant for 100 kΩ or more. Survives ±12 V on any jack by calculation. |
| Depth with cable | 10 mm in front of the panel for plugs plus cable bend, about 35 mm behind it for two boards. Not measured. |

The rule as pseudocode is in [engineering.md](engineering.md#p161).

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
  hands -->|"GATEQ, CLKQ, RESETQ"| clock
  hands -->|"PULL, DIV"| path
  clock -->|"OUTcmd, WAITcmd"| send
```

| Block | Board | Job | Parts | Placed |
| --- | --- | --- | --- | --- |
| rack | engine | Protect both rails and make the 5 V reference | Shrouded bus header, 1206L016WR, SS14 and REF5050 with 1 µF noise filter | 15 |
| clock | engine | Run the timing rule | RP2354B with buck, 3.2 V regulator, crystal, RUN, BOOT and SWD | 56 |
| path | engine | Bring the hands into the processor | 10 kΩ pair, 10 nF and BAT54S per channel | 9 |
| hands | front | Receive cables and hands | LM393B with hysteresis, OPA4191 followers, fader lamp servo | 37 |
| send | front | Drive one cable per section | OPA4191 with gain 1.55, 1.5 kΩ behind it | 16 |

Processor pins: GP12 GATEQ, GP13 CLKQ, GP14 RESETQ, GP20 OUTcmd, GP21 WAITcmd, GP40 PULLadc, GP41 DIVadc.

| Connector pair | Plug | Socket | Contacts |
| --- | --- | --- | --- |
| mate4 | mate4.plug | mate4.socket | VCC, VEE, GND |
| mate7 | mate7.plug | mate7.socket | +REF, GND, open |
| mate9 | mate9.plug | mate9.socket | 3V2, GND, open |
| mate11 | mate11.plug | mate11.socket | GATEQ, CLKQ, RESETQ |
| mate14 | mate14.plug | mate14.socket | PULL, DIV, open |
| mate16 | mate16.plug | mate16.socket | OUTcmd, WAITcmd, open |

## Numbers

| Quantity | Formula | Result | Conditions |
| --- | --- | --- | --- |
| Longest added wait | 500 / 0.25 | 2000 ms | DIV 1/4 and PULL 100 %. At DIV 4 it is 125 ms. |
| Slack after a line | min(5 ms, 125 ms / 8) | 5 ms | DIV 4. From lines closer than 40 ms on it is an eighth of their distance. |
| Line error after a tempo step | 0.75 × (550 − 500) | 37.5 ms | Last line at DIV 4 in the first clock after a step from 500 to 550 ms. Gone at the next edge. |
| PULL step | 500 / 512 | 0.97656 ms | Nine effective converter bits over one line at DIV 1. |
| Input delay | 2 agreeing samples + 1 output tick, 0.1 ms each | 0.3 ms | Largest delay of an edge. The smallest is 0.2 ms. It is the same for every input, so relations between inputs stay within one tick. |
| +12 V load | 4.00 + 2.02 + 2.31 + 25.22 + 0.30 + 1 | 34.8479 mA | Amplifiers and comparators, reference with pots, lamps at full travel, processor, gates, 1 mA reserve. Processor side assumed 48 mA at 4.75 V through a buck at 80 %. Not measured. |
| −12 V load | 4.00 + 1 | 5 mA | Quad amplifiers and 1 mA reserve. |
| Fuse margin | 0.80 × 120 − 34.85 | 61.1521 mA | 120 mA hold current derated to 50 °C. Start-up surge not included. |

## Rejected

Restarting a one-shot for the time to the next line cannot keep the length of a gate that ends while it waits, and it loses the first of two gates.

## Test that could prove it wrong

**Risk.** Between two clocks the lines are predicted from the last period. When the tempo falls, lines inside the clock come too early and PULL 100 % is audibly off the beat.

**Do.** Clock 500 ms, then one step to 550 ms. DIV 4, PULL 100 %. Send a gate 10 ms after each clock and one 10 ms before each quarter line, 200 times, and log OUT against the true quarter lines.

**Pass.** Lines on a clock edge within 0.4 ms. Lines between edges off by no more than 37.6 ms in the one clock after the step and 0.4 ms from the next clock on. Gate length unchanged within 0.2 ms.

Status: NOT RUN.

## Parts

133 parts for this version alone: [every part](P161-Core.csv), [grouped list](P161-Core-bom.md).

| Package | Used sections | Parked sections |
| --- | --- | --- |
| cpu.buck | 1 buck | none |
| cpu.ldo | 1 ldo | none |
| cpu.processor | 1 processor | none |
| standard | 1 5 V reference | none |
| frontQuad1 | 1/2/3 hands: PULLanode from + PULLwiper and − PULLlamp · 7/6/5 hands: PULL from + PULLwiper and − PULL · 8/9/10 hands: DIV from + DIVwiper and − DIV · 14/13/12 send: OUTdrive from + OUTcmd and − OUTneg | none |
| frontQuad2 | 1/2/3 send: WAITdrive from + WAITcmd and − WAITneg | 7/6/5 Unity feedback, + to GND, output isolated · 8/9/10 Unity feedback, + to GND, output isolated · 14/13/12 Unity feedback, + to GND, output isolated |
| events1 | 1/2/3 GATEQ open collector from + GATEplus and − EDGE · 7/6/5 CLKQ open collector from + CLKplus and − EDGE | none |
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
