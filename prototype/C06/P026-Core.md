# Alternating Sync Duet · P026-Core

Hold ROOT at 110 Hz. Pull RATIOA up and RATIOB down, then move BLEND through centre. Listen for a repeating two-cycle accent. Select ALL to remove that alternation.

**Physical hold · tests NOT RUN.** [Design and component evidence](engineering.md#p026) · [Grouped population](P026-Core-bom.md) · [Expanded CSV](P026-Core.csv)

## Playing states

| Condition | Response |
| --- | --- |
| Timing | Beat follows the first fresh saw wrap after arming and each wrap thereafter. Delayed trigger about 10 µs later, reset strobe about 26 µs. |
| Startup | 100 kΩ and 1 µF feed Schmitt power-on logic. Delay RUN through 10 kΩ and 1 nF to Ready before sensing low. Allow 0.5 s after both rails stabilize. |
| Reset | RUN low clears parity, mode and Armed. Require a low after Ready before accepting a rise. A held high cannot launch. First accepted Beat selects A in ALT. |
| Simultaneous | Apply the sampled mode to the current assignment. Continue parity even in ALL. |
| Clipping | Out-of-range summed pitch can lose calibration or saturate the exponential core. |
| Inactive | The unselected oscillator plays freely. The dry outputs ignore BLEND. |
| Failure | An opposite-polarity tail at pin 6 can reset a voice twice. Disregard output on undervoltage, missing rail or short. |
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
  rack -->|"VCC, VEE, GND, 5V · supply"| hands
  hands -->|"+REF, -REF · reference"| path
  hands -->|"VCC, VEE, GND · supply"| send
  hands -->|"BOTHFilter · logic or RC sense"| time
  hands -->|"FREQ, TUNE, RATIOA, RATIOB, BLEND, PITCH, A-CV, B-CV · buffered CV and audio"| path
  path -->|"ROOT, A, B, PAIR · audio and monitor"| send
  rack -->|"N5 · regulated negative"| path
  path -->|"Cycle · 5 V collector, rising on saw wrap"| time
  time -->|"notN21 to A, notN26 to B · steered positive reset"| path
```

| Block | Purpose | Operation | Topology | Instances |
| --- | --- | --- | --- | --- |
| rack | Protect and derive rails | Shroud and protect each polarity, regulate local logic | Series Schottky and PTC, 5 V linear regulator | 16 |
| hands | Read FREQ, TUNE, BOTH, RATIOA, RATIOB, BLEND, PITCH, A-CV, B-CV | Buffer jacks and tracks. Meter physical travel separately. | REF5050 and inverter, switched jacks, clamp pairs, followers and local filters | 54 |
| time | Commit pair assignments | Delay the root wrap until the sampled controls settle | Alternating register and gated one-shot | 29 |
| path | Generate three pitches | Sum currents into pin 15 on all three cores. Steer pin 6 on the two slaves and crossfade the buffered triangles. | Three AS3340AD, SSI2164 blend | 142 |
| send | Drive ROOT, A, B, PAIR | Drive one cable per jack | Audio followers with 1.5 kΩ out of loop | 13 |

| Pair | Mates | Contacts in order |
| --- | --- | --- |
| mate2 | mate2.plug ↔ mate2.socket | VCC, VEE, GND |
| mate5 | mate5.plug ↔ mate5.socket | 5V, NC, NC |
| mate6 | mate6.plug ↔ mate6.socket | +REF, -REF, NC |
| mate9 | mate9.plug ↔ mate9.socket | BOTHFilter, NC, NC |
| mate10 | mate10.plug ↔ mate10.socket | FREQ, TUNE, RATIOA |
| mate13 | mate13.plug ↔ mate13.socket | RATIOB, BLEND, PITCH |
| mate16 | mate16.plug ↔ mate16.socket | A-CV, B-CV, NC |
| mate18 | mate18.plug ↔ mate18.socket | ROOT, A, B |
| mate21 | mate21.plug ↔ mate21.socket | PAIR, NC, NC |

## Interface

ID retains the physical role and original legend. Toggle meanings run from open to grounded sense. Verify lever direction before print.

| ID | Print | Role | Action | Priority | Range | Default or normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kFREQ | FREQ | continuous | Raise the shared pitch before external modulation | secondary | 0…2.5 octaves | Clockwise increases | Wiper follower | — | kFREQ.panel |
| bTUNE | TUNE | centre click | Trim pitch around the centre click | secondary | ±0.201 octave | Clockwise increases | Wiper follower | — | bTUNE.panel |
| tBOTH | BOTH | two-state toggle | Alternate A then B, or reset both on each root cycle | live | First open, second grounded | Maintained position | 10 kΩ to 5 V | ALT → ALL | parttBOTH |
| sRATIOA | RATIOA | unipolar fader | Raise free A against ROOT | live | 1…5.66 times | Up increases | Wiper follower | Integral red follows physical travel, dark at bottom. External CV excluded · 4.7 kΩ return, brightness on hold | partsRATIOA |
| sRATIOB | RATIOB | unipolar fader | Raise free B against ROOT | live | 1…5.66 times | Up increases | Wiper follower | Integral red follows physical travel, dark at bottom. External CV excluded · 4.7 kΩ return, brightness on hold | partsRATIOB |
| sBLEND | BLEND | unipolar fader | Fade from A to B | live | 0…100% travel | Up increases | Wiper follower | Integral red follows physical travel, dark at bottom. External CV excluded · 4.7 kΩ return, brightness on hold | partsBLEND |
| iPITCH | PITCH | input | Transpose all oscillators | patch | 0…1 V, 1 V/octave | 0 V | 1 MΩ nominal | — | iPITCH.panel |
| iA-CV | A-CV | input | Move A alone | patch | ±1 V, half octave/V | 0 V | 1 MΩ nominal | — | iA-CV.panel |
| iB-CV | B-CV | input | Move B alone | patch | ±1 V, half octave/V | 0 V | 1 MΩ nominal | — | iB-CV.panel |
| oROOT | ROOT | output | Timing saw before steering | patch | ±3.8 V | Free running | ≥100 kΩ, ≤2 nF | — | oROOT.panel |
| oA | A | output | A triangle | patch | ±1.9 V | Free running | ≥100 kΩ, ≤2 nF | — | oA.panel |
| oB | B | output | B triangle | patch | ±1.9 V | Free running | ≥100 kΩ, ≤2 nF | — | oB.panel |
| oPAIR | PAIR | output | Blended triangles | patch | about ±2 V | Free running | ≥100 kΩ, ≤2 nF | — | oPAIR.panel |

## Calculated checks

Within the 96 mA arithmetic screen only. Check actual hot current and inrush.

| Quantity | Calculation | Result | Assumption |
| --- | --- | --- | --- |
| A reset interval | 2 × 1000 / 110 | 18.181818 ms | ALT, steady root |
| Shared analog per rail | 36 + 8 + 0 + 0.00 | 44.0 mA | Quad amplifiers, gain cells, OTAs and switch allowance, including unused channels |
| Reference | 3 × 0.625 + 1 × 1.25 + 1 × 0.063 + 3 × 0.67 + 1 | 6.198 mA | Minimum track resistances and 1 mA for networks. Count even rheostats as reference loads |
| Lamps | 3 × 1.08 | 3.24 mA | Every integral LED at full travel |
| Logic feed | 7 + 0 × 1.13 + 2 × 0.54 + 2 | 10.08 mA | Regulator, gate and local pull-ups, switching and threshold allowance |
| Protected positive | 44.00 + 0.80 + 3 × 6.5 + 10.08 + 6.198 + 1.2 + 3.24 + 6 | 91.018 mA | Analog, comparators, oscillators, logic, reference and IQ, lamps and other loads |
| Protected negative | 44.00 + 30 + 8 | 82.0 mA | Analog, oscillator regulator including bias, return reserve |
| Rack dissipation envelope | 12 × (91.018 + 82.000) | 2076.216 mW | All input power as heat. Excludes shorts, inrush and external faults |

## First rejection test

An opposite-polarity tail at pin 6 can reset a voice twice.

Probe ROOT wrap, two pin-6 excursions and both triangles over 1000 wraps at 28, 110 and 350 Hz. Change both ratios at the limits. Repeat with ALL. Release power-on clear with the raw input high, low and rising during clear. Repeat after a full discharge.

Proposed pass condition — Exactly 500 positive reset events per slave in ALT and 1000 each in ALL. No restart on the tail. No pulse on release or while held high. After at least 50 µs low following Ready, exactly one pulse on the next rise.

## Allocation

254 proposed fitted parts. All 216 groups have an open assembly route. Additional open fields affect 1206L016WR, 2MS1T1B1M2QES-5, AS3340AD, BAV199-7-F, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, PTL30-10R0-103B2, SSI2164S-TU. See the expanded CSV for their consequences and resolution.

| Package | Active sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.front.amp.1 | 1/2/3 hands/reference invert +REF to −REF, plus grounded · 7/6/5 hands/kFREQ unity wiper buffer · 8/9/10 hands/bTUNE unity wiper buffer · 14/13/12 hands/iPITCH sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/iA-CV sense follower, local feedback · 7/6/5 hands/iB-CV sense follower, local feedback · 8/9/10 send/oROOT plus audio, unity feedback before limit · 14/13/12 send/oA plus audio, unity feedback before limit | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | 1/2/3 send/oB plus audio, unity feedback before limit · 7/6/5 send/oPAIR plus audio, unity feedback before limit | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| minus5 | 1 Dedicated negative oscillator rail | — | minus5VEE, minus5N5 |
| ROOTCore | 1 ROOT oscillator | — | ROOTCoreVCC, ROOTCoreN5 |
| ACore | 1 A oscillator | — | ACoreVCC, ACoreN5 |
| BCore | 1 B oscillator | — | BCoreVCC, BCoreN5 |
| gain1 | 2/3/4 cell1 from A, VC FadeL, current to PAIRBus · 7/6/5 cell2 from B, VC FadeR, current to PAIRBus | 10/11/12 Ground input, control and output · 15/14/13 Ground input, control and output | gain1VCC, gain1VEE |
| timenand1 | 1/2/3 BOTH = NAND(BOTHFilter, BOTHFilter) · 4/5/6 notPOR = NAND(POR, POR) · 9/10/8 STOP = NAND(POR, 5V) · 12/13/11 RUN = NAND(STOP, STOP) | — | timenand15V |
| timenand2 | 1/2/3 notCycle = NAND(Cycle, Cycle) · 4/5/6 RawBeat = NAND(notCycle, notCycle) · 9/10/8 notReadyRC = NAND(ReadyRC, ReadyRC) · 12/13/11 Ready = NAND(notReadyRC, notReadyRC) | — | timenand25V |
| timenand3 | 1/2/3 notRawBeat = NAND(RawBeat, RawBeat) · 4/5/6 N10 = NAND(Ready, notRawBeat) · 9/10/8 notN10 = NAND(N10, N10) · 12/13/11 N12 = NAND(Armed, RawBeat) | — | timenand35V |
| timenand4 | 1/2/3 Beat = NAND(N12, N12) · 4/5/6 notLateRC = NAND(LateRC, LateRC) · 9/10/8 Late = NAND(notLateRC, notLateRC) · 12/13/11 N16 = NAND(Beat, Late) | — | timenand45V |
| timenand5 | 1/2/3 notN16 = NAND(N16, N16) · 4/5/6 N18 = NAND(Strobe, RUN) · 9/10/8 notN18 = NAND(N18, N18) · 12/13/11 N20 = NAND(notAll, notEven) | — | timenand55V |
| timenand6 | 1/2/3 N21 = NAND(notN18, N20) · 4/5/6 notN21 = NAND(N21, N21) · 9/10/8 N23 = NAND(Strobe, RUN) · 12/13/11 notN23 = NAND(N23, N23) | — | timenand65V |
| timenand7 | 1/2/3 N25 = NAND(notAll, Even) · 4/5/6 N26 = NAND(notN23, N25) · 9/10/8 notN26 = NAND(N26, N26) | 12/13/11 Both inputs grounded, Y open | timenand75V |
| handsamp1 | 1/2/3 RATIOA from + RATIOA raw wiper and − RATIOA unity feedback · 7/6/5 RATIOA B from + RATIOA raw wiper and − RATIOA E · 8/9/10 RATIOB from + RATIOB raw wiper and − RATIOB unity feedback · 14/13/12 RATIOB B from + RATIOB raw wiper and − RATIOB E | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3 BLEND from + BLEND raw wiper and − BLEND unity feedback · 7/6/5 BLEND B from + BLEND raw wiper and − BLEND E | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsamp2VCC, handsamp2VEE |
| pathamp1 | 1/2/3 Third from + Div3 and − Third unity feedback · 7/6/5 minusThird from + GND and − minusThird virtual ground · 8/9/10 ROOTSaw from + ROOT pin 8 and − ROOTSaw unity feedback · 14/13/12 ROOT from + GND and − ROOT virtual ground | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 ADriver from + APeak and − ADriver unity feedback · 7/6/5 A from + GND and − A virtual ground · 8/9/10 BDriver from + BPeak and − BDriver unity feedback · 14/13/12 B from + GND and − B virtual ground | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 Balance from + GND and − Balance virtual ground · 7/6/5 Opposite from + GND and − Opposite virtual ground · 8/9/10 FadeLDriver from + Opposite and − FadeL · 14/13/12 FadeRDriver from + Balance and − FadeR | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 PAIR from + GND and − PAIRBus | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp4VCC, pathamp4VEE |
| pathcmp1 | 1/2/3 Cycle open collector, + Third and − ROOTSaw | 7/6/5 plus ground, minus +REF, output isolated | pathcmp1VCC |
| timeff1 | 1/2/3/4/5/6 Armed samples 5V on notN10 rise. /CLR RUN, /PRE high, complement notArmed · 13/12/11/10/9/8 Even samples notEven on Beat rise. /CLR RUN, /PRE high, complement notEven | — | timeff15V |
| timeff2 | 1/2/3/4/5/6 All samples BOTH on Beat rise. /CLR RUN, /PRE high, complement notAll | 13/12/11/10/9/8 D and clock grounded, preset and clear high, outputs open | timeff25V |
| timetime1 | 13/1/2/3/14/15 Strobe on notN16 rise at B, A low, /CLR RUN, inverse notStrobe | 5/9/10/11/6/7 A, B, clear low. Outputs and RC pins isolated | timetime15V |
