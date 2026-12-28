# P118-Core · Bowline

Patch NEAR to a bell. Raise GL3 until a distant third note becomes a passing bend between two equal notes and a fourth.

**Proposed · physical hold · hardware tests NOT RUN.** [Electrical assumptions and sources](evidence.md) · [Expanded CSV](P118-Core.csv) · [Panel roles](interfaces.csv)

## Playing states

| Event | Response |
| --- | --- |
| Startup | Wait 500 ms for both rails and reference, apply RST ≥10 ms and allow 5 ms low before a fresh clock. RC readiness, reset-dominant request registers and counter at Q0. Keep external gates low during power-up. |
| RST high | Disconnect both banks, drain ramp, clear arrival memory and inhibit NEAR. |
| CLK ↑ | Clear arrived and blank both four-way banks while the address changes. |
| Decoded | Enable matching V and GL. RAW jumps and the integrator follows. Defer comparison through the guard. |
| Inside band | Set arrived once, including equality at rearm. Subsequent entries cannot fire before the next clock. |
| Idle | Both outputs start low. Between clocks track changes to the selected controls. A visit already marked cannot emit again. |

Period ≥5 ms, both levels ≥1 ms. Select after decode settles. Enable band test about 10 µs after the 262 µs guard. NEAR nominally 700 µs. A new guard truncates an unfinished pulse to rearm the timer. RST wins, then address blanking, then any fast track, then compare. Clear old arrival even if the target is unchanged.

Track endpoints bound the target. The steering amplifier deliberately limits in flight. Check recovery and reject a stuck rail. C87360 minimum load HOLD. The 4.75…5.25 V assumption for logic.ic requires evidence of 1…40 mA output at 7…20 V input under TI SLVS010X §6.7. Until then CREF, receiver margins and all +5 V timing and stress estimates remain conditional. Ignore outputs on supply loss, overload, invalid timing or missed deadlines. Watch for this failure mode — equality fails to rearm. Clear the fault, discharge reservoirs, restart and verify idle levels before the first clock.

## Panel contract

Cable all three outputs. At maximum V2, trim GL2 across the missed-bell boundary. Reject any change to V2.

| Source | Print | Function | Range | Normal | Load | Up/down or lamp |
| --- | --- | --- | --- | --- | --- | --- |
| kGL1 | GL1 | Slow the glide into destination · stage 1 | 0…5 V command | As set, clockwise increases, no detent | 100 kΩ track | — |
| kGL2 | GL2 | Slow the glide into destination · stage 2 | 0…5 V command | As set, clockwise increases, no detent | 100 kΩ track | — |
| kGL3 | GL3 | Slow the glide into destination · stage 3 | 0…5 V command | As set, clockwise increases, no detent | 100 kΩ track | — |
| kGL4 | GL4 | Slow the glide into destination · stage 4 | 0…5 V command | As set, clockwise increases, no detent | 100 kΩ track | — |
| sV1 | V1 | Set the destination voltage · stage 1 | 0…5 V | As set, up increases | 10 kΩ track | Red meter follows setting, dark at foot |
| sV2 | V2 | Set the destination voltage · stage 2 | 0…5 V | As set, up increases | 10 kΩ track | Red meter follows setting, dark at foot |
| sV3 | V3 | Set the destination voltage · stage 3 | 0…5 V | As set, up increases | 10 kΩ track | Red meter follows setting, dark at foot |
| sV4 | V4 | Set the destination voltage · stage 4 | 0…5 V | As set, up increases | 10 kΩ track | Red meter follows setting, dark at foot |
| iCLK | CLK | Select the next target and speed | 0…5 V, low ≤0.8, high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ sense | — |
| iRST | RST | Cancel activity and return to first entry | 0…5 V, low ≤0.8, high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ sense | — |
| oRAW | RAW | Selected target without glide | 0…5 V nominal | Track selected V | ≥100 kΩ, ≤10 nF | — |
| oBOW | BOW | Moving voltage | 0…5 V nominal | Chase RAW | ≥100 kΩ, ≤10 nF | — |
| oNEAR | NEAR | First entry into the arrival band this visit | 0/5 V | Low between events | ≥100 kΩ, ≤1 nF | — |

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
    hands -->|"collector at 5 V · CLK, RST"| time
    hands -->|"buffered control · GL1, GL2, GL3, GL4, V1, V2, V3, V4"| path
    hands -->|"precision reference · +REF"| path
    path -->|"analog level · RAW, BOW"| send
    time -->|"gate or pulse · NEAR"| send
    path -->|"open collectors pulled to 5 V · above, below"| time
    time -->|"5 V logic · STOP, operate, four paired selects"| path
```

| Block | Purpose | Action | Implementation | Parts |
| --- | --- | --- | --- | --- |
| rack | Protect rack and set threshold | Filter both rails, derive +5 V and CREF | Keyed input, Schottkys, PTCs, reservoirs, linear supply and divider | 16 |
| hands | Read GL1, GL2, GL3, GL4, V1, V2, V3, V4, CLK, RST | Isolate the tracks and condition incoming edges | Switched normals, reference, meter feedback and receivers | 57 |
| time | Qualify events and prioritize reset | Period ≥5 ms, both levels ≥1 ms. Select after decode settles. Enable band test about 10 µs after the 262 µs guard. NEAR nominally 700 µs. A new guard truncates an unfinished pulse to rearm the timer. | Decoded counter, D registers, one-shots and Schmitt gates | 50 |
| path | Follow selected destination and detect arrival | Select target and speed together. BOW keeps following RAW. A separate latch lets NEAR pulse only on the first in-band result per visit | Two four-way switch banks, OTA, steering amplifier and dual threshold detector | 60 |
| send | Drive RAW, BOW, NEAR | Isolate cables and feed back slow levels | Separate OPA4197 sections, series limits, remote sense for CV | 12 |

GL sees 1 kΩ plus the switch into 1 MΩ, losing ≤7.0 mV at 5 V for RON ≤400 Ω. A 10 nF target store bridges the decode break instead of dropping RAW to zero. Allow 102 µs for 0.1% acquisition at 1.401 kΩ and 10.5 nF. A grounded reset switch drains it. The command inverter multiplies GL by −151/100. Assume the OTA bias terminal at VEE+1.4 V, then Iabc ≈ (9.9−1.51 GL)/37.4k. Steering compares RAW to MOVE, divides ±10 V by 101, and drives the OTA into 2.2 kΩ then 200 nF. Feedback before the resistor provides damping. At 63 µA the final IR region spans about 139 mV with a 440 µs time constant. Check saturation recovery and phase margin. Expect downward motion to mirror upward motion. Two comparators test (BOW+r)/2 > RAW/2 and (RAW+r)/2 > BOW/2 with equal 51 kΩ arms. The latch prevents chatter from counting twice. A low unmasked comparator alone would miss equal neighbours. The 1 MΩ and 10 kΩ divider gives r=5/101 V.

## Calculated checks

| Check | Expression | Result | Assumptions |
| --- | --- | --- | --- |
| Slow current | (9.9−1.51×5)/37.4k | 62.834225 µA | Nominal full GL, neglect switch loss |
| Minimum slow crossing time | 200 nF × 5 V / 62.83 µA | 15.915964 ms | Ideal current ceiling, far step, before tail |
| Arrival radius | 5/101 | 0.049505 V | Nominal, widest control if present |
| C87360 static subtotal | 5/(20+10) | 0.166667 mA | Hold CLK, RST high together after startup. Reset makes RAW and BOW equal, releasing both window collectors. Nominal 5 V, kΩ. Count only the CREF divider. Other DC contributions lack a demonstrated floor. Minimum load HOLD. |
| Lamp ceiling | 4 × 2.31 | 9.24 mA | All red meters, 5.01 V / 2178 Ω rounded up |
| Reference load | 4 × 0.627 + 4 × 0.063 + 1.1 | 3.86 mA | −20% track tolerance, inverter and other loads. DEC driven by ENV |
| Logic feed | 7 + 2 × 1.13 + 2 × 0.54 + 3 | 13.34 mA | Input budget with IQ, sinking pull-ups, threshold and switching reserve. Cannot establish minimum output current |
| Positive rail | 41.15 + 2 + 13.34 + 3.86 + 9.24 + 0 + 1.2 + 6 | 76.79 mA | Op amps, mux and OTA, comparators, logic, reference load, lamps, processor chain, REF IQ and other loads |
| Negative rail | 41.15 + 8 | 49.15 mA | Amplifiers and switch allowance plus sinking reserve. Magnitude |

## Rejection test · NOT RUN

Equality fails to rearm. Use two 0 V steps followed by 5 V at full GL3 and 5 ms beats. One NEAR on each equal visit and none at the distant third step.

## Board crossings

Keep raw wipers and tip feedback on front, high impedance stores, timing and converter inputs on engine. Cross via buffers or defined logic levels. Two boards. Allow 10 mm front offset and 12 mm posts, approximately 43.3 mm to mated power and 53 mm with bend. Reserve 5 mm extra until tested.

| Direction | Plug | Socket | Pins 1–3, trailing unused open |
| --- | --- | --- | --- |
| rack → hands | mate2.plug | mate2.socket | VCC, VEE, GND |
| rack → hands | mate5.plug | mate5.socket | 5V, CREF |
| hands → time | mate8.plug | mate8.socket | CLK, RST |
| hands → path | mate10.plug | mate10.socket | GL1, GL2, GL3 |
| hands → path | mate13.plug | mate13.socket | GL4, V1, V2 |
| hands → path | mate16.plug | mate16.socket | V3, V4 |
| hands → path | mate18.plug | mate18.socket | +REF |
| path → send | mate19.plug | mate19.socket | RAW, BOW |
| time → send | mate21.plug | mate21.socket | NEAR |

## Package assignments

| Instance | Part | Used | Parked | Bypass |
| --- | --- | --- | --- | --- |
| logic.ic | UA78L05ACDR | 1 · logic | — | logic.ic.input, logic.ic.output |
| reference.ic | REF5050AIDGKR | 1 · reference | — | reference.ic.VCC |
| pool.front.amp.1 | OPA4197IPWR | 1/2/3 · hands/reference invert +REF to −REF, plus grounded, 7/6/5 · hands/kGL1 unity wiper buffer, 8/9/10 · hands/kGL2 unity wiper buffer, 14/13/12 · hands/kGL3 unity wiper buffer | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | OPA4197IPWR | 1/2/3 · hands/kGL4 unity wiper buffer, 7/6/5 · hands/sV1 plus wiper, minus E, drive B, 8/9/10 · hands/sV2 plus wiper, minus E, drive B, 14/13/12 · hands/sV3 plus wiper, minus E, drive B | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | OPA4197IPWR | 1/2/3 · hands/sV4 plus wiper, minus E, drive B, 7/6/5 · send/oRAW plus CV, split feedback at tip and driver, 8/9/10 · send/oBOW plus CV, split feedback at tip and driver, 14/13/12 · send/oNEAR plus audio, unity feedback before limit | — | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| pool.front.cmp.1 | LM393BIPWR | 1/2/3 · hands/iCLK plus conditioned tip, minus CREF, collector 5 V logic, 7/6/5 · hands/iRST plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| handsamp1 | OPA4197IPWR | 1/2/3 · V1 buffer from + V1 wiper and − V1 buffer unity feedback, 7/6/5 · V2 buffer from + V2 wiper and − V2 buffer unity feedback, 8/9/10 · V3 buffer from + V3 wiper and − V3 buffer unity feedback, 14/13/12 · V4 buffer from + V4 wiper and − V4 buffer unity feedback | — | handsamp1VCC, handsamp1VEE |
| timenand1 | SN74HC132PWR | 1/2/3 · notreadiness = NAND(readiness, readiness), 4/5/6 · ready = NAND(notreadiness, notreadiness), 9/10/8 · notRST = NAND(RST, RST), 12/13/11 · STOP = NAND(ready, notRST) | — | timenand15V |
| timenand2 | SN74HC132PWR | 1/2/3 · RUN = NAND(STOP, STOP), 4/5/6 · notCLK = NAND(CLK, CLK), 9/10/8 · clean = NAND(notCLK, notCLK), 12/13/11 · notguardAckRC = NAND(guardAckRC, guardAckRC) | — | timenand25V |
| timenand3 | SN74HC132PWR | 1/2/3 · guardAck = NAND(notguardAckRC, notguardAckRC), 4/5/6 · notguardAck = NAND(guardAck, guardAck), 9/10/8 · N11 = NAND(RUN, notguardAck), 12/13/11 · notN11 = NAND(N11, N11) | — | timenand35V |
| timenand4 | SN74HC132PWR | 1/2/3 · N13 = NAND(RUN, notguardAck), 4/5/6 · notN13 = NAND(N13, N13), 9/10/8 · N15 = NAND(notroll, RUN), 12/13/11 · notsettledRC = NAND(settledRC, settledRC) | — | timenand45V |
| timenand5 | SN74HC132PWR | 1/2/3 · settled = NAND(notsettledRC, notsettledRC), 4/5/6 · N18 = NAND(RUN, notguardReq), 9/10/8 · notN18 = NAND(N18, N18), 12/13/11 · N20 = NAND(visible, Q0) | — | timenand55V |
| timenand6 | SN74HC132PWR | 1/2/3 · notN20 = NAND(N20, N20), 4/5/6 · N22 = NAND(visible, Q1), 9/10/8 · notN22 = NAND(N22, N22), 12/13/11 · N24 = NAND(visible, Q2) | — | timenand65V |
| timenand7 | SN74HC132PWR | 1/2/3 · notN24 = NAND(N24, N24), 4/5/6 · N26 = NAND(visible, Q3), 9/10/8 · notN26 = NAND(N26, N26), 12/13/11 · operate = NAND(notvisible, notvisible) | — | timenand75V |
| timenand8 | SN74HC132PWR | 1/2/3 · notlateRC = NAND(lateRC, lateRC), 4/5/6 · late = NAND(notlateRC, notlateRC), 9/10/8 · N31 = NAND(late, notguard), 12/13/11 · notN31 = NAND(N31, N31) | — | timenand85V |
| timenand9 | SN74HC132PWR | 1/2/3 · N33 = NAND(active, notN31), 4/5/6 · notN33 = NAND(N33, N33), 9/10/8 · N35 = NAND(above, below), 12/13/11 · notN35 = NAND(N35, N35) | — | timenand95V |
| timenand10 | SN74HC132PWR | 1/2/3 · N37 = NAND(notN33, notN35), 4/5/6 · notN37 = NAND(N37, N37), 9/10/8 · N39 = NAND(RUN, notguard), 12/13/11 · notN39 = NAND(N39, N39) | — | timenand105V |
| timenand11 | SN74HC132PWR | 1/2/3 · N41 = NAND(RUN, notguard), 4/5/6 · notN41 = NAND(N41, N41) | 9/10/8 · Both inputs grounded, Y open, 12/13/11 · Both inputs grounded, Y open | timenand115V |
| timeff1 | SN74HC74PWR | 1/2/3/4/5/6 · guardReq samples 5V on clean rise. /CLR notN11, /PRE high, complement notguardReq, 13/12/11/10/9/8 · active samples 5V on notguard rise. /CLR RUN, /PRE high, complement notactive | — | timeff15V |
| timeff2 | SN74HC74PWR | 1/2/3/4/5/6 · step samples active on guard rise. /CLR notN13, /PRE high, complement notstep, 13/12/11/10/9/8 · visible samples 5V on settled rise. /CLR notN18, /PRE high, complement notvisible | — | timeff25V |
| timeff3 | SN74HC74PWR | 1/2/3/4/5/6 · arrived samples 5V on notN37 rise. /CLR notN39, /PRE high, complement notarrived | 13/12/11/10/9/8 · D and clock grounded, preset and clear high, outputs open | timeff35V |
| timetime1 | CD74HC221M96 | 13/1/2/3/14/15 · guard on guardReq rise at B, A low, /CLR RUN, inverse notguard, 5/9/10/11/6/7 · roll on Q4 rise at B, A low, /CLR RUN, inverse notroll | — | timetime15V |
| timetime2 | CD74HC221M96 | 13/1/2/3/14/15 · NEAR on arrived rise at B, A grounded, /CLR notN41, inverse isolated | 5/9/10/11/6/7 · A, B, clear low. Outputs and RC pins isolated | timetime25V |
| timecount1 | CD4017BM96 | 14/13/15/3/2/4 · 14 step, 13 GND, 15 N15. Q0…9 pins 3/2/4/7/10/1/5/6/9/11. Q0…Q3 address in order, Q4 wraps. Remaining Q and carry 12 open | — | timecount15V |
| pathmux1 | TMUX6112PWR | 3/1/2 · V1 protected through switch high on notN20 to target, 14/16/15 · GL1 protected through switch high on notN20 to speed, 11/9/10 · V2 protected through switch high on notN22 to target, 6/8/7 · GL2 protected through switch high on notN22 to speed | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | TMUX6112PWR | 3/1/2 · V3 protected through switch high on notN24 to target, 14/16/15 · GL3 protected through switch high on notN24 to speed, 11/9/10 · V4 protected through switch high on notN26 to target, 6/8/7 · GL4 protected through switch high on notN26 to speed | — | pathmux2VCC, pathmux2VEE |
| pathmux3 | TMUX6112PWR | 3/1/2 · target drain through switch high on STOP to target, 14/16/15 · bias feed through switch high on operate to Iabc, 11/9/10 · clear through switch high on STOP to ramp | 6/8/7 · S, SEL and D grounded | pathmux3VCC, pathmux3VEE |
| pathamp1 | OPA4197IPWR | 1/2/3 · RAW from + target and − RAW unity feedback, 7/6/5 · rate from + speed and − rate unity feedback, 8/9/10 · command from + GND and − command virtual earth, 14/13/12 · steer from + RAW and − MOVE | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | OPA4197IPWR | 1/2/3 · BOW from + ramp and − BOW unity feedback, 7/6/5 · radius from + band and − radius unity feedback | 8/9/10 · Ground plus, feedback minus, output isolated, 14/13/12 · Ground plus, feedback minus, output isolated | pathamp2VCC, pathamp2VEE |
| pathota1 | LM13700MX/NOPB | 1/2/3/4/5/7/8 · Iabc via gated bias feed, diode open, OTA+ and OTA− sense, current to MOVE. Buffers open | 16/15/14/13/12/10/9 · Inputs at ground, bias, diode, buffers and output open | pathota1VCC, pathota1VEE |
| pathcmp1 | LM393BIPWR | 1/2/3 · above open collector, + abovePlus and − aboveMinus, 7/6/5 · below open collector, + belowPlus and − belowMinus | — | pathcmp1VCC |

## P118-Core · proposed population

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
| engine | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | logic.ic.output | assembly |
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
| front | continuous | 100k linear | 20% | 50 mW 20 V DC | Bourns | PTV09A-4025F-B104 | 9 mm potentiometer, rear mount, 25 mm flat shaft (THT) | C5830005 | unresolved | 4 | kGL1.panel, kGL2.panel, kGL3.panel, kGL4.panel | assembly |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 4 | sV1.panel, sV2.panel, sV3.panel, sV4.panel | assembly, lamp |
| front | lamp current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 4 | sV1.sense, sV2.sense, sV3.sense, sV4.sense | assembly |
| front | lamp return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 4 | sV1.reverse, sV2.reverse, sV3.reverse, sV4.reverse | assembly, manufacturer evidence |
| front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 2 | iCLK.panel, iRST.panel | assembly, manufacturer evidence, model |
| front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.load, iRST.load | assembly |
| front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.series, iRST.series | assembly |
| front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 2 | iCLK.clamp, iRST.clamp | assembly, suffix |
| front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 2 | iCLK.hyst, iRST.hyst | assembly |
| front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 2 | iCLK.pull, iRST.pull | assembly |
| front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 3 | oRAW.panel, oBOW.panel, oNEAR.panel | assembly, manufacturer evidence, model |
| front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 3 | oRAW.limit, oBOW.limit, oNEAR.limit | assembly |
| front | remote feedback | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 2 | oRAW.sense, oBOW.sense | assembly |
| front | local compensation | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 2 | oRAW.fast, oBOW.fast | assembly |
| engine | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 4 | mate2.plug, mate5.plug, mate19.plug, mate21.plug | assembly, manufacturer evidence |
| front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 4 | mate2.socket, mate5.socket, mate19.socket, mate21.socket | assembly, manufacturer evidence |
| front | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 5 | mate8.plug, mate10.plug, mate13.plug, mate16.plug, mate18.plug | assembly, manufacturer evidence |
| engine | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 5 | mate8.socket, mate10.socket, mate13.socket, mate16.socket, mate18.socket | assembly, manufacturer evidence |
| front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 3 | pool.front.amp.1, pool.front.amp.2, pool.front.amp.3 | assembly |
| front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 7 | pool.front.amp.1.VCC, pool.front.amp.1.VEE, pool.front.amp.2.VCC, pool.front.amp.2.VEE, pool.front.amp.3.VCC, pool.front.amp.3.VEE, pool.front.cmp.1.VCC | assembly |
| front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pool.front.cmp.1 | assembly |
| engine | 5V to readiness | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | powerR | assembly |
| engine | readiness to GND | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | powerC | assembly |
| engine | guard to guardAckRC | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | guardAckR | assembly |
| engine | guardAckRC to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | guardAckC | assembly |
| engine | guard RXCX to 5V | 37.4k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0737K4L | 0603 | C163425 | unresolved | 1 | guardR | assembly |
| engine | guard CX to RXCX | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | guardC | assembly |
| engine | roll RXCX to 5V | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | rollR | assembly |
| engine | roll CX to RXCX | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | rollC | assembly |
| engine | guardAck to settledRC | 37.4k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0737K4L | 0603 | C163425 | unresolved | 1 | settledR | assembly |
| engine | settledRC to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | settledC | assembly |
| engine | V1 to V1 protected | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | V1Isolate | assembly |
| engine | GL1 to GL1 protected | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | GL1Isolate | assembly |
| engine | V2 to V2 protected | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | V2Isolate | assembly |
| engine | GL2 to GL2 protected | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | GL2Isolate | assembly |
| engine | V3 to V3 protected | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | V3Isolate | assembly |
| engine | GL3 to GL3 protected | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | GL3Isolate | assembly |
| engine | V4 to V4 protected | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | V4Isolate | assembly |
| engine | GL4 to GL4 protected | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | GL4Isolate | assembly |
| engine | target to ground during address break | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | targetMemory | assembly |
| engine | target drain to GND | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | targetReset | assembly |
| engine | speed to GND | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | speedIdle | assembly |
| engine | rate to command virtual earth | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | cmdIn | assembly |
| engine | command to command tap | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | cmdFb | assembly |
| engine | command tap to command virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | cmdPlus | assembly |
| engine | command to command virtual earth | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | cmdComp | assembly |
| engine | command to bias feed | 37.4k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0737K4L | 0603 | C163425 | unresolved | 1 | bias | assembly |
| engine | steer to OTA+ | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | scale | assembly |
| engine | OTA+ to GND | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | ground | assembly |
| engine | OTA− to GND | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | balance | assembly |
| engine | MOVE to ramp | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | zero | assembly |
| engine | Low absorption timing store | 100 nF C0G | ±5% | 50 VDC | TDK | CGA5L2C0G1H104J160AA | 1206 | C2167479 | unresolved | 1 | ramp0 | assembly, warm insulation |
| engine | Low absorption timing store | 100 nF C0G | ±5% | 50 VDC | TDK | CGA5L2C0G1H104J160AA | 1206 | C2167479 | unresolved | 1 | ramp1 | assembly, warm insulation |
| engine | clear to GND | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | drain | assembly |
| engine | +REF to band | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | floor | assembly |
| engine | band to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | floorLow | assembly |
| engine | BOW to abovePlus | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | above0 | assembly |
| engine | radius to abovePlus | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | above1 | assembly |
| engine | RAW to aboveMinus | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | above2 | assembly |
| engine | GND to aboveMinus | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | above3 | assembly |
| engine | 5V to above | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | abovepull | assembly |
| engine | RAW to belowPlus | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | below0 | assembly |
| engine | radius to belowPlus | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | below1 | assembly |
| engine | BOW to belowMinus | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | below2 | assembly |
| engine | GND to belowMinus | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | below3 | assembly |
| engine | 5V to below | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | belowpull | assembly |
| engine | notguard to lateRC | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lateR | assembly |
| engine | lateRC to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | lateC | assembly |
| engine | NEAR RXCX to 5V | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | nearR | assembly |
| engine | NEAR CX to RXCX | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | nearC | assembly |
| front | handsamp1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsamp1VCC | assembly |
| front | handsamp1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsamp1VEE | assembly |
| front | amp sections | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | handsamp1 | assembly |
| engine | timenand1 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand15V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand1 | assembly |
| engine | timenand2 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand25V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand2 | assembly |
| engine | timenand3 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand35V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand3 | assembly |
| engine | timenand4 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand45V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand4 | assembly |
| engine | timenand5 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand55V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand5 | assembly |
| engine | timenand6 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand65V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand6 | assembly |
| engine | timenand7 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand75V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand7 | assembly |
| engine | timenand8 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand85V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand8 | assembly |
| engine | timenand9 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand95V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand9 | assembly |
| engine | timenand10 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand105V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand10 | assembly |
| engine | timenand11 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand115V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand11 | assembly |
| engine | timeff1 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timeff15V | assembly |
| engine | ff sections | Dual positive-edge D register | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC74PWR | TSSOP-14 (PW) | C6761 | unresolved | 1 | timeff1 | assembly |
| engine | timeff2 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timeff25V | assembly |
| engine | ff sections | Dual positive-edge D register | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC74PWR | TSSOP-14 (PW) | C6761 | unresolved | 1 | timeff2 | assembly |
| engine | timeff3 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timeff35V | assembly |
| engine | ff sections | Dual positive-edge D register | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC74PWR | TSSOP-14 (PW) | C6761 | unresolved | 1 | timeff3 | assembly |
| engine | timetime1 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timetime15V | assembly |
| engine | time sections | CD74HC221M96 | See limits, no nominal passive tolerance | 2 to 6 V supply | Texas Instruments | CD74HC221M96 | SOIC-16 (D) | C133954 | unresolved | 1 | timetime1 | assembly |
| engine | timetime2 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timetime25V | assembly |
| engine | time sections | CD74HC221M96 | See limits, no nominal passive tolerance | 2 to 6 V supply | Texas Instruments | CD74HC221M96 | SOIC-16 (D) | C133954 | unresolved | 1 | timetime2 | assembly |
| engine | timecount1 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timecount15V | assembly |
| engine | count sections | Decoded decade counter | IC limits by parameter | 5 V operating point | Texas Instruments | CD4017BM96 | SOIC-16 (D) | C11349 | unresolved | 1 | timecount1 | assembly |
| engine | pathmux1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux1VCC | assembly |
| engine | pathmux1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux1VEE | assembly |
| engine | mux sections | Four active-high SPST | IC limits by parameter | Dual ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | pathmux1 | assembly |
| engine | pathmux2 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux2VCC | assembly |
| engine | pathmux2 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux2VEE | assembly |
| engine | mux sections | Four active-high SPST | IC limits by parameter | Dual ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | pathmux2 | assembly |
| engine | pathmux3 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux3VCC | assembly |
| engine | pathmux3 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux3VEE | assembly |
| engine | mux sections | Four active-high SPST | IC limits by parameter | Dual ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | pathmux3 | assembly |
| engine | pathamp1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp1VCC | assembly |
| engine | pathamp1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp1VEE | assembly |
| engine | amp sections | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pathamp1 | assembly |
| engine | pathamp2 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp2VCC | assembly |
| engine | pathamp2 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp2VEE | assembly |
| engine | amp sections | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pathamp2 | assembly |
| engine | pathota1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathota1VCC | assembly |
| engine | pathota1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathota1VEE | assembly |
| engine | ota sections | Dual OTA | IC limits by parameter | Dual ±4.75 to ±16 V, 0 to 70 °C | Texas Instruments | LM13700MX/NOPB | SOIC-16 (D) | C174050 | unresolved | 1 | pathota1 | assembly |
| engine | pathcmp1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathcmp1VCC | assembly |
| engine | cmp sections | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pathcmp1 | assembly |

Proposed fitted total 195

- Separate finish · 4 × Jtung LS10125ZW D shaft knobs, verify insert and pointer
- Separate finish · 2 × Black jack nuts
- Separate finish · 3 × Red jack nuts
- Separate finish · 5 × Silver 6 × 9 × 0.5 mm washers
- Separate mechanical · 1 × Grounded 3U panel, selected alternative only
- Separate mechanical · 4 × 12 mm M3 loose stack posts
- Separate mechanical · 8 × M3 stack fasteners
- Separate mechanical · 2 × Rack fasteners, two diagonal
- Separate lead · 1 × Keyed rack power ribbon
