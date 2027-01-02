# P212-Core · Barber Steps

Can the next pulse restore a low notch without announcing the top of the sweep? Feed bright noise to IN, CLK at 150 BPM. Set RATE at 2, PEAK halfway. Advance STEP on OUT. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs.

Two staggered all-pass banks move in log frequency. On each quarter pulse advance by STEP times RATE. A bank leaving the top fades to zero before reseeding low. Wet combines the two phase paths and an aligned reference for cancellation.

**Proposal only · physical hold · hardware and listening NOT RUN.** [Design and bench limits](engineering.md#p212) · [Research](traces.md) · [Grouped BOM](P212-Core-bom.md) · [Instance CSV](P212-Core.csv)

## Signal and control paths

```text
INbus → pad → ADC → dry alignment ────────────────────┐
                       ↳ send → phase-effects → wet guard → MIX → OUT DAC → drivers
Detector / event → CLKQ
GP40 onward → RATE, STEP, PEAK, MIX → smoothed commands
No separate control output
Engine → Two staggered all-pass banks move in log frequency. On each quarter pulse advance by STEP times RATE. A bank leaving the top fades to zero before reseeding low. Wet combines the two phase paths and an aligned reference for cancellation.
```

```mermaid
flowchart LR
  rack["engine · rack"]
  hands["front · hands"]
  send["front · send"]
  clock["engine · clock"]
  local["engine · local"]
  path["engine · path"]
  rack -->|"VCC · supply"| hands
  rack -->|"VEE · supply"| hands
  rack -->|"GND · supply"| hands
  rack -->|"+REF · supply"| hands
  rack -->|"-REF · supply"| hands
  rack -->|"GND · supply"| hands
  hands -->|"VCC VEE GND · power"| send
  rack -->|"VCC VEE GND ±REF · power"| path
  rack -->|"VCC GND · power"| clock
  clock -->|"3V2 RESET MCLK BCLK LRCK DAC · power and 3V2 I²S"| path
  path -->|"ADC and scan bank · I²S and 0…3 V"| clock
  clock -->|"3V2 · digital supply"| hands
  clock -->|"GND · digital supply"| hands
  rack -->|"VCC GND · supply"| local
  local -->|"VA GND · 5 V analog power"| path
  hands -->|"INbus · buffered analog"| path
  hands -->|"RATE · buffered analog"| path
  hands -->|"STEP · buffered analog"| path
  hands -->|"PEAK · buffered analog"| path
  hands -->|"MIX · buffered analog"| path
  hands -->|"CLKQ · 3V2 contact or event"| clock
  path -->|"OUT · audio or recovered CV"| send
```

| Block | Purpose | Construction | Count |
| --- | --- | --- | --- |
| rack | Limit rack faults and isolate bias | Keyed bus, PTCs, series diodes and REF5050 with inverse | 21 |
| hands | Sense patch and travel | Tip protection, followers, lamp servos and maintained contacts | 33 |
| send | Separate cable loads | Local unity feedback and 1.5 kΩ per tip | 6 |
| clock | Service synchronous audio and control | RP2354B with integral flash, crystal, converters, RUN, BOOT and SWD | 55 |
| local | Keep converter clocks off the reference | TPS562208 synchronous buck | 14 |
| path | Convert the live signal and scan controls | PCM3060 stereo slave, attenuating inputs, AC recovery and independent control dividers | 46 |

| Mate | Plug | Socket | Contact sequence |
| --- | --- | --- | --- |
| mate0 | mate0.plug | mate0.socket | VCC / VEE / GND |
| mate3 | mate3.plug | mate3.socket | +REF / -REF / GND |
| mate11 | mate11.plug | mate11.socket | 3V2 / GND / NC |
| mate15 | mate15.plug | mate15.socket | INbus / RATE / STEP |
| mate18 | mate18.plug | mate18.socket | PEAK / MIX / NC |
| mate20 | mate20.plug | mate20.socket | CLKQ / NC / NC |
| mate21 | mate21.plug | mate21.socket | OUT / NC / NC |

## Playing surface

Switch order is isolated throw then ground. All faders rise electrically upwards.

| id | label | instance | role | function | range | normal | load | Lamp or throws |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iIN | IN | tipIN | input | Live programme | ±3 V peak | 0 V | 1 MΩ, 4.7 kΩ series | — |
| iCLK | CLK | tipCLK | input | Advance one notch | 0…5 V, ≥1 ms | 0 V | 100 kΩ to ground plus 100 kΩ sense | — |
| kRATE | RATE | partkRATE | continuous | Step multiplier | 1…3 integer | Clockwise increases | 100 kΩ buffered, no click | — |
| sSTEP | STEP | partsSTEP | unipolar fader | Set increment | 1/32…1/8 lap | Up increases | 10 kΩ buffered | Red follows travel, B+ E− L free |
| kPEAK | PEAK | partkPEAK | continuous | Set cancellation | 0…1 | Clockwise increases | 100 kΩ buffered, no click | — |
| kMIX | MIX | partkMIX | continuous | Fade dry to wet | 0…1 wet | Clockwise increases | 100 kΩ buffered, no click | — |
| oOUT | OUT | partoOUT | output | Insert after MIX | ±3 V peak | Zero idle, TN isolated | 1.5 kΩ series to ≥100 kΩ, ≤1 nF | — |

| State | Response |
| --- | --- |
| Timing | 8 kHz two-sample qualification and release. Require 1 ms both levels. 1 kHz control scan, 5 ms slew unless overridden. |
| Startup | Clear history. Hold reset under clocks 50 ms, wait 100 ms, ramp from zero. Require low before events. |
| Reset | Purge pending actions and all addresses, fade output back from zero when stable. |
| Simultaneous | Fault then reset, committed contacts, accepted clock, gate then capture. Read before write. Latest queued retap wins. |
| Clipping | Bound input and recovery to ±1. Reject persistent limiting. Saturate writes before storage, never wrap. |
| Inactive | Without excitation, finish existing tails. Park unused converters and idle audio at zero. Status taps follow their own state. |
| Failure | Loss of sync, overflow or invalid index inhibits writes and zeros DAC and control codes. |
| Recovery | Reset and requalify on stable rails. Downstream mute required during loss of power. |
| Impedance | Sources ≤100 Ω. Loads ≥100 kΩ and ≤1 nF. No passive bypass. Digital dry shares ADC and DAC. |
| Depth with cable | 10 mm front shoulder + 12 mm separation + 21.3 mm rear + 15 mm bend = 58.3 mm allowance. Verify cable sweep. |
| Processing | 120 MHz RP2354B, 46875 frames/s, stereo 24-bit I²S, 16-frame DMA. Target-voltage SWD only. No firmware. |

## Calculated screens

| Quantity | Expression | Result | Limits |
| --- | --- | --- | --- |
| Audio rail | .768 × (1 + 55.7/10) | 5.04576 V | TPS562208 SLVSD91D §§5.5, 7.2.2. Calculated 4.866…5.229 V corners. Require ≤5.30 V including ripple. |
| VA nominal | 5 × 10 + 1 × .1 | 50.1 µF | Entire direct rail including pin bypass. Verify 20…68 µF effective under bias and temperature. |
| VA lower screen | 50 × .90 × .85 × .60 | 22.95 µF | Exclude bypass credit. Require ≥60% combined retention after initial tolerance and temperature. |
| VA upper screen | (50 + .1 × 1) × 1.10 × 1.15 | 63.3765 µF | No loss assumed. Recheck effective LC, load steps and start-up before accepting the reduced reservoirs. |
| VA charging current | 63.37650 µF × 6 V/ms | 0.38026 A | Conditional ramp ceiling. Allow another 0.65 A for all indirect loads including bias charging. |
| Buck ripple | (12/4)/(3.3 × .45) | 2.0202 A pp | Upper envelope over the ramp. Require effective L ≥3.3 µH and switching ≥450 kHz in this model. |
| Start peak | charging + .65 + ripple/2 | 2.04036 A | Screen at 2.10 A peak against 2.32 A derated. Check actual waveform and hot saturation. |
| Start RMS | sqrt((charging + .65)² + ripple²/12) | 1.18386 A | Triangular envelope. Screen at 1.20 A RMS against 1.60 A derated. Inrush excluded from continuous rail budget. |
| Converter traversal | 1000 × (17.4 + 20 + 32)/46875 | 1.48053 ms | ADC + DAC + two DMA windows, Excludes analog phase. |
| DAC nominal | 2 × 2.2 × 15/22 | 3 V peak | Negative signed code for positive output. Use 15/22 of FS per normalized unit, before cable. |
| External ADC reserve | 8 − 4 | 4 pins | GPIO40 onward in order RATE, STEP, PEAK, MIX. Signed CV biased by +REF. Others halved. |
| Direct settle | 5.05 kΩ × 10.5 nF × ln(8192) | 477.80368 µs | 12-bit half-code RC estimate, ignore input leakage and ADC kick. Continuous dedicated pools. |
| Digital inputs | Event and switch count | 1 pins | GP6 CLKQ |
| History allocation | 1000 × 2 | 2000 bytes | Signed 16-bit stores including retap guards. |
| Free SRAM | 520 × 1024 − 160 × 1024 − 2000 | 366640 bytes | Reserve hot code, queues, tables, DMA and stacks even during overlap. |
| Frame scheduling reserve | 120000000 / 46875 − 480 − 1620 | 460 cycles | Worst active target 1620 with both readers or transitions, plus 480 service and scan. Measure contention. |
| Reference load | 1.30 + .63 + .40 bias + .063 per pot + 1.3 per signed | 2.519 mA | Including threshold and divider allowance. |
| Converted input | (38 × 5.30 + 58 × 4.75)/(.8 × 11.3) | 52.75442 mA | Both converters at estimated ceilings. |
| Positive rail | 6 + 2.519 + 2.31 + 1.2 + 52.7544 + 7 | 71.78342 mA | Unloaded dual packages, REF load, lamp, reference IQ, converters and dynamic allowance. |
| Negative rail | 6 + 8 + signed load | 14.0 mA | Dual devices plus drive and negative bias. |
| Hot margin | 0.80 × 120 − larger rail | 24.21658 mA | 50 °C allocation. Reject over budget or hot foldback. Excludes faults and startup. |

## Proposed rejection test

A reseeded all-pass can expose stored state.

Can the next pulse restore a low notch without announcing the top of the sweep? Feed bright noise to IN, CLK at 150 BPM. Set RATE at 2, PEAK halfway. Advance STEP on OUT. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs.

Compare energy at a phase wrap with neighbouring steps. Reject a reset impulse or an exposed low bank before the previous one fades.

## Physical ledger

175 proposed instances for this version alone. All assembly routes open. See the instance CSV for terminal wiring and evidence.

| Package | Assigned | Parked | Bypass |
| --- | --- | --- | --- |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| standard | 1 Five volt reference | — | standarddec0 |
| racklow1 | 1/2/3 -REF from + GND and − zero | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | racklow1VCC, racklow1VEE |
| supply | 1 Regulate VA | — | supplydec0 |
| pair | 25 INbus · 20 OUT | 26 AC ground · 18 Zero word, open | pairdec0, pairdec1 |
| sendlow1 | 1/2/3 OUTdrive from + OUT and − OUTdrive unity feedback | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | sendlow1VCC, sendlow1VEE |
| pathlow1 | 1/2/3 OUT from + GND and − OUT virtual ground | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | pathlow1VCC, pathlow1VEE |
| handsslow1 | 1/2/3 INbus from + INsense and − INbus unity feedback · 7/6/5 RATE from + RATE wiper and − RATE unity feedback · 8/9/10 lampB from + STEP wiper and − lampE · 14/13/12 STEP from + STEP wiper and − STEP unity feedback | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 PEAK from + PEAK wiper and − PEAK unity feedback · 7/6/5 MIX from + MIX wiper and − MIX unity feedback | 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow2VCC, handsslow2VEE |
| handscmp1 | 1/2/3 CLKQ open collector from + CLKplus and − TRIP | 7/6/5 plus ground, minus +REF, output isolated | handscmp1VCC |

| MPN | Open field | Consequence | Resolution |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| BAT54S,215 | suffix | Packing variant only in listing | Check 12NC against manufacturer |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| FNR4030S100MT | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for FNR4030S100MT |
| FNR4030S4R7MT | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for FNR4030S4R7MT |
| HX PZ2.54-1x3P TP-YQ | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B |
| HYCW-PJ301CM-146B | model | Drawing lacks listing cross-reference | Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | key | Shifted or reversed cable | Confirm pin 1 and shroud with keyed cable |
| IDC2.54-01-05PZS | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| OPA4191IPWR | loop stability | 2.5 MHz typical bandwidth changes loop phase | Measure settling and peaking at maximum pole frequency and cable capacitance |
| PCM3060PWR | application | Transfer at design extremes uncertain | Measure filter rejection, converter loading and rail current at 256 fs and 46.875 kHz. |
| PCM3060PWR | current supplier evidence | DigiKey refresh returned HTTP 403. Earlier mapping is historical only. | Recheck exact model and packing against 296-38201-2-ND before relying on it |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
| RP2354B | programming | Unprogrammed control | Verify SWD access, reset and image readback |
| TS-1187A-B-A-B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for TS-1187A-B-A-B |

## Excluded from fitted quantities

| Kind | Obligation | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 3 |
| finish | Black jack nuts | 2 |
| finish | Red jack nuts | 1 |
| finish | Silver 6 × 9 × 0.5 mm washers | 3 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
| lead | Removable target-compatible SWD lead | 1 |
| mechanical | External powered 3U enclosure with free bus position | 1 |
| lead | Removable mono patch leads, fully patched | 3 |
| mechanical | Front and engine substrates, fit on hold | 2 |

## Curation comparison

P043 chooses simultaneous stage taps. P215 holds polarity. This wraps a moving cancellation with a hidden replacement.
