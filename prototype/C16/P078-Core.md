# P078-Core · Grain Spill

Strike once at minimum LOAD, then repeat with eight grains. Move EMPTY up as the second handful spills.

**Physical hold · hardware NOT RUN**

[Signal calculations and evidence](engineering.md#p078) · [Grouped parts](P078-Core-bom.md) · [Individual parts and terminals](P078-Core.csv)

## Operating states

LOAD is latched on entry. EMPTY affects each next energy update. SHAKE can advance existing events only.

| Condition | Response |
| --- | --- |
| Timing | 32 µs frames. Accept HIT high and low each ≥1 ms, ≥10 ms between entries. Hard limit 62,500 frames per handful. |
| Reset | RUN clears all slots, output history and markers. BOOT during reset selects recovery. Watchdog timeout invalidates the entire handful. |
| Startup | Bring up both rails with gates low. Mute externally for one second and confirm idle levels and stable references before playing. |
| Simultaneous | New HIT replaces old slots before the due scan. Apply the last complete control scan. Coincident grains sum once and share one marker. LOAD is latched on entry. EMPTY affects each next energy update. SHAKE can advance existing events only. |
| Clipping | Saturate control fractions to 0…1. Scale eight slots by 1/8 and clamp PWM to 8…248 counts. Drop no single due event. |
| Inactive | No active timers means PWM midpoint and GP9 low. SHAKE cannot create energy. During reset external pulls hold both low. |
| Failure | Timer collisions could serialize voices, steal energy or keep a grain alive indefinitely. |
| Recovery | Remove the offending patch and lower levels. After a short or supply loss let both reservoirs discharge, check rails, restart and repeat the experiment. |
| Impedance | Wipers, jack clamps and lamp loops stay on front. Timing charge, resonant feedback and virtual grounds stay on engine. Only driven tracks, buffered returns, logic and contact sense cross. |
| Depth with cable | 10 mm shoulder + 3.2 mm boards + 12 mm gap + 18.1 mm plug allowance + 10…15 mm bend gives 53.3…58.3 mm. Check actual key, post and cable. |
| Processing | RP2354B, 12 MHz crystal, target 96 MHz system and 48 MHz ADC. GP4 HIT, GP8 PWM, GP9 TICK. GP40…45 LOAD, EMPTY, GRAIN, TONE, WIDTH, SHAKE. Two conversions per channel per ms, first discarded, 20 ksample/s aggregate, 12 nominal bits with 3.2 V reference and half-scale dividers. 375 kHz eight-bit PWM, twelve carrier cycles per sample. No DAC IC. Limit RAM to 16 KiB including eight 64-byte states and two 64-sample 16-bit buffers, image to 256 KiB. Use target-voltage SWD with separate ground. No USB power. Confirm RUN, BOOT and readback before testing. Missing clock, missed deadline or brownout requires mute and cold recovery. No firmware supplied. Six ADC inputs only. |

## Signal flow

```mermaid
flowchart LR
  rack["rack · engine · power"]
  hands["hands · front · mixed"]
  time["time · engine · mixed"]
  path["path · engine · mixed"]
  send["send · front · analog"]
  rack -->|"supply · VCC, VEE, GND, 5V, CREF"| hands
  hands -->|"supply · VCC VEE GND"| send
  hands -->|"reference · +REF, -REF, GND"| path
  rack -->|"supply · VCC VEE GND 5V CREF"| path
  rack -->|"supply · VCC VEE GND 5V CREF"| time
  time -->|"digital 3V2 · GP8 PWM, GP9 marker"| path
  hands -->|"buffered track · TONE, WIDTH, GND, LOAD, EMPTY, GRAIN"| time
  hands -->|"5 V gate · HIT, GND"| time
  hands -->|"buffered input · SHAKE, GND"| time
  path -->|"audio · RAIN, GND"| send
  path -->|"pulse · TICK, GND"| send
```

| Block | Purpose | Topology | Instances |
| --- | --- | --- | --- |
| rack | Protect both rails and establish local references | Keyed feed, separate fuses and diodes, reservoirs and filtered supplies | 19 |
| hands | Read the playing surface | Hysteretic gate receiver, protected followers, lamp feedback and wiper buffers | 51 |
| time | Schedule a bounded independent lifetime per grain | Embedded flash controller, ADC dividers, service and reset | 85 |
| path | Convert collisions into a coloured pulse train | Two buffered poles, active high-pass and gain | 21 |
| send | Drive each cable independently | Unity feedback before each series limit | 6 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC · VEE · GND |
| mate3 | mate3.plug ↔ mate3.socket | 5V · CREF · GND |
| mate7 | mate7.plug ↔ mate7.socket | +REF · -REF · GND |
| mate13 | mate13.plug ↔ mate13.socket | TONE · WIDTH · GND |
| mate16 | mate16.plug ↔ mate16.socket | LOAD · EMPTY · GND |
| mate19 | mate19.plug ↔ mate19.socket | GRAIN · GND · NC |
| mate21 | mate21.plug ↔ mate21.socket | HIT · GND · NC |
| mate23 | mate23.plug ↔ mate23.socket | SHAKE · GND · NC |
| mate25 | mate25.plug ↔ mate25.socket | RAIN · GND · NC |
| mate27 | mate27.plug ↔ mate27.socket | TICK · GND · NC |

## Front roles

Switch order runs from open to grounded. Continuous knobs have no detent. Both fronts use this exact set.

| Key | Print | Priority | Function | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kTONE | TONE | secondary | Raise the centre of the decaying click | GND → +REF continuous | As set, clockwise increases, no detent | High impedance wiper follower | — | partkTONE |
| kWIDTH | WIDTH | secondary | Spread initial times and subsequent intervals | GND → +REF continuous | As set, clockwise increases, no detent | High impedance wiper follower | — | partkWIDTH |
| sLOAD | LOAD | live | Select one to eight seeds on the next hit | 0…5 V continuous | As set, upward increases | High impedance wiper follower | Red tracks manual setting from dark to 2.3 mA, independent of patch offsets | sLOAD.panel |
| sEMPTY | EMPTY | live | Remove more energy at every bounce | 0…5 V continuous | As set, upward increases | High impedance wiper follower | Red tracks manual setting from dark to 2.3 mA, independent of patch offsets | sEMPTY.panel |
| sGRAIN | GRAIN | live | Lengthen each click without adding events | 0…5 V continuous | As set, upward increases | High impedance wiper follower | Red tracks manual setting from dark to 2.3 mA, independent of patch offsets | sGRAIN.panel |
| iHIT | HIT | patch | Clear the previous handful and seed distinct timers | 0/5 V, low ≤0.8 V, high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ receiver arm | — | iHIT.panel |
| iSHAKE | SHAKE | patch | Advance running timers without waking a spent grain | 0…5 V | 0 V | 1 MΩ nominal | — | iSHAKE.panel |
| oRAIN | RAIN | patch | Listen to the bounded collision sum | ±5 V peak design ceiling | Decay to silence, TN isolated | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — | oRAIN.panel |
| oTICK | TICK | patch | Mark occupied collision frames, merging adjacent pulses | 0/5 V nominal | Low between events | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — | oTICK.panel |

## Calculated examples

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| ADC settling | 6.91 × 5 kΩ × 10 nF | 345.5 µs | Track step to 0.1%, ideal bucket. Leave 1 ms before accepting a new setting |
| SHAKE conversion | 4 V × 0.5 × 4096 / 3.2 | 2560 codes | 12 nominal bits. One input code represents 1.5625 mV |
| Carrier rejection | 20 log10(1 + (2π × 375000 × 10 µs)²) | 54.904077 dB | Two independent 10 kΩ × 1 nF poles. Check AM sidebands and aliases |
| Third collision energy | 0.8² | 0.64 relative | EMPTY halfway, first energy unity. CUP enabled when fitted |
| Busy frame | 96 MHz / 31.25 kHz − 8 × 240 − 640 | 512 cycles | Reserve 240 cycles per active slot and 640 for I/O and clipping. Deadline must survive all simultaneous events |
| Click duration | (8 + 48 × 0.25) / 31250 | 0.64 ms | GRAIN quarter, SIZE +2.5 V when fitted. No change in timer intervals |
| Dual supply packages | 6 × 2 + 4 + 8 × 0 + .1 × 0 + 5 × 0 | 16.0 mA | Per rail, wideband quads, low-current quads, VCA, switches and OTA respectively |
| Reference load | .625 × 3 + .063 × 2 + 1.2 | 3.201 mA | Include 20% track tolerance and reserve for bias and inverter |
| Red lamps | 3 × 2.31 | 6.93 mA | 5.01 V over 2.178 kΩ per fully raised lamp |
| Logic feed | 5.020 + 9 | 14.02 mA | 5 V loads plus regulator allowance, see engineering notes |
| Regulator minimum input | 11.3 − 14.020 × .0505 | 10.59199 V | Parallel 100 Ω arms at +1% |
| Regulator junction screen | 50 + 115 × .012 × 14.020 | 69.3476 °C | Assume full 12 V input dissipated locally. Verify assembly thermal impedance |
| Processor rack allowance | 4.5 × 65 / (11.3 × .8) + 4 | 36.356195 mA | 65 mA including I/O and divider at converter output, 80% target efficiency plus reserve |
| Positive rail | 16 + 0.8 + 3.201 + 1.2 + 6.93 + 14.02 + 36.35619 + 6 | 84.507195 mA | Packages, comparators, reference load and IQ, lamps, logic, processor and signal drive. Excludes inrush and faults |
| Negative rail | 16 + 8 | 24.0 mA | Dual packages and sink reserve |
| Hot margin | 96 − 84.50719 | 11.492805 mA | Against provisional hot hold screen. Stop if measured current consumes this reserve |

## Rejection test

Timer collisions could serialize voices, steal energy or keep a grain alive indefinitely.

Compare slot traces for one and eight, arrange all eight due in one frame, then sweep SHAKE after the deadline.

Proposed pass condition. Service every due slot in that frame, keep the sum within the digital limit, and produce no new event at or after 2 s. Require silence after filter settling.

## Allocation

182 individual parts, 125 groups. All assembly routes await confirmation.

| Package | Active channels | Parked channels | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.front.amp.1 | 1/2/3 hands/reference invert +REF to −REF, plus grounded · 7/6/5 hands/sLOAD plus wiper, minus E, drive B · 8/9/10 hands/sEMPTY plus wiper, minus E, drive B · 14/13/12 hands/sGRAIN plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/iSHAKE sense follower, local feedback · 7/6/5 send/oRAIN plus audio, unity feedback before limit · 8/9/10 send/oTICK plus audio, unity feedback before limit | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iHIT plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| handsbuffer1 | 1/2/3 TONE from + TONE wiper and − TONE unity feedback · 7/6/5 WIDTH from + WIDTH wiper and − WIDTH unity feedback · 8/9/10 LOAD from + LOAD wiper and − LOAD unity feedback · 14/13/12 EMPTY from + EMPTY wiper and − EMPTY unity feedback | — | handsbuffer1VCC, handsbuffer1VEE |
| handsbuffer2 | 1/2/3 GRAIN from + GRAIN wiper and − GRAIN unity feedback | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsbuffer2VCC, handsbuffer2VEE |
| pathbuffer1 | 1/2/3 poleA from + poleA tap and − poleA unity feedback · 7/6/5 poleB from + poleB tap and − poleB unity feedback · 8/9/10 band from + band tap and − band unity feedback · 14/13/12 RAIN from + band and − RAIN feedback divider | — | pathbuffer1VCC, pathbuffer1VEE |
| pathbuffer2 | 1/2/3 TICK from + GP9 and − TICK feedback divider | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathbuffer2VCC, pathbuffer2VEE |

## Open fields beyond assembly

| Candidate | Field | Consequence | Next test |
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
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
| RP2354B | programming | Unprogrammed control | Verify SWD access, reset and image readback |
| TS-1187A-B-A-B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for TS-1187A-B-A-B |
