# P016-Core · Falling Echo

Strike HIT once and listen to TICK against LAST. Shorten the tail with FLOOR while holding LOSS.

**Physical hold. Hardware tests NOT RUN.** [Transfer, timing and evidence](engineering.md#p016) · [Grouped parts](P016-Core-bom.md) · [Single-instance ledger](P016-Core.csv)

## Playing states

| Condition | Behavior |
| --- | --- |
| Timing | At HIT capture GAP G = 40 + 460g ms and prime M to 5 V. At each scheduled rebound copy M to ACC, then return (1−LOSS) × ACC to M. Sample live RATIO r = 0.25 + 0.65r₀ and FLOOR F = 10 + 90f ms. Round next interval G × r to a 10 µs bin. Always play the first rebound. LAST coincides with the current pulse if the next interval is below F, M is below cutoff or this is rebound 64. Each pulse lasts 2 ms. Keep the final ACC until STOP or another launch. Every accepted launch replaces the pending series. Re-prime after erasing residual voltage. |
| Startup | Erase both stores with the pull-up and wait for low inputs. No initial launch. Ignore initial outputs for at least 500 ms. |
| Reset | STOP high overrides HIT. Drop pending times and gate drives immediately, assert erase for at least 2 ms and require a new rising HIT after release. |
| Simultaneous | Sample STOP before HIT, then a due echo. Restart preempts a coincident old echo. Suppress HIT during the 4 ms preparation aperture and during the first 4 ms of startup charging. Accept events at least 10 ms apart. |
| Clipping | The shortest selectable floor is 10 ms. LOSS at maximum ends the series after the first echo. No gain above unity is commanded. The cutoff is separate from the timing floor. |
| Inactive | Idle with outputs low and both stores discharged after STOP. A final held voltage can droop. |
| Failure | Residual energy could survive a rapid launch. Disregard output on rail loss, overload or timing violation. |
| Recovery | Remove the fault, discharge supplies, restore both rails and verify idle and the first new transition before repatching. |
| Impedance | Wipers and input protection stay on front. Sensitive timing nodes and summing junctions stay on engine. Cross buffered controls and logic. Check common return at peak lamp current. |
| Depth with cable | Two boards. 10 mm front offset and 12 mm stack. Estimate 43.3 mm plugged, about 53 mm including bend. Allow 5 mm more pending cable and engagement checks. |
| Processing | Rack-only RP2354B with internal flash. From 12 MHz target 48 MHz, 1 µs timestamps, 10 µs arbitration bins (480 cycles), 32-bit modular deltas with 64-bit epochs. Reserve 256 KiB of 2 MB flash and 16 KiB of 520 kB SRAM including a 64 × 16 byte edge queue. Flush and mute on overflow of that queue, watchdog or missed scheduling budget. Qualify interrupt latency under all edges. No DAC. Use 12-bit ADC, filtered 3.2 V full scale, 20 ksamples/s aggregate, throw away the first conversion after switching. Calibrate endpoints, saturate fractions to 0…1 and use a 16-code dead band on changes. Scan contacts at 1 kHz, retain the last state until eight identical reads. Grounded is the second caption. SWD is for target-level service, RUN resets and BOOT held during reset enters ROM. No USB supply or executable image. Set unused GPIO inputs with pulls, leave them externally open.  Pad functions in addition to supply, boot, clock and SWD. GP4 HIT, GP5 STOP, GP12 TICK, GP13 LAST, GP20 prime, GP21 copy, GP22 retain, GP23 erase, GP25 enough, GP40 GAP, GP41 RATIO, GP42 FLOOR. |

## Playing surface

Legends preserve the source labels. Toggle captions run from open to grounded sense. Verify lever orientation before printing.

| Source | Legend | Role | Priority | Action | Span | Normal | Load | Lamp or throws | Part | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sGAP | GAP | unipolar fader | live | Set first interval | 40…500 ms | As set, upward increases | Buffered wiper | Integral red follows wiper, L open | PTL30-10R0-103B2 | sGAP.panel |
| sRATIO | RATIO | unipolar fader | live | Multiply each gap | 0.25…0.90 | As set, upward increases | Buffered wiper | Integral red follows wiper, L open | PTL30-10R0-103B2 | sRATIO.panel |
| sLOSS | LOSS | unipolar fader | live | Remove a fraction on transfer | 0…100% | As set, upward increases | Buffered wiper | Red shows retained accent, dims upward | PTL30-10R0-103B2 | partsLOSS |
| kFLOOR | FLOOR | continuous | live | Shortest allowed interval | 10…100 ms | As set, clockwise increases | Buffered wiper | — | PTV09A-4025F-B104 | kFLOOR.panel |
| iHIT | HIT | input | patch | Launch the bounce | 0…5 V, ≤0.8 low, ≥2.2 high | 0 V | 100 kΩ shunt plus 100 kΩ receiver leg | — | HYCW-PJ301CM-146B | iHIT.panel |
| iSTOP | STOP | input | patch | Cancel echoes and erase accent | 0…5 V, ≤0.8 low, ≥2.2 high | 0 V | 100 kΩ shunt plus 100 kΩ receiver leg | — | HYCW-PJ301CM-146B | iSTOP.panel |
| oTICK | TICK | output | patch | Selected rebounds | 0/3.2 V source | Low until asserted | ≥100 kΩ with ≤10 nF | — | HYCW-PJ301CM-146B | oTICK.panel |
| oACC | ACC | output | patch | Sampled accent at each rebound | 0…5 V nominal | Zero on clear, then analog state | ≥100 kΩ with ≤10 nF | — | HYCW-PJ301CM-146B | oACC.panel |
| oLAST | LAST | output | patch | Final rebound | 0/3.2 V source | Low until asserted | ≥100 kΩ with ≤10 nF | — | HYCW-PJ301CM-146B | oLAST.panel |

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
  rack -->|"VCC, VEE, GND, 5V, CREF, +REF · supply"| hands
  hands -->|"VCC, VEE, GND · supply"| send
  hands -->|"HIT, STOP · 5 V edge"| time
  hands -->|"GAP, RATIO, LOSS, FLOOR · buffered control"| path
  path -->|"ACC · DC"| send
  time -->|"TICK, LAST · logic"| send
  send -->|"ACC before tip stage · track drive"| hands
  path -->|"GAP, RATIO, FLOOR · 0…2.5 V ADC"| time
  time -->|"3V2 · clamp return"| path
  time -->|"store enables on GP20 onward · 3.2 V"| path
  path -->|"enough · open collector to 3.2 V"| time
```

| Block | Responsibility | Implementation | Parts |
| --- | --- | --- | --- |
| rack | Derive protected rails | Shrouded input, two diode/PTC paths, logic regulator and precision reference | 27 |
| hands | Read GAP, RATIO, LOSS, FLOOR, HIT, STOP | Ground normals, buffered tracks, lamp servos and hysteretic edge receivers | 35 |
| path | Attenuate a buffered sample in two phases | Master and output stores, cutoff comparator, control ADC dividers | 36 |
| time | Count a finite bounce train | RP2354B, local converters, reference clock and service | 67 |
| send | Drive TICK, ACC, LAST | Unity gate buffers and split feedback DC driver | 13 |

| Pair | Ends | Contacts |
| --- | --- | --- |
| mate2 | mate2.plug ↔ mate2.socket | VCC, VEE, GND |
| mate5 | mate5.plug ↔ mate5.socket | 5V, CREF, +REF |
| mate9 | mate9.plug ↔ mate9.socket | HIT, STOP, NC |
| mate11 | mate11.plug ↔ mate11.socket | GAP, RATIO, LOSS |
| mate14 | mate14.plug ↔ mate14.socket | FLOOR, NC, NC |
| mate15 | mate15.plug ↔ mate15.socket | ACC, NC, NC |
| mate16 | mate16.plug ↔ mate16.socket | TICK, LAST, NC |

## Calculated limits

| Quantity | Calculation | Prediction | Assumptions |
| --- | --- | --- | --- |
| Next rejected gap | 160 × 0.5³ | 20 ms | Below 30 ms floor |
| Lamp ceiling | 3 × 2.31 | 6.93 mA | All faders at full voltage |
| Reference output | 3 × 0.626 + 1 × 0.063 + 1.3 | 3.241 mA | Allow all tracks, inverter and auxiliary loads even if a follower supplies a track |
| Logic feed | 7 + 2 × 1.13 + 0 × 0.54 + 2 | 11.26 mA | Regulator overhead, gate and other pull-ups, divider and switching reserve |
| Bipolar devices | 5 × 6 + 2 × 0.05 + 0 × 5 | 30.1 mA | Per rail for quad amplifiers, switches and dual OTAs |
| Positive rail | 30.1 + 2 + 3.241 + 1.2 + 6.93 + 11.26 + 18 + 6 | 78.731 mA | Bipolar devices, comparators, reference load and overhead, lamps, logic, processor input and signal reserve |
| Negative rail magnitude | 30.1 + 8 | 38.1 mA | Bipolar devices plus return reserve |

## Rejection experiment

Residual energy could survive a rapid launch.

Choose 160 ms, 0.5, 20% loss and 30 ms floor. Relaunch at 400 ms and then hold STOP.

Pass condition. Edges at 160, 240 and 280 ms ±1 ms after each launch. Only the third carries LAST. ACC sequence 5, 4, 3.2 V within 0.1 V. STOP clears.

## Channel allocation

178 proposed fitted parts. Assembly route unresolved on all 120 groups. Further sourcing or qualification gaps on C151161, C167874, C167879, C17590043, C2167479, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626. See ledger for specific limits and resolution.

| Package | MPN | Allocated pin groups | Parked pin groups | Bypass |
| --- | --- | --- | --- | --- |
| logic.ic | UA78L05ACDR | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | REF5050AIDGKR | 1 reference | — | reference.ic.VCC |
| cpu.buck | TPS562208DDCR | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | AP7365-WG-7 | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | RP2354B | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.engine.amp.1 | OPA4197IPWR | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | OPA4197IPWR | 1/2/3 hands/sGAP plus wiper, minus E, drive B · 7/6/5 hands/sRATIO plus wiper, minus E, drive B · 8/9/10 hands/kFLOOR unity wiper buffer · 14/13/12 send/oTICK plus audio, unity feedback before limit | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | OPA4197IPWR | 1/2/3 send/oACC plus CV, split feedback at tip and driver · 7/6/5 send/oLAST plus audio, unity feedback before limit | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | LM393BIPWR | 1/2/3 hands/iHIT plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 hands/iSTOP plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| handsamp1 | OPA4197IPWR | 1/2/3 GAP from + GAP wiper and − GAP unity feedback · 7/6/5 RATIO from + RATIO wiper and − RATIO unity feedback · 8/9/10 LOSS B from + LOSS wiper and − LOSS E · 14/13/12 LOSS from + LOSS wiper and − LOSS unity feedback | — | handsamp1VCC, handsamp1VEE |
| pathmux1 | TMUX6112PWR | 3/1/2 M source through switch high on retain to M memory · 14/16/15 M initial source through switch high on erase to M memory · 11/9/10 ACC source through switch high on copy to ACC memory · 6/8/7 ACC initial source through switch high on erase to ACC memory | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | TMUX6112PWR | 3/1/2 sourcePrime through switch high on prime to M memory | 14/16/15 S, SEL and D grounded · 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux2VCC, pathmux2VEE |
| pathamp1 | OPA4197IPWR | 1/2/3 M from + M memory and − M unity feedback · 7/6/5 ACC from + ACC memory and − ACC unity feedback · 8/9/10 launch from + +REF and − launch unity feedback | 14/13/12 Ground plus, feedback minus, output isolated | pathamp1VCC, pathamp1VEE |
| pathcmp1 | LM393BIPWR | 1/2/3 enough collector, plus M, minus cutoff | 7/6/5 plus ground, minus +REF, output isolated | pathcmp1VCC |

## Separate finishing obligations

| Category | Item | Quantity | Controls |
| --- | --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 1 | kFLOOR |
| finish | Black jack nuts | 2 | iHIT, iSTOP |
| finish | Red jack nuts | 3 | oTICK, oACC, oLAST |
| finish | Silver 6 × 9 × 0.5 mm washers | 5 | iHIT, iSTOP, oTICK, oACC, oLAST |
| mechanical | Grounded 3U panel, selected alternative only | 1 | — |
| mechanical | 12 mm M3 loose stack posts | 4 | — |
| mechanical | M3 stack fasteners | 8 | — |
| mechanical | Rack fasteners, two diagonal | 2 | — |
| lead | Keyed rack power ribbon | 1 | — |
| lead | Removable target-compatible SWD lead | 1 | — |
