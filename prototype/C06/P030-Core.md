# Mutual Pull Drone · P030-Core

Tune ONE, TWO and THREE slightly apart. Engage LOOP, advance PULL until the beating narrows and nudge B while holding C still. Drop PULL.

**Physical hold · tests NOT RUN.** [Design and component evidence](engineering.md#p030) · [Grouped population](P030-Core-bom.md) · [Expanded CSV](P030-Core.csv)

## Playing states

| Condition | Response |
| --- | --- |
| Timing | Continuous current reversal at both thresholds. Allow lever filters 50 ms before judging phase. |
| Startup | Let the self-starting integrators run with PULL down. Allow 0.5 s after both rails stabilize. |
| Reset | No clock or digital state. Even at exact equilibrium the comparator offset should initiate motion. Check cold starts. |
| Simultaneous | Combine bias and injection algebraically. LINE disconnects only the return. TUG acts on all gains. |
| Clipping | Overdrive can reverse net current. Do not infer capture from a stationary DC level. |
| Inactive | Individual outputs continue with no return. COLOR does not enter any feedback path. |
| Failure | An injection current larger than the restoring current can stall a ramp. Disregard output on undervoltage, missing rail or short. |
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
  hands -->|"RINGFilter · logic or RC sense"| time
  hands -->|"SKEW, A, B, C, PULL, A-CV, TUG · buffered CV and audio"| path
  hands -->|"SUM · smoothed audio"| send
  path -->|"RawCOLOR · buffered internal source"| hands
  path -->|"ONE, TWO, THREE · audio and monitor"| send
  time -->|"RING and inverse · return select"| path
```

| Block | Purpose | Operation | Topology | Instances |
| --- | --- | --- | --- | --- |
| rack | Protect and derive rails | Shroud and protect each polarity, regulate local logic | Series Schottky and PTC, 5 V linear regulator | 13 |
| hands | Read COLOR, SKEW, RING, A, B, C, PULL, A-CV, TUG | Buffer jacks and tracks. Meter physical travel separately. | REF5050 and inverter, switched jacks, clamp pairs, followers and local filters | 56 |
| time | Change loop direction | Filter the lever before connecting the return | Schmitt NAND and complement | 3 |
| path | Couple three ramps | Each comparator reverses its own OTA current. Add a bounded neighbour contribution at each integrating input. | LM13700 current integrators, shared SSI2164 | 122 |
| send | Drive ONE, TWO, THREE, SUM | Drive one cable per jack | Audio followers with 1.5 kΩ out of loop | 12 |

| Pair | Mates | Contacts in order |
| --- | --- | --- |
| mate2 | mate2.plug ↔ mate2.socket | VCC, VEE, GND |
| mate5 | mate5.plug ↔ mate5.socket | 5V, NC, NC |
| mate6 | mate6.plug ↔ mate6.socket | +REF, -REF, NC |
| mate9 | mate9.plug ↔ mate9.socket | RINGFilter, NC, NC |
| mate10 | mate10.plug ↔ mate10.socket | SKEW, A, B |
| mate13 | mate13.plug ↔ mate13.socket | C, PULL, A-CV |
| mate16 | mate16.plug ↔ mate16.socket | TUG, NC, NC |
| mate18 | mate18.plug ↔ mate18.socket | RawCOLOR, NC, NC |
| mate19 | mate19.plug ↔ mate19.socket | ONE, TWO, THREE |

## Interface

ID retains the physical role and original legend. Toggle meanings run from open to grounded sense. Verify lever direction before print.

| ID | Print | Role | Action | Priority | Range | Default or normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kCOLOR | COLOR | continuous | Roll off the combined output only | secondary | bright to dark | Clockwise increases | 1 kΩ series plus local 10 nF filter | — | partkCOLOR |
| bSKEW | SKEW | centre click | Detune B and C in opposite directions about centre | live | ±5 V, positive raises B | Clockwise increases | Wiper follower | — | bSKEW.panel |
| tRING | RING | two-state toggle | Leave the return silent or feed the last source to A | live | First open, second grounded | Maintained position | 10 kΩ to 5 V | LINE → LOOP | parttRING |
| sA | A | unipolar fader | Increase A bias current | live | 0…5 V command | Up increases | Wiper follower | Integral red follows physical travel, dark at bottom. External CV excluded · 4.7 kΩ return, brightness on hold | partsA |
| sB | B | unipolar fader | Increase B bias current | live | 0…5 V command | Up increases | Wiper follower | Integral red follows physical travel, dark at bottom. External CV excluded · 4.7 kΩ return, brightness on hold | partsB |
| sC | C | unipolar fader | Increase C bias current | live | 0…5 V command | Up increases | Wiper follower | Integral red follows physical travel, dark at bottom. External CV excluded · 4.7 kΩ return, brightness on hold | partsC |
| sPULL | PULL | unipolar fader | Increase the three injection currents together | live | near zero to nominal full | Up increases | Wiper follower | Integral red follows physical travel, dark at bottom. External CV excluded · 4.7 kΩ return, brightness on hold | partsPULL |
| iA-CV | A-CV | input | Change A bias | patch | ±1 V | 0 V | 1 MΩ nominal | — | iA-CV.panel |
| iTUG | TUG | input | Modulate injection depth | patch | ±1 V | 0 V | 1 MΩ nominal | — | iTUG.panel |
| oONE | ONE | output | A triangle before COLOR | patch | about −1.10…+1.15 V nominal | Free running | ≥100 kΩ, ≤2 nF | — | oONE.panel |
| oTWO | TWO | output | B triangle before COLOR | patch | about −1.10…+1.15 V nominal | Free running | ≥100 kΩ, ≤2 nF | — | oTWO.panel |
| oTHREE | THREE | output | C triangle before COLOR | patch | about −1.10…+1.15 V nominal | Free running | ≥100 kΩ, ≤2 nF | — | oTHREE.panel |
| oSUM | SUM | output | Filtered inverted sum at −0.374 per ramp | patch | about −1.29…+1.23 V coherent | Free running | ≥100 kΩ, ≤2 nF | — | oSUM.panel |

## Calculated checks

Within the 96 mA arithmetic screen only. Check actual hot current and inrush.

| Quantity | Calculation | Result | Assumption |
| --- | --- | --- | --- |
| Loaded centre frequency | 62 µA / (2 × 2.245618 V × 100 nF) | 138.04666 Hz | Nominal steering with loaded collector high 4.691 V and low 0.2 V |
| Loaded threshold span | (4.691235 − 0.2)/2 | 2.245618 V | 5 V collector pull through 10 kΩ, 200 kΩ parallel 110 kΩ to Mid |
| Shared analog per rail | 36 + 8 + 10 + 0.05 | 54.05 mA | Quad amplifiers, gain cells, OTAs and switch allowance, including unused channels |
| Reference | 4 × 0.625 + 1 × 1.25 + 1 × 0.063 + 0 × 0.67 + 1 | 4.813 mA | Minimum track resistances and 1 mA for networks. Count even rheostats as reference loads |
| Lamps | 4 × 1.08 | 4.32 mA | Every integral LED at full travel |
| Logic feed | 7 + 0 × 1.13 + 4 × 0.54 + 2 | 11.16 mA | Regulator, gate and local pull-ups, switching and threshold allowance |
| Protected positive | 54.05 + 1.60 + 0 × 6.5 + 11.16 + 4.813 + 1.2 + 4.32 + 6 | 83.143 mA | Analog, comparators, oscillators, logic, reference and IQ, lamps and other loads |
| Protected negative | 54.05 + 0 + 8 | 62.05 mA | Analog, oscillator regulator including bias, return reserve |
| Rack dissipation envelope | 12 × (83.143 + 62.050) | 1742.316 mW | All input power as heat. Excludes shorts, inrush and external faults |

## First rejection test

An injection current larger than the restoring current can stall a ramp.

Record the three rates and phase slips for 10 s at zero and rising PULL with free rates within 1%. Nudge B, then release PULL.

Proposed pass condition — Find a region with no phase slip for 5 s. No stalled slope. Return within 1% of the individual free rates within three cycles after release.

## Allocation

206 proposed fitted parts. All 175 groups have an open assembly route. Additional open fields affect 1206L016WR, 2MS1T1B1M2QES-5, BAT54S,215, BAV199-7-F, BAV99,215, CGA5L2C0G1H104J160AA, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, PTL30-10R0-103B2, SSI2164S-TU. See the expanded CSV for their consequences and resolution.

| Package | Active sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.front.amp.1 | 1/2/3 hands/reference invert +REF to −REF, plus grounded · 7/6/5 hands/bSKEW unity wiper buffer · 8/9/10 hands/iA-CV sense follower, local feedback · 14/13/12 hands/iTUG sense follower, local feedback | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/oONE plus audio, unity feedback before limit · 7/6/5 send/oTWO plus audio, unity feedback before limit · 8/9/10 send/oTHREE plus audio, unity feedback before limit · 14/13/12 send/oSUM plus audio, unity feedback before limit | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| gain1 | 2/3/4 cell1 from Return, VC Injection, current to ABus · 7/6/5 cell2 from ONE, VC Injection, current to BBus · 10/11/12 cell3 from TWO, VC Injection, current to CBus | 15/14/13 Ground input, control and output | gain1VCC, gain1VEE |
| handsamp1 | 1/2/3 SUM from + COLOR filtered and − SUM unity feedback · 7/6/5 A from + A raw wiper and − A unity feedback · 8/9/10 A B from + A raw wiper and − A E · 14/13/12 B from + B raw wiper and − B unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3 B B from + B raw wiper and − B E · 7/6/5 C from + C raw wiper and − C unity feedback · 8/9/10 C B from + C raw wiper and − C E · 14/13/12 PULL from + PULL raw wiper and − PULL unity feedback | — | handsamp2VCC, handsamp2VEE |
| handsamp3 | 1/2/3 PULL B from + PULL raw wiper and − PULL E | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsamp3VCC, handsamp3VEE |
| timenand1 | 1/2/3 RING = NAND(RINGFilter, RINGFilter) · 4/5/6 notRING = NAND(RING, RING) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand15V |
| pathamp1 | 1/2/3 Mid from + HalfSupply and − Mid unity feedback · 7/6/5 PullLoss from + GND and − PullLoss virtual ground · 8/9/10 Injection from + Loss and − Injection unity feedback · 14/13/12 NegativeSkew from + GND and − NegativeSkew virtual ground | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 NegativeMid from + GND and − NegativeMid virtual ground · 7/6/5 ANeg from + GND and − ANeg virtual ground · 8/9/10 ABias from + GND and − ABias virtual ground · 14/13/12 AShift from + GND and − AShift virtual ground | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 ONE from + GND and − ABus · 7/6/5 BNeg from + GND and − BNeg virtual ground · 8/9/10 BBias from + GND and − BBias virtual ground · 14/13/12 BShift from + GND and − BShift virtual ground | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 TWO from + GND and − BBus · 7/6/5 CNeg from + GND and − CNeg virtual ground · 8/9/10 CBias from + GND and − CBias virtual ground · 14/13/12 CShift from + GND and − CShift virtual ground | — | pathamp4VCC, pathamp4VEE |
| pathamp5 | 1/2/3 THREE from + GND and − CBus · 7/6/5 RawCOLOR from + GND and − RawCOLOR virtual ground | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp5VCC, pathamp5VEE |
| pathmux1 | 3/1/2 last return switch through switch high on RING to Return · 14/16/15 GND through switch high on notRING to Return | 11/9/10 S, SEL and D grounded · 6/8/7 S, SEL and D grounded | pathmux1VCC, pathmux1VEE |
| pathcmp1 | 1/2/3 AQ open collector, + AThreshold and − AShift · 7/6/5 BQ open collector, + BThreshold and − BShift | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 CQ open collector, + CThreshold and − CShift | 7/6/5 plus ground, minus +REF, output isolated | pathcmp2VCC |
| pathota1 | 1/2/3/4/5/7/8 A Iabc, + ADiff, − Mid, output ABus. Diode and Darlington pins open · 16/15/14/13/12/10/9 B Iabc, + BDiff, − Mid, output BBus. Diode and Darlington pins open | — | pathota1VCC, pathota1VEE |
| pathota2 | 1/2/3/4/5/7/8 C Iabc, + CDiff, − Mid, output CBus. Diode and Darlington pins open | 16/15/14/13/12/10/9 Inputs at ground, bias, diode, buffers and output open | pathota2VCC, pathota2VEE |
