# P096-Core · Contact Split

Tap a table, then drag a coin across it. Send HIT to a short echo and RUB to a slow filter.

**Physical hold · tests NOT RUN.** [Circuit equations and limits](engineering.md#p096) · [BOM](P096-Core-bom.md) · [Expanded CSV](P096-Core.csv)

A 0.2 V buffered tap at 50% GAIN gives 1.1 V drive in direct. At crossover, HIT and RUB at full travel each see 0.778 V before the output resistor. Their complex sum recovers drive. At minimum GUARD that hit can trigger.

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
  hands -->|"KNOCK → HIT, SCRAPE → RUB · audio"| send
  hands -->|"treble, GUARD, GND · pre-fader high band and threshold"| path
  path -->|"edge · 5 V collector"| time
  time -->|"event, GND · 5 V pulse to GATE"| send
```

| Block | Purpose | Implementation | Instances |
| --- | --- | --- | --- |
| rack | Protect the rack and derive VCC, VEE, GND, +REF, -REF, 5V | Shrouded entry with power, reference, logic | 24 |
| hands | Read GAIN, KNOCK, SCRAPE, SPLIT, GUARD, PAD, PIEZO | FET input, passive pad, variable low pass and subtractive high pass | 49 |
| path | Split a contact pickup and qualify impacts | High-band precision rectifier, biased comparator and hysteresis | 20 |
| send | Drive HIT, RUB, GATE | 1.5 kΩ outside fast feedback, tip sensing on slow CV only | 7 |
| time | Reject bounce and gate the impact | Schmitt power-on release, nonretriggerable timer and admission logic where fitted | 9 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, 5V |
| mate10 | mate10.plug ↔ mate10.socket | treble, GUARD, GND |
| mate14 | mate14.plug ↔ mate14.socket | event, GND, NC |

## Conditions and response

| Condition | Response |
| --- | --- |
| Timing | Switch PAD at low gain. Recover after a full quiet interval. Positive high-band crossings alone fire the 6–9 ms nominal lockout. |
| Startup | Lower levels and ignore output until both rails settle for two seconds, then apply the test signal. |
| Reset | Power-on RC through Schmitt gates clears the timer. Wait one second and require a quiet input. |
| Simultaneous | The detector listens before KNOCK. SCRAPE cannot disarm it. A second crossing during lockout is lost. |
| Clipping | The pickup follower precedes PAD. Above ±5 V it can overload regardless of PAD. Reduce strike energy, then GAIN. |
| Inactive | Empty PIEZO grounds the input. No high band means no new GATE. |
| Failure | The pickup capacitance can remove the bottom of the scrape before the crossover. Discard observations made during a short or rail loss. |
| Recovery | Remove the fault, discharge, restart and repeat the rejection test with a known source. |
| Impedance | Front holds the raw piezo, pad and variable pole. Cross buffered treble and GUARD. Return only the timer output to the jack driver. |
| Depth with cable | Two boards. 10 mm front shoulder, 12 mm posts, about 43.3 mm to plug and 53 mm with bend. Allow 5 mm more while cable and mate engagement remain unverified. |

## Panel interface

Each legend retains the source ID and role. Switch order follows throws 3 then 1. Check physical orientation on a sample.

| ID | Legend | Role | Priority | Action | Span | Normal | Load | States or lamp | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sGAIN | GAIN | unipolar fader | live | Raise pickup drive before both filters | 0…11× selected pickup | As set, up increases | 10 kΩ linear | Red follows positive wiper peaks at 1 mA per 2.2 V, dark on negative swings | partsGAIN |
| sKNOCK | KNOCK | unipolar fader | live | Fade high band into HIT without changing the detector | 0…100% | As set, up increases | 10 kΩ linear | Red follows positive wiper peaks at 1 mA per 2.2 V, dark on negative swings | partsKNOCK |
| sSCRAPE | SCRAPE | unipolar fader | live | Fade low band into RUB | 0…100% | As set, up increases | 10 kΩ linear | Red follows positive wiper peaks at 1 mA per 2.2 V, dark on negative swings | partsSCRAPE |
| kSPLIT | SPLIT | continuous | secondary | Raise crossover clockwise | 145 Hz…1.59 kHz | As set, clockwise increases | 100 kΩ continuous | — | partkSPLIT |
| kGUARD | GUARD | continuous | secondary | Reject lighter positive hits | 0.45…5 V high-band threshold | As set, clockwise increases | 100 kΩ continuous | — | kGUARD.panel |
| tPAD | PAD | two-state toggle | setup | Select direct pickup or attenuate before GAIN | direct / about −21 dB | As set, throw 3 then 1 | 1 MΩ break return plus high impedance receiver | DIR → PAD | parttPAD |
| iPIEZO | PIEZO | input | patch | Passive contact pickup | ±5 V intended, reduce on hard impacts | 0 V | 5 MΩ plus cable and clamp capacitance | — | jackPIEZO |
| oHIT | HIT | output | patch | High band after KNOCK | ±5 V | Driven, silent without excitation | 1.5 kΩ series, ≥100 kΩ and ≤1 nF cable | — | oHIT.panel |
| oRUB | RUB | output | patch | Low band after SCRAPE | ±5 V | Driven, silent without excitation | 1.5 kΩ series, ≥100 kΩ and ≤1 nF cable | — | oRUB.panel |
| oGATE | GATE | output | patch | One positive pulse per accepted hit | 0/5 V, about 7 ms | Low when idle | 1.5 kΩ series, ≥100 kΩ and ≤1 nF cable | — | oGATE.panel |

## Calculated limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Small pickup transfer | (1/1.2) / hypot(1, 1/(2π·40·5M·1.2n)) | 0.6945018199519898 V/V | 40 Hz before split, passive series source and 200 pF shunt |
| Lamp allowance | 3 × 5.3/2.178 | 7.3003 mA | Peak per positive wiper or clock high. Reserve 2.44 mA per lamp |
| Reference load limit | 2 | 2 mA | Allocation for divider tracks, inverter and bias arms. Verify against 10 mA capability |
| Analog packages | 6 × 6 + 1 × 5 | 41.0 mA | Allowance per rail, in order of OPA4197IPWR, OPA1652AIDR |
| Logic input | 7 + 3 + 1.2 per comparator pair | 11.2 mA | Overhead, logic, threshold and pull-ups. Check edges separately |
| Linear heat | 11.3 × 7 + 6.3 × (logic input − 7) | 105.56 mW | Filter drop omitted for heat |
| Opposed fault | 24²/1485 | 0.3879 W | Single tip, 1% minimum limit, check duration and temperature |
| Positive rail | analog + logic + reference load + lamp reserve + comparator pairs + processor + 12 | 74.52 mA | 12 mA for reference IC, signal currents, cables and control networks. Check the sum at full signal |
| Negative rail | analog + lamp reserve + 12 | 60.32 mA | Includes dark return paths. No positive-only regulator loads |

## Rejection test

The pickup capacitance can remove the bottom of the scrape before the crossover.

Apply equal 40 Hz charge-equivalent voltages through 1 nF and 10 nF with 200 pF cable. Follow with a positive knock and 4 ms ringing, 100 ms apart. Repeat on a pickup.

Proposed acceptance — At maximum SPLIT recover ≥0.60 and ≥0.94 of the respective 40 Hz sources at unity drive and full SCRAPE. Count one GATE per qualified packet.

## Package audit

109 proposed instances across 95 assembly-unconfirmed groups. Open manufacturer or suffix evidence covers 1206L016WR, 2MS1T1B1M2QES-5, BAV99,215, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85. See the CSV for consequences, remaining gaps and next checks.

| Package | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 hands/kGUARD unity wiper buffer · 7/6/5 send/oHIT plus audio, unity feedback before limit · 8/9/10 send/oRUB plus audio, unity feedback before limit · 14/13/12 send/oGATE plus audio, unity feedback before limit | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| handsfet1 | 1/2/3 raw follows protected pickup, local unity feedback · 7/6/5 drive from + GAIN and − gain return | — | handsfet1VCC, handsfet1VEE |
| handsamp1 | 1/2/3 selectedBuffer from + selected and − selectedBuffer unity feedback · 7/6/5 GAIN from + GAIN wiper and − GAIN unity feedback · 8/9/10 GAIN B from + GAIN and − GAIN E · 14/13/12 bass from + bass tap and − bass unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3 treble from + positive and − negative · 7/6/5 KNOCK from + KNOCK wiper and − KNOCK unity feedback · 8/9/10 KNOCK B from + KNOCK and − KNOCK E · 14/13/12 SCRAPE from + SCRAPE wiper and − SCRAPE unity feedback | — | handsamp2VCC, handsamp2VEE |
| handsamp3 | 1/2/3 SCRAPE B from + SCRAPE and − SCRAPE E | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsamp3VCC, handsamp3VEE |
| pathamp1 | 1/2/3 cut drive from + GND and − cut virtual ground · 7/6/5 cut from + cut diode node and − cut unity feedback · 8/9/10 strikeLevel from + GND and − strikeLevel virtual ground · 14/13/12 threshold from + trip tap and − threshold unity feedback | — | pathamp1VCC, pathamp1VEE |
| pathcmp1 | 1/2/3 edge open collector, + sense and − limit | 7/6/5 plus ground, minus +REF, output isolated | pathcmp1VCC |
| timenand1 | 1/2/3 notPOR = NAND(POR, POR) · 4/5/6 STOP = NAND(POR, 5V) · 9/10/8 RUN = NAND(STOP, STOP) | 12/13/11 Both inputs grounded, Y open | timenand15V |
| timetime1 | 13/1/2/3/14/15 event on edge rise at B, A low, /CLR RUN, inverse notevent | 5/9/10/11/6/7 A, B, clear low. Outputs and RC pins isolated | timetime15V |

## Outside the fitted count

| Class | Item | Count |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 2 |
| finish | Black jack nuts | 1 |
| finish | Red jack nuts | 3 |
| finish | Silver 6 × 9 × 0.5 mm washers | 4 |
| finish | Toggle nut sets | 1 |
| finish | Toggle washers | 1 |
| finish | 1.4 mm toggle spacers | 1 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
