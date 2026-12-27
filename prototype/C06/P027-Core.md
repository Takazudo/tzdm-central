# Vowel Packets · P027-Core

Hold BASE near 55 Hz, open LENGTH and sweep VOWEL. Raise ATTACK until the sharp beginning becomes a rounded vowel.

**Physical hold · tests NOT RUN.** [Design and component evidence](engineering.md#p027) · [Grouped population](P027-Core-bom.md) · [Expanded CSV](P027-Core.csv)

## Playing states

| Condition | Response |
| --- | --- |
| Timing | Every accepted BASE wrap starts clear after a short delay. Discharge for about 0.7 ms then compare age continuously. |
| Startup | 100 kΩ and 1 µF feed Schmitt power-on logic. Delay RUN through 10 kΩ and 1 nF to Ready before sensing low. Allow 0.5 s after both rails stabilize. |
| Reset | RUN low clears Armed, Seen and any divider. Require low after Ready and a fresh wrap. Inhibit playback until the first Clear ends. A high across release never counts. |
| Simultaneous | A new wrap truncates an unfinished window. CV and panel commands add continuously. |
| Clipping | Threshold below residual age suppresses the packet. Excess length can fill the period. |
| Inactive | Close to about 2.5 V loss bias. BASE and internal carrier continue. |
| Failure | Resetting a nonzero carrier before the gain closes may make an audible tick. Disregard output on undervoltage, missing rail or short. |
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
  hands -->|"VOWEL, LENGTH, ATTACK, FREQ, TUNE, PITCH, V-CV, L-CV · buffered CV and audio"| path
  path -->|"BASE, BURST · audio and monitor"| send
  rack -->|"N5 · regulated negative"| path
  path -->|"Cycle · 5 V collector, rising on saw wrap"| time
  time -->|"Clear · 5 V sync and envelope restart"| path
  path -->|"BeforeEnd · collector window"| time
  time -->|"notN21 and N21 · gate and inverse"| path
```

| Block | Purpose | Operation | Topology | Instances |
| --- | --- | --- | --- | --- |
| rack | Protect and derive rails | Shroud and protect each polarity, regulate local logic | Series Schottky and PTC, 5 V linear regulator | 16 |
| hands | Read VOWEL, LENGTH, ATTACK, FREQ, TUNE, PITCH, V-CV, L-CV | Buffer jacks and tracks. Meter physical travel separately. | REF5050 and inverter, switched jacks, clamp pairs, followers and local filters | 49 |
| time | Frame each syllable | Start the discharge before allowing a new attack | One-shot and comparator window | 24 |
| path | Shape one carrier | Compare one shared age ramp with the end command. Convert remaining attack distance to exponential gain. | Two AS3340AD, reset RC and SSI2164 | 120 |
| send | Drive BASE, BURST | Drive one cable per jack | Audio followers with 1.5 kΩ out of loop | 5 |

| Pair | Mates | Contacts in order |
| --- | --- | --- |
| mate2 | mate2.plug ↔ mate2.socket | VCC, VEE, GND |
| mate5 | mate5.plug ↔ mate5.socket | 5V, NC, NC |
| mate6 | mate6.plug ↔ mate6.socket | +REF, -REF, NC |
| mate9 | mate9.plug ↔ mate9.socket | VOWEL, LENGTH, ATTACK |
| mate12 | mate12.plug ↔ mate12.socket | FREQ, TUNE, PITCH |
| mate15 | mate15.plug ↔ mate15.socket | V-CV, L-CV, NC |
| mate17 | mate17.plug ↔ mate17.socket | BASE, BURST, NC |

## Interface

ID retains the physical role and original legend. Toggle meanings run from open to grounded sense. Verify lever direction before print.

| ID | Print | Role | Action | Priority | Range | Default or normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sVOWEL | VOWEL | unipolar fader | Raise the synchronous carrier | live | 2…11.3 times | Up increases | Wiper follower | Integral red follows physical travel, dark at bottom. External CV excluded | sVOWEL.panel |
| sLENGTH | LENGTH | unipolar fader | Raise the packet end threshold | live | about 1…11 ms including clear | Up increases | Wiper follower | Integral red follows physical travel, dark at bottom. External CV excluded | sLENGTH.panel |
| sATTACK | ATTACK | unipolar fader | Delay full level within the packet | live | 0…approximately 7 ms | Up increases | Wiper follower | Integral red follows physical travel, dark at bottom. External CV excluded | sATTACK.panel |
| kFREQ | FREQ | continuous | Raise the shared pitch before external modulation | secondary | 0…2.5 octaves | Clockwise increases | Wiper follower | — | kFREQ.panel |
| bTUNE | TUNE | centre click | Trim pitch around the centre click | secondary | ±0.201 octave | Clockwise increases | Wiper follower | — | bTUNE.panel |
| iPITCH | PITCH | input | Transpose all oscillators | patch | 0…1 V, 1 V/octave | 0 V | 1 MΩ nominal | — | iPITCH.panel |
| iV-CV | V-CV | input | Shift the carrier ratio | patch | ±1 V, half octave/V | 0 V | 1 MΩ nominal | — | iV-CV.panel |
| iL-CV | L-CV | input | Move packet end voltage | patch | ±1 V | 0 V | 1 MΩ nominal | — | iL-CV.panel |
| oBASE | BASE | output | Continuous timing saw | patch | ±3.8 V | Free running | ≥100 kΩ, ≤2 nF | — | oBASE.panel |
| oBURST | BURST | output | Inverted packet of carrier | patch | about ±1.9 V | Near zero between packets | ≥100 kΩ, ≤2 nF | — | oBURST.panel |

## Calculated checks

Within the 96 mA arithmetic screen only. Check actual hot current and inrush.

| Quantity | Calculation | Result | Assumption |
| --- | --- | --- | --- |
| Half length threshold | (2.5/51 + 5/499)/(1/51 + 1/200 + 1/499 + 1/100) | 1.612583 V | L-CV grounded, resistances in kΩ |
| Shared analog per rail | 33 + 8 + 0 + 0.05 | 41.05 mA | Quad amplifiers, gain cells, OTAs and switch allowance, including unused channels |
| Reference | 3 × 0.625 + 1 × 1.25 + 1 × 0.063 + 2 × 0.67 + 1 | 5.528 mA | Minimum track resistances and 1 mA for networks. Count even rheostats as reference loads |
| Lamps | 3 × 2.31 | 6.93 mA | Every integral LED at full travel |
| Logic feed | 7 + 0 × 1.13 + 2 × 0.54 + 2 | 10.08 mA | Regulator, gate and local pull-ups, switching and threshold allowance |
| Protected positive | 41.05 + 0.80 + 2 × 6.5 + 10.08 + 5.528 + 1.2 + 6.93 + 6 | 84.588 mA | Analog, comparators, oscillators, logic, reference and IQ, lamps and other loads |
| Protected negative | 41.05 + 22 + 8 | 71.05 mA | Analog, oscillator regulator including bias, return reserve |
| Rack dissipation envelope | 12 × (84.588 + 71.050) | 1867.656 mW | All input power as heat. Excludes shorts, inrush and external faults |

## First rejection test

Resetting a nonzero carrier before the gain closes may make an audible tick.

Record 64 BASE cycles, BURST and Shape at 55 Hz. Sweep VOWEL over one octave with LENGTH at half, ATTACK low. Repeat with maximum length and pitch. Release power-on clear with the raw input high, low and rising during clear. Repeat after a full discharge.

Proposed pass condition — One window per 18.18 ms at 55 Hz, dominant packet energy moves upward, no residual above 50 mV at the end of clear. No pulse on release or while held high. After at least 50 µs low following Ready, exactly one pulse on the next rise.

## Allocation

214 proposed fitted parts. All 178 groups have an open assembly route. Additional open fields affect 1206L016WR, AS3340AD, BAV199-7-F, BAV99,215, CGA5L2C0G1H104J160AA, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, PTL30-10R0-103B2, SSI2164S-TU. See the expanded CSV for their consequences and resolution.

| Package | Active sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.front.amp.1 | 1/2/3 hands/reference invert +REF to −REF, plus grounded · 7/6/5 hands/sVOWEL plus wiper, minus E, drive B · 8/9/10 hands/sLENGTH plus wiper, minus E, drive B · 14/13/12 hands/sATTACK plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/kFREQ unity wiper buffer · 7/6/5 hands/bTUNE unity wiper buffer · 8/9/10 hands/iPITCH sense follower, local feedback · 14/13/12 hands/iV-CV sense follower, local feedback | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | 1/2/3 hands/iL-CV sense follower, local feedback · 7/6/5 send/oBASE plus audio, unity feedback before limit · 8/9/10 send/oBURST plus audio, unity feedback before limit | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| minus5 | 1 Dedicated negative oscillator rail | — | minus5VEE, minus5N5 |
| BASECore | 1 BASE oscillator | — | BASECoreVCC, BASECoreN5 |
| CarrierCore | 1 Carrier oscillator | — | CarrierCoreVCC, CarrierCoreN5 |
| gain1 | 2/3/4 cell1 from Carrier, VC EnvelopeDrive, current to BURSTBus | 7/6/5 Ground input, control and output · 10/11/12 Ground input, control and output · 15/14/13 Ground input, control and output | gain1VCC, gain1VEE |
| handsamp1 | 1/2/3 VOWEL from + VOWEL raw wiper and − VOWEL unity feedback · 7/6/5 LENGTH from + LENGTH raw wiper and − LENGTH unity feedback · 8/9/10 ATTACK from + ATTACK raw wiper and − ATTACK unity feedback | 14/13/12 Ground plus, feedback minus, output isolated | handsamp1VCC, handsamp1VEE |
| timenand1 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 STOP = NAND(POR, 5V) · 9/10/8 RUN = NAND(STOP, STOP) · 12/13/11 notCycle = NAND(Cycle, Cycle) | — | timenand15V |
| timenand2 | 1/2/3 RawBeat = NAND(notCycle, notCycle) · 4/5/6 notReadyRC = NAND(ReadyRC, ReadyRC) · 9/10/8 Ready = NAND(notReadyRC, notReadyRC) · 12/13/11 notRawBeat = NAND(RawBeat, RawBeat) | — | timenand25V |
| timenand3 | 1/2/3 N9 = NAND(Ready, notRawBeat) · 4/5/6 notN9 = NAND(N9, N9) · 9/10/8 N11 = NAND(Armed, RawBeat) · 12/13/11 Beat = NAND(N11, N11) | — | timenand35V |
| timenand4 | 1/2/3 notLateRC = NAND(LateRC, LateRC) · 4/5/6 Late = NAND(notLateRC, notLateRC) · 9/10/8 N15 = NAND(Beat, Late) · 12/13/11 notN15 = NAND(N15, N15) | — | timenand45V |
| timenand5 | 1/2/3 N17 = NAND(BeforeEnd, RUN) · 4/5/6 notN17 = NAND(N17, N17) · 9/10/8 N19 = NAND(Seen, notClear) · 12/13/11 notN19 = NAND(N19, N19) | — | timenand55V |
| timenand6 | 1/2/3 N21 = NAND(notN17, notN19) · 4/5/6 notN21 = NAND(N21, N21) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand65V |
| pathamp1 | 1/2/3 Third from + Div3 and − Third unity feedback · 7/6/5 minusThird from + GND and − minusThird virtual ground · 8/9/10 BASESaw from + BASE pin 8 and − BASESaw unity feedback · 14/13/12 BASE from + GND and − BASE virtual ground | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 CarrierDriver from + CarrierPeak and − CarrierDriver unity feedback · 7/6/5 Carrier from + GND and − Carrier virtual ground · 8/9/10 Age from + charge node and − Age unity feedback · 14/13/12 AttackNeg from + GND and − AttackNeg virtual ground | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 Remain from + GND and − Remain virtual ground · 7/6/5 ContourDriver from + Remain and − Contour · 8/9/10 Off from + Half and − Off unity feedback · 14/13/12 EnvelopeDrive from + Shape and − EnvelopeDrive unity feedback | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 BURST from + GND and − BURSTBus | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp4VCC, pathamp4VEE |
| pathcmp1 | 1/2/3 Cycle open collector, + Third and − BASESaw · 7/6/5 BeforeEnd open collector, + packet threshold and − Age | — | pathcmp1VCC |
| timeff1 | 1/2/3/4/5/6 Armed samples 5V on notN9 rise. /CLR RUN, /PRE high, complement notArmed · 13/12/11/10/9/8 Seen samples 5V on notClear rise. /CLR RUN, /PRE high, complement notSeen | — | timeff15V |
| timetime1 | 13/1/2/3/14/15 Clear on notN15 rise at B, A low, /CLR RUN, inverse notClear | 5/9/10/11/6/7 A, B, clear low. Outputs and RC pins isolated | timetime15V |
| pathmux1 | 3/1/2 clear switch through switch high on Clear to GND · 14/16/15 On switch through switch high on notN21 to Shape · 11/9/10 Off switch through switch high on N21 to Shape | 6/8/7 S, SEL and D grounded | pathmux1VCC, pathmux1VEE |
