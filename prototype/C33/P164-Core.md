# P164-Core · Ratio Lock

**On paper only. No board, firmware, hardware test or listening test exists.**

Run a free beat, and hold it at a simple ratio of the clock while its speed is close enough.

All nine ratios are offered. Inside a zone the beat bends its speed by at most a quarter until its phase agrees with the clock.

## Try this patch

Send the master clock to CLK and turn RATE by ear. The second beat drifts freely, then falls into 2/3 or 3/2 and TRUE lights. Turn CATCH to zero and the same fader is a free clock again.

## Controls

| Control | Does | Range | Unpatched or at rest | Load | Priority |
| --- | --- | --- | --- | --- | --- |
| iCLK | Give the tempo that the beat may lock to | 0…5 V, high for ≥1 ms, every 20 ms…4 s | 0 V | 100 kΩ to ground, 100 kΩ to the comparator | patch |
| iRESET | Stop at phase 0 and start with the next clock | 0…5 V, high for ≥1 ms | 0 V | 100 kΩ to ground, 100 kΩ to the comparator | patch |
| sRATE | Set the free speed of the beat | 0.2…12.8 Hz, 6 octaves | Up increases | Buffered, 10 kΩ track | live |
| kCATCH | Set how far from a ratio the beat still locks | 0…0.19 octave to either side | Clockwise increases | Buffered, 100 kΩ track | live |
| oBEAT | Fire once per turn of the phase | 0/5 V, 5 ms | Low until fired | 1.5 kΩ, for 100 kΩ or more | patch |
| oRAMP | Give the phase as a rising voltage | 0…5 V | 0 V while parked | 1.5 kΩ, for 100 kΩ or more | patch |
| oTRUE | Stay high while locked and in phase | 0/5 V | Low until fired | 1.5 kΩ, for 100 kΩ or more | patch |

## How it behaves

| Situation | Answer |
| --- | --- |
| Timing | BEAT follows its own phase. In a lock it sits within 0.04 turn of the ratio while TRUE is high. |
| Startup | The beat runs free from phase 0 and TRUE is low. An input that is high at power-up counts only after it has been low. |
| Reset | RESET stops the phase at 0. RAMP rests at 0 V and BEAT fires with the next clock, or at once without a clock. |
| Simultaneous | RESET with a clock starts the turn on that clock. |
| Clipping | RATE stops at 0.2 and 12.8 Hz. |
| Inactive | No clock: a free clock at RATE. TRUE stays low. |
| Failure | Processor stopped: a 100 ms watchdog restarts it and the 4.7 kΩ resistors hold the sends low. Clock lost: after 2.5 periods TRUE falls and the beat runs on at RATE. |
| Recovery | Two clocks allow a new lock. The phase closes within about two beats. |
| Processing | One phase, one division table and a search over the ratios each 1 ms, estimated 600 of 4800 cycles. RP2354B at 48 MHz, 10 kHz tick, 1 kHz scan of dials and switches with eight equal readings. State below 4 KiB of 520 KiB. No firmware exists. |
| Impedance | Events 50 kΩ or more, voltages 1 MΩ. Sends 1.5 kΩ, meant for 100 kΩ or more. Survives ±12 V on any jack by calculation. |
| Depth with cable | 10 mm in front of the panel for plugs plus cable bend, about 35 mm behind it for two boards. Not measured. |

The rule as pseudocode is in [engineering.md](engineering.md#p164).

## Blocks and boards

```mermaid
flowchart LR
  rack["engine: rack<br/>Shrouded bus header, 1206L016WR, SS14 and REF5050 with 1 µF noise filter"]
  clock["engine: clock<br/>RP2354B with buck, 3.2 V regulator, crystal, RUN, BOOT and SWD"]
  path["engine: path<br/>10 kΩ pair, 10 nF and BAT54S per channel"]
  hands["front: hands<br/>LM393B with hysteresis, OPA4191 followers, fader lamp servo"]
  send["front: send<br/>OPA4191 with gain 1.55, 1.5 kΩ behind it"]
  rack -->|"VCC GND"| clock
  clock -->|"3V2, RAMP pulses"| path
  path -->|"scan voltages"| clock
  hands -->|"VCC VEE GND"| send
  rack -->|"VCC, VEE, GND, +REF, GND"| hands
  clock -->|"3V2, GND"| hands
  hands -->|"CLKQ, RESETQ"| clock
  hands -->|"RATE, CATCH"| path
  clock -->|"BEATcmd, TRUEcmd"| send
  path -->|"RAMPdc"| send
```

| Block | Board | Job | Parts | Placed |
| --- | --- | --- | --- | --- |
| rack | engine | Protect both rails and make the 5 V reference | Shrouded bus header, 1206L016WR, SS14 and REF5050 with 1 µF noise filter | 15 |
| clock | engine | Run the timing rule | RP2354B with buck, 3.2 V regulator, crystal, RUN, BOOT and SWD | 56 |
| path | engine | Bring the hands into the processor | 10 kΩ pair, 10 nF and BAT54S per channel | 14 |
| hands | front | Receive cables and hands | LM393B with hysteresis, OPA4191 followers, fader lamp servo | 29 |
| send | front | Drive one cable per section | OPA4191 with gain 1.55, 1.5 kΩ behind it | 22 |

Processor pins: GP12 CLKQ, GP13 RESETQ, GP20 BEATcmd, GP21 TRUEcmd, GP28 RAMPpwm, GP40 RATEadc, GP41 CATCHadc.

| Connector pair | Plug | Socket | Contacts |
| --- | --- | --- | --- |
| mate4 | mate4.plug | mate4.socket | VCC, VEE, GND |
| mate7 | mate7.plug | mate7.socket | +REF, GND, open |
| mate9 | mate9.plug | mate9.socket | 3V2, GND, open |
| mate12 | mate12.plug | mate12.socket | CLKQ, RESETQ, open |
| mate14 | mate14.plug | mate14.socket | RATE, CATCH, open |
| mate16 | mate16.plug | mate16.socket | BEATcmd, TRUEcmd, open |
| mate18 | mate18.plug | mate18.socket | RAMPdc, open, open |

## Numbers

| Quantity | Formula | Result | Conditions |
| --- | --- | --- | --- |
| Closest ratios | log2(2/3 ÷ 1/2) | 0.41504 octave | The same between 1/4 and 1/3, 3/2 and 2, 3 and 4. Two half zones of 0.20 fit. |
| Zones at full CATCH | 2 × (0.19 + 0.01) | 0.4 octave | 0.01 octave is the extra way out of a lock. Always one candidate only. |
| Longest time to close | (0.5 − 0.0625) / 0.25 + ln(0.0625 / 0.02) / 4 | 2.03485 beats | Half a turn of phase error, speed change at most a quarter. |
| RAMP ripple | 3.2 × 2/π ÷ (27.7 × 58.9) × 1.55 × 1000 | 1.93538 mV peak | First harmonic of 93.75 kHz after 3.39 and 1.59 kHz, half duty. |
| RAMP fall | 5 × (47 + 100) / 1000 | 0.735 ms | Both poles to 1 % after the turn. At 12.8 Hz this is 1 % of the ramp. |
| Input delay | 2 agreeing samples + 1 output tick, 0.1 ms each | 0.3 ms | Largest delay of an edge. The smallest is 0.2 ms. It is the same for every input, so relations between inputs stay within one tick. |
| +12 V load | 3.00 + 2.02 + 2.31 + 25.22 + 0.45 + 1 | 33.9979 mA | Amplifiers and comparators, reference with pots, lamps at full travel, processor, gates, 1 mA reserve. Processor side assumed 48 mA at 4.75 V through a buck at 80 %. Not measured. |
| −12 V load | 3.00 + 1 | 4 mA | Quad amplifiers and 1 mA reserve. |
| Fuse margin | 0.80 × 120 − 34.00 | 62.0021 mA | 120 mA hold current derated to 50 °C. Start-up surge not included. |

## Rejected

A hard sync on every clock locks at once but cuts the last beat short, a double trigger at every ratio above 1/1.

## Test that could prove it wrong

**Risk.** The step into the lock can add a beat or leave a hole. The ear hears a flam long before TRUE reports anything.

**Do.** Clock 500 ms. Jump RATE from 1.63 Hz into the 1, 3/2 and 2 zones at 200 random moments, and leave them again. Then send RESET between two clocks.

**Pass.** No two BEATs closer than 0.74 of a beat at RATE. TRUE within three beats. After RESET the ramp rests at 0 V and BEAT fires with the next clock.

Status: NOT RUN.

## Parts

136 parts for this version alone: [every part](P164-Core.csv), [grouped list](P164-Core-bom.md).

| Package | Used sections | Parked sections |
| --- | --- | --- |
| cpu.buck | 1 buck | none |
| cpu.ldo | 1 ldo | none |
| cpu.processor | 1 processor | none |
| standard | 1 5 V reference | none |
| frontQuad1 | 1/2/3 hands: RATEanode from + RATEwiper and − RATElamp · 7/6/5 hands: RATE from + RATEwiper and − RATE · 8/9/10 hands: CATCH from + CATCHwiper and − CATCH · 14/13/12 send: BEATdrive from + BEATcmd and − BEATneg | none |
| frontQuad2 | 1/2/3 send: RAMPdrive from + RAMPdc and − RAMPneg · 7/6/5 send: TRUEdrive from + TRUEcmd and − TRUEneg | 8/9/10 Unity feedback, + to GND, output isolated · 14/13/12 Unity feedback, + to GND, output isolated |
| events1 | 1/2/3 CLKQ open collector from + CLKplus and − EDGE · 7/6/5 RESETQ open collector from + RESETplus and − EDGE | none |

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
