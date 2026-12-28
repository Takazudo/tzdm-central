# P116-Core · Afterglow

Run the odd envelopes to separate noise gates. Let the first voice ring through a short second voice and use MIX for the filter.

**Proposed · physical hold · hardware tests NOT RUN.** [Electrical assumptions and sources](evidence.md) · [Expanded CSV](P116-Core.csv) · [Panel roles](interfaces.csv)

## Playing states

| Event | Response |
| --- | --- |
| Startup | Wait 500 ms for both rails and reference, apply RST ≥10 ms and allow 5 ms low before a fresh clock. RC readiness, reset-dominant request registers and counter at Q0. Keep external gates low during power-up. |
| RST high | Discharge all six stores and clear phase. No tails survive. |
| CLK ↑ | Advance and open guard. Prepare the fixed peak. |
| Guard ends | Charge only the addressed store and fire HIT. Other stores are untouched. |
| Write ends | Release the switch. Live DEC scales the return voltage while the independent follower feeds ENV and MIX. |
| Idle | Tails continue to decay between visits. No clocks means no new peak. |

10 ms minimum period. Hold both clock levels ≥2 ms. A 262 µs nominal guard precedes a 1.40 ms write. HIT lasts about 700 µs from write start. RST wins over CLK. Charge from fixed +REF after the guard. All other tails continue.

Use 0…5 V peaks. Overdrive can charge beyond range, reverse the lamp path or saturate the buffer. No precision limiter. C87360 minimum load HOLD. The 4.75…5.25 V assumption for logic.ic requires evidence of 1…40 mA output at 7…20 V input under TI SLVS010X §6.7. Until then CREF, receiver margins and all +5 V timing and stress estimates remain conditional. Ignore outputs on supply loss, overload, invalid timing or missed deadlines. Watch for this failure mode — peak stacking on a revisit. Clear the fault, discharge reservoirs, restart and verify idle levels before the first clock.

## Panel contract

Run all six ENV cables. Slide DEC3 to both stops between a high DEC1 and low DEC2. Reject a snag, a shifted neighbour or a hand covering MIX.

| Source | Print | Function | Range | Normal | Load | Up/down or lamp |
| --- | --- | --- | --- | --- | --- | --- |
| sDEC1 | DEC1 | Stretch the live tail · stage 1 | 0.10…1.1 s nominal time constant | As set, up increases | 10 kΩ track | Red meter follows scaled tail, dark at minimum even during a hit |
| sDEC2 | DEC2 | Stretch the live tail · stage 2 | 0.10…1.1 s nominal time constant | As set, up increases | 10 kΩ track | Red meter follows scaled tail, dark at minimum even during a hit |
| sDEC3 | DEC3 | Stretch the live tail · stage 3 | 0.10…1.1 s nominal time constant | As set, up increases | 10 kΩ track | Red meter follows scaled tail, dark at minimum even during a hit |
| sDEC4 | DEC4 | Stretch the live tail · stage 4 | 0.10…1.1 s nominal time constant | As set, up increases | 10 kΩ track | Red meter follows scaled tail, dark at minimum even during a hit |
| sDEC5 | DEC5 | Stretch the live tail · stage 5 | 0.10…1.1 s nominal time constant | As set, up increases | 10 kΩ track | Red meter follows scaled tail, dark at minimum even during a hit |
| sDEC6 | DEC6 | Stretch the live tail · stage 6 | 0.10…1.1 s nominal time constant | As set, up increases | 10 kΩ track | Red meter follows scaled tail, dark at minimum even during a hit |
| oENV1 | ENV1 | Independent decaying level · stage 1 | 0…5 V nominal | Decay toward ground | ≥100 kΩ, ≤10 nF | — |
| oENV2 | ENV2 | Independent decaying level · stage 2 | 0…5 V nominal | Decay toward ground | ≥100 kΩ, ≤10 nF | — |
| oENV3 | ENV3 | Independent decaying level · stage 3 | 0…5 V nominal | Decay toward ground | ≥100 kΩ, ≤10 nF | — |
| oENV4 | ENV4 | Independent decaying level · stage 4 | 0…5 V nominal | Decay toward ground | ≥100 kΩ, ≤10 nF | — |
| oENV5 | ENV5 | Independent decaying level · stage 5 | 0…5 V nominal | Decay toward ground | ≥100 kΩ, ≤10 nF | — |
| oENV6 | ENV6 | Independent decaying level · stage 6 | 0…5 V nominal | Decay toward ground | ≥100 kΩ, ≤10 nF | — |
| iCLK | CLK | Restart the next voice | 0…5 V, low ≤0.8, high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ sense | — |
| iRST | RST | Cancel activity and return to first entry | 0…5 V, low ≤0.8, high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ sense | — |
| oMIX | MIX | Average the six live stores | 0…5 V nominal | Follow tails | ≥100 kΩ, ≤10 nF | — |
| oHIT | HIT | Dry arrival | 0/5 V | Low between events | ≥100 kΩ, ≤1 nF | — |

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
    hands -->|"buffered control · DEC1, DEC2, DEC3, DEC4, DEC5, DEC6"| path
    hands -->|"precision reference · +REF"| path
    path -->|"analog level · ENV1, ENV2, ENV3, ENV4, ENV5, ENV6, MIX"| send
    time -->|"gate or pulse · HIT"| send
    time -->|"5 V logic · STOP, guard, six qualified writes"| path
    send -->|"buffered track excitation · ENV1…6 before cable drivers"| hands
```

| Block | Purpose | Action | Implementation | Parts |
| --- | --- | --- | --- | --- |
| rack | Protect rack and set threshold | Filter both rails, derive +5 V and CREF | Keyed input, Schottkys, PTCs, reservoirs, linear supply and divider | 16 |
| hands | Read DEC1, DEC2, DEC3, DEC4, DEC5, DEC6, CLK, RST | Isolate the tracks and condition incoming edges | Switched normals, reference, meter feedback and receivers | 64 |
| time | Qualify events and prioritize reset | 10 ms minimum period. Hold both clock levels ≥2 ms. A 262 µs nominal guard precedes a 1.40 ms write. HIT lasts about 700 µs from write start. | Decoded counter, D registers, one-shots and Schmitt gates | 55 |
| path | Restart and average six tails | Through zero or full recharge, each voice retains a separate history | Six switched stores with live bootstrapped decay and a passive mean follower | 51 |
| send | Drive ENV1, ENV2, ENV3, ENV4, ENV5, ENV6, MIX, HIT | Isolate cables and feed back slow levels | Separate OPA4197 sections, series limits, remote sense for CV | 40 |

Charge or discharge through 1 kΩ into 100 nF, so a revisit overwrites residual charge. Each ENV follower excites its own track through 1 kΩ. The buffered wiper returns a fraction f = travel × Rtrack/(Rtrack+1k) through 1 MΩ to the memory. Thus dV/dt = −(1−f)V/RC. At full travel, 8…12 kΩ tracks, 1% R and 5% C give about 0.84…1.38 s. A stalled or overshooting return can defeat decay. Test at maximum cable pickup. Six independent 100 kΩ 0.1% arms into one non-inverting follower give a positive weighted mean. Even the heaviest weight is only 1001/(1001+5×999) ≈ 0.16695. Reject a raw sum because coincident tails would clip.

## Calculated checks

| Check | Expression | Result | Assumptions |
| --- | --- | --- | --- |
| Full decay | 1 MΩ × 100 nF × (10+1) | 1.1 s | Linear track, unity buffers, nominal |
| Loaded overwrite error | 5000 × (1−d × (1−exp(−1050/(1.401 × d × 105)))) | 10.992929 mV | 0→5 V in 1.05 ms with DEC at zero, d = 990/(990+1.401), 990 kΩ drain, 400 Ω switch, 1001 Ω feed, 105 nF. Before buffer errors |
| Mean after entry | (4+5+1)/6 | 1.666667 V | Three contributors, three silent. Illustrative buffered levels. |
| C87360 static subtotal | 5/(20+10) | 0.166667 mA | Hold CLK, RST high together after startup. Nominal 5 V, kΩ. Count only the CREF divider. Other DC contributions lack a demonstrated floor. Minimum load HOLD. |
| Lamp ceiling | 6 × 2.31 | 13.86 mA | All red meters, 5.01 V / 2178 Ω rounded up |
| Reference load | 0 × 0.627 + 0 × 0.063 + 1.1 | 1.1 mA | −20% track tolerance, inverter and other loads. DEC driven by ENV |
| Logic feed | 7 + 2 × 1.13 + 0 × 0.54 + 3 | 12.26 mA | Input budget with IQ, sinking pull-ups, threshold and switching reserve. Cannot establish minimum output current |
| Positive rail | 48.15 + 1 + 12.26 + 1.1 + 13.86 + 0 + 1.2 + 6 | 83.57 mA | Op amps, mux and OTA, comparators, logic, reference load, lamps, processor chain, REF IQ and other loads |
| Negative rail | 48.15 + 8 | 56.15 mA | Amplifiers and switch allowance plus sinking reserve. Magnitude |

## Rejection test · NOT RUN

Peak stacking on a revisit. Run two laps at 50 ms with every DEC high and record all tips. After settling, repeat peaks within 25 mV and MIX within 10 mV of the mean, never above the largest by over 10 mV.

## Board crossings

Keep raw wipers and tip feedback on front, high impedance stores, timing and converter inputs on engine. Cross via buffers or defined logic levels. Two boards. Allow 10 mm front offset and 12 mm posts, approximately 43.3 mm to mated power and 53 mm with bend. Reserve 5 mm extra until tested.

| Direction | Plug | Socket | Pins 1–3, trailing unused open |
| --- | --- | --- | --- |
| rack → hands | mate2.plug | mate2.socket | VCC, VEE, GND |
| rack → hands | mate5.plug | mate5.socket | 5V, CREF |
| hands → time | mate8.plug | mate8.socket | CLK, RST |
| hands → path | mate10.plug | mate10.socket | DEC1, DEC2, DEC3 |
| hands → path | mate13.plug | mate13.socket | DEC4, DEC5, DEC6 |
| hands → path | mate16.plug | mate16.socket | +REF |
| path → send | mate17.plug | mate17.socket | ENV1, ENV2, ENV3 |
| path → send | mate20.plug | mate20.socket | ENV4, ENV5, ENV6 |
| path → send | mate23.plug | mate23.socket | MIX |
| time → send | mate24.plug | mate24.socket | HIT |

## Package assignments

| Instance | Part | Used | Parked | Bypass |
| --- | --- | --- | --- | --- |
| logic.ic | UA78L05ACDR | 1 · logic | — | logic.ic.input, logic.ic.output |
| reference.ic | REF5050AIDGKR | 1 · reference | — | reference.ic.VCC |
| pool.front.amp.1 | OPA4197IPWR | 1/2/3 · hands/reference invert +REF to −REF, plus grounded, 7/6/5 · send/oENV1 plus CV, split feedback at tip and driver, 8/9/10 · send/oENV2 plus CV, split feedback at tip and driver, 14/13/12 · send/oENV3 plus CV, split feedback at tip and driver | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | OPA4197IPWR | 1/2/3 · send/oENV4 plus CV, split feedback at tip and driver, 7/6/5 · send/oENV5 plus CV, split feedback at tip and driver, 8/9/10 · send/oENV6 plus CV, split feedback at tip and driver, 14/13/12 · send/oMIX plus CV, split feedback at tip and driver | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | OPA4197IPWR | 1/2/3 · send/oHIT plus audio, unity feedback before limit | 7/6/5 · unity feedback to minus, plus at ground, output isolated, 8/9/10 · unity feedback to minus, plus at ground, output isolated, 14/13/12 · unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| pool.front.cmp.1 | LM393BIPWR | 1/2/3 · hands/iCLK plus conditioned tip, minus CREF, collector 5 V logic, 7/6/5 · hands/iRST plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| handsamp1 | OPA4197IPWR | 1/2/3 · DEC1 buffer from + DEC1 wiper and − DEC1 buffer unity feedback, 7/6/5 · DEC1 B from + DEC1 wiper and − DEC1 E, 8/9/10 · DEC2 buffer from + DEC2 wiper and − DEC2 buffer unity feedback, 14/13/12 · DEC2 B from + DEC2 wiper and − DEC2 E | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | OPA4197IPWR | 1/2/3 · DEC3 buffer from + DEC3 wiper and − DEC3 buffer unity feedback, 7/6/5 · DEC3 B from + DEC3 wiper and − DEC3 E, 8/9/10 · DEC4 buffer from + DEC4 wiper and − DEC4 buffer unity feedback, 14/13/12 · DEC4 B from + DEC4 wiper and − DEC4 E | — | handsamp2VCC, handsamp2VEE |
| handsamp3 | OPA4197IPWR | 1/2/3 · DEC5 buffer from + DEC5 wiper and − DEC5 buffer unity feedback, 7/6/5 · DEC5 B from + DEC5 wiper and − DEC5 E, 8/9/10 · DEC6 buffer from + DEC6 wiper and − DEC6 buffer unity feedback, 14/13/12 · DEC6 B from + DEC6 wiper and − DEC6 E | — | handsamp3VCC, handsamp3VEE |
| timenand1 | SN74HC132PWR | 1/2/3 · notreadiness = NAND(readiness, readiness), 4/5/6 · ready = NAND(notreadiness, notreadiness), 9/10/8 · notRST = NAND(RST, RST), 12/13/11 · STOP = NAND(ready, notRST) | — | timenand15V |
| timenand2 | SN74HC132PWR | 1/2/3 · RUN = NAND(STOP, STOP), 4/5/6 · notCLK = NAND(CLK, CLK), 9/10/8 · clean = NAND(notCLK, notCLK), 12/13/11 · notguardAckRC = NAND(guardAckRC, guardAckRC) | — | timenand25V |
| timenand3 | SN74HC132PWR | 1/2/3 · guardAck = NAND(notguardAckRC, notguardAckRC), 4/5/6 · notguardAck = NAND(guardAck, guardAck), 9/10/8 · N11 = NAND(RUN, notguardAck), 12/13/11 · notN11 = NAND(N11, N11) | — | timenand35V |
| timenand4 | SN74HC132PWR | 1/2/3 · N13 = NAND(RUN, notguardAck), 4/5/6 · notN13 = NAND(N13, N13), 9/10/8 · N15 = NAND(notroll, RUN), 12/13/11 · notsettledRC = NAND(settledRC, settledRC) | — | timenand45V |
| timenand5 | SN74HC132PWR | 1/2/3 · settled = NAND(notsettledRC, notsettledRC), 4/5/6 · N18 = NAND(RUN, notguardReq), 9/10/8 · notN18 = NAND(N18, N18), 12/13/11 · N20 = NAND(visible, Q0) | — | timenand55V |
| timenand6 | SN74HC132PWR | 1/2/3 · notN20 = NAND(N20, N20), 4/5/6 · N22 = NAND(visible, Q1), 9/10/8 · notN22 = NAND(N22, N22), 12/13/11 · N24 = NAND(visible, Q2) | — | timenand65V |
| timenand7 | SN74HC132PWR | 1/2/3 · notN24 = NAND(N24, N24), 4/5/6 · N26 = NAND(visible, Q3), 9/10/8 · notN26 = NAND(N26, N26), 12/13/11 · N28 = NAND(visible, Q4) | — | timenand75V |
| timenand8 | SN74HC132PWR | 1/2/3 · notN28 = NAND(N28, N28), 4/5/6 · N30 = NAND(visible, Q5), 9/10/8 · notN30 = NAND(N30, N30), 12/13/11 · notwriteAckRC = NAND(writeAckRC, writeAckRC) | — | timenand85V |
| timenand9 | SN74HC132PWR | 1/2/3 · writeAck = NAND(notwriteAckRC, notwriteAckRC), 4/5/6 · notwriteAck = NAND(writeAck, writeAck), 9/10/8 · N35 = NAND(RUN, notwriteAck), 12/13/11 · notN35 = NAND(N35, N35) | — | timenand95V |
| timenand10 | SN74HC132PWR | 1/2/3 · N37 = NAND(notN20, write), 4/5/6 · notN37 = NAND(N37, N37), 9/10/8 · N39 = NAND(notN22, write), 12/13/11 · notN39 = NAND(N39, N39) | — | timenand105V |
| timenand11 | SN74HC132PWR | 1/2/3 · N41 = NAND(notN24, write), 4/5/6 · notN41 = NAND(N41, N41), 9/10/8 · N43 = NAND(notN26, write), 12/13/11 · notN43 = NAND(N43, N43) | — | timenand115V |
| timenand12 | SN74HC132PWR | 1/2/3 · N45 = NAND(notN28, write), 4/5/6 · notN45 = NAND(N45, N45), 9/10/8 · N47 = NAND(notN30, write), 12/13/11 · notN47 = NAND(N47, N47) | — | timenand125V |
| timeff1 | SN74HC74PWR | 1/2/3/4/5/6 · guardReq samples 5V on clean rise. /CLR notN11, /PRE high, complement notguardReq, 13/12/11/10/9/8 · active samples 5V on notguard rise. /CLR RUN, /PRE high, complement notactive | — | timeff15V |
| timeff2 | SN74HC74PWR | 1/2/3/4/5/6 · step samples active on guard rise. /CLR notN13, /PRE high, complement notstep, 13/12/11/10/9/8 · visible samples 5V on settled rise. /CLR notN18, /PRE high, complement notvisible | — | timeff25V |
| timeff3 | SN74HC74PWR | 1/2/3/4/5/6 · writeReq samples 5V on notguard rise. /CLR notN35, /PRE high, complement notwriteReq | 13/12/11/10/9/8 · D and clock grounded, preset and clear high, outputs open | timeff35V |
| timetime1 | CD74HC221M96 | 13/1/2/3/14/15 · guard on guardReq rise at B, A low, /CLR RUN, inverse notguard, 5/9/10/11/6/7 · roll on Q6 rise at B, A low, /CLR RUN, inverse notroll | — | timetime15V |
| timetime2 | CD74HC221M96 | 13/1/2/3/14/15 · write on writeReq rising at B, A grounded, /CLR RUN, complement notwrite, 5/9/10/11/6/7 · HIT on write rise at B, A low, /CLR RUN, inverse notHIT | — | timetime25V |
| timecount1 | CD4017BM96 | 14/13/15/3/2/4 · 14 step, 13 GND, 15 N15. Q0…9 pins 3/2/4/7/10/1/5/6/9/11. Q0…Q5 address in order, Q6 wraps. Remaining Q and carry 12 open | — | timecount15V |
| pathamp1 | OPA4197IPWR | 1/2/3 · peakStore from + +REF and − peakStore unity feedback, 7/6/5 · ENV1 from + ENV1 memory and − ENV1 unity feedback, 8/9/10 · ENV2 from + ENV2 memory and − ENV2 unity feedback, 14/13/12 · ENV3 from + ENV3 memory and − ENV3 unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | OPA4197IPWR | 1/2/3 · ENV4 from + ENV4 memory and − ENV4 unity feedback, 7/6/5 · ENV5 from + ENV5 memory and − ENV5 unity feedback, 8/9/10 · ENV6 from + ENV6 memory and − ENV6 unity feedback, 14/13/12 · MIX from + mean and − MIX unity feedback | — | pathamp2VCC, pathamp2VEE |
| pathmux1 | TMUX6112PWR | 3/1/2 · ENV1 source through switch high on notN37 to ENV1 memory, 14/16/15 · ENV1 initial source through switch high on STOP to ENV1 memory, 11/9/10 · ENV2 source through switch high on notN39 to ENV2 memory, 6/8/7 · ENV2 initial source through switch high on STOP to ENV2 memory | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | TMUX6112PWR | 3/1/2 · ENV3 source through switch high on notN41 to ENV3 memory, 14/16/15 · ENV3 initial source through switch high on STOP to ENV3 memory, 11/9/10 · ENV4 source through switch high on notN43 to ENV4 memory, 6/8/7 · ENV4 initial source through switch high on STOP to ENV4 memory | — | pathmux2VCC, pathmux2VEE |
| pathmux3 | TMUX6112PWR | 3/1/2 · ENV5 source through switch high on notN45 to ENV5 memory, 14/16/15 · ENV5 initial source through switch high on STOP to ENV5 memory, 11/9/10 · ENV6 source through switch high on notN47 to ENV6 memory, 6/8/7 · ENV6 initial source through switch high on STOP to ENV6 memory | — | pathmux3VCC, pathmux3VEE |

## P116-Core · proposed population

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
| front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 8 | oENV1.panel, oENV2.panel, oENV3.panel, oENV4.panel, oENV5.panel, oENV6.panel, oMIX.panel, oHIT.panel | assembly, manufacturer evidence, model |
| front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 8 | oENV1.limit, oENV2.limit, oENV3.limit, oENV4.limit, oENV5.limit, oENV6.limit, oMIX.limit, oHIT.limit | assembly |
| front | remote feedback | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 7 | oENV1.sense, oENV2.sense, oENV3.sense, oENV4.sense, oENV5.sense, oENV6.sense, oMIX.sense | assembly |
| front | local compensation | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 7 | oENV1.fast, oENV2.fast, oENV3.fast, oENV4.fast, oENV5.fast, oENV6.fast, oMIX.fast | assembly |
| front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 2 | iCLK.panel, iRST.panel | assembly, manufacturer evidence, model |
| front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.load, iRST.load | assembly |
| front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.series, iRST.series | assembly |
| front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 2 | iCLK.clamp, iRST.clamp | assembly, suffix |
| front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 2 | iCLK.hyst, iRST.hyst | assembly |
| front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 2 | iCLK.pull, iRST.pull | assembly |
| engine | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 6 | mate2.plug, mate5.plug, mate17.plug, mate20.plug, mate23.plug, mate24.plug | assembly, manufacturer evidence |
| front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 6 | mate2.socket, mate5.socket, mate17.socket, mate20.socket, mate23.socket, mate24.socket | assembly, manufacturer evidence |
| front | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 4 | mate8.plug, mate10.plug, mate13.plug, mate16.plug | assembly, manufacturer evidence |
| engine | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 4 | mate8.socket, mate10.socket, mate13.socket, mate16.socket | assembly, manufacturer evidence |
| front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 3 | pool.front.amp.1, pool.front.amp.2, pool.front.amp.3 | assembly |
| front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 7 | pool.front.amp.1.VCC, pool.front.amp.1.VEE, pool.front.amp.2.VCC, pool.front.amp.2.VEE, pool.front.amp.3.VCC, pool.front.amp.3.VEE, pool.front.cmp.1.VCC | assembly |
| front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pool.front.cmp.1 | assembly |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | partsDEC1 | assembly, lamp |
| front | ENV1 to DEC1 top | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | DEC1Top | assembly |
| front | DEC1 E to GND | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | DEC1Led | assembly |
| front | Lamp protection | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | DEC1Reverse | assembly, manufacturer evidence |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | partsDEC2 | assembly, lamp |
| front | ENV2 to DEC2 top | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | DEC2Top | assembly |
| front | DEC2 E to GND | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | DEC2Led | assembly |
| front | Lamp protection | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | DEC2Reverse | assembly, manufacturer evidence |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | partsDEC3 | assembly, lamp |
| front | ENV3 to DEC3 top | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | DEC3Top | assembly |
| front | DEC3 E to GND | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | DEC3Led | assembly |
| front | Lamp protection | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | DEC3Reverse | assembly, manufacturer evidence |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | partsDEC4 | assembly, lamp |
| front | ENV4 to DEC4 top | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | DEC4Top | assembly |
| front | DEC4 E to GND | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | DEC4Led | assembly |
| front | Lamp protection | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | DEC4Reverse | assembly, manufacturer evidence |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | partsDEC5 | assembly, lamp |
| front | ENV5 to DEC5 top | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | DEC5Top | assembly |
| front | DEC5 E to GND | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | DEC5Led | assembly |
| front | Lamp protection | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | DEC5Reverse | assembly, manufacturer evidence |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | partsDEC6 | assembly, lamp |
| front | ENV6 to DEC6 top | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | DEC6Top | assembly |
| front | DEC6 E to GND | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | DEC6Led | assembly |
| front | Lamp protection | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | DEC6Reverse | assembly, manufacturer evidence |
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
| engine | write to writeAckRC | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | writeAckR | assembly |
| engine | writeAckRC to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | writeAckC | assembly |
| engine | write RXCX to write midpoint | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | writer1 | assembly |
| engine | write midpoint to 5V | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | writer2 | assembly |
| engine | write CX to RXCX | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | writecap | assembly |
| engine | HIT RXCX to 5V | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | HITR | assembly |
| engine | HIT CX to RXCX | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | HITC | assembly |
| engine | peakStore to ENV1 source | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | ENV1limit | assembly |
| engine | Lane memory | 100 nF C0G | ±5% | 50 VDC | TDK | CGA5L2C0G1H104J160AA | 1206 | C2167479 | unresolved | 1 | ENV1cap | assembly, warm insulation |
| engine | GND to ENV1 initial source | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | ENV1clear | assembly |
| engine | ENV1 memory to DEC1 return | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | bleed1 | assembly |
| engine | ENV1 to mean | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | mean1 | assembly |
| engine | peakStore to ENV2 source | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | ENV2limit | assembly |
| engine | Lane memory | 100 nF C0G | ±5% | 50 VDC | TDK | CGA5L2C0G1H104J160AA | 1206 | C2167479 | unresolved | 1 | ENV2cap | assembly, warm insulation |
| engine | GND to ENV2 initial source | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | ENV2clear | assembly |
| engine | ENV2 memory to DEC2 return | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | bleed2 | assembly |
| engine | ENV2 to mean | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | mean2 | assembly |
| engine | peakStore to ENV3 source | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | ENV3limit | assembly |
| engine | Lane memory | 100 nF C0G | ±5% | 50 VDC | TDK | CGA5L2C0G1H104J160AA | 1206 | C2167479 | unresolved | 1 | ENV3cap | assembly, warm insulation |
| engine | GND to ENV3 initial source | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | ENV3clear | assembly |
| engine | ENV3 memory to DEC3 return | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | bleed3 | assembly |
| engine | ENV3 to mean | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | mean3 | assembly |
| engine | peakStore to ENV4 source | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | ENV4limit | assembly |
| engine | Lane memory | 100 nF C0G | ±5% | 50 VDC | TDK | CGA5L2C0G1H104J160AA | 1206 | C2167479 | unresolved | 1 | ENV4cap | assembly, warm insulation |
| engine | GND to ENV4 initial source | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | ENV4clear | assembly |
| engine | ENV4 memory to DEC4 return | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | bleed4 | assembly |
| engine | ENV4 to mean | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | mean4 | assembly |
| engine | peakStore to ENV5 source | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | ENV5limit | assembly |
| engine | Lane memory | 100 nF C0G | ±5% | 50 VDC | TDK | CGA5L2C0G1H104J160AA | 1206 | C2167479 | unresolved | 1 | ENV5cap | assembly, warm insulation |
| engine | GND to ENV5 initial source | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | ENV5clear | assembly |
| engine | ENV5 memory to DEC5 return | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | bleed5 | assembly |
| engine | ENV5 to mean | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | mean5 | assembly |
| engine | peakStore to ENV6 source | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | ENV6limit | assembly |
| engine | Lane memory | 100 nF C0G | ±5% | 50 VDC | TDK | CGA5L2C0G1H104J160AA | 1206 | C2167479 | unresolved | 1 | ENV6cap | assembly, warm insulation |
| engine | GND to ENV6 initial source | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | ENV6clear | assembly |
| engine | ENV6 memory to DEC6 return | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | bleed6 | assembly |
| engine | ENV6 to mean | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | mean6 | assembly |
| front | handsamp1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsamp1VCC | assembly |
| front | handsamp1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsamp1VEE | assembly |
| front | amp sections | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | handsamp1 | assembly |
| front | handsamp2 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsamp2VCC | assembly |
| front | handsamp2 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsamp2VEE | assembly |
| front | amp sections | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | handsamp2 | assembly |
| front | handsamp3 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsamp3VCC | assembly |
| front | handsamp3 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsamp3VEE | assembly |
| front | amp sections | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | handsamp3 | assembly |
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
| engine | timenand12 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand125V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand12 | assembly |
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
| engine | pathamp1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp1VCC | assembly |
| engine | pathamp1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp1VEE | assembly |
| engine | amp sections | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pathamp1 | assembly |
| engine | pathamp2 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp2VCC | assembly |
| engine | pathamp2 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp2VEE | assembly |
| engine | amp sections | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pathamp2 | assembly |
| engine | pathmux1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux1VCC | assembly |
| engine | pathmux1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux1VEE | assembly |
| engine | mux sections | Four active-high SPST | IC limits by parameter | Dual ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | pathmux1 | assembly |
| engine | pathmux2 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux2VCC | assembly |
| engine | pathmux2 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux2VEE | assembly |
| engine | mux sections | Four active-high SPST | IC limits by parameter | Dual ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | pathmux2 | assembly |
| engine | pathmux3 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux3VCC | assembly |
| engine | pathmux3 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux3VEE | assembly |
| engine | mux sections | Four active-high SPST | IC limits by parameter | Dual ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | pathmux3 | assembly |

Proposed fitted total 226

- Separate finish · 2 × Black jack nuts
- Separate finish · 8 × Red jack nuts
- Separate finish · 10 × Silver 6 × 9 × 0.5 mm washers
- Separate mechanical · 1 × Grounded 3U panel, selected alternative only
- Separate mechanical · 4 × 12 mm M3 loose stack posts
- Separate mechanical · 8 × M3 stack fasteners
- Separate mechanical · 2 × Rack fasteners, two diagonal
- Separate lead · 1 × Keyed rack power ribbon
