# Drawn Cycle · P028-Core

Lift only H4. Listen to DRAW against RAMP as you lower the filter bandwidth with EDGE. Restore the bright end to see where the terrace begins.

**Physical hold · tests NOT RUN.** [Design and component evidence](engineering.md#p028) · [Grouped population](P028-Core-bom.md) · [Expanded CSV](P028-Core.csv)

## Playing states

| Condition | Response |
| --- | --- |
| Timing | Six forward intervals per cycle, address changes asynchronously. RESET ignores another rise during the 26 µs one-shot. |
| Startup | 100 kΩ and 1 µF feed Schmitt power-on logic. Delay RUN through 10 kΩ and 1 nF to Ready before sensing low. Allow 0.5 s after both rails stabilize. |
| Reset | RUN low disarms RESET. Require low after Ready and a fresh rise. Holding RESET high across startup neither triggers nor stops playback. |
| Simultaneous | Read live heights even during RESET. Discard the partial slot during restart. |
| Clipping | Reject overrange at the scanner. DRAW can move by a full height on a large step. |
| Inactive | RAMP runs continuously. Only equal effective heights after any replacement give a constant stream and settled DC silence on DRAW. |
| Failure | A binary carry can momentarily read the wrong height. Disregard output on undervoltage, missing rail or short. |
| Recovery | Remove fault and power down to discharge. Restore both rails, wait for startup and repeat the experiment with the stated patch. |
| Impedance | High impedance wipers stay on front. Engine keeps timing capacitors and current nodes local. Cross buffered signals, protected supplies and filtered switch contacts only. |
| Depth with cable | Two boards, 10 mm shoulder, 12 mm posts. Allow 53 mm including plug and bend plus provisional 5 mm reserve. Check cable and engagement. |

## Signal flow

```mermaid
flowchart LR
  rack["rack · power · engine"]
  hands["hands · mixed · front"]
  time["time · logic · engine"]
  path["path · mixed · engine"]
  send["send · analog · front"]
  rack -->|"5V and GND · supply"| time
  rack -->|"VCC, VEE, 5V, GND · supply"| path
  rack -->|"VCC, VEE, GND, 5V, CREF · supply"| hands
  hands -->|"+REF, -REF · reference"| path
  hands -->|"VCC, VEE, GND · supply"| send
  hands -->|"RESET · logic or RC sense"| time
  hands -->|"FREQ, TUNE, H1, H2, H3, H4, H5, H6, PITCH · buffered CV and audio"| path
  hands -->|"DRAW · smoothed audio"| send
  path -->|"RawEDGE · buffered internal source"| hands
  path -->|"RAMP · audio and monitor"| send
  rack -->|"N5 · regulated negative"| path
  time -->|"Fire · shaped reset request"| path
  path -->|"ScanLow1…5 · thermometer to active low"| time
  time -->|"notScanBitN0, notScanBitN1, notScanBitN2 · positive scanner address"| path
```

| Block | Purpose | Operation | Topology | Instances |
| --- | --- | --- | --- | --- |
| rack | Protect and derive rails | Shroud and protect each polarity, regulate local logic | Series Schottky and PTC, 5 V linear regulator | 19 |
| hands | Read FREQ, EDGE, TUNE, H1, H2, H3, H4, H5, H6, PITCH, RESET | Buffer jacks and tracks. Meter physical travel separately. | REF5050 and inverter, switched jacks, clamp pairs, followers and local filters | 66 |
| time | Choose an address | Prioritise the highest crossed boundary, then invert each bit | Five thresholds per encoder and Schmitt inversions | 21 |
| path | Read and reconstruct | Resolve the address against a supply-proportional ladder. AC couple before the variable front filter. | AS3340AD, LM393B and 4051 | 84 |
| send | Drive RAMP, DRAW | Drive one cable per jack | Audio followers with 1.5 kΩ out of loop | 8 |

| Pair | Mates | Contacts in order |
| --- | --- | --- |
| mate2 | mate2.plug ↔ mate2.socket | VCC, VEE, GND |
| mate5 | mate5.plug ↔ mate5.socket | 5V, CREF, NC |
| mate7 | mate7.plug ↔ mate7.socket | +REF, -REF, NC |
| mate10 | mate10.plug ↔ mate10.socket | RESET, NC, NC |
| mate11 | mate11.plug ↔ mate11.socket | FREQ, TUNE, H1 |
| mate14 | mate14.plug ↔ mate14.socket | H2, H3, H4 |
| mate17 | mate17.plug ↔ mate17.socket | H5, H6, PITCH |
| mate21 | mate21.plug ↔ mate21.socket | RawEDGE, NC, NC |
| mate22 | mate22.plug ↔ mate22.socket | RAMP, NC, NC |

## Interface

ID retains the physical role and original legend. Toggle meanings run from open to grounded sense. Verify lever direction before print.

| ID | Print | Role | Action | Priority | Range | Default or normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kFREQ | FREQ | continuous | Raise the shared pitch before external modulation | secondary | 0…2.5 octaves | Clockwise increases | Wiper follower | — | kFREQ.panel |
| kEDGE | EDGE | continuous | Lower reconstruction bandwidth | live | about 16 kHz to 158 Hz | Clockwise increases | 1 kΩ series plus local 10 nF filter | — | partkEDGE |
| bTUNE | TUNE | centre click | Trim pitch around the centre click | secondary | ±0.201 octave | Clockwise increases | Wiper follower | — | bTUNE.panel |
| sH1 | H1 | unipolar fader | Raise sample 1 before DC removal | live | 0…5 V track | Up increases | Wiper follower | Integral red follows physical travel, dark at bottom. External CV excluded · 4.7 kΩ return, brightness on hold | partsH1 |
| sH2 | H2 | unipolar fader | Raise sample 2 before DC removal | live | 0…5 V track | Up increases | Wiper follower | Integral red follows physical travel, dark at bottom. External CV excluded · 4.7 kΩ return, brightness on hold | partsH2 |
| sH3 | H3 | unipolar fader | Raise sample 3 before DC removal | live | 0…5 V track | Up increases | Wiper follower | Integral red follows physical travel, dark at bottom. External CV excluded · 4.7 kΩ return, brightness on hold | partsH3 |
| sH4 | H4 | unipolar fader | Raise sample 4 before DC removal | live | 0…5 V track | Up increases | Wiper follower | Integral red follows physical travel, dark at bottom. External CV excluded · 4.7 kΩ return, brightness on hold | partsH4 |
| sH5 | H5 | unipolar fader | Raise sample 5 before DC removal | live | 0…5 V track | Up increases | Wiper follower | Integral red follows physical travel, dark at bottom. External CV excluded · 4.7 kΩ return, brightness on hold | partsH5 |
| sH6 | H6 | unipolar fader | Raise sample 6 before DC removal | live | 0…5 V track | Up increases | Wiper follower | Integral red follows physical travel, dark at bottom. External CV excluded · 4.7 kΩ return, brightness on hold | partsH6 |
| iPITCH | PITCH | input | Transpose all oscillators | patch | 0…1 V, 1 V/octave | 0 V | 1 MΩ nominal | — | iPITCH.panel |
| iRESET | RESET | input | Restart on a fresh rise after observing low when ready | patch | 0…5 V, low ≤0.8 V, high ≥2.2 V | 0 V | 100 kΩ shunt and 100 kΩ series | — | iRESET.panel |
| oRAMP | RAMP | output | Continuous centred forward saw | patch | ±3.8 V | Free running | ≥100 kΩ, ≤2 nF | — | oRAMP.panel |
| oDRAW | DRAW | output | AC coupled height stream | patch | up to ±5 V | Free running | ≥100 kΩ, ≤2 nF | — | oDRAW.panel |

## Calculated checks

Within the 96 mA arithmetic screen only. Check actual hot current and inrush.

| Quantity | Calculation | Result | Assumption |
| --- | --- | --- | --- |
| Fourth terrace onset | 1000 × 3 / (6 × 350) | 1.428571 ms | Saw wrap is time zero |
| Shared analog per rail | 36 + 0 + 0 + 0.00 | 36.0 mA | Quad amplifiers, gain cells, OTAs and switch allowance, including unused channels |
| Reference | 6 × 0.625 + 1 × 1.25 + 2 × 0.063 + 1 × 0.67 + 1 | 6.796 mA | Minimum track resistances and 1 mA for networks. Count even rheostats as reference loads |
| Lamps | 6 × 1.08 | 6.48 mA | Every integral LED at full travel |
| Logic feed | 7 + 1 × 1.13 + 5 × 0.54 + 2 | 12.83 mA | Regulator, gate and local pull-ups, switching and threshold allowance |
| Protected positive | 36.00 + 3.20 + 1 × 6.5 + 12.83 + 6.796 + 1.2 + 6.48 + 6 | 79.006 mA | Analog, comparators, oscillators, logic, reference and IQ, lamps and other loads |
| Protected negative | 36.00 + 14 + 8 | 58.0 mA | Analog, oscillator regulator including bias, return reserve |
| Rack dissipation envelope | 12 × (79.006 + 58.000) | 1644.072 mW | All input power as heat. Excludes shorts, inrush and external faults |

## First rejection test

A binary carry can momentarily read the wrong height.

Set H4 high and all others low. Probe the scanner common and RAMP at 55 and 350 Hz. Walk the high sample over all six positions. Sweep EDGE separately. Release power-on clear with the raw input high, low and rising during clear. Repeat after a full discharge.

Proposed pass condition — At 350 Hz only slot four exceeds half scale for H4, within 5% of an ideal slot. No other excursion above half scale lasting 2 µs. No pulse on release or while held high. After at least 50 µs low following Ready, exactly one pulse on the next rise.

## Allocation

198 proposed fitted parts. All 173 groups have an open assembly route. Additional open fields affect 1206L016WR, AS3340AD, BAT54S,215, BAV199-7-F, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, PTL30-10R0-103B2. See the expanded CSV for their consequences and resolution.

| Package | Active sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.front.amp.1 | 1/2/3 hands/reference invert +REF to −REF, plus grounded · 7/6/5 hands/kFREQ unity wiper buffer · 8/9/10 hands/bTUNE unity wiper buffer · 14/13/12 hands/iPITCH sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/oRAMP plus audio, unity feedback before limit · 7/6/5 send/oDRAW plus audio, unity feedback before limit | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iRESET plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| minus5 | 1 Dedicated negative oscillator rail | — | minus5VEE, minus5N5 |
| RAMPCore | 1 RAMP oscillator | — | RAMPCoreVCC, RAMPCoreN5 |
| ScanEncoder | 1 Highest passed Scan boundary | — | ScanEncoder5V |
| Read | 13 Y0 · 14 Y1 · 15 Y2 · 12 Y3 · 1 Y4 · 5 Y5 | 2 Ground Y6 · 4 Ground Y7 | Read5V |
| handsamp1 | 1/2/3 DRAW from + EDGE filtered and − DRAW unity feedback · 7/6/5 H1 from + H1 raw wiper and − H1 unity feedback · 8/9/10 H1 B from + H1 raw wiper and − H1 E · 14/13/12 H2 from + H2 raw wiper and − H2 unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3 H2 B from + H2 raw wiper and − H2 E · 7/6/5 H3 from + H3 raw wiper and − H3 unity feedback · 8/9/10 H3 B from + H3 raw wiper and − H3 E · 14/13/12 H4 from + H4 raw wiper and − H4 unity feedback | — | handsamp2VCC, handsamp2VEE |
| handsamp3 | 1/2/3 H4 B from + H4 raw wiper and − H4 E · 7/6/5 H5 from + H5 raw wiper and − H5 unity feedback · 8/9/10 H5 B from + H5 raw wiper and − H5 E · 14/13/12 H6 from + H6 raw wiper and − H6 unity feedback | — | handsamp3VCC, handsamp3VEE |
| handsamp4 | 1/2/3 H6 B from + H6 raw wiper and − H6 E | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsamp4VCC, handsamp4VEE |
| timenand1 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 STOP = NAND(POR, 5V) · 9/10/8 RUN = NAND(STOP, STOP) · 12/13/11 notReadyRC = NAND(ReadyRC, ReadyRC) | — | timenand15V |
| timenand2 | 1/2/3 Ready = NAND(notReadyRC, notReadyRC) · 4/5/6 notRESET = NAND(RESET, RESET) · 9/10/8 N7 = NAND(Ready, notRESET) · 12/13/11 notN7 = NAND(N7, N7) | — | timenand25V |
| timenand3 | 1/2/3 N9 = NAND(Armed, RESET) · 4/5/6 FreshReset = NAND(N9, N9) · 9/10/8 notScanBitN0 = NAND(ScanBitN0, ScanBitN0) · 12/13/11 notScanBitN1 = NAND(ScanBitN1, ScanBitN1) | — | timenand35V |
| timenand4 | 1/2/3 notScanBitN2 = NAND(ScanBitN2, ScanBitN2) | 4/5/6 Both inputs grounded, Y open · 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand45V |
| pathamp1 | 1/2/3 Third from + Div3 and − Third unity feedback · 7/6/5 minusThird from + GND and − minusThird virtual ground · 8/9/10 RAMPDriver from + RAMPPeak and − RAMPDriver unity feedback · 14/13/12 RAMPSaw from + RAMP pin 8 and − RAMPSaw unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 RAMP from + GND and − RAMP virtual ground · 7/6/5 HalfSaw from + HalfSawNode and − HalfSaw unity feedback · 8/9/10 ReadBuffer from + Read common 3 and − ReadBuffer unity feedback · 14/13/12 RawEDGE from + AC node and − RawEDGE unity feedback | — | pathamp2VCC, pathamp2VEE |
| timeff1 | 1/2/3/4/5/6 Armed samples 5V on notN7 rise. /CLR RUN, /PRE high, complement notArmed | 13/12/11/10/9/8 D and clock grounded, preset and clear high, outputs open | timeff15V |
| timetime1 | 13/1/2/3/14/15 Fire on FreshReset rise at B, A low, /CLR RUN, inverse notFire | 5/9/10/11/6/7 A, B, clear low. Outputs and RC pins isolated | timetime15V |
| pathcmp1 | 1/2/3 ScanLow1 open collector, + Scan1 and − HalfSaw · 7/6/5 ScanLow2 open collector, + Scan2 and − HalfSaw | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 ScanLow3 open collector, + Scan3 and − HalfSaw · 7/6/5 ScanLow4 open collector, + Scan4 and − HalfSaw | — | pathcmp2VCC |
| pathcmp3 | 1/2/3 ScanLow5 open collector, + Scan5 and − HalfSaw | 7/6/5 plus ground, minus +REF, output isolated | pathcmp3VCC |
