# P140-Core · Rumble Press

Set dry MIX and strike KICK. Raise MIX to 35%, then turn COMP and DUCK independently.

Only the field traverses the codec. The post-return gain cell and master cell are separate.

**Proposal only · physical hold · hardware and listening NOT RUN.** [Design and bench limits](engineering.md#p140) · [Research](traces.md) · [Grouped BOM](P140-Core-bom.md) · [Instance CSV](P140-Core.csv)

## Signal and control paths

```text
KICK or SC → HP → |x| → attack / REL → ADC ┐
CV → protected ADC → clamp ────────────────┴→ select → e × DUCK → loss
KICK → ADC L → excitation
D>R   excitation → D ↺ FB → drive → R ↺ damped matrix ┐
R>D   excitation → R ↺ damped matrix → drive → D ↺ FB ┴→ HP25 → LOW → DAC L → ducked W
KICK analog + W → MIX → COMP → OUT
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
  hands -->|"KICK · buffered analog"| path
  hands -->|"SC · buffered analog"| path
  hands -->|"CV · buffered analog"| path
  hands -->|"DIV · buffered analog"| path
  hands -->|"FB · buffered analog"| path
  hands -->|"ROOM · buffered analog"| path
  hands -->|"LOW · buffered analog"| path
  hands -->|"DUCK · buffered analog"| path
  hands -->|"REL · buffered analog"| path
  hands -->|"MIX · buffered analog"| path
  hands -->|"COMP · buffered analog"| path
  hands -->|"CLKQ · 3V2 contact or event"| clock
  hands -->|"KEY · 3V2 contact or event"| clock
  hands -->|"EXT · 3V2 contact or event"| clock
  hands -->|"ORDER · 3V2 contact or event"| clock
  path -->|"OUT · audio or envelope"| send
  clock -->|"GP14 KICK GP15 SC GP16 REL GP17 clear · exclusive gates and PWM"| path
  clock -->|"GP12 LOSS · 3V2 PWM"| path
  clock -->|"GP20…23 DIV FB ROOM LOW · one-hot select"| path
```

| Block | Purpose | Construction | Count |
| --- | --- | --- | --- |
| rack | Limit rack faults and isolate bias | Keyed bus, PTCs, series diodes and REF5050 with inverse | 22 |
| hands | Sense patch and travel | Tip protection, followers, lamp servos and maintained contacts | 60 |
| send | Separate cable loads | Local unity feedback and 1.5 kΩ per tip | 6 |
| clock | Service synchronous audio and control | RP2354B with integral flash, crystal, converters, RUN, BOOT and SWD | 56 |
| local | Keep converter clocks off the reference | TPS562208 synchronous buck | 14 |
| path | Convert and condition the signal and controls | Selected analog follower, scanned bank, wet conversion, analog reduction, multiplier and master servo | 183 |

| Mate | Plug | Socket | Contact sequence |
| --- | --- | --- | --- |
| mate0 | mate0.plug | mate0.socket | VCC / VEE / GND |
| mate3 | mate3.plug | mate3.socket | +REF / -REF / GND |
| mate11 | mate11.plug | mate11.socket | 3V2 / GND / NC |
| mate15 | mate15.plug | mate15.socket | KICK / SC / CV |
| mate18 | mate18.plug | mate18.socket | DIV / FB / ROOM |
| mate21 | mate21.plug | mate21.socket | LOW / DUCK / REL |
| mate24 | mate24.plug | mate24.socket | MIX / COMP / NC |
| mate26 | mate26.plug | mate26.socket | CLKQ / KEY / EXT |
| mate29 | mate29.plug | mate29.socket | ORDER / NC / NC |
| mate30 | mate30.plug | mate30.socket | OUT / NC / NC |

## Playing surface

Switch order is isolated throw then ground. All faders rise electrically upwards.

| id | label | instance | role | function | range | normal | load | Lamp or throws |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iKICK | KICK | tipKICK | input | Excite wet branch and supply dry and local key | ±3 V peak | 0 V | 1 MΩ, 4.7 kΩ series | — |
| iCLK | CLK | tipCLK | input | One rising edge per quarter | 0…5 V, 80…200 BPM, ≥1 ms | 0 V | 100 kΩ to ground plus 100 kΩ sense | — |
| iSC | SC | tipSC | input | External audio detector only | ±3 V peak | 0 V | 1 MΩ, 4.7 kΩ series | — |
| iCV | CV | tipCV | input | Direct reduction command, independent of REL | 0…5 V | 0 V | 1 MΩ, 4.7 kΩ series | — |
| tKEY | KEY | swKEY.panel | two-state toggle | Choose internal kick or EXT selection | one key | KICK startup patch | 10 kΩ pull-up, active low | KICK → EXT |
| tEXT | EXT | swEXT.panel | two-state toggle | Choose external audio or positive control | ignored with KICK | SC startup patch | 10 kΩ pull-up, active low | SC → CV |
| tORDER | ORDER | swORDER.panel | two-state toggle | Set first and second effect | delay first or room first | D>R startup patch | 10 kΩ pull-up, active low | D>R → R>D |
| kDIV | DIV | partkDIV | continuous | Step through three zones | 1/16, 1/8, 3/16 | Clockwise increases | 100 kΩ buffered, no click | — |
| kFB | FB | partkFB | continuous | Raise local delay feedback | 0…0.80 | Clockwise increases | 100 kΩ buffered, no click | — |
| kROOM | ROOM | partkROOM | continuous | Increase low-band RT60 target | 0.25…2.5 s | Clockwise increases | 100 kΩ buffered, no click | — |
| kLOW | LOW | partkLOW | continuous | Open return low-pass | 80…450 Hz | Clockwise increases | 100 kΩ buffered, no click | — |
| kDUCK | DUCK | partkDUCK | continuous | Increase wet attenuation per full key | 0…24 dB loss | Clockwise increases | 100 kΩ buffered, no click | — |
| kREL | REL | partkREL | continuous | Extend audio follower recovery | 40…300 ms τ | Clockwise increases | 100 kΩ buffered, no click | — |
| sMIX | MIX | partsMIX | unipolar fader | Linear dry to ducked wet | 0…1 wet | Up increases | 10 kΩ buffered | Red follows travel, B+ E− L free |
| kCOMP | COMP | partkCOMP | continuous | Lower master threshold | 4.5…0.5 V peak, 2:1 | Clockwise increases | 100 kΩ buffered, no click | — |
| oOUT | OUT | partoOUT | output | Main mono audio | ±3 V nominal peak | Zero idle, TN isolated | 1.5 kΩ series to ≥100 kΩ, ≤1 nF | — |

| State | Response |
| --- | --- |
| Timing | 1 ms minimum pulse. Sample at 8 kHz, accept two highs and rearm on two lows. Free 150 BPM, hold last tempo on dropout. |
| Startup | Hold codec reset for 50 ms with clocks, wait 100 ms after release, clear event history, arm on low. Keep return down. Analog dry live when settled. |
| Reset | Discard readers, envelope and volatile history. Restart from cleared state with current panel settings. |
| Simultaneous | Commit switches together, latch valid clock target, prioritize wet fade over retap. Keep dry running. |
| Clipping | Limit normalized digital values to ±1. Reject repeated clamps or analog overload. |
| Inactive | Unpatched external key means zero reduction. With excitation removed, allow field to decay. |
| Failure | A converter mute could silence dry or destabilize the master servo. |
| Recovery | Zero DAC on loss of sync, reset and rearm. Isolate loads and mute downstream before rail recovery. |
| Impedance | Use ≤100 Ω sources and ≥100 kΩ loads. Front tracks buffered. Engine retains high impedance ADC reservoirs. |
| Depth with cable | Allow 10 mm front shoulder, 12 mm separation and 21.3 mm rear allowance plus 15 mm bend. Verify 58.3 mm and cable sweep. |
| Processing | 120 MHz RP2354B, 46875 frames/s, stereo 24-bit I²S, 16-frame DMA. Target-level SWD only. No firmware. |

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
| Converter traversal | 1000 × (17.4 + 20 + 32)/46875 | 1.48053 ms | ADC + DAC + two DMA windows, omit ADC for voices and add event arbitration. Excludes analog phase. |
| DAC nominal | 2 × 2.2 × 15/22 | 3 V peak | Negative signed code for positive output. Use 15/22 of FS per normalized unit, before cable. |
| Tail rejection pole | 1/(2π × 20k × 100n) | 79.57747 Hz | AC key only. At 40 Hz magnitude ≈0.449. Require release and ripple tests with long tails. |
| Fast release duty | 37.75 × (1/40 − 1/300) | 0.81792 fraction | 1 µF, 350 Ω assumed switch, parallel conductance, 0 duty for 300 ms. |
| Gain pin at full depth | 24 × 0.033 | 0.792 V | Positive VC reduces SSI2164 gain. GP12 duty .792/3.208 nominal. Calibrate zero and slope. |
| Master charge | (12.2 &#124;&#124; 100 &#124;&#124; 1000) × 1 µF | 10.75648 ms | Time to 63% of loaded asymptote. 90.91 ms release. Calibrate storage and threshold. |
| External ADC reserve | 8 − 5 | 3 pins | GPIO40 onward in order BANK, AUDIOKEY, CV, DUCK, REL. Signed CV biased by +REF. Others halved. |
| Direct settle | 5.05 kΩ × 10.5 nF × ln(8192) | 477.80368 µs | 12-bit half-code RC estimate, ignore input leakage and ADC kick. Continuous dedicated pools. |
| Switched settle | 5.3 kΩ × 1.1 nF × ln(8192) | 52.53362 µs | Allow 500 Ω switch and 50 pF additional. Wait 80 µs then discard one conversion. |
| Digital inputs | Event and switch count | 4 pins | GP6 CLKQ, GP7 KEY, GP8 EXT, GP9 ORDER after GP0…5 codec. |
| Scheduling | 120e6 × 16 / 46875 | 40960 cycles | One core. Processing ceiling 30720, rest for service. |
| Last tap | ceil(0.5625 × 46875) | 26368 frames | Two guards inside 32768. Never sum old and new without complementary weights. |
| Spare SRAM | 520 × 1024 − 2 × 32768 × 4 − 196608 | 73728 bytes | Before extra transition and control reserves. |
| Half depth | 10^(−12/20) | 0.25119 gain | Full key, wet only. |
| Full depth | 10^(−24/20) | 0.0631 gain | Full key, wet only. |
| Period at start | 60000/(150 × 2) | 200 ms | 1/8. CLK governs taps only. |
| Reference load | 1.30 + .63 + .063 per knob | 2.371 mA | Including threshold and divider allowance. |
| Converted input | (38 × 5.30 + 58 × 4.75)/(.8 × 11.3) | 52.75442 mA | Both converters at estimated ceilings. |
| Positive rail | 27.2 + 2.371 + 2.31 + 1.2 + 52.7544 + 7 | 92.83542 mA | Unloaded dual packages, REF load, lamp, reference IQ, converters and dynamic allowance. |
| Negative rail | 27.2 + 8 | 35.2 mA | Dual devices plus drive and negative bias. |
| Hot margin | 0.80 × 120 − larger rail | 3.16458 mA | 50 °C allocation. Reject over budget or hot foldback. Excludes faults and startup. |

## Proposed rejection test

A converter mute could silence dry or destabilize the master servo.

At zero MIX compare SUM with wet DAC running and muted. Step COMP with a slow calibrated level ramp.

Dry change below 0.2 dB, same polarity, master slope 0.45…0.55 dB/dB above knee without sustained hunting.

## Physical ledger

341 proposed instances for this version alone. All assembly routes open. See the instance CSV for terminal wiring and evidence.

| Package | Assigned | Parked | Bypass |
| --- | --- | --- | --- |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| standard | 1 Five volt reference | — | standarddec0 |
| racklow1 | 1/2/3 -REF from + GND and − zero | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | racklow1VCC, racklow1VEE |
| supply | 1 Regulate VA | — | supplydec0 |
| pair | 25 KICK · 20 FIELD | 26 AC ground · 18 Zero word, open | pairdec0, pairdec1 |
| sendlow1 | 1/2/3 OUTdrive from + OUT and − OUTdrive unity feedback | 7/6/5 Ground +, feedback −, isolate output · 8/9/10 Ground +, feedback −, isolate output · 14/13/12 Ground +, feedback −, isolate output | sendlow1VCC, sendlow1VEE |
| pathlow1 | 1/2/3 FIELD from + GND and − FIELD virtual ground · 7/6/5 keyIn from + PICK and − keyIn unity feedback · 8/9/10 keyHPF from + HP and − keyHPF unity feedback · 14/13/12 AUDIOKEYraw from + GND and − AUDIOKEYnull | — | pathlow1VCC, pathlow1VEE |
| pathlow2 | 1/2/3 AUDIOKEYabs from + GND and − AUDIOKEYabs virtual ground · 7/6/5 AUDIOKEYsink from + AUDIOKEYabs and − AUDIOKEYrect · 8/9/10 AUDIOKEYhold from + AUDIOKEYmem and − AUDIOKEYhold unity feedback · 14/13/12 AUDIOKEY from + GND and − AUDIOKEY virtual ground | — | pathlow2VCC, pathlow2VEE |
| pathlow3 | 1/2/3 LOSSa from + LOSSapole and − LOSSa unity feedback · 7/6/5 LOSS from + LOSSpole and − LOSS unity feedback · 8/9/10 wetNeg from + GND and − wetNegsum · 14/13/12 wetPos from + GND and − wetPos virtual ground | — | pathlow3VCC, pathlow3VEE |
| pathlow4 | 1/2/3 delta from + deltahalf and − deltasense · 7/6/5 dryHalf from + dryHalftap and − dryHalf unity feedback · 8/9/10 SUM from + halfSum and − sumTap · 14/13/12 MASTERraw from + GND and − MASTERnull | — | pathlow4VCC, pathlow4VEE |
| pathlow5 | 1/2/3 MASTERabs from + GND and − MASTERabs virtual ground · 7/6/5 MASTERsink from + MASTERabs and − MASTERrect · 8/9/10 MASTERhold from + MASTERmem and − MASTERhold unity feedback · 14/13/12 MASTER from + GND and − MASTER virtual ground | — | pathlow5VCC, pathlow5VEE |
| pathlow6 | 1/2/3 firm from + firmhalf and − firmsense · 7/6/5 threshold from + thresholdTap and − threshold unity feedback · 8/9/10 error from + GND and − errorsum · 14/13/12 search from + GND and − balance | — | pathlow6VCC, pathlow6VEE |
| pathlow7 | 1/2/3 masterCV from + halfLog and − masterCV unity feedback · 7/6/5 compNeg from + GND and − compNegsum · 8/9/10 OUT from + GND and − OUT virtual ground | 14/13/12 Ground +, feedback −, isolate output | pathlow7VCC, pathlow7VEE |
| handsslow1 | 1/2/3 KICKbuf from + KICKsense and − KICKbuf unity feedback · 7/6/5 SCbuf from + SCsense and − SCbuf unity feedback · 8/9/10 CVbuf from + CVsense and − CVbuf unity feedback · 14/13/12 DIV from + DIV wiper and − DIV unity feedback | — | handsslow1VCC, handsslow1VEE |
| handsslow2 | 1/2/3 FB from + FB wiper and − FB unity feedback · 7/6/5 ROOM from + ROOM wiper and − ROOM unity feedback · 8/9/10 LOW from + LOW wiper and − LOW unity feedback · 14/13/12 DUCK from + DUCK wiper and − DUCK unity feedback | — | handsslow2VCC, handsslow2VEE |
| handsslow3 | 1/2/3 REL from + REL wiper and − REL unity feedback · 7/6/5 lampB from + MIX wiper and − lampE · 8/9/10 MIX from + MIX wiper and − MIX unity feedback · 14/13/12 COMP from + COMP wiper and − COMP unity feedback | — | handsslow3VCC, handsslow3VEE |
| handscmp1 | 1/2/3 CLKQ open collector from + CLKplus and − TRIP | 7/6/5 plus ground, minus +REF, output isolated | handscmp1VCC |
| pathmux1 | 3/1/2 KICK through switch high on GP14 to PICK · 14/16/15 SC through switch high on GP15 to PICK · 11/9/10 discharge through switch high on GP16 to GND · 6/8/7 dump through switch high on GP17 to GND | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 DIV through switch high on GP20 to BANK · 14/16/15 FB through switch high on GP21 to BANK · 11/9/10 ROOM through switch high on GP22 to BANK · 6/8/7 LOW through switch high on GP23 to BANK | — | pathmux2VCC, pathmux2VEE |
| cell1 | 2/3/4 duckI, control LOSS, current into wetNegsum · 7/6/5 servoI, control LOG, current into errorsum · 10/11/12 masterI, control masterCV, current into compNegsum | 15/14/13 Ground I, VC and O | cell1VCC, cell1VEE |
| product1 | 7/8/1/2/4/5 halfSum = (delta − GND) × (MIX − GND) / 10 V + dryHalf | — | product1VCC, product1VEE |

| MPN | Open field | Consequence | Resolution |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| 2MS1T1B1M2QES-5 | contacts | State may be reversed | Measure each throw at logic current |
| 2MS1T1B1M2QES-5 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 2MS1T1B1M2QES-5 |
| AD633ARZ | current supplier evidence | DigiKey refresh returned HTTP 403. Earlier mapping is historical only. | Recheck exact model and packing against 505-AD633ARZ-ND before relying on it |
| AD633ARZ | rail transfer | Carrier residual and DC terms uncertain at ±11.3 V | Check all quadrants, feedthrough and swing on protected rails |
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
| SSI2164S-TU | order_code | Listing does not distinguish TU from RT | Match sealed packing label and exact tube suffix before consignment |
| TS-1187A-B-A-B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for TS-1187A-B-A-B |

## Excluded from fitted quantities

| Kind | Obligation | Qty |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 7 |
| finish | Black jack nuts | 4 |
| finish | Red jack nuts | 1 |
| finish | Silver 6 × 9 × 0.5 mm washers | 5 |
| finish | Toggle nut sets | 3 |
| finish | Toggle washers | 3 |
| finish | 1.4 mm toggle spacers | 3 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
| lead | Removable target-compatible SWD lead | 1 |
| mechanical | External powered 3U enclosure with free bus position | 1 |
| lead | Removable mono patch leads, fully patched | 5 |
| mechanical | Front and engine substrates, fit on hold | 2 |
