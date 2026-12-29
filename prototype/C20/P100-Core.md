# P100-Core · Latency Window

Split the launch to START and the device under test. Return its pulse to BACK. Tighten the two faders around the delay.

**Physical hold · tests NOT RUN.** [Circuit equations and limits](engineering.md#p100) · [BOM](P100-Core-bom.md) · [Expanded CSV](P100-Core.csv)

OPEN 10, CLOSE 20 and WAIT 40 ms classify a 15 ms return as GOOD. A 41 ms edge after a missing reply finds no open trial. A stale reply later than 100 ms is indistinguishable after rearm.

## Signal path

```mermaid
flowchart LR
  rack["engine · rack · power"]
  hands["front · hands · mixed"]
  path["engine · path · mixed"]
  send["front · send · analog"]
  rack -->|"VCC, VEE, GND, +REF, -REF · supply"| hands
  rack -->|"VCC, VEE, GND, +REF, -REF · protected supplies"| path
  hands -->|"VCC VEE GND · supply"| send
  path -->|"3V2, GND · local logic rail"| hands
  hands -->|"START, BACK, GND · active low digital"| path
  hands -->|"OPEN, CLOSE, GND, WAIT · wiper buffers"| path
  path -->|"EARLY, GOOD, GND, LATE, MISS · logic raised to 4.8 V"| send
```

| Block | Purpose | Implementation | Instances |
| --- | --- | --- | --- |
| rack | Protect the rack and derive VCC, VEE, GND, +REF, -REF | Shrouded entry with power, reference | 20 |
| hands | Read START, BACK, OPEN, CLOSE, WAIT, THR | Offset comparators with 3.2 V collectors, Schmitt inverters and buffered tracks | 49 |
| path | Classify one returned edge against a sampled window | Schmitt inputs, synchronous timestamps, one-hot outputs and protected drivers | 86 |
| send | Drive EARLY, GOOD, LATE, MISS | 1.5 kΩ outside fast feedback, tip sensing on slow CV only | 13 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC, VEE, GND |
| mate3 | mate3.plug ↔ mate3.socket | +REF, -REF, NC |
| mate7 | mate7.plug ↔ mate7.socket | 3V2, GND, NC |
| mate9 | mate9.plug ↔ mate9.socket | START, BACK, GND |
| mate12 | mate12.plug ↔ mate12.socket | OPEN, CLOSE, GND |
| mate15 | mate15.plug ↔ mate15.socket | WAIT, GND, NC |
| mate17 | mate17.plug ↔ mate17.socket | EARLY, GOOD, GND |
| mate20 | mate20.plug ↔ mate20.socket | LATE, MISS, GND |

## Conditions and response

| Condition | Response |
| --- | --- |
| Timing | 1 µs samples. Require ≥50 µs high and low and ≥110 ms between launches. Hold outputs for 2 ms. Ignore further START until 100 ms after launch and both lines low for 2 ms. |
| Startup | Lower levels and ignore output until both rails settle for two seconds, then apply the test signal. |
| Reset | RUN, clock loss, overflow or brownout discards the trial. Require a clean restart and fresh low levels. Do not trust pins through rail transitions. |
| Simultaneous | At idle accept START then same-tick BACK as zero. While busy ignore START. BACK before OPEN is EARLY, through CLOSE is GOOD, through WAIT is LATE. BACK at deadline wins, otherwise MISS. Consume the trial once. |
| Clipping | Clamp sampled window order. A held-high input cannot rearm. Ignore out-of-range voltage and reset if classification becomes unreliable. |
| Inactive | No START, no report. Disconnected BACK gives one MISS on an accepted test. Ignore any later edge during quarantine. |
| Failure | A stale return after timeout could look like the next test. Discard observations made during a short or rail loss. |
| Recovery | Remove the fault, discharge, restart and repeat the rejection test with a known source. |
| Impedance | Cross buffered faders into local ADC filters. Carry the 3.2 V Schmitt edges separately from the crystal and output gain stages. |
| Depth with cable | Two boards. 10 mm front shoulder, 12 mm posts, about 43.3 mm to plug and 53 mm with bend. Allow 5 mm more while cable and mate engagement remain unverified. |
| Processing | RP2354B with 12 MHz crystal, 48 MHz target and 1 µs common sampling ticks. GP4/5 active-low START/BACK. GP40…42 read OPEN, CLOSE, WAIT after 2:1 attenuation at 6 ksamples/s aggregate. GP8…11 drive EARLY, GOOD, LATE, MISS. Allocate 16 KiB of 520 kB SRAM and 256 KiB of 2 MB flash. RUN resets, BOOT selects ROM recovery. Use 3.2 V compatible SWD and verify readback. No image or USB supply. No additional GPIO functions. |

## Panel interface

Each legend retains the source ID and role. Switch order follows throws 3 then 1. Check physical orientation on a sample.

| ID | Legend | Role | Priority | Action | Span | Normal | Load | States or lamp | Part |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| iSTART | START | input | patch | Tap the outgoing launch, one outstanding test | 0/5 V | 0 V | 100 kΩ shunt plus 100 kΩ into biased comparator network, drive from ≤1 kΩ | — | jackSTART |
| iBACK | BACK | input | patch | Classify first return edge | 0/5 V | 0 V | 100 kΩ shunt plus 100 kΩ into biased comparator network, drive from ≤1 kΩ | — | jackBACK |
| oEARLY | EARLY | output | patch | Before OPEN | 0/4.8 V, 2 ms | Low when idle | 1.5 kΩ series, ≥100 kΩ and ≤1 nF cable | — | oEARLY.panel |
| oGOOD | GOOD | output | patch | Within inclusive window | 0/4.8 V, 2 ms | Low when idle | 1.5 kΩ series, ≥100 kΩ and ≤1 nF cable | — | oGOOD.panel |
| oLATE | LATE | output | patch | After CLOSE through deadline | 0/4.8 V, 2 ms | Low when idle | 1.5 kΩ series, ≥100 kΩ and ≤1 nF cable | — | oLATE.panel |
| oMISS | MISS | output | patch | No return through WAIT | 0/4.8 V, 2 ms | Low when idle | 1.5 kΩ series, ≥100 kΩ and ≤1 nF cable | — | oMISS.panel |
| sOPEN | OPEN | unipolar fader | live | Raise first acceptable delay | 0…50 ms | As set, up increases | 10 kΩ linear | Red follows setting up to 2.3 mA, before arbitration | sOPEN.panel |
| sCLOSE | CLOSE | unipolar fader | live | Raise last acceptable delay | 0…50 ms, clamped up to OPEN | As set, up increases | 10 kΩ linear | Red follows setting up to 2.3 mA, before arbitration | sCLOSE.panel |
| sWAIT | WAIT | unipolar fader | secondary | Extend final deadline | 1…100 ms, at least CLOSE + 1 ms | As set, up increases | 10 kΩ linear | Red follows setting up to 2.3 mA, before arbitration | sWAIT.panel |
| kTHR | THR | continuous | secondary | Raise the live input switching threshold | about 0.96…3.59 V rising | As set, clockwise increases | 100 kΩ continuous | — | kTHR.panel |

## Calculated limits

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Good return | (13500−0)/1000 | 13.5 ms | 1 MHz timestamp, 10…20 ms window |
| Lamp allowance | 3 × 5.3/2.178 | 7.3003 mA | Peak per positive wiper or clock high. Reserve 2.44 mA per lamp |
| Reference load limit | 4 | 4 mA | Allocation for divider tracks, inverter and bias arms. Verify against 10 mA capability |
| Analog packages | 6 × 6 | 36.0 mA | Allowance per rail, in order of OPA4197IPWR |
| Processor rack allocation | 4.5 × 50/(10.8 × 0.8) + 10 | 36.0417 mA | Round up to 37 mA including 10 mA reserve |
| Opposed fault | 24²/1485 | 0.3879 W | Single tip, 1% minimum limit, check duration and temperature |
| Positive rail | analog + logic + reference load + lamp reserve + comparator pairs + processor + 12 | 97.32 mA | 12 mA for reference IC, signal currents, cables and control networks. Check the sum at full signal |
| Negative rail | analog + lamp reserve + 12 | 55.32 mA | Includes dark return paths. No positive-only regulator loads |

## Rejection test

A stale return after timeout could look like the next test.

Set 10/20/40 ms. Inject returns at 9, 10, 20, 25, 40 and 41 ms and none. Sweep across each boundary and record the actual sampled settings and times.

Proposed acceptance — With exact captured ticks expect EARLY, GOOD, GOOD, LATE, LATE, MISS, MISS respectively. Exactly one 2 ms event per accepted launch. No double on stale edges.

## Package audit

168 proposed instances across 111 assembly-unconfirmed groups. Open manufacturer or suffix evidence covers 1206L016WR, BAT54S,215, BAV99,215, FNR4030S100MT, FNR4030S4R7MT, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, TS-1187A-B-A-B. See the CSV for consequences, remaining gaps and next checks.

| Package | Assigned sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| cpu.buck | 1 buck | — | cpu.buck.VIN, cpu.buck.bulk |
| cpu.ldo | 1 ldo | — | cpu.ldo.input, cpu.ldo.output |
| cpu.processor | 1 processor | — | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69, cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 |
| pool.engine.amp.1 | 1/2/3 rack/reference invert +REF to −REF, plus grounded | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | 1/2/3 send/oEARLY plus audio, unity feedback before limit · 7/6/5 send/oGOOD plus audio, unity feedback before limit · 8/9/10 send/oLATE plus audio, unity feedback before limit · 14/13/12 send/oMISS plus audio, unity feedback before limit | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/sOPEN plus wiper, minus E, drive B · 7/6/5 hands/sCLOSE plus wiper, minus E, drive B · 8/9/10 hands/sWAIT plus wiper, minus E, drive B · 14/13/12 hands/kTHR unity wiper buffer | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| handsamp1 | 1/2/3 OPEN from + OPEN wiper and − OPEN unity feedback · 7/6/5 CLOSE from + CLOSE wiper and − CLOSE unity feedback · 8/9/10 WAIT from + WAIT wiper and − WAIT unity feedback · 14/13/12 floor from + floor tap and − floor unity feedback | — | handsamp1VCC, handsamp1VEE |
| handsamp2 | 1/2/3 T from + quarter sum and − T unity feedback | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsamp2VCC, handsamp2VEE |
| handscmp1 | 1/2/3 START collector from + START sense and − T · 7/6/5 BACK collector from + BACK sense and − T | — | handscmp1VCC |
| handslow1 | 1/2/3 both inputs START collector, output active low to GP4 · 4/5/6 both inputs BACK collector, output active low to GP5 | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | handslow13V2 |
| pathamp1 | 1/2/3 EARLY from + GP8 and − EARLY feedback divider · 7/6/5 GOOD from + GP9 and − GOOD feedback divider · 8/9/10 LATE from + GP10 and − LATE feedback divider · 14/13/12 MISS from + GP11 and − MISS feedback divider | — | pathamp1VCC, pathamp1VEE |

## Outside the fitted count

| Class | Item | Count |
| --- | --- | --- |
| finish | Jtung LS10125ZW D shaft knobs, verify insert and pointer | 1 |
| finish | Black jack nuts | 2 |
| finish | Red jack nuts | 4 |
| finish | Silver 6 × 9 × 0.5 mm washers | 6 |
| mechanical | Grounded 3U panel, selected alternative only | 1 |
| mechanical | 12 mm M3 loose stack posts | 4 |
| mechanical | M3 stack fasteners | 8 |
| mechanical | Rack fasteners, two diagonal | 2 |
| lead | Keyed rack power ribbon | 1 |
| lead | Removable target-compatible SWD lead | 1 |
