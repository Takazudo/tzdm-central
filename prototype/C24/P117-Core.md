# P117-Core · Needlework

Play the hat from HIT with ACC controlling level. Mute groups two and four and let END play a different drum.

**Proposed · physical hold · hardware tests NOT RUN.** [Electrical assumptions and sources](evidence.md) · [Expanded CSV](P117-Core.csv) · [Panel roles](interfaces.csv)

## Playing states

| Event | Response |
| --- | --- |
| Startup | Wait 500 ms for both rails and reference, apply RST ≥10 ms and allow 5 ms low before a fresh clock. Complete boot and eight stable scans first. Ignore held inputs until low. |
| RST high | Invalidate the period and event generation. Force HIT and END low and command ACC zero. |
| CLK ↑ | Cancel outstanding events and lower old gates. Snapshot latest stable controls. Advance through all five groups including muted ones. |
| Entry | Mute suppresses the whole group. Otherwise emit one strike on an unmeasured first beat, then N strikes from the last measured period. |
| Deadline | Set ACC first. Only a still-current event may fire HIT. Assert END with the final HIT, including a singleton. |
| Idle | Muted entries still advance. After the final group event wait without repeating and hold ACC until mute, reset or the next strike. |

20 ms…4 s measured periods, high and low ≥1 ms. Request ACC at each deadline. Finish any active frame, commit the replacement within 24 µs and allow 150 µs to settle. HIT and final END target +200 µs (0…10 µs late, never early), width 500 µs unless cancelled. RST, new CLK, deadline, then scans. Entry sees last stable snapshot. A new clock may truncate an already high pulse. Finish any active 24-bit SPI frame. Discard unstarted writes and old triggers, then send the latest first accent or zero for mute or reset after ≥2 µs SYNC high.

Clamp travel to 1…5 strikes and accent to 1.5…4.5 V on hits. Invalid periods lose prediction and restart as unmeasured. C87360 minimum load HOLD. The 4.75…5.25 V assumption for logic.ic requires evidence of 1…40 mA output at 7…20 V input under TI SLVS010X §6.7. Until then CREF, receiver margins and all +5 V timing and stress estimates remain conditional. Ignore outputs on supply loss, overload, invalid timing or missed deadlines. Watch for this failure mode — an obsolete hit escapes cancellation. Clear the fault, discharge reservoirs, restart and verify idle levels before the first clock.

## Panel contract

Mark the five REP sectors. Rest REP4 beside a boundary and mute twice with ON4. Reject a changed strike count or hidden sector mark.

| Source | Print | Function | Range | Normal | Load | Up/down or lamp |
| --- | --- | --- | --- | --- | --- | --- |
| sREP1 | REP1 | Choose group size · stage 1 | 1…5 in five marked sectors | As set, up increases | 10 kΩ track | Red meter follows setting, dark at foot |
| sREP2 | REP2 | Choose group size · stage 2 | 1…5 in five marked sectors | As set, up increases | 10 kΩ track | Red meter follows setting, dark at foot |
| sREP3 | REP3 | Choose group size · stage 3 | 1…5 in five marked sectors | As set, up increases | 10 kΩ track | Red meter follows setting, dark at foot |
| sREP4 | REP4 | Choose group size · stage 4 | 1…5 in five marked sectors | As set, up increases | 10 kΩ track | Red meter follows setting, dark at foot |
| sREP5 | REP5 | Choose group size · stage 5 | 1…5 in five marked sectors | As set, up increases | 10 kΩ track | Red meter follows setting, dark at foot |
| tON1 | ON1 | Up play the latched count. Down skip this group while consuming its beat · stage 1 | Up grounded, down open | Maintained position | 10 kΩ pull-up | ON / OFF |
| tON2 | ON2 | Up play the latched count. Down skip this group while consuming its beat · stage 2 | Up grounded, down open | Maintained position | 10 kΩ pull-up | ON / OFF |
| tON3 | ON3 | Up play the latched count. Down skip this group while consuming its beat · stage 3 | Up grounded, down open | Maintained position | 10 kΩ pull-up | ON / OFF |
| tON4 | ON4 | Up play the latched count. Down skip this group while consuming its beat · stage 4 | Up grounded, down open | Maintained position | 10 kΩ pull-up | ON / OFF |
| tON5 | ON5 | Up play the latched count. Down skip this group while consuming its beat · stage 5 | Up grounded, down open | Maintained position | 10 kΩ pull-up | ON / OFF |
| iCLK | CLK | Start the next group and discard its predecessor | 0…5 V, low ≤0.8, high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ sense | — |
| iRST | RST | Cancel activity and return to first entry | 0…5 V, low ≤0.8, high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ sense | — |
| oHIT | HIT | Each strike | 0/3.2 V | Low between events | ≥100 kΩ, ≤1 nF | — |
| oACC | ACC | Latched accent for each strike | 0…4.5 V | Hold last accent, zero on mute or reset | ≥100 kΩ, ≤1 nF | — |
| oEND | END | Mark final strike only | 0/3.2 V | Low between events | ≥100 kΩ, ≤1 nF | — |

## Signal flow

```mermaid
flowchart LR
    rack["engine · rack · power"]
    hands["front · hands · mixed"]
    time["engine · time · mixed"]
    path["engine · path · analog"]
    send["front · send · analog"]
    rack -->|"power · VCC, 5V, GND"| time
    rack -->|"power · VCC, VEE, 5V, GND"| path
    rack -->|"protected supply · VCC, VEE, GND, 5V, CREF"| hands
    hands -->|"supply · VCC, VEE, GND"| send
    time -->|"logic supply · 3V2"| hands
    hands -->|"collector at 5 V · CLK, RST"| time
    hands -->|"contact sense · ON1, ON2, ON3, ON4, ON5"| time
    hands -->|"buffered control · REP1, REP2, REP3, REP4, REP5"| path
    path -->|"analog level · ACC"| send
    time -->|"gate or pulse · HIT, END"| send
    time -->|"local supply · 3V2, GND"| path
    path -->|"0…2.5 V ADC · five samples"| time
    time -->|"3V2 SPI · SCLK, SYNC, SDIN"| path
```

| Block | Purpose | Action | Implementation | Parts |
| --- | --- | --- | --- | --- |
| rack | Protect rack and set threshold | Filter both rails, derive +5 V and CREF | Keyed input, Schottkys, PTCs, reservoirs, linear supply and divider | 16 |
| hands | Read REP1, REP2, REP3, REP4, REP5, ON1, ON2, ON3, ON4, ON5, CLK, RST | Isolate the tracks and condition incoming edges | Switched normals, reference, meter feedback and receivers | 72 |
| time | Qualify events and prioritize reset | 20 ms…4 s measured periods, high and low ≥1 ms. Request ACC at each deadline. Finish any active frame, commit the replacement within 24 µs and allow 150 µs to settle. HIT and final END target +200 µs (0…10 µs late, never early), width 500 µs unless cancelled. | Controller, buck, LDO, crystal, ADC and SWD | 66 |
| path | Read counts and set accent before HIT | Latch sector levels and prepare one amplitude per event | Five filtered ADC inputs, dual SPI DAC with A at gain two | 35 |
| send | Drive HIT, ACC, END | Isolate cables and feed back slow levels | Separate OPA4197 sections, series limits, remote sense for CV | 11 |

Normalize calibrated endpoints, split travel at 20, 40, 60 and 80%, and retain the previous sector within ±32 ADC codes of each boundary. Require four matching ADC observations to cross a boundary. Keep updating each count while muted. Latch ON and REP at entry. For N>1 number strikes j from zero. Use ACC = 4.5 − 3j/(N−1) V, with a single stroke always at 4.5 V.

**Serial ownership.** Generation-tag each pending write, trigger and clear. RST or CLK cancels all unstarted old work, including the trigger for a preloaded strike. Before launching a frame or strobe check for newer captured CLK or RST through that tick. Clear old gates within the 10 µs service allowance. A single bus owner always finishes the active 24-bit frame, even during panel reset. Its obsolete voltage may briefly appear on ACC without a new strike. Replace the waiting command with the new first accent or zero on mute or reset. Reserve 2 µs SYNC high between back-to-back frames, including arbitration. When already idle, credit the elapsed high time. At 4 MHz use 125 ns setup to the first falling edge and 125 ns hold after the 24th before SYNC rises to commit.

**Interruption check.** For a 100 ms five-hit group interrupted at 80.001 ms, finish 80.000…80.006 ms. With immediate service, replace at 80.008…80.014 ms, settle by 80.164 ms, suppress the old 80.200 ms strike and target 80.201 ms if enabled. Budget 150 µs from replacement commit through gain and cable. Require gain-two output before the limiter within 12 mV of command and tip within 100 mV into 100 kΩ and 1 nF. This settling limit needs measurement. Suppress HIT and END on scheduling overrun and restart.

**Strike pattern.** Reject free-running subdivisions because an accelerated beat would inherit them. Place deadlines at jT/N.

Rack only. RP2354B GP4 CLK and GP5 RST, 12 MHz crystal, proposed 48 MHz system and 1 MHz timestamps. Allow 480 cycles per 10 µs event service and reject jitter over 10 µs. Reserve ≤256 KiB of 2 MB stacked flash and ≤16 KiB of 520 kB SRAM including 16 × 16-byte event records. Power via 4.49 V buck and 3.208 V LDO, filtered ADC and internal core supply. Scan 12-bit ADC at 24 ksamples/s aggregate, discard first after each change. Retain ≥2 kHz/channel. Sample contacts at 1 kHz, require eight matching scans. Unused inputs get defined pulls. RUN resets, BOOT held on reset enters recovery. Verify image over target-compatible SWD. No USB power or firmware here. GP40…44 REP1…5, GP8…12 ON1…5, GP6 HIT, GP7 END. GP18 SCLK, GP19 SDIN and GP17 SYNC. Use only five ADC inputs. DAC on 3V2, internal 2.5 V with REF-DIV and gain two, external gain two. At 4 MHz allow 6 µs per 24-bit frame plus settling. At most one active frame and one replaceable pending command. Ordinary closest warped strokes are 1.6 ms apart. Allow an extra zero or replacement write on cancellation.

## Calculated checks

| Check | Expression | Result | Assumptions |
| --- | --- | --- | --- |
| Played count | 1+0+3+0+5 | 9 hits/lap | Measured tempo, second and fourth muted |
| Spacing floor | 20/5 | 4 ms | Shortest supported beat, five events |
| Latest commit | 10 + 6 + 2 + 6 | 24 µs | Service, full outstanding frame, SYNC high, replacement frame. No other SPI users |
| Lead remaining | 200 − 24 − 150 | 26 µs | Worst commit plus conditional loaded settling limit |
| Loaded ACC | 4.5 × 100/101.5 | 4.433498 V | Nominal tip at strongest strike, 2.25 V DAC A into gain two |
| Accent code | round(V × 65536/5) | 58982 codes | First of five, ordinary order, ideal gain two |
| C87360 static subtotal | 5/(20+10) + 2 × 5/(4.7+10+20) | 0.454851 mA | Hold CLK, RST high together after startup. Nominal 5 V, kΩ. Count only the CREF divider and released GPIO divider paths. Other DC contributions lack a demonstrated floor. Minimum load HOLD. |
| Lamp ceiling | 5 × 2.31 | 11.55 mA | All red meters, 5.01 V / 2178 Ω rounded up |
| Reference load | 5 × 0.627 + 0 × 0.063 + 1.1 | 4.235 mA | −20% track tolerance, inverter and other loads. DEC driven by ENV |
| Logic feed | 7 + 2 × 1.13 + 0 × 0.54 + 3 | 12.26 mA | Input budget with IQ, sinking pull-ups, threshold and switching reserve. Cannot establish minimum output current |
| Positive rail | 36 + 1 + 12.26 + 4.235 + 11.55 + 20 + 1.2 + 6 | 92.245 mA | Op amps, mux and OTA, comparators, logic, reference load, lamps, processor chain, REF IQ and other loads |
| Negative rail | 36 + 8 | 44.0 mA | Amplifiers and switch allowance plus sinking reserve. Magnitude |

## Rejection test · NOT RUN

An obsolete hit escapes cancellation. After warm-up use 1…5, mute 2 and 4, then halve the period during five. Nine HIT and three END per steady lap. No stale HIT or END after the new edge. An active frame may finish silently.

## Board crossings

Keep raw wipers and tip feedback on front, high impedance stores, timing and converter inputs on engine. Cross via buffers or defined logic levels. Two boards. Allow 10 mm front offset and 12 mm posts, approximately 43.3 mm to mated power and 53 mm with bend. Reserve 5 mm extra until tested.

| Direction | Plug | Socket | Pins 1–3, trailing unused open |
| --- | --- | --- | --- |
| rack → hands | mate2.plug | mate2.socket | VCC, VEE, GND |
| rack → hands | mate5.plug | mate5.socket | 5V, CREF |
| time → hands | mate8.plug | mate8.socket | 3V2 |
| hands → time | mate9.plug | mate9.socket | CLK, RST |
| hands → time | mate11.plug | mate11.socket | ON1, ON2, ON3 |
| hands → time | mate14.plug | mate14.socket | ON4, ON5 |
| hands → path | mate16.plug | mate16.socket | REP1, REP2, REP3 |
| hands → path | mate19.plug | mate19.socket | REP4, REP5 |
| path → send | mate21.plug | mate21.socket | ACC |
| time → send | mate22.plug | mate22.socket | HIT, END |

## Package assignments

| Instance | Part | Used | Parked | Bypass |
| --- | --- | --- | --- | --- |
| logic.ic | UA78L05ACDR | 1 · logic | — | logic.ic.input, logic.ic.output |
| reference.ic | REF5050AIDGKR | 1 · reference | — | reference.ic.VCC |
| cpu.buck | TPS562208DDCR | 1 · buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | AP7365-WG-7 | 1 · ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | RP2354B | 1 · processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.front.amp.1 | OPA4197IPWR | 1/2/3 · hands/reference invert +REF to −REF, plus grounded, 7/6/5 · hands/sREP1 plus wiper, minus E, drive B, 8/9/10 · hands/sREP2 plus wiper, minus E, drive B, 14/13/12 · hands/sREP3 plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | OPA4197IPWR | 1/2/3 · hands/sREP4 plus wiper, minus E, drive B, 7/6/5 · hands/sREP5 plus wiper, minus E, drive B, 8/9/10 · send/oHIT plus audio, unity feedback before limit, 14/13/12 · send/oACC plus audio, unity feedback before limit | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | OPA4197IPWR | 1/2/3 · send/oEND plus audio, unity feedback before limit | 7/6/5 · unity feedback to minus, plus at ground, output isolated, 8/9/10 · unity feedback to minus, plus at ground, output isolated, 14/13/12 · unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| pool.front.cmp.1 | LM393BIPWR | 1/2/3 · hands/iCLK plus conditioned tip, minus CREF, collector 5 V logic, 7/6/5 · hands/iRST plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| dac | DAC80502DRXT | 2 · A drives gain two | 9 · B powered down, output isolated | supply |
| handsamp1 | OPA4197IPWR | 1/2/3 · REP1 buffer from + REP1 wiper and − REP1 buffer unity feedback, 7/6/5 · REP2 buffer from + REP2 wiper and − REP2 buffer unity feedback, 8/9/10 · REP3 buffer from + REP3 wiper and − REP3 buffer unity feedback, 14/13/12 · REP4 buffer from + REP4 wiper and − REP4 buffer unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | OPA4197IPWR | 1/2/3 · REP5 buffer from + REP5 wiper and − REP5 buffer unity feedback | 7/6/5 · Ground plus, feedback minus, output isolated, 8/9/10 · Ground plus, feedback minus, output isolated, 14/13/12 · Ground plus, feedback minus, output isolated | handsamp2VCC, handsamp2VEE |
| pathamp1 | OPA4197IPWR | 1/2/3 · ACC from + DAC A and − gain tap | 7/6/5 · Ground plus, feedback minus, output isolated, 8/9/10 · Ground plus, feedback minus, output isolated, 14/13/12 · Ground plus, feedback minus, output isolated | pathamp1VCC, pathamp1VEE |

## P117-Core · proposed population

Physical hold. Hardware tests NOT RUN. One instrument, either front.

| Board | Role | Value | Tolerance | Rating | Manufacturer | MPN | Package | Code | Route | Qty | Instances | Open fields |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| engine | shrouded power | IDC2.54-01-05PZS | See limits, no nominal passive tolerance | 3 A family, key and exact drawing open | XUNPU | IDC2.54-01-05PZS | 2x5 shrouded header, 2.54 mm (THT) | C7501626 | unresolved | 1 | power.bus | assembly, manufacturer evidence, key |
| engine | series protection | SS14 | See limits, no nominal passive tolerance | 40 V VRRM, 1 A average subject to thermal conditions | Vishay | SS14-E3/61T | SMA (DO-214AC) | C47460 | unresolved | 2 | power.VCCD, power.VEED | assembly |
| engine | PTC | 160mA 30V PTC | See limits, no nominal passive tolerance | 30 V, hold 120 mA at 50 C still air (mirror) | Littelfuse | 1206L016WR | 1206 | C151161 | unresolved | 2 | power.VCCF, power.VEEF | assembly, manufacturer evidence |
| engine | bulk | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 2 | power.VCCC, power.VEEC | assembly |
| engine | regulator filter | 100 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100RL | 0603 | C105588 | unresolved | 1 | logic.filter | assembly |
| engine | logic | UA78L05ACDR | 4.75 to 5.25 V under rated conditions | 7 to 20 V in, 100 mA ceiling before thermal limits | Texas Instruments | UA78L05ACDR | SOIC-8 (D) | C87360 | unresolved | 1 | logic.ic | assembly |
| engine | local bypass | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | logic.ic.input | assembly |
| engine | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 4 | logic.ic.output, cpu.buck.bulk, cpu.ldo.input, cpu.ldo.output | assembly |
| engine | threshold upper | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | threshold.top | assembly |
| engine | threshold lower | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | threshold.foot | assembly |
| engine | threshold filter | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | threshold.filter | assembly |
| front | reference | REF5050AIDGKR | 0.1% initial | VIN 5.2 to 18 V, output C 1 to 50 uF, ESR ≤1.5 ohm | Texas Instruments | REF5050AIDGKR | VSSOP-8 (DGK) | C194571 | unresolved | 1 | reference.ic | assembly |
| front | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | reference.ic.VCC | assembly |
| front | noise filter | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | reference.noise | assembly |
| front | output ESR | 1.2 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071R2L | 0603 | C137771 | unresolved | 1 | reference.esr | assembly |
| front | reference reservoir | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | reference.reservoir | assembly |
| front | reference input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | reference.input | assembly |
| front | reference feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | reference.feedback | assembly |
| front | inverter compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | reference.comp | assembly |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 5 | sREP1.panel, sREP2.panel, sREP3.panel, sREP4.panel, sREP5.panel | assembly, lamp |
| front | lamp current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 5 | sREP1.sense, sREP2.sense, sREP3.sense, sREP4.sense, sREP5.sense | assembly |
| front | lamp return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 5 | sREP1.reverse, sREP2.reverse, sREP3.reverse, sREP4.reverse, sREP5.reverse | assembly, manufacturer evidence |
| front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 5 | tON1.panel, tON2.panel, tON3.panel, tON4.panel, tON5.panel | assembly, manufacturer evidence, contacts |
| front | input pull-up | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 5 | tON1.pull, tON2.pull, tON3.pull, tON4.pull, tON5.pull | assembly |
| front | GPIO isolation | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 5 | tON1.series, tON2.series, tON3.series, tON4.series, tON5.series | assembly |
| front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 2 | iCLK.panel, iRST.panel | assembly, manufacturer evidence, model |
| front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.load, iRST.load | assembly |
| front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.series, iRST.series | assembly |
| front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 2 | iCLK.clamp, iRST.clamp | assembly, suffix |
| front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 2 | iCLK.hyst, iRST.hyst | assembly |
| front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 2 | iCLK.pull, iRST.pull | assembly |
| front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 3 | oHIT.panel, oACC.panel, oEND.panel | assembly, manufacturer evidence, model |
| front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 3 | oHIT.limit, oACC.limit, oEND.limit | assembly |
| engine | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 5 | mate2.plug, mate5.plug, mate8.plug, mate21.plug, mate22.plug | assembly, manufacturer evidence |
| front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 5 | mate2.socket, mate5.socket, mate8.socket, mate21.socket, mate22.socket | assembly, manufacturer evidence |
| front | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 5 | mate9.plug, mate11.plug, mate14.plug, mate16.plug, mate19.plug | assembly, manufacturer evidence |
| engine | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 5 | mate9.socket, mate11.socket, mate14.socket, mate16.socket, mate19.socket | assembly, manufacturer evidence |
| engine | bus isolation | 10u 1.95A | 20% | 1.5 A RMS, 1.95 A saturation | Changjiang Microelectronics Tech | FNR4030S100MT | SMD,4x4mm | C167879 | unresolved | 1 | cpu.filter | assembly, manufacturer evidence |
| engine | enable upper | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | cpu.en1 | assembly |
| engine | enable lower | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | unresolved | 1 | cpu.en2 | assembly |
| engine | buck | TPS562208 | See limits, no nominal passive tolerance | VIN 4.5 to 17 V, TJ ≤125 C | Texas Instruments | TPS562208DDCR | SOT-6 | C91301 | unresolved | 1 | cpu.buck | assembly |
| engine | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | cpu.buck.VIN | assembly |
| engine | bootstrap | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | cpu.bootcap | assembly |
| engine | buck energy | 4.7u 2.9A | 20% | 2.0 A RMS, 2.9 A saturation | Changjiang Microelectronics Tech | FNR4030S4R7MT | SMD,4x4mm | C167874 | unresolved | 1 | cpu.coil | assembly, manufacturer evidence |
| engine | buck reservoir | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 3 | cpu.out0, cpu.out1, cpu.out2 | assembly |
| engine | buck upper | 48.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0748K7L | 0603 | C165749 | unresolved | 1 | cpu.fb1 | assembly |
| engine | buck lower | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | cpu.fb2 | assembly |
| engine | reverse feed isolation | SS14 | See limits, no nominal passive tolerance | 40 V VRRM, 1 A average subject to thermal conditions | Vishay | SS14-E3/61T | SMA (DO-214AC) | C47460 | unresolved | 1 | cpu.isolate | assembly |
| engine | ldo | AP7365-ADJ | 2% reference | VIN 2 to 6 V, 600 mA ceiling before thermal limits | Diodes Incorporated | AP7365-WG-7 | SOT-25 | C264087 | unresolved | 1 | cpu.ldo | assembly |
| engine | LDO upper | 3.01k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD073K01L | 0603 | C705772 | unresolved | 1 | cpu.adj1 | assembly |
| engine | LDO lower | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | cpu.adj2 | assembly |
| engine | ADC isolation | 10 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710RL | 0603 | C109318 | unresolved | 1 | cpu.adc | assembly |
| engine | ADC reservoir | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 2 | cpu.adc0, cpu.adc1 | assembly |
| engine | processor | RP2354B | See limits, no nominal passive tolerance | IOVDD 3.63 V and DVDD 1.21 V absolute maxima, ADC 0 to ADC_AVDD | Raspberry Pi | RP2354B | QFN-80-EP(10x10) | C39843328 | unresolved | 1 | cpu.processor | assembly, programming |
| engine | local bypass | 100n 16V X7R | 10% | 16 V | YAGEO | CC0402KRX7R7BB104 | 0402 | C60474 | unresolved | 14 | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69 | assembly |
| engine | local bypass | 4.7u 10V X5R | 20% | 10 V | Samsung Electro-Mechanics | CL05A475MP5NRNC | 0402 | C23733 | unresolved | 4 | cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 | assembly |
| engine | core converter | 3.3u 2.4A | 20% | 2.1 A RMS, 2.4 A saturation | Abracon | AOTA-B201610S3R3-101-T | 0806 | C42411119 | unresolved | 1 | cpu.core | assembly |
| engine | VREG isolation | 33 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-0733RL | 0402 | C138002 | unresolved | 1 | cpu.vreg | assembly |
| engine | reference crystal | 12MHz 10pF | 30 ppm initial plus 30 ppm stability | 10 pF load, ESR ≤50 ohm, 200 uW max drive | Abracon | ABM8-272-T3 | SMD3225-4P | C20625731 | unresolved | 1 | cpu.clock | assembly |
| engine | crystal drive | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | cpu.drive | assembly |
| engine | crystal load | 15p 50V C0G | 5% | 50 V | YAGEO | CC0402JRNPO9BN150 | 0402 | C106997 | unresolved | 2 | cpu.XIN, cpu.XTAL | assembly |
| engine | reset pull-up | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | cpu.pull | assembly |
| engine | button series | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 2 | cpu.RUNR, cpu.BOOTR | assembly |
| engine | RUN service | TS-1187A | See limits, no nominal passive tolerance | 12 V 50 mA mirror | XKB Connection | TS-1187A-B-A-B | SMD-4P,5.1x5.1mm | C318884 | unresolved | 1 | cpu.RUN | assembly, manufacturer evidence |
| engine | BOOT service | TS-1187A | See limits, no nominal passive tolerance | 12 V 50 mA mirror | XKB Connection | TS-1187A-B-A-B | SMD-4P,5.1x5.1mm | C318884 | unresolved | 1 | cpu.BOOT | assembly, manufacturer evidence |
| engine | programming header | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 1 | cpu.swd | assembly, manufacturer evidence |
| front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 3 | pool.front.amp.1, pool.front.amp.2, pool.front.amp.3 | assembly |
| front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 7 | pool.front.amp.1.VCC, pool.front.amp.1.VEE, pool.front.amp.2.VCC, pool.front.amp.2.VEE, pool.front.amp.3.VCC, pool.front.amp.3.VEE, pool.front.cmp.1.VCC | assembly |
| front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pool.front.cmp.1 | assembly |
| engine | REP1 buffer to sample | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | REP1Top | assembly |
| engine | REP1 sample to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | REP1Bottom | assembly |
| engine | REP1 sample to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | REP1Bucket | assembly |
| engine | ADC guard | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | REP1Clamp | assembly, suffix |
| engine | REP2 buffer to sample | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | REP2Top | assembly |
| engine | REP2 sample to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | REP2Bottom | assembly |
| engine | REP2 sample to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | REP2Bucket | assembly |
| engine | ADC guard | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | REP2Clamp | assembly, suffix |
| engine | REP3 buffer to sample | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | REP3Top | assembly |
| engine | REP3 sample to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | REP3Bottom | assembly |
| engine | REP3 sample to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | REP3Bucket | assembly |
| engine | ADC guard | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | REP3Clamp | assembly, suffix |
| engine | REP4 buffer to sample | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | REP4Top | assembly |
| engine | REP4 sample to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | REP4Bottom | assembly |
| engine | REP4 sample to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | REP4Bucket | assembly |
| engine | ADC guard | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | REP4Clamp | assembly, suffix |
| engine | REP5 buffer to sample | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | REP5Top | assembly |
| engine | REP5 sample to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | REP5Bottom | assembly |
| engine | REP5 sample to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | REP5Bucket | assembly |
| engine | ADC guard | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | REP5Clamp | assembly, suffix |
| engine | CLK collector to logic input | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | CLKTop | assembly |
| engine | CLK logic input to GND | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | CLKBottom | assembly |
| engine | Logic guard | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | CLKClamp | assembly, suffix |
| engine | RST collector to logic input | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | RSTTop | assembly |
| engine | RST logic input to GND | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | RSTBottom | assembly |
| engine | Logic guard | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | RSTClamp | assembly, suffix |
| engine | HIT GPIO to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | HITQuiet | assembly |
| engine | END GPIO to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | ENDQuiet | assembly |
| engine | DAC VDD to AGND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | supply | assembly |
| engine | DAC VDD to AGND | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | bulk | assembly |
| engine | VREFIO to AGND | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | internal | assembly |
| engine | SYNC to 3V2 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | SYNCIdle | assembly |
| engine | SDIN to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | SDINIdle | assembly |
| engine | SCLK to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | SCLKIdle | assembly |
| engine | ACC to gain tap | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | gainHi | assembly |
| engine | gain tap to GND | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | gainLo | assembly |
| engine | Accent level | Dual 16-bit voltage DAC | Conversion limits by parameter | 2.7…5.5 V | Texas Instruments | DAC80502DRXT | WSON-10 (DRX) | C2861168 | unresolved | 1 | dac | assembly |
| front | handsamp1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsamp1VCC | assembly |
| front | handsamp1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsamp1VEE | assembly |
| front | amp sections | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | handsamp1 | assembly |
| front | handsamp2 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsamp2VCC | assembly |
| front | handsamp2 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsamp2VEE | assembly |
| front | amp sections | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | handsamp2 | assembly |
| engine | pathamp1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp1VCC | assembly |
| engine | pathamp1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp1VEE | assembly |
| engine | amp sections | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pathamp1 | assembly |

Proposed fitted total 200

- Separate finish · 2 × Black jack nuts
- Separate finish · 3 × Red jack nuts
- Separate finish · 5 × Silver 6 × 9 × 0.5 mm washers
- Separate finish · 5 × Toggle nut sets
- Separate finish · 5 × Toggle washers
- Separate finish · 5 × 1.4 mm toggle spacers
- Separate mechanical · 1 × Grounded 3U panel, selected alternative only
- Separate mechanical · 4 × 12 mm M3 loose stack posts
- Separate mechanical · 8 × M3 stack fasteners
- Separate mechanical · 2 × Rack fasteners, two diagonal
- Separate lead · 1 × Keyed rack power ribbon
