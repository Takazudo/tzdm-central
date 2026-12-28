# P099-Core · Patch Beacon

Add a burst under a through signal. Walk PROBE down the patch while listening on MON.

**Physical hold · tests NOT RUN.** [Circuit equations and limits](engineering.md#p099) · [BOM](P099-Core-bom.md) · [Expanded CSV](P099-Core.csv)

A 1.25 V peak triangle injected at full level over 2 V peak THRU can reach 3.25 V before the tip. A separate 2 V sine near band centre produces about 1 V peak in the detector and should assert the gate.

## Signal path

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  path["engine · path · mixed"]
  send["front · send · analog"]
  time["engine · time · logic"]
  rack -->|"VCC, VEE, GND, +REF, -REF, 5V · supply"| hands
  rack -->|"VCC, VEE, GND, +REF, -REF, 5V · protected supplies"| path
  hands -->|"VCC VEE GND · supply"| send
  rack -->|"5V GND · supply"| time
  hands -->|"LEVEL, LISTEN, GND, THRU, PROBE · audio"| path
  hands -->|"enable, GND · active window"| time
  time -->|"notenable · active-high attenuation"| path
  path -->|"SEND, MON, GND · audio"| send
  path -->|"SEEN, GND · activity gate"| send
```

| Block | Purpose | Implementation | Instances |
| --- | --- | --- | --- |
| rack | Protect the rack and derive VCC, VEE, GND, +REF, -REF, 5V | Shrouded entry with power, reference, logic | 24 |
| hands | Read LEVEL, SPACE, LISTEN, FREQ, GATE, BURST, THRU, PROBE | Two Schmitt integrators, window comparator and independent audio tracks | 61 |
| path | Listen to a probe independently of excitation | VCAs for tone and probe, through summation and fixed state-variable band detector | 66 |
| send | Drive SEND, MON, SEEN | 1.5 kΩ outside fast feedback, tip sensing on slow CV only | 11 |
| time | Separate the listening interval from injection | Schmitt NAND polarity and gap selection | 3 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, 5V |
| mate9 | mate9.plug ↔ mate9.socket | LEVEL, LISTEN, GND |
| mate12 | mate12.plug ↔ mate12.socket | THRU, PROBE, GND |
| mate15 | mate15.plug ↔ mate15.socket | enable, GND, NC |
| mate18 | mate18.plug ↔ mate18.socket | SEND, MON, GND |
| mate21 | mate21.plug ↔ mate21.socket | SEEN, GND, NC |

## Conditions and response

| Condition | Response |
| --- | --- |
| Timing | Both oscillators free-run. BURST gates injection on clock triangle below GATE. Switching mid-cycle can truncate an interval. |
| Startup | Lower levels and ignore output until both rails settle for two seconds, then apply the test signal. |
| Reset | Power cycling restarts at unspecified phase. Discard the first two seconds. A stopped ramp requires a restart and investigation. |
| Simultaneous | THRU always passes. LISTEN changes only MON. SEEN monitors the ungated probe before LISTEN. |
| Clipping | Keep the sum below ±5 V, reduce LEVEL before testing hot through audio. A clipped detector cannot estimate spectral level. |
| Inactive | An empty probe grounds MON and allows SEEN to release. No return is internally normalled. |
| Failure | Source leakage can report activity with no return cable. Discard observations made during a short or rail loss. |
| Recovery | Remove the fault, discharge, restart and repeat the rejection test with a known source. |
| Impedance | Front holds both integrating capacitors. Cross buffered signals and commands. Keep envelope state beside the detector and away from injection. |
| Depth with cable | Two boards. 10 mm front shoulder, 12 mm posts, about 43.3 mm to plug and 53 mm with bend. Allow 5 mm more while cable and mate engagement remain unverified. |

## Panel interface

Each legend retains the source ID and role. Switch order follows throws 3 then 1. Check physical orientation on a sample.

| ID | Legend | Role | Priority | Action | Span | Normal | Load | States or lamp | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sLEVEL | LEVEL | unipolar fader | secondary | Raise injected source independently of through audio | 0…100% | As set, up increases | 10 kΩ linear | Red follows positive wiper peaks at 1 mA per 2.2 V, dark on negative swings | partsLEVEL |
| sSPACE | SPACE | unipolar fader | live | Stretch burst cycle and gaps together | 0.20…0.40 s nominal | As set, up increases | 10 kΩ linear | Red on during clock high, about 2.3 mA, shows period | partsSPACE |
| sLISTEN | LISTEN | unipolar fader | live | Raise probe monitor without changing SEEN | 0…100% | As set, up increases | 10 kΩ linear | Red follows positive wiper peaks at 1 mA per 2.2 V, dark on negative swings | partsLISTEN |
| kFREQ | FREQ | continuous | secondary | Raise triangle frequency toward and through detector band | 49.3 Hz…3.33 kHz nominal, 796 Hz near clockwise end | As set, clockwise increases | 100 kΩ continuous | — | partkFREQ |
| kGATE | GATE | continuous | secondary | Increase burst duty fraction | about 18…82% | As set, clockwise increases | 100 kΩ continuous | — | kGATE.panel |
| tBURST | BURST | two-state toggle | setup | Select continuous excitation or timed bursts | steady / bursts | As set, throw 3 then 1 | 1 MΩ break return plus high impedance receiver | ON → GAP | parttBURST |
| iTHRU | THRU | input | patch | Keep existing path audible during gaps | ±3 V | 0 V | 1 MΩ | — | iTHRU.panel |
| iPROBE | PROBE | input | patch | Listen to return and test near 796 Hz | ±5 V | 0 V | 1 MΩ | — | iPROBE.panel |
| oSEND | SEND | output | patch | Combine THRU and gated injection | ±5 V target with summed levels limited | Internal tone plus through audio, turn LEVEL down for through only | 1.5 kΩ series, ≥100 kΩ and ≤1 nF cable | — | oSEND.panel |
| oMON | MON | output | patch | Rack monitor after LISTEN | ±5 V, no headphone drive | Driven, silent without excitation | 1.5 kΩ series, ≥100 kΩ and ≤1 nF cable | — | oMON.panel |
| oSEEN | SEEN | output | patch | Report sustained energy near 796 Hz | 0/5 V | Low when idle | 1.5 kΩ series, ≥100 kΩ and ≤1 nF cable | — | oSEEN.panel |

## Calculated limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Witness frequency | 1/(2π × 20k × 10n) | 795.7747154594767 Hz | Two nominal equal integrators |
| Tone low | 1 / (2 × 101.5k × 100n) | 49.2611 Hz | Ideal ramp at full resistance |
| Tone high | 1 / (2 × 1.5k × 100n) | 3333.3333 Hz | Ideal ramp at minimum resistance |
| FREQ at detector centre | 100 × (1 − (1/(2 × f × 100n) − 1.5k)/100k) | 95.2168 % | Linear nominal travel from low for 795.77 Hz. Confirm with a sweep |
| Lamp allowance | 3 × 5.3/2.178 | 7.3003 mA | Peak per positive wiper or clock high. Reserve 2.44 mA per lamp |
| Reference load limit | 2 | 2 mA | Allocation for divider tracks, inverter and bias arms. Verify against 10 mA capability |
| Analog packages | 10 × 6 + 1 × 8 | 68.0 mA | Allowance per rail, in order of OPA4197IPWR, SSI2164S-TU |
| Logic input | 7 + 3 + 1.2 per comparator pair | 13.6 mA | Overhead, logic, threshold and pull-ups. Check edges separately |
| Linear heat | 11.3 × 7 + 6.3 × (logic input − 7) | 120.68 mW | Filter drop omitted for heat |
| Opposed fault | 24²/1485 | 0.3879 W | Single tip, 1% minimum limit, check duration and temperature |
| Positive rail | analog + logic + reference load + lamp reserve + comparator pairs + processor + 12 | 105.92 mA | 12 mA for reference IC, signal currents, cables and control networks. Check the sum at full signal |
| Negative rail | analog + lamp reserve + 12 | 87.32 mA | Includes dark return paths. No positive-only regulator loads |

## Rejection test

Source leakage can report activity with no return cable.

Ground THRU, leave PROBE empty and sweep LEVEL and FREQ, then loop SEND to PROBE near 796 Hz at half duty. Turn LISTEN down.

Proposed acceptance — No SEEN during 60 s open. For 100 settled cycles of ≥100 ms on and off at ≥1 V peak return, see one activity interval per burst even with MON down.

## Package audit

165 proposed instances across 138 assembly-unconfirmed groups. Open manufacturer or suffix evidence covers 1206L016WR, 2MS1T1B1M2QES-5, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85. See the CSV for consequences, remaining gaps and next checks.

| Package | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/kGATE unity wiper buffer · 7/6/5 hands/iTHRU sense follower, local feedback · 8/9/10 hands/iPROBE sense follower, local feedback · 14/13/12 send/oSEND plus audio, unity feedback before limit | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 send/oMON plus audio, unity feedback before limit · 7/6/5 send/oSEEN plus audio, unity feedback before limit | 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsamp1 | 1/2/3 mid from + centre and − mid unity feedback · 7/6/5 tone logic from + tone OC and − tone logic unity feedback · 8/9/10 tone triangle from + mid and − tone virtual mid · 14/13/12 clock logic from + clock OC and − clock logic unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3 SPACE B from + clock logic and − SPACE E · 7/6/5 clock triangle from + mid and − clock virtual mid · 8/9/10 voice from + tone plus and − tone minus · 14/13/12 LEVEL from + LEVEL wiper and − LEVEL unity feedback | — | handsamp2VCC, handsamp2VEE |
| handsamp3 | 1/2/3 LEVEL B from + LEVEL and − LEVEL E · 7/6/5 LISTEN from + LISTEN wiper and − LISTEN unity feedback · 8/9/10 LISTEN B from + LISTEN and − LISTEN E | 14/13/12 Ground plus, feedback minus, output isolated | handsamp3VCC, handsamp3VEE |
| handscmp1 | 1/2/3 tone OC from + tone trip and − mid · 7/6/5 clock OC from + clock trip and − mid | — | handscmp1VCC |
| handscmp2 | 1/2/3 window OC from + duty tap and − clock triangle | 7/6/5 plus ground, minus +REF, output isolated | handscmp2VCC |
| timenand1 | 1/2/3 notenable = NAND(enable, enable) | 4/5/6 Both inputs grounded, Y open · 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand15V |
| pathamp1 | 1/2/3 insertCV from + insertCV tap and − insertCV unity feedback · 7/6/5 insert from + GND and − insert summing node · 8/9/10 SEND from + GND and − SEND virtual ground · 14/13/12 listen from + GND and − listen summing node | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 MON from + GND and − MON virtual ground · 7/6/5 probeSmall from + probeSmall tap and − probeSmall unity feedback · 8/9/10 high from + damping and − high return · 14/13/12 band from + GND and − band virtual ground | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 low from + GND and − low virtual ground · 7/6/5 detect drive from + GND and − detect virtual ground · 8/9/10 detect from + detect diode node and − detect unity feedback · 14/13/12 positive from + GND and − positive virtual ground | — | pathamp3VCC, pathamp3VEE |
| pathamp4 | 1/2/3 envelope from + activity and − envelope unity feedback | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp4VCC, pathamp4VEE |
| pathquad1 | 2/3/4 insert current input, VC insertCV, current into insert summing node · 7/6/5 listen current input, VC GND, current into listen summing node | 10/11/12 All three pins grounded · 15/14/13 All three pins grounded | pathquad1VCC, pathquad1VEE |
| pathcmp1 | 1/2/3 SEEN open collector, + detect plus and − detect level | 7/6/5 plus ground, minus +REF, output isolated | pathcmp1VCC |

## Outside the fitted count

| Class | Item | Count |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 |
| finish | Black jack nuts | 2 |
| finish | Red jack nuts | 3 |
| finish | Silver 6 × 9 × 0.5 mm washers | 5 |
| finish | Toggle nut sets | 1 |
| finish | Toggle washers | 1 |
| finish | 1.4 mm toggle spacers | 1 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
