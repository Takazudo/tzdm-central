# P259-Core · Wave Dictionary

Can I teach a family of single cycles and recall one without overwriting the sounding shape? Patch periodic audio to IN, SIZE four, MATCH 80%, DET zero. Hold REC through several periods then pulse NOTE on the desired model. Recall a quieter copy of the first shape.

Prefer for timbre matching because amplitude cancels in the distance.

**Proposal only · physical hold · hardware and listening NOT RUN.** [Design and bench limits](engineering.md#p259) · [Research](traces.md) · [Grouped BOM](P259-Core-bom.md) · [Instance CSV](P259-Core.csv)

## Signal and control paths

```text
AC IN → 20k/10k and RF shunt → 10µ coupling → VIN → GP3
DC SIZE, MATCH, DET → buffered 1:2 dividers → GP40 upward
Events and contacts RECQ, NOTEQ → GP6 upward → state latch
GP4 → VOUT+ → 10µ → −22k/10k → OUT
PWM → two buffered 47µs poles → ×2 → unused
GPIO → ×2 → parked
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
  hands -->|"SIZE · buffered analog"| path
  hands -->|"MATCH · buffered analog"| path
  hands -->|"DET · buffered analog"| path
  hands -->|"RECQ · 3V2 contact or event"| clock
  hands -->|"NOTEQ · 3V2 contact or event"| clock
  path -->|"OUT · conditioned output"| send
```

| Block | Purpose | Construction | Count |
| --- | --- | --- | --- |
| rack | Limit rack faults and isolate bias | Keyed bus, PTCs, series diodes and REF5050 with inverse | 21 |
| hands | Sense patch and travel | Tip protection, followers, lamp servos and maintained contacts | 38 |
| send | Separate cable loads | Local unity feedback and 1.5 kΩ per tip | 6 |
| clock | Service synchronous audio and control | RP2354B with integral flash, crystal, converters, RUN, BOOT and SWD | 55 |
| local | Keep converter clocks off the reference | TPS562208 synchronous buck | 14 |
| path | Condition controls and convert active signals | PCM3060PWR plus direct ADC and dedicated output stages | 42 |

| Mate | Plug | Socket | Contact sequence |
| --- | --- | --- | --- |
| mate0 | mate0.plug | mate0.socket | VCC / VEE / GND |
| mate3 | mate3.plug | mate3.socket | +REF / -REF / GND |
| mate11 | mate11.plug | mate11.socket | 3V2 / GND / NC |
| mate15 | mate15.plug | mate15.socket | INbuf / SIZE / MATCH |
| mate18 | mate18.plug | mate18.socket | DET / NC / NC |
| mate19 | mate19.plug | mate19.socket | RECQ / NOTEQ / NC |
| mate21 | mate21.plug | mate21.socket | OUT / NC / NC |

## Playing surface

Switch order is isolated throw then ground. All faders rise electrically upwards.

| id | label | instance | role | function | range | normal | load | Lamp or throws |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iIN | IN | tipIN | input | Analysis audio | AC ±3 V peak | 0 V | 1 MΩ, 4.7 kΩ series | — |
| iREC | REC | tipREC | input | Arm cycle training | 0…5 V, ≥1 ms | 0 V | 100 kΩ to ground plus 100 kΩ sense | — |
| iNOTE | NOTE | tipNOTE | input | Recall nearest shape | 0…5 V, ≥1 ms | 0 V | 100 kΩ to ground plus 100 kΩ sense | — |
| kSIZE | SIZE | partkSIZE | continuous | Limit dictionary | 1…8 | Clockwise increases | 100 kΩ buffered, no click | — |
| sMATCH | MATCH | partsMATCH | unipolar fader | Require shape similarity | 0…100% | Up increases | 10 kΩ buffered | Red follows travel, B+ E− L free |
| kDET | DET | partkDET | continuous | Set recall deviation | 0…100 cents | Clockwise increases | 100 kΩ buffered, no click | — |
| oOUT | OUT | partoOUT | output | Resynthesized voice | AC ±3 V peak | TN open, remain silent on empty NOTE, ID zero when empty | 1.5 kΩ series to ≥100 kΩ, ≤1 nF | — |

| State | Response |
| --- | --- |
| Timing | Window 1024, hop 1024 frames. Event samples 8 kHz, two agreeing samples and ≥1 ms high and low. Panel 1 kHz. |
| Startup | Zero outputs. Hold codec reset for 50 ms with clocks. Wait 100 ms after release. Arm after qualified low. |
| Reset | Clear all volatile data, counters and phases. Reset seeds to one. Repeat reset is idempotent. |
| Simultaneous | Reset first. CLR clears active voice and inhibits NOTE. Otherwise finish training before recall. Resize clears dictionary. |
| Clipping | Limit AC words to ±1, DC commands to 0…5 V. Inhibit on nonfinite data or repeated full-scale blocks. |
| Inactive | remain silent on empty NOTE, ID zero when empty |
| Failure | A silent cycle becomes the nearest. |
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
| Converter traversal | 1000 × (ADC + DAC + 32)/46875 | 1.48053 ms | Active AC legs only, plus two scheduling windows. Add analysis, event and DC settling times. |
| Direct scan | 20 × 3 | 60 µs | GP40 upward, discard and retain at fixed address for each of SIZE, MATCH, DET |
| Logic inputs | One GPIO per collector or switch | 2 pins | GP6 RECQ, GP7 NOTEQ |
| Scheduling screen | 12000 + 4 × (16 × 260 + 938) | 32392 cycles/block | Against 40960 gross. 8 × 128 dot products and normalization up to 10000 plus two 128 transforms and 39248 staging and search. two band-limited wavetable reads and slew, peak guards, crossing queue. Slice at most 938 per block. No timing measurement. |
| Recognition and commit bound | 1000 × (1024 + 2 × 1024)/46875 | 65.536 ms | One full window after alignment plus worker hop. Add converter traversal and multi-frame persistence. |
| Signal state | 32 + 24 | 56 KiB | First and second stripe reservations respectively. See memory ledger for platform overhead. |
| Reference load | 1.30 + .63 + .063 per knob | 2.056 mA | Including threshold and divider allowance. |
| Converted input | (38 × 5.30 + 58 × 4.75)/(.8 × 11.3) | 52.75442 mA | Both converters at estimated ceilings. |
| Positive rail | 6 + 2.056 + 2.31 + 1.2 + 52.7544 + 7 | 71.32042 mA | Unloaded dual packages, REF load, lamp, reference IQ, converters and dynamic allowance. |
| Negative rail | 6 + 8 | 14.0 mA | Dual devices plus drive and negative bias. |
| Hot margin | 0.80 × 120 − larger rail | 24.67958 mA | 50 °C allocation. Reject over budget or hot foldback. Excludes faults and startup. |

## Proposed rejection test

A silent cycle becomes the nearest.

Use equal shapes, equal scores and silence.

Same unit vector within 1e−10, lowest ID wins and silence rejects.

## Physical ledger

176 proposed instances for this version alone. All assembly routes open. See the instance CSV for terminal wiring and evidence.

| Package | Assigned | Parked | Bypass |
| --- | --- | --- | --- |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| standard | 1 Five volt reference | — | standarddec0 |
| racklow1 | 1/2/3 -REF from + GND and − zero | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | racklow1VCC, racklow1VEE |
| supply | 1 Regulate VA | — | supplydec0 |
| pair | 25 INbuf · 20 OUT | 26 AC ground · 18 Zero word, open | pairdec0, pairdec1 |
| sendlow1 | 1/2/3 OUTdrive from + OUT and − OUTdrive unity feedback | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | sendlow1VCC, sendlow1VEE |
| pathlow1 | 1/2/3 OUT from + GND and − OUT virtual ground | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | pathlow1VCC, pathlow1VEE |
| handsslow1 | 1/2/3 INbuf from + INsense and − INbuf unity feedback · 7/6/5 SIZE from + SIZE wiper and − SIZE unity feedback · 8/9/10 lampB from + MATCH wiper and − lampE · 14/13/12 MATCH from + MATCH wiper and − MATCH unity feedback | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 DET from + DET wiper and − DET unity feedback | 7/6/5 Ground plus, minus follows isolated output · 8/9/10 Ground plus, minus follows isolated output · 14/13/12 Ground plus, minus follows isolated output | handsslow2VCC, handsslow2VEE |
| handscmp1 | 1/2/3 RECQ open collector from + RECplus and − TRIP · 7/6/5 NOTEQ open collector from + NOTEplus and − TRIP | — | handscmp1VCC |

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
| finish | Black jack nuts | 3 |
| finish | Red jack nuts | 1 |
| finish | Silver 6 × 9 × 0.5 mm washers | 4 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
| lead | Removable target-compatible SWD lead | 1 |
| mechanical | External powered 3U enclosure with free bus position | 1 |
| lead | Removable mono patch leads, fully patched | 4 |
| mechanical | Front and engine substrates, fit on hold | 2 |
