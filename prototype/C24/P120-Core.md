# P120-Core · Heelprint

Play CLK by hand. Patch bass to A and DOWN, ping to B and UP. Retune the third answer during its press.

**Proposed · physical hold · hardware tests NOT RUN.** [Electrical assumptions and sources](evidence.md) · [Expanded CSV](P120-Core.csv) · [Panel roles](interfaces.csv)

## Playing states

| Event | Response |
| --- | --- |
| Startup | Wait 500 ms for both rails and reference, apply RST ≥10 ms and allow 5 ms low before a fresh clock. RC readiness, reset-dominant request registers and counter at Q0. Keep external gates low during power-up. |
| RST high | Drain A and B, clear release permission and discard any queued answer. A held CLK falling after reset is inert. |
| CLK ↑ | Arm release and advance. After decode, acquire V into A then pulse DOWN. |
| Held | A no longer tracks. Edit the selected REL live. |
| Armed fall | Capture REL. Close B then send UP. |
| Idle | A and B retain charge independently. Waiting indefinitely loses voltage. Pulses rest low. |

High and low ≥6 ms each. Pick for 1.40 ms after the guard, capture the answer for 1.40 ms from fall. Each 262 µs nominal trigger starts at store closure. RST wins over either edge. A fall needs a prior press. Discard invalid pairs and rearm from low after reset.

Track endpoints define the usable span. Negative external pulses are invalid. A rail fault can leave a saturated held voltage. C87360 minimum load HOLD. The 4.75…5.25 V assumption for logic.ic requires evidence of 1…40 mA output at 7…20 V input under TI SLVS010X §6.7. Until then CREF, receiver margins and all +5 V timing and stress estimates remain conditional. Ignore outputs on supply loss, overload, invalid timing or missed deadlines. Watch for this failure mode — an orphan release follows reset. Clear the fault, discharge reservoirs, restart and verify idle levels before the first clock.

## Panel contract

Hold the third press. Retune REL3 without shifting V3 or reaching into REL4. Reject ambiguity about which pair owns the release.

| Source | Print | Function | Range | Normal | Load | Up/down or lamp |
| --- | --- | --- | --- | --- | --- | --- |
| sV1 | V1 | Set the destination voltage · stage 1 | 0…5 V | As set, up increases | 10 kΩ track | Red meter follows setting, dark at foot |
| sV2 | V2 | Set the destination voltage · stage 2 | 0…5 V | As set, up increases | 10 kΩ track | Red meter follows setting, dark at foot |
| sV3 | V3 | Set the destination voltage · stage 3 | 0…5 V | As set, up increases | 10 kΩ track | Red meter follows setting, dark at foot |
| sV4 | V4 | Set the destination voltage · stage 4 | 0…5 V | As set, up increases | 10 kΩ track | Red meter follows setting, dark at foot |
| kREL1 | REL1 | Tune the release while holding · stage 1 | 0…5 V | As set, clockwise increases, no detent | 100 kΩ track | — |
| kREL2 | REL2 | Tune the release while holding · stage 2 | 0…5 V | As set, clockwise increases, no detent | 100 kΩ track | — |
| kREL3 | REL3 | Tune the release while holding · stage 3 | 0…5 V | As set, clockwise increases, no detent | 100 kΩ track | — |
| kREL4 | REL4 | Tune the release while holding · stage 4 | 0…5 V | As set, clockwise increases, no detent | 100 kΩ track | — |
| iCLK | CLK | Rise selects press, fall samples its answer | 0…5 V, low ≤0.8, high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ sense | — |
| iRST | RST | Cancel activity and return to first entry | 0…5 V, low ≤0.8, high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ sense | — |
| oDOWN | DOWN | Mark updated A | 0/5 V | Low between events | ≥100 kΩ, ≤1 nF | — |
| oUP | UP | Mark updated B | 0/5 V | Low between events | ≥100 kΩ, ≤1 nF | — |
| oA | A | Store press pitch | 0…5 V nominal | Hold until downstroke | ≥100 kΩ, ≤10 nF | — |
| oB | B | Store delivered answer pitch | 0…5 V nominal | Hold until delivered release | ≥100 kΩ, ≤10 nF | — |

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
    hands -->|"buffered control · V1, V2, V3, V4, REL1, REL2, REL3, REL4"| path
    path -->|"analog level · A, B"| send
    time -->|"gate or pulse · DOWN, UP"| send
    time -->|"5 V track controls · STOP, pick, fall"| path
    time -->|"one hot after address guard · four paired selects"| path
```

| Block | Purpose | Action | Implementation | Parts |
| --- | --- | --- | --- | --- |
| rack | Protect rack and set threshold | Filter both rails, derive +5 V and CREF | Keyed input, Schottkys, PTCs, reservoirs, linear supply and divider | 16 |
| hands | Read V1, V2, V3, V4, REL1, REL2, REL3, REL4, CLK, RST | Isolate the tracks and condition incoming edges | Switched normals, reference, meter feedback and receivers | 56 |
| time | Qualify events and prioritize reset | High and low ≥6 ms each. Pick for 1.40 ms after the guard, capture the answer for 1.40 ms from fall. Each 262 µs nominal trigger starts at store closure. | Decoded counter, D registers, one-shots and Schmitt gates | 74 |
| path | Store press and release independently | Read the same address twice with separate acquisition phases | Two four-way banks, independent buffered stores and reset paths | 32 |
| send | Drive DOWN, UP, A, B | Isolate cables and feed back slow levels | Separate OPA4197 sections, series limits, remote sense for CV | 17 |

Two independent four-way banks select V and REL, each through 1 kΩ into a 1 MΩ return and a separate buffer. Hold an adjusted REL steady from fall through 2 ms. A and B each have independent 100 nF storage, read follower and reset switch. A shared capacitor would erase the question while tuning its answer. Use the unscaled 1 V/oct convention with no guaranteed pitch precision. At 5 V, 1.401 kΩ into 1 MΩ costs 7 mV before offsets. Measure end-to-end flatness.

## Calculated checks

| Check | Expression | Result | Assumptions |
| --- | --- | --- | --- |
| Acquisition to 0.1% | ln(1000) × 1.401 kΩ × 105 nF | 1016.16534 µs | RON ≤400 Ω, 1 kΩ ±0.1%, 100 nF ±5% |
| Drift example | 2 nA × 0.5 s / 95 nF | 10.526316 mV | Per holding interval, room leakage assumption only |
| Delivered answer | 2 | 2 V | REL set to 2 V before fall, ideal |
| C87360 static subtotal | 5/(20+10) | 0.166667 mA | Hold CLK, RST high together after startup. Nominal 5 V, kΩ. Count only the CREF divider. Other DC contributions lack a demonstrated floor. Minimum load HOLD. |
| Lamp ceiling | 4 × 2.31 | 9.24 mA | All red meters, 5.01 V / 2178 Ω rounded up |
| Reference load | 4 × 0.627 + 4 × 0.063 + 1.1 | 3.86 mA | −20% track tolerance, inverter and other loads. DEC driven by ENV |
| Logic feed | 7 + 2 × 1.13 + 0 × 0.54 + 3 | 12.26 mA | Input budget with IQ, sinking pull-ups, threshold and switching reserve. Cannot establish minimum output current |
| Positive rail | 36.15 + 1 + 12.26 + 3.86 + 9.24 + 0 + 1.2 + 6 | 69.71 mA | Op amps, mux and OTA, comparators, logic, reference load, lamps, processor chain, REF IQ and other loads |
| Negative rail | 36.15 + 8 | 44.15 mA | Amplifiers and switch allowance plus sinking reserve. Magnitude |

## Rejection test · NOT RUN

An orphan release follows reset. Assert RST on press three. Release RST, then CLK. Play one complete gate. No UP from the abandoned press. Next outputs follow V1 then REL1 with one DOWN and one UP.

## Board crossings

Keep raw wipers and tip feedback on front, high impedance stores, timing and converter inputs on engine. Cross via buffers or defined logic levels. Two boards. Allow 10 mm front offset and 12 mm posts, approximately 43.3 mm to mated power and 53 mm with bend. Reserve 5 mm extra until tested.

| Direction | Plug | Socket | Pins 1–3, trailing unused open |
| --- | --- | --- | --- |
| rack → hands | mate2.plug | mate2.socket | VCC, VEE, GND |
| rack → hands | mate5.plug | mate5.socket | 5V, CREF |
| hands → time | mate8.plug | mate8.socket | CLK, RST |
| hands → path | mate10.plug | mate10.socket | V1, V2, V3 |
| hands → path | mate13.plug | mate13.socket | V4, REL1, REL2 |
| hands → path | mate16.plug | mate16.socket | REL3, REL4 |
| path → send | mate18.plug | mate18.socket | A, B |
| time → send | mate20.plug | mate20.socket | DOWN, UP |

## Package assignments

| Instance | Part | Used | Parked | Bypass |
| --- | --- | --- | --- | --- |
| logic.ic | UA78L05ACDR | 1 · logic | — | logic.ic.input, logic.ic.output |
| reference.ic | REF5050AIDGKR | 1 · reference | — | reference.ic.VCC |
| pool.front.amp.1 | OPA4197IPWR | 1/2/3 · hands/reference invert +REF to −REF, plus grounded, 7/6/5 · hands/sV1 plus wiper, minus E, drive B, 8/9/10 · hands/sV2 plus wiper, minus E, drive B, 14/13/12 · hands/sV3 plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | OPA4197IPWR | 1/2/3 · hands/sV4 plus wiper, minus E, drive B, 7/6/5 · hands/kREL1 unity wiper buffer, 8/9/10 · hands/kREL2 unity wiper buffer, 14/13/12 · hands/kREL3 unity wiper buffer | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | OPA4197IPWR | 1/2/3 · hands/kREL4 unity wiper buffer, 7/6/5 · send/oDOWN plus audio, unity feedback before limit, 8/9/10 · send/oUP plus audio, unity feedback before limit, 14/13/12 · send/oA plus CV, split feedback at tip and driver | — | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| pool.front.amp.4 | OPA4197IPWR | 1/2/3 · send/oB plus CV, split feedback at tip and driver | 7/6/5 · unity feedback to minus, plus at ground, output isolated, 8/9/10 · unity feedback to minus, plus at ground, output isolated, 14/13/12 · unity feedback to minus, plus at ground, output isolated | pool.front.amp.4.VCC, pool.front.amp.4.VEE |
| pool.front.cmp.1 | LM393BIPWR | 1/2/3 · hands/iCLK plus conditioned tip, minus CREF, collector 5 V logic, 7/6/5 · hands/iRST plus conditioned tip, minus CREF, collector 5 V logic | — | pool.front.cmp.1.VCC |
| handsamp1 | OPA4197IPWR | 1/2/3 · V1 buffer from + V1 wiper and − V1 buffer unity feedback, 7/6/5 · V2 buffer from + V2 wiper and − V2 buffer unity feedback, 8/9/10 · V3 buffer from + V3 wiper and − V3 buffer unity feedback, 14/13/12 · V4 buffer from + V4 wiper and − V4 buffer unity feedback | — | handsamp1VCC, handsamp1VEE |
| timenand1 | SN74HC132PWR | 1/2/3 · notreadiness = NAND(readiness, readiness), 4/5/6 · ready = NAND(notreadiness, notreadiness), 9/10/8 · notRST = NAND(RST, RST), 12/13/11 · STOP = NAND(ready, notRST) | — | timenand15V |
| timenand2 | SN74HC132PWR | 1/2/3 · RUN = NAND(STOP, STOP), 4/5/6 · notCLK = NAND(CLK, CLK), 9/10/8 · clean = NAND(notCLK, notCLK), 12/13/11 · notguardAckRC = NAND(guardAckRC, guardAckRC) | — | timenand25V |
| timenand3 | SN74HC132PWR | 1/2/3 · guardAck = NAND(notguardAckRC, notguardAckRC), 4/5/6 · notguardAck = NAND(guardAck, guardAck), 9/10/8 · N11 = NAND(RUN, notguardAck), 12/13/11 · notN11 = NAND(N11, N11) | — | timenand35V |
| timenand4 | SN74HC132PWR | 1/2/3 · N13 = NAND(RUN, notguardAck), 4/5/6 · notN13 = NAND(N13, N13), 9/10/8 · N15 = NAND(notroll, RUN), 12/13/11 · notsettledRC = NAND(settledRC, settledRC) | — | timenand45V |
| timenand5 | SN74HC132PWR | 1/2/3 · settled = NAND(notsettledRC, notsettledRC), 4/5/6 · N18 = NAND(RUN, notguardReq), 9/10/8 · notN18 = NAND(N18, N18), 12/13/11 · N20 = NAND(visible, Q0) | — | timenand55V |
| timenand6 | SN74HC132PWR | 1/2/3 · notN20 = NAND(N20, N20), 4/5/6 · N22 = NAND(visible, Q1), 9/10/8 · notN22 = NAND(N22, N22), 12/13/11 · N24 = NAND(visible, Q2) | — | timenand65V |
| timenand7 | SN74HC132PWR | 1/2/3 · notN24 = NAND(N24, N24), 4/5/6 · N26 = NAND(visible, Q3), 9/10/8 · notN26 = NAND(N26, N26), 12/13/11 · notpickAckRC = NAND(pickAckRC, pickAckRC) | — | timenand75V |
| timenand8 | SN74HC132PWR | 1/2/3 · pickAck = NAND(notpickAckRC, notpickAckRC), 4/5/6 · notpickAck = NAND(pickAck, pickAck), 9/10/8 · N31 = NAND(RUN, notpickAck), 12/13/11 · notN31 = NAND(N31, N31) | — | timenand85V |
| timenand9 | SN74HC132PWR | 1/2/3 · notDOWNAckRC = NAND(DOWNAckRC, DOWNAckRC), 4/5/6 · DOWNAck = NAND(notDOWNAckRC, notDOWNAckRC), 9/10/8 · notDOWNAck = NAND(DOWNAck, DOWNAck), 12/13/11 · N36 = NAND(RUN, notDOWNAck) | — | timenand95V |
| timenand10 | SN74HC132PWR | 1/2/3 · notN36 = NAND(N36, N36), 4/5/6 · notfallAck = NAND(fallAck, fallAck), 9/10/8 · N39 = NAND(RUN, notfallAck), 12/13/11 · notN39 = NAND(N39, N39) | — | timenand105V |
| timenand11 | SN74HC132PWR | 1/2/3 · notclean = NAND(clean, clean), 4/5/6 · notfallAckRC = NAND(fallAckRC, fallAckRC), 9/10/8 · fallAck = NAND(notfallAckRC, notfallAckRC), 12/13/11 · N44 = NAND(RUN, notfallAck) | — | timenand115V |
| timenand12 | SN74HC132PWR | 1/2/3 · notN44 = NAND(N44, N44), 4/5/6 · notUPAckRC = NAND(UPAckRC, UPAckRC), 9/10/8 · UPAck = NAND(notUPAckRC, notUPAckRC), 12/13/11 · notUPAck = NAND(UPAck, UPAck) | — | timenand125V |
| timenand13 | SN74HC132PWR | 1/2/3 · N49 = NAND(RUN, notUPAck), 4/5/6 · notN49 = NAND(N49, N49) | 9/10/8 · Both inputs grounded, Y open, 12/13/11 · Both inputs grounded, Y open | timenand135V |
| timeff1 | SN74HC74PWR | 1/2/3/4/5/6 · guardReq samples 5V on clean rise. /CLR notN11, /PRE high, complement notguardReq, 13/12/11/10/9/8 · active samples 5V on notguard rise. /CLR RUN, /PRE high, complement notactive | — | timeff15V |
| timeff2 | SN74HC74PWR | 1/2/3/4/5/6 · step samples active on guard rise. /CLR notN13, /PRE high, complement notstep, 13/12/11/10/9/8 · visible samples 5V on settled rise. /CLR notN18, /PRE high, complement notvisible | — | timeff25V |
| timeff3 | SN74HC74PWR | 1/2/3/4/5/6 · pickReq samples 5V on notguard rise. /CLR notN31, /PRE high, complement notpickReq, 13/12/11/10/9/8 · DOWNReq samples 5V on notpick rise. /CLR notN36, /PRE high, complement notDOWNReq | — | timeff35V |
| timeff4 | SN74HC74PWR | 1/2/3/4/5/6 · armed samples 5V on clean rise. /CLR notN39, /PRE high, complement notarmed, 13/12/11/10/9/8 · fallReq samples armed on notclean rise. /CLR notN44, /PRE high, complement notfallReq | — | timeff45V |
| timeff5 | SN74HC74PWR | 1/2/3/4/5/6 · UPReq samples 5V on notfall rise. /CLR notN49, /PRE high, complement notUPReq | 13/12/11/10/9/8 · D and clock grounded, preset and clear high, outputs open | timeff55V |
| timetime1 | CD74HC221M96 | 13/1/2/3/14/15 · guard on guardReq rise at B, A low, /CLR RUN, inverse notguard, 5/9/10/11/6/7 · roll on Q4 rise at B, A low, /CLR RUN, inverse notroll | — | timetime15V |
| timetime2 | CD74HC221M96 | 13/1/2/3/14/15 · pick on pickReq rising at B, A grounded, /CLR RUN, complement notpick, 5/9/10/11/6/7 · DOWN on DOWNReq rise at B, A low, /CLR RUN, inverse notDOWN | — | timetime25V |
| timetime3 | CD74HC221M96 | 13/1/2/3/14/15 · fall on fallReq rising at B, A grounded, /CLR RUN, complement notfall, 5/9/10/11/6/7 · UP on UPReq rise at B, A low, /CLR RUN, inverse notUP | — | timetime35V |
| timecount1 | CD4017BM96 | 14/13/15/3/2/4 · 14 step, 13 GND, 15 N15. Q0…9 pins 3/2/4/7/10/1/5/6/9/11. Q0…Q3 address in order, Q4 wraps. Remaining Q and carry 12 open | — | timecount15V |
| pathmux1 | TMUX6112PWR | 3/1/2 · protected V1 through switch high on notN20 to press, 14/16/15 · protected REL1 through switch high on notN20 to answer, 11/9/10 · protected V2 through switch high on notN22 to press, 6/8/7 · protected REL2 through switch high on notN22 to answer | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | TMUX6112PWR | 3/1/2 · protected V3 through switch high on notN24 to press, 14/16/15 · protected REL3 through switch high on notN24 to answer, 11/9/10 · protected V4 through switch high on notN26 to press, 6/8/7 · protected REL4 through switch high on notN26 to answer | — | pathmux2VCC, pathmux2VEE |
| pathmux3 | TMUX6112PWR | 3/1/2 · A source through switch high on pick to A memory, 14/16/15 · A initial source through switch high on STOP to A memory, 11/9/10 · B source through switch high on fall to B memory, 6/8/7 · B initial source through switch high on STOP to B memory | — | pathmux3VCC, pathmux3VEE |
| pathamp1 | OPA4197IPWR | 1/2/3 · pressBuf from + press and − pressBuf unity feedback, 7/6/5 · answerBuf from + answer and − answerBuf unity feedback, 8/9/10 · A from + A memory and − A unity feedback, 14/13/12 · B from + B memory and − B unity feedback | — | pathamp1VCC, pathamp1VEE |

## P120-Core · proposed population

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
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 4 | sV1.panel, sV2.panel, sV3.panel, sV4.panel | assembly, lamp |
| front | lamp current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 4 | sV1.sense, sV2.sense, sV3.sense, sV4.sense | assembly |
| front | lamp return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 4 | sV1.reverse, sV2.reverse, sV3.reverse, sV4.reverse | assembly, manufacturer evidence |
| front | continuous | 100k linear | 20% | 50 mW 20 V DC | Bourns | PTV09A-4025F-B104 | 9 mm potentiometer, rear mount, 25 mm flat shaft (THT) | C5830005 | unresolved | 4 | kREL1.panel, kREL2.panel, kREL3.panel, kREL4.panel | assembly |
| front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 2 | iCLK.panel, iRST.panel | assembly, manufacturer evidence, model |
| front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.load, iRST.load | assembly |
| front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 2 | iCLK.series, iRST.series | assembly |
| front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 2 | iCLK.clamp, iRST.clamp | assembly, suffix |
| front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 2 | iCLK.hyst, iRST.hyst | assembly |
| front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 2 | iCLK.pull, iRST.pull | assembly |
| front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 4 | oDOWN.panel, oUP.panel, oA.panel, oB.panel | assembly, manufacturer evidence, model |
| front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 4 | oDOWN.limit, oUP.limit, oA.limit, oB.limit | assembly |
| front | remote feedback | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 2 | oA.sense, oB.sense | assembly |
| front | local compensation | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 2 | oA.fast, oB.fast | assembly |
| engine | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 4 | mate2.plug, mate5.plug, mate18.plug, mate20.plug | assembly, manufacturer evidence |
| front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 4 | mate2.socket, mate5.socket, mate18.socket, mate20.socket | assembly, manufacturer evidence |
| front | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 4 | mate8.plug, mate10.plug, mate13.plug, mate16.plug | assembly, manufacturer evidence |
| engine | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 4 | mate8.socket, mate10.socket, mate13.socket, mate16.socket | assembly, manufacturer evidence |
| front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 4 | pool.front.amp.1, pool.front.amp.2, pool.front.amp.3, pool.front.amp.4 | assembly |
| front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 9 | pool.front.amp.1.VCC, pool.front.amp.1.VEE, pool.front.amp.2.VCC, pool.front.amp.2.VEE, pool.front.amp.3.VCC, pool.front.amp.3.VEE, pool.front.amp.4.VCC, pool.front.amp.4.VEE, pool.front.cmp.1.VCC | assembly |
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
| engine | V1 to protected V1 | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | V1Isolate | assembly |
| engine | REL1 to protected REL1 | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | REL1Isolate | assembly |
| engine | V2 to protected V2 | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | V2Isolate | assembly |
| engine | REL2 to protected REL2 | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | REL2Isolate | assembly |
| engine | V3 to protected V3 | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | V3Isolate | assembly |
| engine | REL3 to protected REL3 | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | REL3Isolate | assembly |
| engine | V4 to protected V4 | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | V4Isolate | assembly |
| engine | REL4 to protected REL4 | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | REL4Isolate | assembly |
| engine | press to ground | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | pressIdle | assembly |
| engine | answer to ground | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | answerIdle | assembly |
| engine | pick to pickAckRC | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | pickAckR | assembly |
| engine | pickAckRC to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | pickAckC | assembly |
| engine | pick RXCX to pick midpoint | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | pickr1 | assembly |
| engine | pick midpoint to 5V | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | pickr2 | assembly |
| engine | pick CX to RXCX | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | pickcap | assembly |
| engine | pressBuf to A source | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | Alimit | assembly |
| engine | Lane memory | 100 nF C0G | ±5% | 50 VDC | TDK | CGA5L2C0G1H104J160AA | 1206 | C2167479 | unresolved | 1 | Acap | assembly, warm insulation |
| engine | GND to A initial source | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | Aclear | assembly |
| engine | DOWN to DOWNAckRC | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | DOWNAckR | assembly |
| engine | DOWNAckRC to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | DOWNAckC | assembly |
| engine | DOWN RXCX to 5V | 37.4k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0737K4L | 0603 | C163425 | unresolved | 1 | DOWNR | assembly |
| engine | DOWN CX to RXCX | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | DOWNC | assembly |
| engine | fall to fallAckRC | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | fallAckR | assembly |
| engine | fallAckRC to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | fallAckC | assembly |
| engine | fall RXCX to fall midpoint | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | fallr1 | assembly |
| engine | fall midpoint to 5V | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | fallr2 | assembly |
| engine | fall CX to RXCX | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | fallcap | assembly |
| engine | answerBuf to B source | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | Blimit | assembly |
| engine | Lane memory | 100 nF C0G | ±5% | 50 VDC | TDK | CGA5L2C0G1H104J160AA | 1206 | C2167479 | unresolved | 1 | Bcap | assembly, warm insulation |
| engine | GND to B initial source | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | Bclear | assembly |
| engine | UP to UPAckRC | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | UPAckR | assembly |
| engine | UPAckRC to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | UPAckC | assembly |
| engine | UP RXCX to 5V | 37.4k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0737K4L | 0603 | C163425 | unresolved | 1 | UPR | assembly |
| engine | UP CX to RXCX | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | UPC | assembly |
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
| engine | timenand12 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand125V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand12 | assembly |
| engine | timenand13 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand135V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand13 | assembly |
| engine | timeff1 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timeff15V | assembly |
| engine | ff sections | Dual positive-edge D register | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC74PWR | TSSOP-14 (PW) | C6761 | unresolved | 1 | timeff1 | assembly |
| engine | timeff2 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timeff25V | assembly |
| engine | ff sections | Dual positive-edge D register | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC74PWR | TSSOP-14 (PW) | C6761 | unresolved | 1 | timeff2 | assembly |
| engine | timeff3 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timeff35V | assembly |
| engine | ff sections | Dual positive-edge D register | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC74PWR | TSSOP-14 (PW) | C6761 | unresolved | 1 | timeff3 | assembly |
| engine | timeff4 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timeff45V | assembly |
| engine | ff sections | Dual positive-edge D register | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC74PWR | TSSOP-14 (PW) | C6761 | unresolved | 1 | timeff4 | assembly |
| engine | timeff5 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timeff55V | assembly |
| engine | ff sections | Dual positive-edge D register | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC74PWR | TSSOP-14 (PW) | C6761 | unresolved | 1 | timeff5 | assembly |
| engine | timetime1 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timetime15V | assembly |
| engine | time sections | CD74HC221M96 | See limits, no nominal passive tolerance | 2 to 6 V supply | Texas Instruments | CD74HC221M96 | SOIC-16 (D) | C133954 | unresolved | 1 | timetime1 | assembly |
| engine | timetime2 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timetime25V | assembly |
| engine | time sections | CD74HC221M96 | See limits, no nominal passive tolerance | 2 to 6 V supply | Texas Instruments | CD74HC221M96 | SOIC-16 (D) | C133954 | unresolved | 1 | timetime2 | assembly |
| engine | timetime3 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timetime35V | assembly |
| engine | time sections | CD74HC221M96 | See limits, no nominal passive tolerance | 2 to 6 V supply | Texas Instruments | CD74HC221M96 | SOIC-16 (D) | C133954 | unresolved | 1 | timetime3 | assembly |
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

Proposed fitted total 195

- Separate finish · 4 × Jtung LS10125ZW D shaft knobs, verify insert and pointer
- Separate finish · 2 × Black jack nuts
- Separate finish · 4 × Red jack nuts
- Separate finish · 6 × Silver 6 × 9 × 0.5 mm washers
- Separate mechanical · 1 × Grounded 3U panel, selected alternative only
- Separate mechanical · 4 × 12 mm M3 loose stack posts
- Separate mechanical · 8 × M3 stack fasteners
- Separate mechanical · 2 × Rack fasteners, two diagonal
- Separate lead · 1 × Keyed rack power ribbon
