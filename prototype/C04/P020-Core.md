# P020-Core · Reverse Reply

Record an uneven three-hit bar and leave a hole at the end of its reversed answer with TRIM.

**Physical hold. Hardware tests NOT RUN.** [Transfer, timing and evidence](engineering.md#p020) · [Grouped parts](P020-Core-bom.md) · [Single-instance ledger](P020-Core.csv)

## Playing states

| Condition | Behavior |
| --- | --- |
| Timing | First BAR opens capture. Later BAR closes [0,T), swaps lists and starts a reply while capturing into the spare list. For each recorded time t schedule T−t in ascending reply order. TRIM x retains due times ≤ xT, with x=0 mute. Sample the window and W = 1 + 9w ms at BAR. FIRST accompanies the first emitted REPLY only. Merge attacks closer than W + 1 ms by keeping the first and count suppressed requests. Accept 50 ms…8 s frames. Require ≥1 ms high and low for inputs. Two lists of 64 × 32-bit timestamps take 512 bytes. Latch overflow and assert FULL on hit 65, holding until BAR subject to minimum high. Keep the first 64. BAR resets capture overflow independently of the FULL tip pulse. Count every rejected hit and separately tally merged, windowed, guard-delayed and boundary-cancelled playback requests. Playback uses the prior bar length, even when the incoming frame is shorter. A frozen list can be windowed again at each restart. |
| Startup | Both buffers invalid, no reply until a complete frame. Require low inputs before arming. Ignore initial outputs for at least 500 ms. |
| Reset | CLEAR high immediately flushes lists, overflow, pending playback and freeze history. Finish only the minimum high of a pulse already launched, then hold outputs low. Resume at a fresh BAR. A gap over 8 s invalidates capture and waits for BAR. |
| Simultaneous | CLEAR wins, then BAR cancels every unlaunched old event including a due event in the same 10 µs bin, then IN is at time zero of the new recording. A pulse launched even one bin earlier is committed. A reverse event at exactly T loses to a new BAR. Invalid short bars discard partial capture. A held FREEZE keeps the last valid playback list and original duration, discarding incoming hits. On release repeat that list once while recording resumes. |
| Clipping | Limit scaled reply duration to 16 s. REPLY, FIRST, FULL and any SYNC have minimum high 1000 µs from actual launch. At BAR or CLEAR shorten an active pulse only to the later of that boundary and its minimum end. Require 1 ms low before reusing a line. Defer a new attack through that guard in its own frame only. FIRST follows the first actual REPLY onset, never a cancellation. FULL may finish its old minimum into the next frame without flagging a new overflow. |
| Inactive | Before the first BAR ignore hits. Freeze without a valid playback list gives silence. After any committed pulse finishes, idle outputs are low. |
| Failure | An early boundary may leak the last scheduled event into the next phrase. Disregard output on rail loss, overload or timing violation. |
| Recovery | Remove the fault, discharge supplies, restore both rails and verify idle and the first new transition before repatching. |
| Impedance | Wipers and input protection stay on front. Sensitive timing nodes and summing junctions stay on engine. Cross buffered controls and logic. Check common return at peak lamp current. |
| Depth with cable | Two boards. 10 mm front offset and 12 mm stack. Estimate 43.3 mm plugged, about 53 mm including bend. Allow 5 mm more pending cable and engagement checks. |
| Processing | Rack-only RP2354B with internal flash. From 12 MHz target 48 MHz, 1 µs timestamps, 10 µs arbitration bins (480 cycles), 32-bit modular deltas with 64-bit epochs. Reserve 256 KiB of 2 MB flash and 16 KiB of 520 kB SRAM including a 64 × 16 byte edge queue. Flush and mute on overflow of that queue, watchdog or missed scheduling budget. Qualify interrupt latency under all edges. No DAC. Use 12-bit ADC, filtered 3.2 V full scale, 20 ksamples/s aggregate, throw away the first conversion after switching. Calibrate endpoints, saturate fractions to 0…1 and use a 16-code dead band on changes. Scan contacts at 1 kHz, retain the last state until eight identical reads. Grounded is the second caption. SWD is for target-level service, RUN resets and BOOT held during reset enters ROM. No USB supply or executable image. Set unused GPIO inputs with pulls, leave them externally open.  Pad functions in addition to supply, boot, clock and SWD. GP4 BAR, GP5 IN, GP6 CLEAR, GP8 FREEZE, GP12 REPLY, GP13 FIRST, GP14 FULL, GP40 TRIM, GP41 WIDTH. |

## Playing surface

Legends preserve the source labels. Toggle captions run from open to grounded sense. Verify lever orientation before printing.

| Source | Legend | Role | Priority | Action | Span | Normal | Load | Lamp or throws | Part | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| tFREEZE | FREEZE | two-state toggle | secondary | Swap lists at BAR or repeat the playing list and discard new hits | Open sense / grounded | Maintained position | 10 kΩ pull-up | REC / HOLD | 2MS1T1B1M2QES-5 | tFREEZE.panel |
| sTRIM | TRIM | unipolar fader | live | Keep start of reply | 0…100% | As set, upward increases | Buffered wiper | Integral red follows wiper, L open | PTL30-10R0-103B2 | sTRIM.panel |
| sWIDTH | WIDTH | unipolar fader | secondary | Pulse length | 1…10 ms | As set, upward increases | Buffered wiper | Integral red follows wiper, L open | PTL30-10R0-103B2 | sWIDTH.panel |
| iBAR | BAR | input | patch | Close capture and restart playback | 0…5 V, ≤0.8 low, ≥2.2 high | 0 V | 100 kΩ shunt plus 100 kΩ receiver leg | — | HYCW-PJ301CM-146B | iBAR.panel |
| iIN | IN | input | patch | Record one attack | 0…5 V, ≤0.8 low, ≥2.2 high | 0 V | 100 kΩ shunt plus 100 kΩ receiver leg | — | HYCW-PJ301CM-146B | iIN.panel |
| iCLEAR | CLEAR | input | patch | Erase lists and flags, finish committed minimum highs | 0…5 V, ≤0.8 low, ≥2.2 high | 0 V | 100 kΩ shunt plus 100 kΩ receiver leg | — | HYCW-PJ301CM-146B | iCLEAR.panel |
| oREPLY | REPLY | output | patch | Play retained attacks | 0/3.2 V source | Low until asserted | ≥100 kΩ with ≤10 nF | — | HYCW-PJ301CM-146B | oREPLY.panel |
| oFIRST | FIRST | output | patch | Mark first audible attack | 0/3.2 V source | Low until asserted | ≥100 kΩ with ≤10 nF | — | HYCW-PJ301CM-146B | oFIRST.panel |
| oFULL | FULL | output | patch | Overflow on hit 65, minimum 1 ms high even across BAR | 0/3.2 V source | Low until asserted | ≥100 kΩ with ≤10 nF | — | HYCW-PJ301CM-146B | oFULL.panel |

## Signal flow

```mermaid
flowchart LR
  rack["engine · power · rack"]
  hands["front · mixed · hands"]
  path["engine · analog · path"]
  time["engine · mixed · time"]
  send["front · analog · send"]
  rack -->|"VCC, GND, 5V · power"| time
  rack -->|"VCC, VEE, GND, 5V, +REF, CREF · supply and bias"| path
  rack -->|"VCC, VEE, GND, 5V, CREF, +REF, 3V2 · supply"| hands
  time -->|"3V2 · switch supply"| rack
  hands -->|"VCC, VEE, GND · supply"| send
  hands -->|"BAR, IN, CLEAR · 5 V edge"| time
  hands -->|"FREEZE · mode contact"| time
  hands -->|"TRIM, WIDTH · buffered control"| path
  time -->|"REPLY, FIRST, FULL · logic"| send
  path -->|"TRIM, WIDTH · 0…2.5 V ADC"| time
  time -->|"3V2 · clamp return"| path
```

| Block | Responsibility | Implementation | Parts |
| --- | --- | --- | --- |
| rack | Derive protected rails | Shrouded input, two diode/PTC paths, logic regulator and precision reference | 28 |
| hands | Read FREEZE, TRIM, WIDTH, BAR, IN, CLEAR | Ground normals, buffered tracks, lamp servos and hysteretic edge receivers | 43 |
| path | Read the reply window and shape | Filtered ADC dividers with rail clamps | 9 |
| time | Exchange playback and recording at BAR | RP2354B, local converters, reference clock and service | 68 |
| send | Drive REPLY, FIRST, FULL | Unity gate buffers | 10 |

| Pair | Ends | Contacts |
| --- | --- | --- |
| mate2 | mate2.plug ↔ mate2.socket | VCC, VEE, GND |
| mate5 | mate5.plug ↔ mate5.socket | 5V, CREF, +REF |
| mate8 | mate8.plug ↔ mate8.socket | 3V2, NC, NC |
| mate11 | mate11.plug ↔ mate11.socket | BAR, IN, CLEAR |
| mate14 | mate14.plug ↔ mate14.socket | FREEZE, NC, NC |
| mate15 | mate15.plug ↔ mate15.socket | TRIM, WIDTH, NC |
| mate17 | mate17.plug ↔ mate17.socket | REPLY, FIRST, FULL |

## Calculated limits

| Quantity | Calculation | Prediction | Assumptions |
| --- | --- | --- | --- |
| Last retained under early BAR | 1000 − 350 | 650 ms | 700 ms input becomes first reply |
| Lamp ceiling | 2 × 2.31 | 4.62 mA | All faders at full voltage |
| Reference output | 2 × 0.626 + 0 × 0.063 + 1.3 | 2.552 mA | Allow all tracks, inverter and auxiliary loads even if a follower supplies a track |
| Logic feed | 7 + 3 × 1.13 + 0 × 0.54 + 2 | 12.39 mA | Regulator overhead, gate and other pull-ups, divider and switching reserve |
| Bipolar devices | 4 × 6 + 0 × 0.05 + 0 × 5 | 24.0 mA | Per rail for quad amplifiers, switches and dual OTAs |
| Positive rail | 24 + 2 + 2.552 + 1.2 + 4.62 + 12.39 + 18 + 6 | 70.762 mA | Bipolar devices, comparators, reference load and overhead, lamps, logic, processor input and signal reserve |
| Negative rail magnitude | 24 + 8 | 32.0 mA | Bipolar devices plus return reserve |

## Rejection experiment

An early boundary may leak the last scheduled event into the next phrase.

In a 1 s bar strike at 100, 350 and 700 ms. Play full window, then force BAR at 750 ms on a repeat. Try 65 capture events. In unity reverse mode record only 250.010 ms in a 1 s bar. Force BAR at 750 ms, then repeat at 749.990 ms. Also put input 65 one bin before BAR. Load each tip with 100 kΩ and 10 nF.

Pass condition. Observe 300, 650 and 900 ms with FIRST only at 300. A 750 ms boundary cancels 900. FULL rises only on the excess hit. At 750 ms both REPLY and FIRST launched at 749.990 ms stay driven to 750.990 ms and cross 2.2 V. At the same-bin boundary neither launches. FULL lasts at least 1 ms on overflow with the new count clear. Check each loaded return below 0.8 V.

## Channel allocation

158 proposed fitted parts. Assembly route unresolved on all 92 groups. Further sourcing or qualification gaps on C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626, C908280. See ledger for specific limits and resolution.

| Package | MPN | Allocated pin groups | Parked pin groups | Bypass |
| --- | --- | --- | --- | --- |
| logic.ic | UA78L05ACDR | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | REF5050AIDGKR | 1 reference | — | reference.ic.VCC |
| cpu.buck | TPS562208DDCR | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | AP7365-WG-7 | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | RP2354B | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.engine.amp.1 | OPA4197IPWR | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | OPA4197IPWR | 1/2/3 hands/sTRIM plus wiper, minus E, drive B · 7/6/5 hands/sWIDTH plus wiper, minus E, drive B · 8/9/10 send/oREPLY plus audio, unity feedback before limit · 14/13/12 send/oFIRST plus audio, unity feedback before limit | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | OPA4197IPWR | 1/2/3 send/oFULL plus audio, unity feedback before limit | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | LM393BIPWR | 1/2/3 hands/iBAR plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 hands/iIN plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| pool.front.cmp.2 | LM393BIPWR | 1/2/3 hands/iCLEAR plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.2.VCC |
| handsamp1 | OPA4197IPWR | 1/2/3 TRIM from + TRIM wiper and − TRIM unity feedback · 7/6/5 WIDTH from + WIDTH wiper and − WIDTH unity feedback | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsamp1VCC, handsamp1VEE |

## Separate finishing obligations

| Category | Item | Quantity | Controls |
| --- | --- | --- | --- |
| finish | Black jack nuts | 3 | iBAR, iIN, iCLEAR |
| finish | Red jack nuts | 3 | oREPLY, oFIRST, oFULL |
| finish | Silver 6 × 9 × 0.5 mm washers | 6 | iBAR, iIN, iCLEAR, oREPLY, oFIRST, oFULL |
| finish | Toggle nut sets | 1 | tFREEZE |
| finish | Toggle washers | 1 | tFREEZE |
| finish | 1.4 mm toggle spacers | 1 | tFREEZE |
| mechanical | Grounded 3U panel, selected alternative only | 1 | — |
| mechanical | 12 mm M3 loose stack posts | 4 | — |
| mechanical | M3 stack fasteners | 8 | — |
| mechanical | Rack fasteners, two diagonal | 2 | — |
| lead | Keyed rack power ribbon | 1 | — |
| lead | Removable target-compatible SWD lead | 1 | — |
