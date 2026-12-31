# P165-Core · Length Ruler

**On paper only. No board, firmware, hardware test or listening test exists.**

Pass the start of a gate untouched and move only its end to a whole number of clocks.

The played length is known when the key is released. From that moment the end can only move later, up to the next whole clock from the start.

## Try this patch

Play a bass line by hand. CLK is the eighth note. OUT goes to the envelope and every release now falls on the beat although the attacks stay human. Raise MIN for held notes, lower MAX for staccato.

## Controls

| Control | Does | Range | Unpatched or at rest | Load | Priority |
| --- | --- | --- | --- | --- | --- |
| iGATE | Start and length of a note | 0…5 V, high for ≥1 ms | 0 V | 100 kΩ to ground, 100 kΩ to the comparator | patch |
| iCLK | Give the length unit | 0…5 V, high for ≥1 ms, every 20 ms…4 s | 0 V | 100 kΩ to ground, 100 kΩ to the comparator | patch |
| sROUND | Move the end from the played length to the next whole clock | 0…100 % | Up increases | Buffered, 10 kΩ track | live |
| kMIN | Hold every note at least this long | 6 zones: 0, 1, 2, 3, 4, 8 clocks | Clockwise increases | Buffered, 100 kΩ track | secondary |
| kMAX | End every note at this length | 6 zones: 1, 2, 3, 4, 8 clocks, OFF | Clockwise increases | Buffered, 100 kΩ track | secondary |
| oOUT | Play the note with its new length | 0/5 V | Low until fired | 1.5 kΩ, for 100 kΩ or more | patch |
| oEXTRA | Show the time that was added after the key | 0/5 V | Low until fired | 1.5 kΩ, for 100 kΩ or more | patch |

## How it behaves

| Situation | Answer |
| --- | --- |
| Timing | The start leaves after 0.2…0.3 ms. Only a new note that breaks added time starts 2 ms later, to leave a gap. The end is delayed by up to one clock of rounding, or by MIN. |
| Startup | OUT copies GATE until two clocks have given a period. An input that is high at power-up counts only after it has been low. |
| Reset | There is no RESET. Every note starts its own count. A new period is learned from two clocks. |
| Simultaneous | MAX wins over MIN, ROUND and a held key. A start on the tick of a clock sits exactly on it. |
| Clipping | MIN above MAX gives MAX for every note. |
| Inactive | No gate: all sends low. No clock: OUT copies GATE and MIN, MAX and ROUND do nothing. |
| Failure | Processor stopped: a 100 ms watchdog restarts it and the 4.7 kΩ resistors hold the sends low. Clock lost: after 2.5 periods added time ends at once, so no note hangs. |
| Recovery | The first note after two clocks is measured again. |
| Processing | One state and two comparisons, estimated 400 of 4800 cycles. RP2354B at 48 MHz, 10 kHz tick, 1 kHz scan of dials and switches with eight equal readings. State below 4 KiB of 520 KiB. No firmware exists. |
| Impedance | Events 50 kΩ or more, voltages 1 MΩ. Sends 1.5 kΩ, meant for 100 kΩ or more. Survives ±12 V on any jack by calculation. |
| Depth with cable | 10 mm in front of the panel for plugs plus cable bend, about 35 mm behind it for two boards. Not measured. |

The rule as pseudocode is in [engineering.md](engineering.md#p165).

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
  hands -->|"GATEQ, CLKQ"| clock
  hands -->|"ROUND, MIN, MAX"| path
  clock -->|"OUTcmd, EXTRAcmd"| send
```

| Block | Board | Job | Parts | Placed |
| --- | --- | --- | --- | --- |
| rack | engine | Protect both rails and make the 5 V reference | Shrouded bus header, 1206L016WR, SS14 and REF5050 with 1 µF noise filter | 15 |
| clock | engine | Run the timing rule | RP2354B with buck, 3.2 V regulator, crystal, RUN, BOOT and SWD | 56 |
| path | engine | Bring the hands into the processor | 10 kΩ pair, 10 nF and BAT54S per channel | 13 |
| hands | front | Receive cables and hands | LM393B with hysteresis, OPA4191 followers, fader lamp servo | 30 |
| send | front | Drive one cable per section | OPA4191 with gain 1.55, 1.5 kΩ behind it | 16 |

Processor pins: GP12 GATEQ, GP13 CLKQ, GP20 OUTcmd, GP21 EXTRAcmd, GP40 ROUNDadc, GP41 MINadc, GP42 MAXadc.

| Connector pair | Plug | Socket | Contacts |
| --- | --- | --- | --- |
| mate4 | mate4.plug | mate4.socket | VCC, VEE, GND |
| mate7 | mate7.plug | mate7.socket | +REF, GND, open |
| mate9 | mate9.plug | mate9.socket | 3V2, GND, open |
| mate11 | mate11.plug | mate11.socket | GATEQ, CLKQ, open |
| mate13 | mate13.plug | mate13.socket | ROUND, MIN, MAX |
| mate16 | mate16.plug | mate16.socket | OUTcmd, EXTRAcmd, open |

## Numbers

| Quantity | Formula | Result | Conditions |
| --- | --- | --- | --- |
| Longest rounding | 500 − 200 | 300 ms | A 200 ms note at ROUND 100 %. The most is one clock. |
| Slack above a whole clock | 500 / 16 | 31.25 ms | A note this little over a whole length keeps its length. |
| Longest note after a lost clock | 2.5 × 500 | 1250 ms | Counted from the last clock. Then OUT copies GATE. |
| ROUND step | 500 / 512 | 0.97656 ms | Nine effective converter bits over one clock. |
| Input delay | 2 agreeing samples + 1 output tick, 0.1 ms each | 0.3 ms | Largest delay of an edge. The smallest is 0.2 ms. It is the same for every input, so relations between inputs stay within one tick. |
| +12 V load | 3.00 + 2.07 + 2.31 + 25.22 + 0.30 + 1 | 33.8979 mA | Amplifiers and comparators, reference with pots, lamps at full travel, processor, gates, 1 mA reserve. Processor side assumed 48 mA at 4.75 V through a buck at 80 %. Not measured. |
| −12 V load | 3.00 + 1 | 4 mA | Quad amplifiers and 1 mA reserve. |
| Fuse margin | 0.80 × 120 − 33.90 | 62.1021 mA | 120 mA hold current derated to 50 °C. Start-up surge not included. |

## Rejected

Rounding to the nearest clock would ask a note of 1.4 clocks to end 0.4 clocks before the key is released, in the past.

## Test that could prove it wrong

**Risk.** The end is counted from the start of the note, not from the clock. A player who starts 40 ms late also ends 40 ms late and may expect the grid.

**Do.** Clock 500 ms. Play 200, 700, 1000, 1030 and 1800 ms with ROUND 0, 50 and 100 %. Then MIN 4 and MAX 1 together.

**Pass.** At 100 %: 500, 1000, 1000, 1030 and 2000 ms. OUT rises with the key within 0.3 ms every time. With MIN 4 and MAX 1 every note is 500 ms, MAX decides.

Status: NOT RUN.

## Parts

130 parts for this version alone: [every part](P165-Core.csv), [grouped list](P165-Core-bom.md).

| Package | Used sections | Parked sections |
| --- | --- | --- |
| cpu.buck | 1 buck | none |
| cpu.ldo | 1 ldo | none |
| cpu.processor | 1 processor | none |
| standard | 1 5 V reference | none |
| frontQuad1 | 1/2/3 hands: ROUNDanode from + ROUNDwiper and − ROUNDlamp · 7/6/5 hands: ROUND from + ROUNDwiper and − ROUND · 8/9/10 hands: MIN from + MINwiper and − MIN · 14/13/12 hands: MAX from + MAXwiper and − MAX | none |
| frontQuad2 | 1/2/3 send: OUTdrive from + OUTcmd and − OUTneg · 7/6/5 send: EXTRAdrive from + EXTRAcmd and − EXTRAneg | 8/9/10 Unity feedback, + to GND, output isolated · 14/13/12 Unity feedback, + to GND, output isolated |
| events1 | 1/2/3 GATEQ open collector from + GATEplus and − EDGE · 7/6/5 CLKQ open collector from + CLKplus and − EDGE | none |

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
