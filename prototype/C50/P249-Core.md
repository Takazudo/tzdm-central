# P249-Core · Texture Gates

Can one transient interrupt a bright sustained gate without threshold chatter? Alternate 500 Hz and 6 kHz bursts at IN. Set RATE one, EDGE 0.45 and HYST 0.05. Patch the three gates to separate envelopes. Move EDGE over a bright attack.

Prefer for exclusive routing because flux wins exact ties.

**Proposal only · physical hold · hardware and listening NOT RUN.** [Design and bench limits](engineering.md#p249) · [Research](traces.md) · [Grouped BOM](P249-Core-bom.md) · [Instance CSV](P249-Core.csv)

## Signal and control paths

```text
AC IN → 20k/10k and RF shunt → 10µ coupling → VIN → GP3
DC RATE, EDGE, HYST → buffered 1:2 dividers → GP40 upward
Events and contacts SYNCQ → GP6 upward → state latch
GP4 → VOUT+ → 10µ → −22k/10k → parked
PWM → two buffered 47µs poles → ×2 → unused
GPIO → ×2 → AIR, BODY, HIT
Active outputs → individual unity drivers → 1.5k → tips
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
  hands -->|"INbuf · buffered analog"| path
  hands -->|"RATE · buffered analog"| path
  hands -->|"EDGE · buffered analog"| path
  hands -->|"HYST · buffered analog"| path
  hands -->|"SYNCQ · 3V2 contact or event"| clock
  path -->|"AIR · conditioned output"| send
  path -->|"BODY · conditioned output"| send
  path -->|"HIT · conditioned output"| send
  clock -->|"GP16 AIR · 3V2 GPIO"| path
  clock -->|"GP17 BODY · 3V2 GPIO"| path
  clock -->|"GP18 HIT · 3V2 GPIO"| path
```

| Block | Purpose | Construction | Count |
| --- | --- | --- | --- |
| rack | Limit rack faults and isolate bias | Keyed bus, PTCs, series diodes and REF5050 with inverse | 21 |
| hands | Sense patch and travel | Tip protection, followers, lamp servos and maintained contacts | 32 |
| send | Separate cable loads | Local unity feedback and 1.5 kΩ per tip | 10 |
| clock | Service synchronous audio and control | RP2354B with integral flash, crystal, converters, RUN, BOOT and SWD | 55 |
| local | Keep converter clocks off the reference | TPS562208 synchronous buck | 14 |
| path | Condition controls and convert active signals | PCM3060PWR plus direct ADC and dedicated output stages | 47 |

| Mate | Plug | Socket | Contact sequence |
| --- | --- | --- | --- |
| mate0 | mate0.plug | mate0.socket | VCC / VEE / GND |
| mate3 | mate3.plug | mate3.socket | +REF / -REF / GND |
| mate11 | mate11.plug | mate11.socket | 3V2 / GND / NC |
| mate15 | mate15.plug | mate15.socket | INbuf / RATE / EDGE |
| mate18 | mate18.plug | mate18.socket | HYST / NC / NC |
| mate19 | mate19.plug | mate19.socket | SYNCQ / NC / NC |
| mate20 | mate20.plug | mate20.socket | AIR / BODY / HIT |

## Playing surface

Switch order is isolated throw then ground. All faders rise electrically upwards.

| id | label | instance | role | function | range | normal | load | Lamp or throws |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iIN | IN | tipIN | input | Analysis audio | AC ±3 V peak | 0 V | 1 MΩ, 4.7 kΩ series | — |
| iSYNC | SYNC | tipSYNC | input | Sample latest decision | 0…5 V, ≥1 ms | 0 V | 100 kΩ to ground plus 100 kΩ sense | — |
| kRATE | RATE | partkRATE | continuous | Set free interval | 1…16 hops | Clockwise increases | 100 kΩ buffered, no click | — |
| sEDGE | EDGE | partsEDGE | unipolar fader | Set flux threshold | 0.1…0.9 | Up increases | 10 kΩ buffered | Red follows travel, B+ E− L free |
| kHYST | HYST | partkHYST | continuous | Set switching margin | 0…0.09 | Clockwise increases | 100 kΩ buffered, no click | — |
| oAIR | AIR | partoAIR | output | Bright window | 0 or 6.4 V gate | TN open, all gates low on silence after any stretch | 1.5 kΩ series to ≥100 kΩ, ≤1 nF | — |
| oBODY | BODY | partoBODY | output | Sustained window | 0 or 6.4 V gate | TN open, all gates low on silence after any stretch | 1.5 kΩ series to ≥100 kΩ, ≤1 nF | — |
| oHIT | HIT | partoHIT | output | Rising window | 0 or 6.4 V gate | TN open, all gates low on silence after any stretch | 1.5 kΩ series to ≥100 kΩ, ≤1 nF | — |

| State | Response |
| --- | --- |
| Timing | Window 512, hop 512 frames. Event samples 8 kHz, two agreeing samples and ≥1 ms high and low. Panel 1 kHz. |
| Startup | Zero outputs. Hold codec reset for 50 ms with clocks. Wait 100 ms after release. Arm after qualified low. |
| Reset | Clear all volatile data, counters and phases. Reset seeds to one. Repeat reset is idempotent. |
| Simultaneous | Reset first. RST clears hysteresis before SYNC. An external edge cancels a free tick. |
| Clipping | Limit AC words to ±1, DC commands to 0…5 V. Inhibit on nonfinite data or repeated full-scale blocks. |
| Inactive | all gates low on silence after any stretch |
| Failure | Jitter retriggers HIT. |
| Recovery | Mute on missed DMA or lock loss, discard queued work, reset and require fresh edges. |
| Impedance | ≤100 Ω sources and ≥100 kΩ loads. Buffered controls. Calibrate at the intended load. |
| Depth with cable | 10 mm shoulder + 12 mm stack + 21.3 mm rear + 15 mm ribbon bend. Verify 58.3 mm and strain relief. |
| Processing | RP2354B 120 MHz, 46,875 frames/s, stereo 24-bit I²S, 16-frame DMA, binary32 math and uint32 phases. SWD at target level. No firmware. |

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
| Converter traversal | 1000 × (ADC + DAC + 32)/46875 | 1.05387 ms | Active AC legs only, plus two scheduling windows. Add analysis, event and DC settling times. |
| DC send AIR | 3.208 × (1 + (10 + 10)/20) | 6.416 V | GP16 full-scale before cable. Logic high. |
| DC send BODY | 3.208 × (1 + (10 + 10)/20) | 6.416 V | GP17 full-scale before cable. Logic high. |
| DC send HIT | 3.208 × (1 + (10 + 10)/20) | 6.416 V | GP18 full-scale before cable. Logic high. |
| Direct scan | 20 × 3 | 60 µs | GP40 upward, discard and retain at fixed address for each of RATE, EDGE, HYST |
| Logic inputs | One GPIO per collector or switch | 1 pins | GP6 SYNCQ |
| Scheduling screen | 12000 + 4 × (16 × 24 + 1500) | 19536 cycles/block | Against 40960 gross. 2304 butterflies × 12 plus 20352 bin and latch operations. sample collection and three hold timers. Slice at most 1500 per block. No timing measurement. |
| Recognition and commit bound | 1000 × (512 + 2 × 512)/46875 | 32.768 ms | One full window after alignment plus worker hop. Add converter traversal and multi-frame persistence. |
| Signal state | 16 + 16 | 32 KiB | First and second stripe reservations respectively. See memory ledger for platform overhead. |
| Reference load | 1.30 + .63 + .063 per knob | 2.056 mA | Including threshold and divider allowance. |
| Converted input | (38 × 5.30 + 58 × 4.75)/(.8 × 11.3) | 52.75442 mA | Both converters at estimated ceilings. |
| Positive rail | 6 + 2.056 + 2.31 + 1.2 + 52.7544 + 7 | 71.32042 mA | Unloaded dual packages, REF load, lamp, reference IQ, converters and dynamic allowance. |
| Negative rail | 6 + 8 | 14.0 mA | Dual devices plus drive and negative bias. |
| Hot margin | 0.80 × 120 − larger rail | 24.67958 mA | 50 °C allocation. Reject over budget or hot foldback. Excludes faults and startup. |

## Proposed rejection test

Jitter retriggers HIT.

Oscillate flux inside the dead band after entry.

One rising edge total and one high output per active decision.

## Physical ledger

179 proposed instances for this version alone. All assembly routes open. See the instance CSV for terminal wiring and evidence.

| Package | Assigned | Parked | Bypass |
| --- | --- | --- | --- |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| standard | 1 Five volt reference | — | standarddec0 |
| racklow1 | 1/2/3 -REF from + GND and − zero | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | racklow1VCC, racklow1VEE |
| supply | 1 Regulate VA | — | supplydec0 |
| pair | 25 INbuf | 26 AC ground · 20 Zero word, open · 18 Zero word, open | pairdec0, pairdec1 |
| sendlow1 | 1/2/3 AIRdrive from + AIR and − AIRdrive unity feedback · 7/6/5 BODYdrive from + BODY and − BODYdrive unity feedback · 8/9/10 HITdrive from + HIT and − HITdrive unity feedback | 14/13/12 Ground +, feedback −, isolate output | sendlow1VCC, sendlow1VEE |
| pathlow1 | 1/2/3 AIR from + GP16 and − AIRneg · 7/6/5 BODY from + GP17 and − BODYneg · 8/9/10 HIT from + GP18 and − HITneg | 14/13/12 Ground +, feedback −, isolate output | pathlow1VCC, pathlow1VEE |
| handsslow1 | 1/2/3 INbuf from + INsense and − INbuf unity feedback · 7/6/5 RATE from + RATE wiper and − RATE unity feedback · 8/9/10 lampB from + EDGE wiper and − lampE · 14/13/12 EDGE from + EDGE wiper and − EDGE unity feedback | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 HYST from + HYST wiper and − HYST unity feedback | 7/6/5 Ground plus, minus follows isolated output · 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow2VCC, handsslow2VEE |
| handscmp1 | 1/2/3 SYNCQ open collector from + SYNCplus and − TRIP | 7/6/5 plus ground, minus +REF, output isolated | handscmp1VCC |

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
| PCM3060PWR | current supplier evidence | DigiKey returned HTTP 403 in C28. Reel identity is historical. | Check 296-38201-2-ND packing and suffix before reliance. |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
| RP2354B | programming | Unprogrammed control | Verify SWD access, reset and image readback |
| TS-1187A-B-A-B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for TS-1187A-B-A-B |

## Excluded from fitted quantities

| Kind | Obligation | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 |
| finish | Black jack nuts | 2 |
| finish | Red jack nuts | 3 |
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
