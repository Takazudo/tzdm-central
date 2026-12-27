# P110-Core · Hem

**Proposed, physical hold. Hardware tests NOT RUN.** One instrument for either panel. [Expanded ledger and evidence](P110-Core.csv) · [Shared conditions and candidate decisions](evidence.md)

Alternate bright and dark sources. Raise FADE6 alone to smooth the lap boundary.

**Core population** · Both sides remain internal. Request NEXT at onset, including forced cuts. See the conditional decision and output limitation below.

## Signal path

```mermaid
flowchart LR
  rack["Rear · keyed ±12 V and local rails"]
  time["Rear · scan and clock engine"]
  sense["Front · protected inputs"]
  hand["Front · Capture outgoing time on entry"]
  route["Front · Alternate owners at edges, fade ahead of them"]
  out["Front · isolated drivers"]
  rack -->|"VCC"| time
  rack -->|"VCC, VEE, 5V"| sense
  sense -->|"protected rails and return"| out
  sense -->|"protected rails and return, IN1…6, 3V2"| route
  sense -->|"protected rails and return, 3V2"| hand
  sense -->|"CLK, RST"| time
  route -->|"OUT"| out
  time -->|"3V2"| sense
  hand -->|"SCAN"| time
  time -->|"ADDR0 … L6 (9 lines)"| hand
  time -->|"SDA … Y6 (15 lines)"| route
  route -->|"SDA … DBCheck (5 lines)"| time
  time -->|"NEXT"| out
```

| Block | Board | Purpose | Operation | Topology |
| --- | --- | --- | --- | --- |
| rack | Rear | Reject reverse power | Feed both boards from keyed ±12 V | Diodes, PTCs and reservoirs |
| time | Rear | Choose the active lane | 20–2000 ms between rises, high and low ≥1 ms, 250 µs gain frames, 50 µs event service | Scanned controls and event scheduler |
| sense | Front | Condition patch inputs | Clamp and compare gates, buffer signal tips | Grounded sleeve, normal switch, local limit and clamp |
| hand | Front | Show which lane owns the beat | Capture outgoing time on entry | Independent red lamps, linear tracks and local control nodes |
| route | Front | Transfer the active signal | Alternate owners at edges, fade ahead of them | Two six-way banks and two voltage-controlled current paths |
| out | Front | Isolate cables | OUT | Local unity or split feedback, 1.5 kΩ series per jack |

## Playing states

| Event or condition | Response |
| --- | --- |
| Timing | 20–2000 ms between rises, high and low ≥1 ms, 250 µs gain frames, 50 µs event service. The owner conditionally accepted the Hem concept and deferred the final physical NEXT timing specification. Require one rise at each handoff onset. Unrestricted single-wire NEXT remains unresolved. No coalescing, lost counts, restricted travel or timing shift is approved. |
| Startup | On RUN reset keep switches disabled, events low and lamps dark. Require stable rails, a complete frame and CLK low before arming. Hold ARM low until register and voltage checks pass. |
| Reset | Cancel queued events and pulses, clear snapshots and wait for a fresh first clock. Drop ARM, discard both shadows and repeat initialization. |
| Simultaneous | RST dominates. Take a stable gate before CLK and apply CLK before a timer deadline. |
| Clipping | No limiter in the musical path. Overrange may saturate stages or violate switch and clamp limits. Remove the source. |
| Inactive | Park unused banks at minimum gain and hold the completed fade until a new edge. |
| Failure | Ignore outputs on one-rail loss, incomplete start, overload or stuck address. Disconnect power before cable repair. |
| Recovery | Remove faults, restore both rails, wait 500 ms and assert reset with clock low. Check the first complete lap before use. |
| Impedance | Keep high impedance wipers, storage, feedback and sense nodes on Front. Cross only supplies, conditioned logic, SCAN and three resistor-isolated converter observations. |
| Depth with cable | Two boards. Allow about 43.3 mm through the rear plug and 53 mm including bend by 3U precedent. Cable and mating tolerances unverified. |

Start on source one at unity without NEXT. No prediction exists until the second accepted edge, which cuts to two and pulses NEXT. Thereafter use the preceding complete interval T. Snapshot outgoing f and arm onset T(1−f). Within the fade u = elapsed since onset / (Tf), clipped to [0,1]. For f = 0 cut only on the edge. For nonzero f, schedule the requested onset independently of the 250 µs gain frames. An early edge cuts immediately if onset is pending, or completes an existing fade without another NEXT. If prediction ends early, hold the incoming signal until the real edge. At exact deadline equality process the clock first and retire the old timer. RST outranks LOCK, LOCK outranks clock, clock outranks timer. Reset clears both pulse and PAIR state. A locked pulse already issued may finish. At f = 0 never arm a timer, even if the next interval grows. Check 0, 250 and 750 ms with all cuts. Expected rises are 250 and 750 ms only.

**Conditional concept acceptance for Core, A and B.** The owner accepted the Hem concept and deferred the final physical NEXT timing specification. Unrestricted single-wire NEXT remains unresolved. The target remains one distinct rising edge at every handoff onset, with no loss or time shift. The single jack cannot deliver two rises at one instant. A 2 ms high followed by 1 ms low also excludes all separations below 3 ms from the proposed output's representable cases. This limit describes a failure of the candidate. The unrestricted gesture remains in scope. Even with shorter pulses, simultaneous rises would remain impossible.

The 500/250 ms alternating test has 60 logical requests at 60 distinct times for half travel. With only FADE6 full, a cut from five and the immediate start of the six-to-one fade give ten coincident pairs, so 60 requests occupy 50 times. With clocks at 0, 500 and 750 ms and FADE2 at 0.999, the first cut requests 500 ms and the next onset requests 500.5 ms, during the first high. Preserve both timestamps in each case. No coalescing, queuing, travel restriction or extra output is proposed. Only separated requests at least 3 ms apart clear the ideal spacing check. Actual edges, jitter and recovery remain untested. The 3 ms spacing is a limitation of this candidate. It sets no minimum interval for the player. Physical qualification remains on hold.

GPIO12–17 and 18–23 select X and Y. GPIO24 drives NEXT. Keep the incoming bank through the swap. On these versions apply LOCK rules only where fitted and PAIR rules only with that jack. At an edge or LOCK use paired updates to land on the requested owner before opening the muted bank for 10 µs and preloading its successor. A full-span fade begins logically at the edge, with the first voltage increment after preloading. Test the edge landing within 500 µs from accepted command and allow 10 µs bank break plus one further 250 µs frame for the first new fade increment and explicitly measure the NEXT-to-audio discrepancy. Short fades below one update remain a resolution risk. The twelve selectors span four TMUX6112 packages. Package 1 selects X1–4, package 2 selects X5–6 and Y1 alongside the X interlock, package 3 selects Y2–5 and package 4 selects Y6 alongside the Y interlock. The last two sections of package 4 are parked on Core and A and select the incoming PAIR contribution on B. The two VALID switches disconnect the buffered audio from the 51 kΩ cell feeds, with 100 kΩ shunts. On-state loss ≈210/(210+33775) = 0.62%.

Invert the DAC law in hardware. Each control amplifier sees two fifths of 3V2 on plus (three 51 kΩ above and two below), two series 51 kΩ input and three series 51 kΩ feedback. VC = 3V2 − 1.5 × DAC. Both DAC outputs forced to zero now give VC above 3.1 V with the specified supply range and 0.1% resistors. At the nominal slope the residual gain is below 0.000021. This passive bias does not rely on DAC reference survival. For g > 0 request VC = min(3V2, −0.660 log10(g)) V, then DAC = (3V2−VC)/1.5. At zero use code zero. Half gain requires VC ≈0.199 V, or 2.001 V DAC at 3.2 V. Calibrate the intercept and slopes per channel using a meter and retain the coefficients. Reject gain error or any simultaneous loud paths during fault injection. Verify the amplifier remains stable at noise gain 2.5 and 9 kΩ minimum VC load. Gain law and temperature errors can spoil the sum. For a 25 °C change a 3300 ppm/°C slope variation implies about 8.25% change in dB scaling. Check equal signals for a midpoint dip and calibrate both cells before considering use. A switch-only handoff cannot create the requested overlap.

## Controls and ports

Stable IDs keep the original legends. All faders move upward for more. Lamp drive follows the logical address. Switch legends are shown up then down. Verify the throw mapping by continuity.

| Stable ID | Legend | Gesture or signal | Range | Default or inactive | Interface | Lamp or up / down |
| --- | --- | --- | --- | --- | --- | --- |
| iCLK | CLK | Rising step request | 0–5 V rising logic | 0 V | 100 kΩ shunt plus hysteresis path | — |
| iRST | RST | High resets and wins over clock | 0–5 V rising logic | 0 V | 100 kΩ shunt plus hysteresis path | — |
| sFADE1 | FADE1 | Raise to start leaving IN1 earlier | up increases overlap 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 1 owns the beat, independent of level |
| iIN1 | IN1 | Beat 1 signal | ±5 V | 0 V | 1 MΩ shunt, source ≤100 Ω | — |
| sFADE2 | FADE2 | Raise to start leaving IN2 earlier | up increases overlap 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 2 owns the beat, independent of level |
| iIN2 | IN2 | Beat 2 signal | ±5 V | 0 V | 1 MΩ shunt, source ≤100 Ω | — |
| sFADE3 | FADE3 | Raise to start leaving IN3 earlier | up increases overlap 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 3 owns the beat, independent of level |
| iIN3 | IN3 | Beat 3 signal | ±5 V | 0 V | 1 MΩ shunt, source ≤100 Ω | — |
| sFADE4 | FADE4 | Raise to start leaving IN4 earlier | up increases overlap 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 4 owns the beat, independent of level |
| iIN4 | IN4 | Beat 4 signal | ±5 V | 0 V | 1 MΩ shunt, source ≤100 Ω | — |
| sFADE5 | FADE5 | Raise to start leaving IN5 earlier | up increases overlap 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 5 owns the beat, independent of level |
| iIN5 | IN5 | Beat 5 signal | ±5 V | 0 V | 1 MΩ shunt, source ≤100 Ω | — |
| sFADE6 | FADE6 | Raise to start leaving IN6 earlier | up increases overlap 0–1 | physical position, no detent | 10 kΩ linear | Lit while lane 6 owns the beat, independent of level |
| iIN6 | IN6 | Beat 6 signal | ±5 V | 0 V | 1 MΩ shunt, source ≤100 Ω | — |
| oOUT | OUT | Positive sum of both weighted signals | ±5 V | muted until clock | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| oNEXT | NEXT | One rise requested per onset, simultaneous and sub-3 ms requests unresolved | 0 or 3.2 V | low | ≥100 kΩ, ≤500 pF including cable, one destination | — |

## Timing and conversion

Use the rack-only processor recipe. TPS562208 with 48.7/10 kΩ gives 0.765 × 5.87 = 4.49 V. Isolate by Schottky and regulate to 0.8 × (1 + 3.01/1) = 3.208 V. Keep the ADC supply filter and internal 1.1 V converter. A 12 MHz crystal with two 15 pF legs needs about 2.5 pF additional loading to reach 10 pF. Confirm drive, startup and dropout. RUN pulls high through 10 kΩ, service reset and BOOT use 1 kΩ to ground on press. Hold BOOT through reset for ROM recovery. Use SWCLK/GND/SWDIO at target voltage and require a verified readback before play. Leave unused GPIO with defined internal pulls, USB disconnected. Reserve 256 KiB of 2 MB stacked flash and 16 KiB of 520 kB SRAM including 64 timestamped 16-byte events. No firmware supplied.

Use GPIO0/1 for CLK/RST and 2 for the extra gate when present, 3–5 for address, 6–11 for lamps. ADC0 is GPIO40. The 3V2 track bank draws at most 6 × 3.4/8k = 2.55 mA. A single active lamp draws ≤1.82 mA through 1 kΩ at 3.4 V with Vf ≥1.6 V. Test 4 mA pad drive. The scanner and tracks share 3V2. A full clockwise code may clip against the filtered ADC rail. Check that the mux never overdrives the ADC, including power cycling. Calibrate end stops and clamp normalized travel to [0,1]. Keep the mux and tracks together, cross at SCAN via 1 kΩ with the 10 nF reservoir on the ADC side. With a 3 kΩ maximum track Thevenin resistance and a provisional 500 Ω switch allowance, τ ≤47.4 µs including +5% C and +1% series R. Wait 500 µs per address, discard the first conversion then average four. At 48 MHz / 96 cycles, five conversions take 10 µs. A 520 µs slot gives 3.12 ms per frame, 9.62 ksample/s aggregate. Use only complete frames. Nominal 3.2/4096 = 0.781 mV per code. Nine effective bits would mean about eight raw codes per effective step.

Reserve 2400 cycles per 50 µs tick at 48 MHz. Budget 480 for edge capture and queue handling, 720 for control calculations, 600 for serial service and 600 for background and margin. Hardware-timestamp both edges. Require two stable logic observations 20 µs apart, <100 µs logic event latency and ≤50 µs scheduling jitter. Disarm on queue overflow, missing scan frames for 10 ms or failed converter initialization. Reset the watchdog on a verified frame only. A stopped clock or dead processor cannot ensure mute with latched outputs. Verify independent watchdog and brownout behavior before relying on this proposal.

The 3.2 V DAC uses I²C with SDA GPIO26 and SCL GPIO27. Strap SPI2C high, RSTSEL and A0 low, giving address 0x48. Each 1.5 kΩ pull-up draws at most 2.29 mA at 3.4 V, under the 3 mA bus sink assumption. At 80 pF including the stack, 30–70% rise ≈0.8473 × 1515 × 80 pF = 103 ns against the 120 ns Fast-mode Plus limit. Reject greater than 120 ns or VOL above 0.45 V. Verify the bus loading and controller timing at 1 MHz.

Keep GPIO28 ARM low through initialization. Its 1 kΩ feed and 10 kΩ pull-down drive VALID, observed by GPIO30. A dual open-collector comparator vetoes permission outside a VREFIO window. Nominal thresholds are 3.2 × 22/32 = 2.20 V and 3.2 × 100/120 = 2.67 V. Across 3.14–3.28 V and opposing 1% parts the tight limits are 2.27 and 2.61 V approximately. Require the reference in 2.48–2.52 V after settling, verify offset and sink margin at 3.44 mA, and verify VALID low ≤0.8 V and high ≥2 V. A window alone cannot detect a headroom alarm. GPIO41/42/43 observe VREFIO, DA and DB through independent 1 kΩ / 1 nF networks. Each allows 7 µs settling. Qualify the ADC scale against an independent service meter and reject >20 mV code-to-voltage disagreement. Reserve three discard/read pairs = 12 µs per 250 µs frame and keep the last 10 µs of each 520 µs scan slot clear for the fader. No readback of a buffer substitutes for a voltage check.

| Phase | Required observation before proceeding | On interruption |
| --- | --- | --- |
| Cold or warm restart | ARM low, VALID low, selectors and event outputs low. Disable internal pulls on sense pins. Wait for stable rails and ≥250 µs POR. For guaranteed POR require VDD below 0.7 V for ≥1 ms beforehand. Always assume retained data. | Stay isolated. Do not assume a brownout cleared registers. |
| Program while isolated | Explicitly set CONFIG 03h to 0, GAIN 04h to 0103h (divide reference, gain two), SYNC 02h to 0003h. Load both zeros, then TRIGGER 05h bit 4. | A bad divider can assert REF-ALARM and drive both outputs to zero. Clear the entire sequence, including shadow data, on retry. |
| Check | Read back writable settings and both buffers. Read STATUS 07h bit 0 clear twice, separated by 1 ms. Require valid reference and both analog outputs zero within 20 mV. Exercise half-scale then zero on each channel while isolated. | Mismatch, absent ACK, incomplete byte or stuck bus inhibits ARM. Do not trigger a partly written pair. |
| Run | Assert permission only with the intended first pair loaded and checked. Require VALID high. Read status every 250 µs even when idle and compare both outputs to the staged pair after LDAC. | Drop ARM and all selects, blank lamps and pulses, discard pending commands. Latch a service diagnostic with the last phase, ACK result, status, VALID and ADC readings for SWD inspection. Require explicit reset and full reinitialization. |

A register read uses address/write, index, repeated start, address/read, MSB with ACK and LSB with NACK. Three 36-clock writes for two data words and LDAC plus one 45-clock status read take 153 µs. Allow 15 µs bus guards, 10 µs analog settling and 22 µs monitor service, leaving 50 µs per 250 µs update. At 48 MHz this is 12,000 cycles with a hardware bus peripheral. A frame cannot be preempted by writing half a new pair. If a transaction fails mid-pair, drop ARM immediately even if the last landed gains sound correct. Treat a lost acknowledgment at LDAC as an unknown output state. An edge or LOCK cancels any uncommitted trigger, then rewrites both shadows. Allow one in-flight frame plus a replacement, 500 µs maximum from a qualified edge. Rank then has at least 500 µs before G. At a 100 µs first-order settling constant, residual after a 5 V change is 5 exp(−5) ≈34 mV. Check the additional offset budget and require the stated accuracy by 2 ms. Check real converter settling under load. Half an LSB is 19.1 µV before gain and offset.

A status alarm can disappear and restore retained data before software polls. The analog window only catches actual reference excursions. At 3.14 V with REF-DIV set, 2.48–2.52 V sits within the 2.4 to 3.14−0.2 = 2.94 V reference input limits of §7.3. The default undivided ceiling is only (3.14−0.2)/2 = 1.47 V. Test injected faults at each phase, detection within one frame for persistent faults, stale data on fast return, and watchdog isolation on a stalled processor within 10 ms. A sub-frame transient can still pass. Hold if a transient, rail loss or ADC common-scale error defeats the interlock. Keep the 1 µF reference filter above 150 nF effective.

Use SSI2164S-TU in AB mode. Each used current input has a 51 kΩ feed and series 499 Ω / 560 pF shunt to ground. At 5 V, 98.1 µA peak is below the 1 mA input rating. Each transimpedance stage holds the output near virtual ground with 51 kΩ and 22 pF in parallel, nominal pole 142 kHz. Check compliance within ±100 mV through reversals. Follow with inversion for positive polarity. The 150 nA illustrative offset gives 7.65 mV per cell, before cancellation. Check gain, bleed, feedthrough and recovery at both temperature extremes. The ±8 mA per package allowance gives ≤192 mW from 24 V before signal load. Verify temperature in the actual stack. A family listing cannot establish tube packaging.

## Worked path and limits

| Calculated quantity | Expression | Result | Assumptions |
| --- | --- | --- | --- |
| Half overlap on a long prediction | 500 × 0.5 | 250 ms | last completed interval 500 ms, new edge at the deadline |
| Positive rail screen | 4 × 6 + 1 × 8 + 4 × 0.025 + 4 + 14 + 30 + 0 + 2 | 82.1 mA | Design allocations, one loaded cable per output, no faults |
| Negative rail magnitude | 4 × 6 + 1 × 8 + 4 × 0.025 + 4 | 36.1 mA | Same loads, negative swing |
| Grounded output current | 12 / 1.485 | 8.081 mA | rail saturation and minimum output resistor |
| Hot positive margin | 96 − positive allocation | 13.9 mA | 80% of provisional 50 °C PTC hold, steady state only |
| Hot positive margin with one short | 96 − 82.100 − 12/1.485 | 5.819 mA | 50 °C provisional PTC limit, one saturated output |
| Hot negative margin with one short | 96 − 36.100 − 12/1.485 | 51.819 mA | 50 °C provisional PTC limit, one saturated output |

The allocations use 6 mA per quad including parked channels, 8 mA per VCA package, 25 µA per switch package per rail, 4 mA for signal, ladder and cable drive, 14 mA through the +5 V regulator and 1 mA per comparator package. These are design ceilings to test. Allocate 50 mA downstream including 29 mA controller, 11 mA for bus pulls, DAC and permission circuitry, 5 mA for tracks and lamp and 5 mA overhead. At 80% efficiency, 4.5 × 50/(11.3 × 0.8) = 24.9 mA plus 5.1 mA allowance. LDO dissipation at 4.2 V input ≈50 mW. Verify actual active and startup currents. The 0.39 A RMS recipe screen for the buck includes ripple at a higher 100 mA DC load.

At 12 V input the regulator power bound is 168 mW, about 19.3 °C rise at 115 °C/W. One saturated short adds up to 12/1.485 mA to either rail, bringing positive demand to 90.181 mA. A hot fuse with little margin may trip. Reject sustained heating, folded rails or failure to recover after removal. Multiple shorts and power sequencing remain open.

## Falsifying experiment

**Risk** · An early clock can double-trigger NEXT or skip a source.

After the first two clocks alternate 500 and 250 ms intervals with every track at half, then repeat with only FADE6 high.

**Proposed pass condition** · Require ten visits per source and 60 on-time logical requests. At half travel expect 60 distinct rises. For only FADE6 full, flag the ten unrepresentable coincident pairs and leave the physical output unqualified. Also flag FADE2 at 0.999 after 500 ms with two requests only 0.5 ms apart. Never count a delayed rise as on time.

## Board interfaces

Each mate includes a return. Unlisted third contacts are isolated. The rail bus distributes power inside each board. Shared amplifiers belong to their first requesting block, with all channel users named below.

| From | To | Signal | Domain | Mate |
| --- | --- | --- | --- | --- |
| rack | time | VCC | power | local |
| rack | time | GND | return | local |
| rack | sense | VCC | supply or return | link1 |
| rack | sense | VEE | supply or return | link1 |
| rack | sense | GND | supply or return | link2 |
| rack | sense | 5V | supply or return | link2 |
| sense | out | protected rails and return | power distribution | local |
| sense | route | protected rails and return | power distribution | local |
| sense | hand | protected rails and return | power distribution | local |
| sense | time | CLK | conditioned logic | link3 |
| sense | time | RST | conditioned logic | link3 |
| sense | route | IN1…6 | buffered analog | local |
| route | out | OUT | analog or event | local |
| time | sense | 3V2 | logic clamp supply | link4 |
| sense | hand | 3V2 | track supply | local |
| hand | time | SCAN | 0–3.2 V via 1 kΩ | link4 |
| time | hand | ADDR0 | logic | link5 |
| time | hand | ADDR1 | logic | link5 |
| time | hand | ADDR2 | logic | link6 |
| time | hand | L1 | step LED drive | link6 |
| time | hand | L2 | step LED drive | link7 |
| time | hand | L3 | step LED drive | link7 |
| time | hand | L4 | step LED drive | link8 |
| time | hand | L5 | step LED drive | link8 |
| time | hand | L6 | step LED drive | link9 |
| time | route | SDA | 3V2 open-drain I2C | link9 |
| time | route | SCL | 3V2 open-drain I2C | link10 |
| route | time | SDA | ACK and register readback on same contact | link9 |
| time | route | ARM | GPIO28 permission, low on reset | link10 |
| route | time | VALID | GPIO30 actual switch enable | link11 |
| route | time | VREFIOCheck | ADC monitor, 0–2.5 V | link11 |
| route | time | DACheck | ADC monitor, 0–2.5 V | link12 |
| route | time | DBCheck | ADC monitor, 0–2.5 V | link12 |
| sense | route | 3V2 | DAC supply | local |
| time | route | X1 | one-hot enable | link13 |
| time | route | X2 | one-hot enable | link13 |
| time | route | X3 | one-hot enable | link14 |
| time | route | X4 | one-hot enable | link14 |
| time | route | X5 | one-hot enable | link15 |
| time | route | X6 | one-hot enable | link15 |
| time | route | Y1 | one-hot enable | link16 |
| time | route | Y2 | one-hot enable | link16 |
| time | route | Y3 | one-hot enable | link17 |
| time | route | Y4 | one-hot enable | link17 |
| time | route | Y5 | one-hot enable | link18 |
| time | route | Y6 | one-hot enable | link18 |
| time | out | NEXT | 2 ms pulse | link19 |
| rack | sense | GND | local return | link1 |
| rack | sense | GND | local return | link3 |
| rack | sense | GND | local return | link4 |
| rack | sense | GND | local return | link5 |
| rack | sense | GND | local return | link6 |
| rack | sense | GND | local return | link7 |
| rack | sense | GND | local return | link8 |
| rack | sense | GND | local return | link9 |
| rack | sense | GND | local return | link10 |
| rack | sense | GND | local return | link11 |
| rack | sense | GND | local return | link12 |
| rack | sense | GND | local return | link13 |
| rack | sense | GND | local return | link14 |
| rack | sense | GND | local return | link15 |
| rack | sense | GND | local return | link16 |
| rack | sense | GND | local return | link17 |
| rack | sense | GND | local return | link18 |
| rack | sense | GND | local return | link19 |

## Package allocation

| Package | Used | Parked | Bypass IDs |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| brain.buck | 1 buck | — | brain.buck.VIN, brain.buck.bulk |
| brain.ldo | 1 ldo | — | brain.ldo.input, brain.ldo.output |
| brain.processor | 1 processor | — | brain.processor.IO5, brain.processor.IO15, brain.processor.IO24, brain.processor.IO29, brain.processor.IO41, brain.processor.IO50, brain.processor.IO60, brain.processor.IO76, brain.processor.DV10, brain.processor.DV32, brain.processor.DV51, brain.processor.ADC59, brain.processor.USB_OTP68, brain.processor.QSPI69, brain.processor.VIN64, brain.processor.DVnear, brain.processor.DVfar, brain.processor.VREG61 |
| pool.Front.cmp.1 | 1/2/3 sense/iCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 sense/iRST plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.1.VCC |
| pool.Front.amp.1 | 1/2/3 sense/iIN1 sense follower, local feedback · 7/6/5 sense/iIN2 sense follower, local feedback · 8/9/10 sense/iIN3 sense follower, local feedback · 14/13/12 sense/iIN4 sense follower, local feedback | — | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE |
| pool.Front.amp.2 | 1/2/3 sense/iIN5 sense follower, local feedback · 7/6/5 sense/iIN6 sense follower, local feedback · 8/9/10 out/oOUT plus audio, unity feedback before limit · 14/13/12 out/oNEXT plus audio, unity feedback before limit | — | pool.Front.amp.2.VCC, pool.Front.amp.2.VEE |
| read | 13 wiper 1 · 14 wiper 2 · 15 wiper 3 · 12 wiper 4 · 1 wiper 5 · 5 wiper 6 | 2 ground input · 4 ground input | readBy0 |
| window | 1/2/3 VALID / lo / VREFIO · 7/6/5 VALID / VREFIO / hi | — | windowBy0 |
| levels | 2 gain X · 9 gain Y | — | levelsBy0 |
| pair | 2/3/4 safeX/VCX/IX · 7/6/5 safeY/VCY/IY | 10/11/12 IIN, VC and IOUT grounded · 15/14/13 IIN, VC and IOUT grounded | pairBy0, pairBy1 |
| routemux1 | 3/1/2 isolated IN1 / X1 / X · 14/16/15 isolated IN2 / X2 / X · 11/9/10 isolated IN3 / X3 / X · 6/8/7 isolated IN4 / X4 / X | — | routemux1By0, routemux1By1 |
| routemux2 | 3/1/2 isolated IN5 / X5 / X · 14/16/15 isolated IN6 / X6 / X · 11/9/10 buffered X / VALID / safeX · 6/8/7 isolated IN1 / Y1 / Y | — | routemux2By0, routemux2By1 |
| routemux3 | 3/1/2 isolated IN2 / Y2 / Y · 14/16/15 isolated IN3 / Y3 / Y · 11/9/10 isolated IN4 / Y4 / Y · 6/8/7 isolated IN5 / Y5 / Y | — | routemux3By0, routemux3By1 |
| routemux4 | 3/1/2 isolated IN6 / Y6 / Y · 14/16/15 buffered Y / VALID / safeY | 11/9/10 S, D, SEL grounded · 6/8/7 S, D, SEL grounded | routemux4By0, routemux4By1 |
| routeC20573271 | 1/2/3 X follower → buffered X · 7/6/5 X bias plus and ratio minus → VCX (3V2 − 1.5 × DAC) · 8/9/10 Y follower → buffered Y · 14/13/12 Y bias plus and ratio minus → VCY (3V2 − 1.5 × DAC) | — | routeC20573271By0, routeC20573271By1 |
| routeC20573272 | 1/2/3 IX at minus, plus ground → negX · 7/6/5 IY at minus, plus ground → negY · 8/9/10 sum minus at minus, plus ground → OUT | 14/13/12 plus ground, local unity feedback, OUT isolated | routeC20573272By0, routeC20573272By1 |

## P110-Core · proposed population

Physical hold. Hardware tests NOT RUN. One instrument, either front.

| Board | Role | Value | Tolerance | Rating | Manufacturer | MPN | Package | Code | Route | Qty | Instances | Open fields |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rear | shrouded power | IDC2.54-01-05PZS | See limits, no nominal passive tolerance | 3 A family, key and exact drawing open | XUNPU | IDC2.54-01-05PZS | 2x5 shrouded header, 2.54 mm (THT) | C7501626 | unresolved | 1 | bus.bus | assembly, manufacturer evidence, key |
| Rear | series protection | SS14 | See limits, no nominal passive tolerance | 40 V VRRM, 1 A average subject to thermal conditions | Vishay | SS14-E3/61T | SMA (DO-214AC) | C47460 | unresolved | 2 | bus.VCCD, bus.VEED | assembly |
| Rear | PTC | 160mA 30V PTC | See limits, no nominal passive tolerance | 30 V, hold 120 mA at 50 C still air (mirror) | Littelfuse | 1206L016WR | 1206 | C151161 | unresolved | 2 | bus.VCCF, bus.VEEF | assembly, manufacturer evidence |
| Rear | bulk | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 2 | bus.VCCC, bus.VEEC | assembly |
| Rear | regulator filter | 100 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100RL | 0603 | C105588 | unresolved | 1 | logic.filter | assembly |
| Rear | logic | UA78L05ACDR | 4.75 to 5.25 V under rated conditions | 7 to 20 V in, 100 mA ceiling before thermal limits | Texas Instruments | UA78L05ACDR | SOIC-8 (D) | C87360 | unresolved | 1 | logic.ic | assembly |
| Rear | local bypass | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | logic.ic.input | assembly |
| Rear | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 4 | logic.ic.output, brain.buck.bulk, brain.ldo.input, brain.ldo.output | assembly |
| Front | threshold upper | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | threshold.top | assembly |
| Front | threshold lower | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | threshold.foot | assembly |
| Front | threshold filter | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | threshold.filter | assembly |
| Front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 8 | iCLK.panel, iRST.panel, iIN1.panel, iIN2.panel, iIN3.panel, iIN4.panel, iIN5.panel, iIN6.panel | assembly, manufacturer evidence, model |
| Front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.load, iRST.load | assembly |
| Front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.series, iRST.series | assembly |
| Front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 2 | iCLK.clamp, iRST.clamp | assembly, suffix |
| Front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 2 | iCLK.hyst, iRST.hyst | assembly |
| Front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 2 | iCLK.pull, iRST.pull | assembly |
| Rear | bus isolation | 10u 1.95A | 20% | 1.5 A RMS, 1.95 A saturation | Changjiang Microelectronics Tech | FNR4030S100MT | SMD,4x4mm | C167879 | unresolved | 1 | brain.filter | assembly, manufacturer evidence |
| Rear | enable upper | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | brain.en1 | assembly |
| Rear | enable lower | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | unresolved | 1 | brain.en2 | assembly |
| Rear | buck | TPS562208 | See limits, no nominal passive tolerance | VIN 4.5 to 17 V, TJ ≤125 C | Texas Instruments | TPS562208DDCR | SOT-6 | C91301 | unresolved | 1 | brain.buck | assembly |
| Rear | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | brain.buck.VIN | assembly |
| Rear | bootstrap | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | brain.bootcap | assembly |
| Rear | buck energy | 4.7u 2.9A | 20% | 2.0 A RMS, 2.9 A saturation | Changjiang Microelectronics Tech | FNR4030S4R7MT | SMD,4x4mm | C167874 | unresolved | 1 | brain.coil | assembly, manufacturer evidence |
| Rear | buck reservoir | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 3 | brain.out0, brain.out1, brain.out2 | assembly |
| Rear | buck upper | 48.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0748K7L | 0603 | C165749 | unresolved | 1 | brain.fb1 | assembly |
| Rear | buck lower | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | brain.fb2 | assembly |
| Rear | reverse feed isolation | SS14 | See limits, no nominal passive tolerance | 40 V VRRM, 1 A average subject to thermal conditions | Vishay | SS14-E3/61T | SMA (DO-214AC) | C47460 | unresolved | 1 | brain.isolate | assembly |
| Rear | ldo | AP7365-ADJ | 2% reference | VIN 2 to 6 V, 600 mA ceiling before thermal limits | Diodes Incorporated | AP7365-WG-7 | SOT-25 | C264087 | unresolved | 1 | brain.ldo | assembly |
| Rear | LDO upper | 3.01k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD073K01L | 0603 | C705772 | unresolved | 1 | brain.adj1 | assembly |
| Rear | LDO lower | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | brain.adj2 | assembly |
| Rear | ADC isolation | 10 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710RL | 0603 | C109318 | unresolved | 1 | brain.adc | assembly |
| Rear | ADC reservoir | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 2 | brain.adc0, brain.adc1 | assembly |
| Rear | processor | RP2354B | See limits, no nominal passive tolerance | IOVDD 3.63 V and DVDD 1.21 V absolute maxima, ADC 0 to ADC_AVDD | Raspberry Pi | RP2354B | QFN-80-EP(10x10) | C39843328 | unresolved | 1 | brain.processor | assembly, programming |
| Rear | local bypass | 100n 16V X7R | 10% | 16 V | YAGEO | CC0402KRX7R7BB104 | 0402 | C60474 | unresolved | 14 | brain.processor.IO5, brain.processor.IO15, brain.processor.IO24, brain.processor.IO29, brain.processor.IO41, brain.processor.IO50, brain.processor.IO60, brain.processor.IO76, brain.processor.DV10, brain.processor.DV32, brain.processor.DV51, brain.processor.ADC59, brain.processor.USB_OTP68, brain.processor.QSPI69 | assembly |
| Rear | local bypass | 4.7u 10V X5R | 20% | 10 V | Samsung Electro-Mechanics | CL05A475MP5NRNC | 0402 | C23733 | unresolved | 4 | brain.processor.VIN64, brain.processor.DVnear, brain.processor.DVfar, brain.processor.VREG61 | assembly |
| Rear | core converter | 3.3u 2.4A | 20% | 2.1 A RMS, 2.4 A saturation | Abracon | AOTA-B201610S3R3-101-T | 0806 | C42411119 | unresolved | 1 | brain.core | assembly |
| Rear | VREG isolation | 33 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-0733RL | 0402 | C138002 | unresolved | 1 | brain.vreg | assembly |
| Rear | reference crystal | 12MHz 10pF | 30 ppm initial plus 30 ppm stability | 10 pF load, ESR ≤50 ohm, 200 uW max drive | Abracon | ABM8-272-T3 | SMD3225-4P | C20625731 | unresolved | 1 | brain.clock | assembly |
| Rear | crystal drive | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | brain.drive | assembly |
| Rear | crystal load | 15p 50V C0G | 5% | 50 V | YAGEO | CC0402JRNPO9BN150 | 0402 | C106997 | unresolved | 2 | brain.XIN, brain.XTAL | assembly |
| Rear | reset pull-up | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | brain.pull | assembly |
| Rear | button series | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 2 | brain.RUNR, brain.BOOTR | assembly |
| Rear | RUN service | TS-1187A | See limits, no nominal passive tolerance | 12 V 50 mA mirror | XKB Connection | TS-1187A-B-A-B | SMD-4P,5.1x5.1mm | C318884 | unresolved | 1 | brain.RUN | assembly, manufacturer evidence |
| Rear | BOOT service | TS-1187A | See limits, no nominal passive tolerance | 12 V 50 mA mirror | XKB Connection | TS-1187A-B-A-B | SMD-4P,5.1x5.1mm | C318884 | unresolved | 1 | brain.BOOT | assembly, manufacturer evidence |
| Rear | programming header | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 1 | brain.swd | assembly, manufacturer evidence |
| Front | input load | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 6 | iIN1.load, iIN2.load, iIN3.load, iIN4.load, iIN5.load, iIN6.load | assembly |
| Front | input limit | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 6 | iIN1.series, iIN2.series, iIN3.series, iIN4.series, iIN5.series, iIN6.series | assembly |
| Front | low leakage clamp | BAV199 | See limits, no nominal passive tolerance | 85 V reverse, pin numbering open | Diodes Incorporated | BAV199-7-F | SOT23 | C155248 | unresolved | 6 | iIN1.clamp, iIN2.clamp, iIN3.clamp, iIN4.clamp, iIN5.clamp, iIN6.clamp | assembly, pinout |
| Front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 2 | oOUT.panel, oNEXT.panel | assembly, manufacturer evidence, model |
| Front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 2 | oOUT.limit, oNEXT.limit | assembly |
| Rear | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 19 | link1.plug, link2.plug, link3.plug, link4.plug, link5.plug, link6.plug, link7.plug, link8.plug, link9.plug, link10.plug, link11.plug, link12.plug, link13.plug, link14.plug, link15.plug, link16.plug, link17.plug, link18.plug, link19.plug | assembly, manufacturer evidence |
| Front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 19 | link1.socket, link2.socket, link3.socket, link4.socket, link5.socket, link6.socket, link7.socket, link8.socket, link9.socket, link10.socket, link11.socket, link12.socket, link13.socket, link14.socket, link15.socket, link16.socket, link17.socket, link18.socket, link19.socket | assembly, manufacturer evidence |
| Front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pool.Front.cmp.1 | assembly |
| Front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 5 | pool.Front.cmp.1.VCC, pool.Front.amp.1.VCC, pool.Front.amp.1.VEE, pool.Front.amp.2.VCC, pool.Front.amp.2.VEE | assembly |
| Front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 2 | pool.Front.amp.1, pool.Front.amp.2 | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iCLKTop | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iCLKLow | assembly |
| Front | logic scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | iCLKFoot | assembly |
| Front | GPIO clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iCLKClamp | assembly, suffix |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iRSTTop | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iRSTLow | assembly |
| Front | logic scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | iRSTFoot | assembly |
| Front | GPIO clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iRSTClamp | assembly, suffix |
| Front | address reset | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | addr0 | assembly |
| Front | address reset | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | addr1 | assembly |
| Front | address reset | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | addr2 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | readBy0 | assembly |
| Front | read · hand | 8:1 CMOS scanner | on resistance depends on signal | 2–10 V, signals within rails | Nexperia | 74HC4051PW,118 | TSSOP-16 | C5645 | unresolved | 1 | read | assembly, suffix, application |
| Front | acquisition damping | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | readR | assembly |
| Rear | acquisition reservoir | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | readC | assembly |
| Front | startup dark | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | lampDown1 | assembly |
| Front | startup dark | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | lampDown2 | assembly |
| Front | startup dark | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | lampDown3 | assembly |
| Front | startup dark | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | lampDown4 | assembly |
| Front | startup dark | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | lampDown5 | assembly |
| Front | startup dark | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | lampDown6 | assembly |
| Front | bus pull-up | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | SDABias | assembly |
| Front | bus pull-up | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | SCLBias | assembly |
| Front | veto current limit | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | armLimit | assembly |
| Front | default isolate | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | armLow | assembly |
| Front | reference threshold | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | loHead | assembly |
| Front | reference threshold | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | unresolved | 1 | loFoot | assembly |
| Front | reference threshold | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | hiHead | assembly |
| Front | reference threshold | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | hiFoot | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | windowBy0 | assembly |
| Front | window · route | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | window | assembly |
| Front | ADC isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | VREFIOProbe | assembly |
| Rear | ADC reservoir | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | VREFIOSample | assembly |
| Front | ADC isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | DAProbe | assembly |
| Rear | ADC reservoir | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | DASample | assembly |
| Front | ADC isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | DBProbe | assembly |
| Rear | ADC reservoir | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | DBSample | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | levelsBy0 | assembly |
| Front | levels · route | dual 16 bit DAC | See limits at operating supply and temperature | 2.7–5.5 V | Texas Instruments | DAC80502DRXR | WSON-10 (DRX) | C1880990 | unresolved | 1 | levels | assembly, application |
| Front | DAC supply storage | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | dacBulk | assembly |
| Front | reference filter | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | dacRef | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sFADE1 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sFADE1LED | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sFADE2 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sFADE2LED | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sFADE3 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sFADE3LED | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sFADE4 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sFADE4LED | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sFADE5 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sFADE5LED | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sFADE6 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sFADE6LED | assembly |
| Front | boot inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | X1Low | assembly |
| Front | overlap protection | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | isolateX1 | assembly |
| Front | boot inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | X2Low | assembly |
| Front | overlap protection | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | isolateX2 | assembly |
| Front | boot inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | X3Low | assembly |
| Front | overlap protection | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | isolateX3 | assembly |
| Front | boot inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | X4Low | assembly |
| Front | overlap protection | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | isolateX4 | assembly |
| Front | boot inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | X5Low | assembly |
| Front | overlap protection | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | isolateX5 | assembly |
| Front | boot inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | X6Low | assembly |
| Front | overlap protection | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | isolateX6 | assembly |
| Front | bank release | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | XIdle | assembly |
| Front | isolation discharge | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | safeXLow | assembly |
| Front | gain law Top | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | XTop0 | assembly |
| Front | gain law Top | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | XTop1 | assembly |
| Front | gain law Top | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | XTop2 | assembly |
| Front | gain law Foot | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | XFoot0 | assembly |
| Front | gain law Foot | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | XFoot1 | assembly |
| Front | gain law Feed | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | XFeed0 | assembly |
| Front | gain law Feed | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | XFeed1 | assembly |
| Front | gain law Loop | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | XLoop0 | assembly |
| Front | gain law Loop | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | XLoop1 | assembly |
| Front | gain law Loop | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | XLoop2 | assembly |
| Front | boot inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | Y1Low | assembly |
| Front | overlap protection | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | isolateY1 | assembly |
| Front | boot inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | Y2Low | assembly |
| Front | overlap protection | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | isolateY2 | assembly |
| Front | boot inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | Y3Low | assembly |
| Front | overlap protection | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | isolateY3 | assembly |
| Front | boot inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | Y4Low | assembly |
| Front | overlap protection | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | isolateY4 | assembly |
| Front | boot inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | Y5Low | assembly |
| Front | overlap protection | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | isolateY5 | assembly |
| Front | boot inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | Y6Low | assembly |
| Front | overlap protection | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | isolateY6 | assembly |
| Front | bank release | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | YIdle | assembly |
| Front | isolation discharge | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | safeYLow | assembly |
| Front | gain law Top | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | YTop0 | assembly |
| Front | gain law Top | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | YTop1 | assembly |
| Front | gain law Top | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | YTop2 | assembly |
| Front | gain law Foot | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | YFoot0 | assembly |
| Front | gain law Foot | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | YFoot1 | assembly |
| Front | gain law Feed | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | YFeed0 | assembly |
| Front | gain law Feed | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | YFeed1 | assembly |
| Front | gain law Loop | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | YLoop0 | assembly |
| Front | gain law Loop | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | YLoop1 | assembly |
| Front | gain law Loop | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | YLoop2 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pairBy0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pairBy1 | assembly |
| Front | pair · route | quad exponential VCA | gain and tracking per operating point | ±4 to ±18 V, 1 mA peak input | Sound Semiconductor | SSI2164S-TU | 16-lead SOP, 150 mil | Ecomp_Chip_SSI_2164_Red | unresolved | 1 | pair | assembly, order_code, application |
| Front | cell input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | pair1In | assembly |
| Front | cell compensation | 499 Ω | 1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | pair1Z | assembly, application |
| Front | cell compensation | 560 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | pair1C | assembly, application |
| Front | cell input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | pair2In | assembly |
| Front | cell compensation | 499 Ω | 1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | pair2Z | assembly, application |
| Front | cell compensation | 560 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | pair2C | assembly, application |
| Front | transimpedance | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | negXR | assembly |
| Front | transimpedance | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | negXC | assembly |
| Front | transimpedance | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | negYR | assembly |
| Front | transimpedance | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | negYC | assembly |
| Front | sum weight | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | sumX | assembly |
| Front | sum weight | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | sumY | assembly |
| Front | transimpedance | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | OUTR | assembly |
| Front | transimpedance | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | OUTC | assembly |
| Front | boot inhibit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | nextIdle | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux1By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux1By1 | assembly |
| Front | routemux1 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux1 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux2By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux2By1 | assembly |
| Front | routemux2 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux2 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux3By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux3By1 | assembly |
| Front | routemux3 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux3 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux4By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux4By1 | assembly |
| Front | routemux4 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux4 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573271By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573271By1 | assembly |
| Front | routeC20573271 · route | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | routeC20573271 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573272By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573272By1 | assembly |
| Front | routeC20573272 · route | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | routeC20573272 | assembly |

Proposed fitted total 290

- Separate finish · 8 × black jack nut and silver washer
- Separate finish · 2 × red jack nut and silver washer
- Separate mechanical · 1 × Grounded black aluminium 3U front, 1.5 mm
- Separate mechanical · 4 × 12 mm insulating stack standoff
- Separate mechanical · 8 × Stack fixing screw
- Separate mechanical · 2 × Rack screw and washer
- Separate lead · 1 × Keyed rack ribbon
- Separate lead · 1 × Removable 3V2 SWD lead
