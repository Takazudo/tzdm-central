# P230-Core · Return Ticket

Can I let an external effect answer in the next bar while returning to fresh dry sound? Feed IN, patch SEND through an external processor at unity to RET, clock TAKE at 150 BPM. DELAY zero, FADE 80 ms. Compare OUT through two bars. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs.

Feed SEND from IN only at .25 before MIX. Capture qualified RET during four quarter intervals with OUT dry. In the next bar fade the insert toward a held return at .25 and back to live dry. Inhibit capture throughout release. Silence at capture end, a bad clock or overload cancels release.

**Proposal only · physical hold · hardware and listening NOT RUN.** [Design and bench limits](engineering.md#p230) · [Research](traces.md) · [Grouped BOM](P230-Core-bom.md) · [Instance CSV](P230-Core.csv)

## Signal and control paths

```text
INbus → ADC L → dry ──────────→ timed insert MIX → OUT DAC R → driver
              ↳ ×.25 → SEND DAC L → driver
RETbus → ADC R → capture guard → 4 beats → release ×limit ↗
Detector / event → TAKEQ
GP40 onward → DELAY, FADE, MIX → smoothed commands
No separate control output
Engine → Feed SEND from IN only at .25 before MIX. Capture qualified RET during four quarter intervals with OUT dry. In the next bar fade the insert toward a held return at .25 and back to live dry. Inhibit capture throughout release. Silence at capture end, a bad clock or overload cancels release.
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
  hands -->|"RETbus · buffered analog"| path
  hands -->|"DELAY · buffered analog"| path
  hands -->|"FADE · buffered analog"| path
  hands -->|"MIX · buffered analog"| path
  hands -->|"TAKEQ · 3V2 contact or event"| clock
  path -->|"SEND · audio or recovered CV"| send
  path -->|"OUT · audio or recovered CV"| send
```

| Block | Purpose | Construction | Count |
| --- | --- | --- | --- |
| rack | Limit rack faults and isolate bias | Keyed bus, PTCs, series diodes and REF5050 with inverse | 21 |
| hands | Sense patch and travel | Tip protection, followers, lamp servos and maintained contacts | 36 |
| send | Separate cable loads | Local unity feedback and 1.5 kΩ per tip | 8 |
| clock | Service synchronous audio and control | RP2354B with integral flash, crystal, converters, RUN, BOOT and SWD | 55 |
| local | Keep converter clocks off the reference | TPS562208 synchronous buck | 14 |
| path | Convert the live signal and scan controls | PCM3060 stereo slave, attenuating inputs, AC recovery and independent control dividers | 53 |

| Mate | Plug | Socket | Contact sequence |
| --- | --- | --- | --- |
| mate0 | mate0.plug | mate0.socket | VCC / VEE / GND |
| mate3 | mate3.plug | mate3.socket | +REF / -REF / GND |
| mate11 | mate11.plug | mate11.socket | 3V2 / GND / NC |
| mate15 | mate15.plug | mate15.socket | INbus / RETbus / DELAY |
| mate18 | mate18.plug | mate18.socket | FADE / MIX / NC |
| mate20 | mate20.plug | mate20.socket | TAKEQ / NC / NC |
| mate21 | mate21.plug | mate21.socket | SEND / OUT / NC |

## Playing surface

Switch order is isolated throw then ground. All faders rise electrically upwards.

| id | label | instance | role | function | range | normal | load | Lamp or throws |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iIN | IN | tipIN | input | Live programme | ±3 V peak | 0 V | 1 MΩ, 4.7 kΩ series | — |
| iRET | RET | tipRET | input | External answer | ±3 V peak | 0 V | 1 MΩ, 4.7 kΩ series | — |
| iTAKE | TAKE | tipTAKE | input | Quarter clock | 0…5 V, ≥1 ms | 0 V | 100 kΩ to ground plus 100 kΩ sense | — |
| kDELAY | DELAY | partkDELAY | continuous | Release offset | 0…125 ms | Clockwise increases | 100 kΩ buffered, no click | — |
| sFADE | FADE | partsFADE | unipolar fader | Handover | 5…200 ms | Up increases | 10 kΩ buffered | Red follows travel, B+ E− L free |
| kMIX | MIX | partkMIX | continuous | Dry to timed insert | 0…1 wet | Clockwise increases | 100 kΩ buffered, no click | — |
| oSEND | SEND | partoSEND | output | Quarter gain from IN | ±3 V peak | Zero idle, TN isolated | 1.5 kΩ series to ≥100 kΩ, ≤1 nF | — |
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
| External ADC reserve | 8 − 3 | 5 pins | GPIO40 onward in order DELAY, FADE, MIX. Signed CV biased by +REF. Others halved. |
| Direct settle | 5.05 kΩ × 10.5 nF × ln(8192) | 477.80368 µs | 12-bit half-code RC estimate, ignore input leakage and ADC kick. Continuous dedicated pools. |
| Digital inputs | Event and switch count | 1 pins | GP6 TAKEQ |
| History allocation | 145000 × 2 | 290000 bytes | Signed 16-bit stores including retap guards. |
| Free SRAM | 520 × 1024 − 160 × 1024 − 290000 | 78640 bytes | Reserve hot code, queues, tables, DMA and stacks even during overlap. |
| Frame scheduling reserve | 120000000 / 46875 − 480 − 1480 | 600 cycles | Worst active target 1480 with both readers or transitions, plus 480 service and scan. Measure contention. |
| Reference load | 1.30 + .63 + .40 bias + .063 per pot + 1.3 per signed | 2.456 mA | Including threshold and divider allowance. |
| Converted input | (38 × 5.30 + 58 × 4.75)/(.8 × 11.3) | 52.75442 mA | Both converters at estimated ceilings. |
| Positive rail | 6 + 2.456 + 2.31 + 1.2 + 52.7544 + 7 | 71.72042 mA | Unloaded dual packages, REF load, lamp, reference IQ, converters and dynamic allowance. |
| Negative rail | 6 + 8 + signed load | 14.0 mA | Dual devices plus drive and negative bias. |
| Hot margin | 0.80 × 120 − larger rail | 24.27958 mA | 50 °C allocation. Reject over budget or hot foldback. Excludes faults and startup. |

## Proposed rejection test

An external positive loop can accumulate across bars.

Can I let an external effect answer in the next bar while returning to fresh dry sound? Feed IN, patch SEND through an external processor at unity to RET, clock TAKE at 150 BPM. DELAY zero, FADE 80 ms. Compare OUT through two bars. Begin at MIX .5, other unset dials halfway, first switch state and open optional inputs.

Reject recapture during release, a send dependent on RET, a stale playback after disconnected capture or a release outside the next bar.

## Physical ledger

187 proposed instances for this version alone. All assembly routes open. See the instance CSV for terminal wiring and evidence.

| Package | Assigned | Parked | Bypass |
| --- | --- | --- | --- |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| standard | 1 Five volt reference | — | standarddec0 |
| racklow1 | 1/2/3 -REF from + GND and − zero | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | racklow1VCC, racklow1VEE |
| supply | 1 Regulate VA | — | supplydec0 |
| pair | 25 INbus · 26 RETbus · 20 SEND · 18 OUT | — | pairdec0, pairdec1 |
| sendlow1 | 1/2/3 SENDdrive from + SEND and − SENDdrive unity feedback · 7/6/5 OUTdrive from + OUT and − OUTdrive unity feedback | 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | sendlow1VCC, sendlow1VEE |
| pathlow1 | 1/2/3 SEND from + GND and − SEND virtual ground · 7/6/5 OUT from + GND and − OUT virtual ground | 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | pathlow1VCC, pathlow1VEE |
| handsslow1 | 1/2/3 INbus from + INsense and − INbus unity feedback · 7/6/5 RETbus from + RETsense and − RETbus unity feedback · 8/9/10 DELAY from + DELAY wiper and − DELAY unity feedback · 14/13/12 lampB from + FADE wiper and − lampE | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 FADE from + FADE wiper and − FADE unity feedback · 7/6/5 MIX from + MIX wiper and − MIX unity feedback | 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow2VCC, handsslow2VEE |
| handscmp1 | 1/2/3 TAKEQ open collector from + TAKEplus and − TRIP | 7/6/5 plus ground, minus +REF, output isolated | handscmp1VCC |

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
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 |
| finish | Black jack nuts | 3 |
| finish | Red jack nuts | 2 |
| finish | Silver 6 × 9 × 0.5 mm washers | 5 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
| lead | Removable target-compatible SWD lead | 1 |
| mechanical | External powered 3U enclosure with free bus position | 1 |
| lead | Removable mono patch leads, fully patched | 5 |
| mechanical | Front and engine substrates, fit on hold | 2 |

## Curation comparison

P095 stores ambience. P226 edits a loop. This alternates capture and release of an external return with no internal return-to-send path.
