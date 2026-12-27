# P112-Core · Stencil

**Proposal on physical hold. Hardware tests NOT RUN.** One population for Compact and Play.

Set all five faders to 1 V. Arm 2 and 4 for one circuit of the row, then lower the levers and move V2.

## Playing states

Disarm a written note while sliding its live reference. Prime all five slots from one complete scan. Up writes PEN on a visit, down preserves. COPY holds the resulting slot. LIVE follows the selected track during the beat.

| Event | Response |
| --- | --- |
| Timing | 20 ms minimum period, high and low each ≥2 ms. A stopped clock retains the address. Require 2 ms after accepted edge for stable outputs. Hold analog source steady through +0.5 ms. |
| Startup | Isolate, test converters, wait for stable controls. Restart after 250 ms stable rails and 10 ms low clock. Apply reset semantics on power-up. |
| Reset | Hold RST high ≥20 ms, wait ≥10 ms with CLK low after release. Cancel pending work. After release scan all five V tracks into a fresh shadow row, then publish all five together. Leave LIVE and COPY zero until visit 1. |
| Simultaneous | RST above all. Take qualified gate levels or queued requests before the same timestamp CLK. Require levers stable for 8 ms. A bouncing lever retains its preceding state. |
| Clipping | Saturate calibrated captures at 0 and 5 V. Use unipolar slow CV only. Exclude 12 V gates. After overload disconnect, reset and re-prime. |
| Inactive | Unaddressed slots retain bits. ALLOW low opens DAC switches into 1 MΩ returns. An unarmed slot ignores PEN. |
| Failure | Missing ACK, bad monitor, stale conversion or queue overflow inhibits writes and drops ALLOW and lamp/select outputs. Dead logic may leave the last value. |
| Recovery | Require explicit reset and repeat isolated converter checks before accepting another edge. |
| Impedance | Signal source ≤100 Ω into 1 MΩ. Gate shunt 100 kΩ with hysteresis. One load ≥100 kΩ and cable ≤500 pF per jack. |
| Depth with cable | Front controls and high impedance nodes, rear power and timing. 10 + 1.6 + 12 + 1.6 + 18.1 mm mated estimate plus ≈10 mm bend ≈53 mm. Engagement and cable uncertain. |
| Processing | L1–5 GPIO6–10, INK1–5 GPIO11–15, R1–5 GPIO16–20, PENEN GPIO21. CLK/RST GPIO0/1, CNV/SCK/BIT GPIO23/24/25, SDA/SCL GPIO26/27, ALLOW GPIO28, DA monitor GPIO45. 48 MHz control proposal, 2 ms update deadline, 16 KiB state budget. Use the conversion, watchdog and SWD sequence in evidence.md. No firmware. |

## Signal flow

```mermaid
flowchart LR
  V["V1–5 tracks"] --> L["Live switches"] --> Y["LIVE"]
  V --> S["Independent reset and write bank"]
  P["PEN buffer"] --> S --> Q["SAR"]
  Q --> B["Five-word prime"] -->|all or none| M["Five cells"]
  Q --> W["Write decision"] --> M --> D["DAC A ×2 · COPY"]
  I["INK1–5"] --> W
  T["CLK and RST"] --> L
  T --> S
```

### Board interfaces

```mermaid
flowchart LR
  rack["Rear · Reject reverse power"]
  time["Rear · Choose the active lane"]
  sense["Front · Condition patch inputs"]
  hand["Front · Show which lane owns the beat"]
  route["Front · Transfer the active signal"]
  out["Front · Isolate cables"]
  rack -->|"VCC, GND"| time
  rack -->|"VCC, VEE, GND, 5V"| sense
  sense -->|"protected rails and return"| out
  sense -->|"protected rails and return, PEN, 3V2"| route
  sense -->|"protected rails and return, 3V2"| hand
  sense -->|"CLK, RST"| time
  route -->|"LIVE and COPY"| out
  time -->|"3V2"| sense
  time -->|"L1, L2, L3, L4, L5"| hand
  time -->|"CNV, SCK, SDA, SCL, ALLOW, R1, R2, R3, R4, R5, PENEN"| route
  route -->|"BIT, SDA, DACheck"| time
  route -->|"ROWREF"| hand
  hand -->|"V1–5, L1–5"| route
  hand -->|"INK1, INK2, INK3, INK4, INK5"| time
```

| Block | Board | Domain | Purpose | Behavior | Topology |
| --- | --- | --- | --- | --- | --- |
| rack | Rear | power | Reject reverse power | Feed both boards from keyed ±12 V | Diodes, PTCs and reservoirs |
| time | Rear | mixed | Choose the active lane | 20 ms minimum period, high and low each ≥2 ms. A stopped clock retains the address. | Timestamped scheduler with shadow registers |
| sense | Front | mixed | Condition patch inputs | Clamp and compare gates, buffer signal tips | Grounded sleeve, normal switch, local limit and clamp |
| hand | Front | mixed | Show which lane owns the beat | Disarm a written note while sliding its live reference | Independent red lamps, linear tracks and local control nodes |
| route | Front | mixed | Transfer the active signal | Separate live and stored contours | Independent SPST scan and live banks, SAR and five registers |
| out | Front | analog | Isolate cables | LIVE and COPY | Local unity or split feedback, 1.5 kΩ series per jack |

## Front contract

| Stable ID | Print | Role | Function | Range | Normal or inactive | Load | Up / down or lamp |
| --- | --- | --- | --- | --- | --- | --- | --- |
| iCLK | CLK | input | Rising step request | 0–5 V rising logic | 0 V | 100 kΩ shunt plus hysteresis path | — |
| iRST | RST | input | High resets and wins over clock | 0–5 V, level | 0 V | 100 kΩ shunt plus hysteresis path | — |
| oCOPY | COPY | output | Post-visit register | 0–5 V | zero when inhibited | ≥100 kΩ, ≤500 pF including cable, one destination | — |
| iPEN | PEN | input | Candidate ink on every armed visit | 0–5 V | 0 V | 1 MΩ shunt, source ≤100 Ω | — |
| sV1 | V1 | unipolar fader | Live value and initial mark 1 | up 0–5 V | physical position, no detent | 10 kΩ linear | Lit while lane 1 owns the beat, independent of level |
| tINK1 | INK1 | two-state toggle | Record PEN on visit 1 | maintained ON–ON | HOLD suggested, retain lever | 10 kΩ at 3V2, up grounds sense | INK / HOLD |
| sV2 | V2 | unipolar fader | Live value and initial mark 2 | up 0–5 V | physical position, no detent | 10 kΩ linear | Lit while lane 2 owns the beat, independent of level |
| tINK2 | INK2 | two-state toggle | Record PEN on visit 2 | maintained ON–ON | HOLD suggested, retain lever | 10 kΩ at 3V2, up grounds sense | INK / HOLD |
| sV3 | V3 | unipolar fader | Live value and initial mark 3 | up 0–5 V | physical position, no detent | 10 kΩ linear | Lit while lane 3 owns the beat, independent of level |
| tINK3 | INK3 | two-state toggle | Record PEN on visit 3 | maintained ON–ON | HOLD suggested, retain lever | 10 kΩ at 3V2, up grounds sense | INK / HOLD |
| sV4 | V4 | unipolar fader | Live value and initial mark 4 | up 0–5 V | physical position, no detent | 10 kΩ linear | Lit while lane 4 owns the beat, independent of level |
| tINK4 | INK4 | two-state toggle | Record PEN on visit 4 | maintained ON–ON | HOLD suggested, retain lever | 10 kΩ at 3V2, up grounds sense | INK / HOLD |
| sV5 | V5 | unipolar fader | Live value and initial mark 5 | up 0–5 V | physical position, no detent | 10 kΩ linear | Lit while lane 5 owns the beat, independent of level |
| tINK5 | INK5 | two-state toggle | Record PEN on visit 5 | maintained ON–ON | HOLD suggested, retain lever | 10 kΩ at 3V2, up grounds sense | INK / HOLD |
| oLIVE | LIVE | output | Follow selected track between visits | 0–5 V | zero during prime | ≥100 kΩ, ≤500 pF including cable, one destination | — |

## Calculated limits

[Circuit derivation and component decisions](evidence.md#stencil) · [Common limits](evidence.md#interfaces) · [Timing](evidence.md#sampled-controls)

| Check | Expression | Calculated | Assumptions |
| --- | --- | --- | --- |
| Worked visit | COPY2 = PEN = 3 while LIVE2 can move to 0 | 3 V | Ideal values for the patch below |
| Positive rail | 6×3 + 0.025×3 + 1 + 14 + 30 + 2 + 5 | 70.075 mA | Allocated ceilings in evidence.md, no continuous faults |
| Negative magnitude | 6×3 + 0.025×3 + 5 | 23.075 mA | Includes unused sections and load allowance |
| Hot positive reserve | 96 − positive demand − 12/1.485 | 17.844 mA | One grounded short, excludes inrush and capacitive peaks |
| One output fault | 24²/1485 | 0.38788 W | Opposing rail fault, check 0.5 W derating |
| Cable pole | 1515 × 500 pF | 0.7575 µs | Fast path, verify full loop stability separately |
| Input scale | 7 × (5 × 5/6) / 65536 × 1000 | 0.44505 mV/code | After removing reference bias |
| Acquisition time | 12 × 1.01 kΩ × 10.5 nF | 127.26 µs | 200 µs wait. Test kickback and driver stability |
| DAC ideal scale | 5000 / 65536 | 0.076294 mV/code | Twofold buffer, before offset and loading |
| Paired bus reserve | 2000 − 300 − 153/0.4 − 250 | 1067.5 µs | 300 µs sample, three writes and one status read, 250 µs guards, monitors and compute |
| Prime reservation | 5 × 300 | 1500 µs | Five independent conversions, publish only after slot five |
| Double wiper loading | 5000 × 3000/(495000+3000) | 30.12 mV | During WIPE or concurrent reads, two 990 kΩ returns |

## Falsifying experiment

**Largest risk** · Reset can expose a partly refreshed row.

Interrupt the prime after each scan position. Retry at 1 V and arm only 2 and 4 with PEN at 3 V for one lap. Lower both.

**Pass condition** · COPY repeats 1/3/1/3/1 V within 50 mV. LIVE alone moves with V2. No hybrid row on restart.

## Interconnect and allocation

| From | To | Signal | Type | Pair |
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
| sense | route | PEN | buffered analog | local |
| route | out | LIVE and COPY | analog or event | local |
| time | sense | 3V2 | GPIO clamps and converter supply | link4 |
| sense | hand | 3V2 | control supply | local |
| sense | route | 3V2 | converter supply | local |
| time | hand | L1 | 3V2 output, cold low | link4 |
| time | hand | L2 | 3V2 output, cold low | link5 |
| time | hand | L3 | 3V2 output, cold low | link5 |
| time | hand | L4 | 3V2 output, cold low | link6 |
| time | hand | L5 | 3V2 output, cold low | link6 |
| time | route | CNV | 3V2 output, cold low | link7 |
| time | route | SCK | 3V2 output, cold low | link7 |
| route | time | BIT | 3V2 SAR result, MSB first | link8 |
| time | route | SDA | open drain I²C at 3V2 | link8 |
| time | route | SCL | open drain I²C at 3V2 | link9 |
| route | time | SDA | ACK and readback | link8 |
| time | route | ALLOW | 3V2 output, cold low | link9 |
| route | time | DACheck | 0–2.5 V monitor | link10 |
| route | hand | ROWREF | buffered 5 V for five tracks | local |
| hand | route | V1–5, L1–5 | wipers and live one-hot | local |
| hand | time | INK1 | active low, 1 kΩ to GPIO | link10 |
| time | route | R1 | 3V2 output, cold low | link11 |
| hand | time | INK2 | active low, 1 kΩ to GPIO | link11 |
| time | route | R2 | 3V2 output, cold low | link12 |
| hand | time | INK3 | active low, 1 kΩ to GPIO | link12 |
| time | route | R3 | 3V2 output, cold low | link13 |
| hand | time | INK4 | active low, 1 kΩ to GPIO | link13 |
| time | route | R4 | 3V2 output, cold low | link14 |
| hand | time | INK5 | active low, 1 kΩ to GPIO | link14 |
| time | route | R5 | 3V2 output, cold low | link15 |
| time | route | PENEN | 3V2 output, cold low | link15 |
| rack | sense | GND | return | link1 |
| rack | sense | GND | return | link3 |
| rack | sense | GND | return | link4 |
| rack | sense | GND | return | link5 |
| rack | sense | GND | return | link6 |
| rack | sense | GND | return | link7 |
| rack | sense | GND | return | link8 |
| rack | sense | GND | return | link9 |
| rack | sense | GND | return | link10 |
| rack | sense | GND | return | link11 |
| rack | sense | GND | return | link12 |
| rack | sense | GND | return | link13 |
| rack | sense | GND | return | link14 |
| rack | sense | GND | return | link15 |

| Package | Occupied terminals and functions | Parked | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| brain.buck | 1 buck | — | brain.buck.VIN, brain.buck.bulk |
| brain.ldo | 1 ldo | — | brain.ldo.input, brain.ldo.output |
| brain.processor | 1 processor | — | brain.processor.IO5, brain.processor.IO15, brain.processor.IO24, brain.processor.IO29, brain.processor.IO41, brain.processor.IO50, brain.processor.IO60, brain.processor.IO76, brain.processor.DV10, brain.processor.DV32, brain.processor.DV51, brain.processor.ADC59, brain.processor.USB_OTP68, brain.processor.QSPI69, brain.processor.VIN64, brain.processor.DVnear, brain.processor.DVfar, brain.processor.VREG61 |
| precision.ic | 1 reference | — | precision.ic.VCC |
| pool.Front.cmp.1 | 1/2/3 sense/iCLK plus conditioned tip, minus CREF, collector 5 V logic · 7/6/5 sense/iRST plus conditioned tip, minus CREF, collector 5 V logic | — | pool.Front.cmp.1.VCC |
| pool.Front.amp.1 | 1/2/3 route/precision invert +REF to −REF, plus grounded · 7/6/5 out/oCOPY plus CV, split feedback at tip and driver · 8/9/10 sense/iPEN sense follower, local feedback · 14/13/12 out/oLIVE plus CV, split feedback at tip and driver | — | pool.Front.amp.1.VCC, pool.Front.amp.1.VEE |
| sar16 | 3/4 PICK via MIX | — | AVDD, DVDD |
| pair | 2 COPY | 9 zero shadow, output isolated | pairBy0 |
| routeC20573271 | 1/2/3 REFBUF unity, minus at output, plus tap1 · 7/6/5 ACQ unity, minus at output, plus MIX · 8/9/10 XCOPY gain two, plus DA, minus local feedback divider · 14/13/12 ROWREF unity, minus at output, plus +REF | — | routeC20573271By0, routeC20573271By1 |
| routeC20573272 | 1/2/3 PICK unity, minus at output, plus INITBUS | 7/6/5 plus ground, local unity feedback, OUT isolated · 8/9/10 plus ground, local unity feedback, OUT isolated · 14/13/12 plus ground, local unity feedback, OUT isolated | routeC20573272By0, routeC20573272By1 |
| routemux1 | 3/1/2 XCOPY / ALLOW / COPY · 14/16/15 V1 / L1 / LIVE · 11/9/10 V1 / R1 / INITBUS · 6/8/7 V2 / L2 / LIVE | — | routemux1By0, routemux1By1 |
| routemux2 | 3/1/2 V2 / R2 / INITBUS · 14/16/15 V3 / L3 / LIVE · 11/9/10 V3 / R3 / INITBUS · 6/8/7 V4 / L4 / LIVE | — | routemux2By0, routemux2By1 |
| routemux3 | 3/1/2 V4 / R4 / INITBUS · 14/16/15 V5 / L5 / LIVE · 11/9/10 V5 / R5 / INITBUS · 6/8/7 buffered PEN / PENEN / INITBUS | — | routemux3By0, routemux3By1 |

## Separate hardware

| Category | Item | Qty |
| --- | --- | --- |
| finish | Black jack nut and silver washer | 3 |
| finish | Red jack nut and silver washer | 2 |
| finish | Lever nut, washer and 1.4 mm spacer | 5 |
| mechanical | Grounded 3U aluminium panel, 1.5 mm | 1 |
| mechanical | 12 mm insulated post | 4 |
| mechanical | Stack screw | 8 |
| mechanical | Rack screw and washer | 2 |
| lead | Keyed 10-contact ribbon | 1 |
| lead | Removable SWD lead | 1 |

## Proposed population

231 physical instances. [Expanded CSV with terminals, order evidence and gaps](P112-Core.csv) · [Full records](records.json). Count each CSV instance once.

## P112-Core · proposed population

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
| Front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 3 | iCLK.panel, iRST.panel, iPEN.panel | assembly, manufacturer evidence, model |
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
| Front | reference | REF5050AIDGKR | 0.1% initial | VIN 5.2 to 18 V, output C 1 to 50 uF, ESR ≤1.5 ohm | Texas Instruments | REF5050AIDGKR | VSSOP-8 (DGK) | C194571 | unresolved | 1 | precision.ic | assembly |
| Front | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | precision.ic.VCC | assembly |
| Front | noise filter | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | precision.noise | assembly |
| Front | output ESR | 1.2 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071R2L | 0603 | C137771 | unresolved | 1 | precision.esr | assembly |
| Front | reference reservoir | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | precision.reservoir | assembly |
| Front | reference input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | precision.input | assembly |
| Front | reference feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | precision.feedback | assembly |
| Front | inverter compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | precision.comp | assembly |
| Front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 2 | oCOPY.panel, oLIVE.panel | assembly, manufacturer evidence, model |
| Front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 2 | oCOPY.limit, oLIVE.limit | assembly |
| Front | remote feedback | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 2 | oCOPY.sense, oLIVE.sense | assembly |
| Front | local compensation | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 2 | oCOPY.fast, oLIVE.fast | assembly |
| Front | input load | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | iPEN.load | assembly |
| Front | input limit | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | iPEN.series | assembly |
| Front | low leakage clamp | BAV199 | See limits, no nominal passive tolerance | 85 V reverse, pin numbering open | Diodes Incorporated | BAV199-7-F | SOT23 | C155248 | unresolved | 1 | iPEN.clamp | assembly, pinout |
| Front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 5 | tINK1.panel, tINK2.panel, tINK3.panel, tINK4.panel, tINK5.panel | assembly, manufacturer evidence, contacts |
| Front | input pull-up | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 5 | tINK1.pull, tINK2.pull, tINK3.pull, tINK4.pull, tINK5.pull | assembly |
| Front | GPIO isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 5 | tINK1.series, tINK2.series, tINK3.series, tINK4.series, tINK5.series | assembly |
| Rear | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 15 | link1.plug, link2.plug, link3.plug, link4.plug, link5.plug, link6.plug, link7.plug, link8.plug, link9.plug, link10.plug, link11.plug, link12.plug, link13.plug, link14.plug, link15.plug | assembly, manufacturer evidence |
| Front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 15 | link1.socket, link2.socket, link3.socket, link4.socket, link5.socket, link6.socket, link7.socket, link8.socket, link9.socket, link10.socket, link11.socket, link12.socket, link13.socket, link14.socket, link15.socket | assembly, manufacturer evidence |
| Front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pool.Front.cmp.1 | assembly |
| Front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 3 | pool.Front.cmp.1.VCC, pool.Front.amp.1.VCC, pool.Front.amp.1.VEE | assembly |
| Front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pool.Front.amp.1 | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iCLKTop | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iCLKLow | assembly |
| Front | logic scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | iCLKFoot | assembly |
| Front | GPIO clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iCLKClamp | assembly, suffix |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iRSTTop | assembly |
| Front | logic scaling | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | iRSTLow | assembly |
| Front | logic scaling | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | iRSTFoot | assembly |
| Front | GPIO clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iRSTClamp | assembly, suffix |
| Front | reset low | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | L1Idle | assembly |
| Front | reset low | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | L2Idle | assembly |
| Front | reset low | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | L3Idle | assembly |
| Front | reset low | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | L4Idle | assembly |
| Front | reset low | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | L5Idle | assembly |
| Front | offset and attenuation | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | Scale0 | assembly |
| Front | offset and attenuation | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | Scale1 | assembly |
| Front | offset and attenuation | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | Scale2 | assembly |
| Front | offset and attenuation | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | Scale3 | assembly |
| Front | offset and attenuation | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | Scale4 | assembly |
| Front | offset and attenuation | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | Scale5 | assembly |
| Front | offset and attenuation | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | Scale6 | assembly |
| Front | five sixths reference | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | Ref0 | assembly |
| Front | five sixths reference | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | Ref1 | assembly |
| Front | five sixths reference | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | Ref2 | assembly |
| Front | five sixths reference | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | Ref3 | assembly |
| Front | five sixths reference | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | Ref4 | assembly |
| Front | five sixths reference | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | Ref5 | assembly |
| Front | reference isolation | 1.2 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071R2L | 0603 | C137771 | unresolved | 1 | RefIso | assembly |
| Front | reference charge | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | RefTank1 | assembly |
| Front | reference charge | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | RefTank2 | assembly |
| Front | kickback isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | AcqLimit | assembly |
| Front | charge reservoir | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | AcqTank | assembly |
| Front | SAR supply | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | AVDD | assembly |
| Front | SAR supply | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | DVDD | assembly |
| Front | capture PICK on CNV rise | 16-bit 100 kSPS single-ended SAR | INL ±2 LSB max under specified conditions | AVDD 2.7–3.6 V, DVDD 1.65–3.6 V, REF 2.5–5 V | Texas Instruments | ADS8866IDGSR | VSSOP-10 (DGS) | 296-39885-2-ND | unresolved | 1 | sar16 | assembly, application |
| Front | reset low | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | CNVIdle | assembly |
| Front | reset low | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | SCKIdle | assembly |
| Rear | idle data | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | bitBias | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pairBy0 | assembly |
| Front | pair · route | dual 16 bit DAC | See limits at operating supply and temperature | 2.7–5.5 V | Texas Instruments | DAC80502DRXR | WSON-10 (DRX) | C1880990 | unresolved | 1 | pair | assembly, application |
| Front | DAC local supply | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | DACbulk | assembly |
| Front | internal reference | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | DACfilter | assembly |
| Front | bus pull-up | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | SDAPull | assembly |
| Front | bus pull-up | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | SCLPull | assembly |
| Front | reset low | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | ALLOWIdle | assembly |
| Front | monitor isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | DATap | assembly |
| Rear | monitor charge | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | DACheckC | assembly |
| Front | gain feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | XCOPYBack | assembly |
| Front | gain return | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | XCOPYFoot | assembly |
| Front | mute return | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | COPYMute | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV1 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV1LED | assembly |
| Front | reset low | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | R1Idle | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV2 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV2LED | assembly |
| Front | reset low | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | R2Idle | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV3 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV3LED | assembly |
| Front | reset low | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | R3Idle | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV4 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV4LED | assembly |
| Front | reset low | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | R4Idle | assembly |
| Front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sV5 | assembly, lamp |
| Front | red step current | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | sV5LED | assembly |
| Front | reset low | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | R5Idle | assembly |
| Front | reset low | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | PENENIdle | assembly |
| Front | open input bias | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | initIdle | assembly |
| Front | live bias | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | liveIdle | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573271By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573271By1 | assembly |
| Front | routeC20573271 · route | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | routeC20573271 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573272By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routeC20573272By1 | assembly |
| Front | routeC20573272 · route | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | routeC20573272 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux1By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux1By1 | assembly |
| Front | routemux1 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux1 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux2By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux2By1 | assembly |
| Front | routemux2 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux2 | assembly, application |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux3By0 | assembly |
| Front | package bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | routemux3By1 | assembly |
| Front | routemux3 · route | four active-high SPST | Ron depends on rails and temperature | ±5 to ±17 V dual, 25 mA continuous channel | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | routemux3 | assembly, application |

Proposed fitted total 231

- Separate finish · 3 × Black jack nut and silver washer
- Separate finish · 2 × Red jack nut and silver washer
- Separate finish · 5 × Lever nut, washer and 1.4 mm spacer
- Separate mechanical · 1 × Grounded 3U aluminium panel, 1.5 mm
- Separate mechanical · 4 × 12 mm insulated post
- Separate mechanical · 8 × Stack screw
- Separate mechanical · 2 × Rack screw and washer
- Separate lead · 1 × Keyed 10-contact ribbon
- Separate lead · 1 × Removable SWD lead
