# Bowed Mode · P049-Core

Set SPEED just above zero, raise PRESS and nudge EXC. Monitor SLIP alongside BODY while easing off pressure.

**Physical hold · hardware tests NOT RUN.** [Operating limits](engineering.md) · [Proposed parts](P049-Core-bom.md) · [Expanded CSV](P049-Core.csv) · [Index](README.md)

| Front | Fitted | IC | Used | Parked | Pairs | Gaps | Route open | Insert | mA + | mA − | Hot margin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 179 | 14 | 41 | 12 | 7 | 10 | 179 | 0 | 79.418 | 69.0 | 16.582 |

Current estimate passes the provisional continuous screen only. Verify surge, idle, full drive and temperature.

## Playing surface

| Source | Legend | Role in the patch | Span | Default | Loading | Lamp or up / down |
|---|---|---|---|---|---|---|
| iP-CV | P-CV | Add pressure before friction control | 0…5 V | 0 V | 1 MΩ, 4.7 kΩ series | — |
| iS-CV | S-CV | Offset speed before direction | ±5 V | 0 V | 1 MΩ, 4.7 kΩ series | — |
| iEXC | EXC | Apply an independent force to the body | ±5 V | 0 V | 1 MΩ, 4.7 kΩ series | — |
| oBODY | BODY | Monitor body displacement | Audio, aim within ±5 V, clip on excess | Open load | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — |
| oSLIP | SLIP | Monitor inverted bow minus body velocity | Audio, aim within ±5 V, clip on excess | Open load | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — |
| sPRESS | PRESS | Increase the strength of friction | 0…5 V continuous | As set, upward increases | 10 kΩ track, E follower isolates lamp sense | Red follows local travel, dark at bottom, independent of jack modulation |
| sSPEED | SPEED | Raise bow velocity magnitude | 0…5 V continuous | As set, upward increases | 10 kΩ track, E follower isolates lamp sense | Red follows local travel, dark at bottom, independent of jack modulation |
| sLOSS | LOSS | Increase loss | 0…5 V continuous | As set, upward increases | 10 kΩ track, E follower isolates lamp sense | Red follows local travel, dark at bottom, independent of jack modulation |
| kFREQ | FREQ | Raise the common frequency | 0…5 V continuous | As set, clockwise increases | 100 kΩ across +REF and ground, buffered | — |
| bTUNE | TUNE | Trim all modes above or below centre | −5…+5 V with centre detent | Centre tick targets 0 V, verify offset | 10 kΩ across ±REF, buffered | — |

## Signal flow

```text
SPEED + S-CV → relative velocity ← V ─┐
                   ├→ SLIP           │
                   └→ grip − slide → PRESS cell → state pair → BODY
                                         EXC ──→ force sum
```

```mermaid
flowchart LR
  rack["Protect the rack and derive references<br/>engine · power"]
  hands["Read gestures and external sources<br/>front · mixed"]
  send["Isolate the listening taps<br/>front · analog"]
  excite["Compare velocity and shape friction<br/>engine · analog"]
  body["Return velocity to contact<br/>engine · analog"]
  rack -->|"VCC"| hands
  rack -->|"VEE"| hands
  rack -->|"GND"| hands
  rack -->|"+REF"| hands
  rack -->|"-REF"| hands
  hands -->|"VCC VEE GND"| send
  rack -->|"VCC VEE GND ±REF"| excite
  rack -->|"VCC VEE GND ±REF"| body
  hands -->|"P-CV"| excite
  hands -->|"S-CV"| excite
  hands -->|"PRESS"| excite
  hands -->|"SPEED"| excite
  hands -->|"EXC"| body
  body -->|"BODY"| send
  body -->|"SLIP"| send
  hands -->|"LOSS"| body
  hands -->|"FREQ"| body
  hands -->|"TUNE"| body
  excite -->|"force, ec"| body
  body -->|"bowV"| excite
```

| Block | Purpose | Behavior | Implementation |
|---|---|---|---|
| rack | Protect the rack and derive references | ±12 V in, assume ±11.3 V after protection. Keep 5V logic apart from ±REF. | Keyed header, diode and resettable fuse per rail, local reservoirs, reference inverter and regulator |
| hands | Read gestures and external sources | Empty inputs return to zero. Up and clockwise increase. Preserve bipolar centre marks. | Protected tip followers or gate comparators. Light each slider from its wiper and buffer E separately. |
| send | Isolate the listening taps | Local unity feedback before 1.5 kΩ. Patch each output independently. | One driver per tip with grounded sleeve and free TN |
| excite | Compare velocity and shape friction | EXC adds after friction and can ring the body at zero pressure. Pressure CV remains effective with the fader down. | Precision subtractor, matched pair and diode-limited sliding branch |
| body | Return velocity to contact | Low slip gives restoring friction. In a falling region the feedback can supply energy. The two state limiters catch large excursions. | Pressure cell driving one lossy state pair and a displacement output |

| From | To | Signal type | Connector |
|---|---|---|---|
| rack.VCC | hands.VCC | power | link0 |
| rack.VEE | hands.VEE | power | link0 |
| rack.GND | hands.GND | power | link0 |
| rack.+REF | hands.+REF | power | link3 |
| rack.-REF | hands.-REF | power | link3 |
| hands.VCC VEE GND | send.VCC VEE GND | power | on board |
| rack.VCC VEE GND ±REF | excite.VCC VEE GND ±REF | power | on board |
| rack.VCC VEE GND ±REF | body.VCC VEE GND ±REF | power | on board |
| hands.P-CV | excite.P-CV | buffered DC | link8 |
| hands.S-CV | excite.S-CV | buffered DC | link8 |
| hands.PRESS | excite.PRESS | buffered DC | link8 |
| hands.SPEED | excite.SPEED | buffered DC | link11 |
| hands.EXC | body.EXC | audio | link12 |
| body.BODY | send.BODY | audio | link13 |
| body.SLIP | send.SLIP | audio | link13 |
| hands.LOSS | body.LOSS | buffered DC | link15 |
| hands.FREQ | body.FREQ | buffered DC | link15 |
| hands.TUNE | body.TUNE | buffered DC | link15 |
| excite.force, ec | body.force, ec | audio and gain commands | on board |
| body.bowV | excite.bowV | velocity feedback | on board |

| Link | First | Second | In contact order |
|---|---|---|---|
| link0 | link0.plug | link0.socket | VCC, VEE, GND |
| link3 | link3.plug | link3.socket | +REF, -REF |
| link8 | link8.plug | link8.socket | P-CV, S-CV, PRESS |
| link11 | link11.plug | link11.socket | SPEED |
| link12 | link12.plug | link12.socket | EXC |
| link13 | link13.plug | link13.socket | BODY, SLIP |
| link15 | link15.plug | link15.socket | LOSS, FREQ, TUNE |

## State and recovery

| Condition | Response |
|---|---|
| Timing | Continuous contact. After each speed step allow at least 100 cycles to judge onset. |
| Startup | Begin at zero PRESS with pressure CV grounded. Apply a small EXC seed before a sustained-motion trial. Wait ≥0.5 s after both rails settle. No automatic start mute. |
| Reset | Lower pressure and remove both CV and EXC. Residual force and offset must not maintain a note. |
| Simultaneous | EXC adds after friction and can ring the body at zero pressure. Pressure CV remains effective with the fader down. |
| Clipping | Antiparallel diodes compress X and V around a junction drop. Sums can saturate before the output. Reduce drive. |
| Inactive | Low slip gives restoring friction. In a falling region the feedback can supply energy. The two state limiters catch large excursions. Empty tips switch to ground. Outputs remain driven. |
| Failure | The friction slope never overcomes loss, or the body sticks against a limit. Disregard output on lost rail, overload or invalid logic. |
| Recovery | Remove excess input and shorts. If stuck, power down through discharge, reapply both rails and repeat the start test. |
| Impedance | Keep wipers on front and virtual earths, timing and high impedance state nodes on engine. Only conditioned signals and supply references cross. |
| Depth with cable | Two board roles. 10 mm shoulder, 12 mm nominal stack, allow about 43 mm through mated power and 10 mm bend plus 5 mm uncertainty. Check connector engagement, populated space and cable. |

## Worked path

Let u = (5 SPEED + S-CV)/30 and P = (5 PRESS + P-CV)/6 in volts. Relative velocity z = u − v, before any grain. SLIP reads −5z. Bases see approximately z/5.7 differential. A 22 kΩ tail to −11.3 V gives about 0.484 mA for −0.65 V emitters. Two 10 kΩ loads convert imbalance into C2−C1, buffered before subtraction. With 26 mV thermal voltage, grip ≈ 4.84 tanh(z/0.2964) V. The second branch feeds a diode pair through 10 kΩ. The force request is 0.1 grip − 0.51 slide(z). Model slide as z before its knee. The curve first rises, then falls. A real diode rounds the knee and can erase the useful interval.

Traction = G[20(5−P)/51] × force. Independent EXC adds 0.051 EXC to acceleration. LOSS gives E = 10(5−LOSS)/51 on the damping cell. With z = 0.45 V and slide slope one, force slope is about −0.224. Negative slope can overcome damping plus 2λ/ω. Recheck with actual diode slope, VBE spread, base current and tail variation. The −5 displacement output is separate from SLIP. This is a bounded research oscillator, with no assumption that a periodic region exists.

Use [the state equations, rail limits and evidence](engineering.md) with the following calculations.

| Quantity | Calculation | Estimate | Assumption |
|---|---|---|---|
| First mode | G(50/81 − 0.25)/(2π R × 10 nF) | 86.648115 Hz | 51 kΩ, mid FREQ, signed control centred |
| Leak-only 60 dB decay | ln(1000) × 10 MΩ × 10 nF | 0.690776 s | Ideal undriven system with additional damping set to zero |
| Friction derivative | 0.484/0.2964 sech²(0.45/0.2964) − 0.51 | -0.224509 V/V | Unclipped sliding term, illustrative only |
| LED bank | 3 × 2.31 | 6.93 mA | 5.01 V across 2.178 kΩ, rounded up |
| Reference source | 3 × 0.625 + signed and plain tracks + 1.1 | 4.288 mA | −20% tracks, inversion and 1 mA auxiliary reserve, verify source and sink |
| Analog IC allocation | 6 × 5 + 3 × 7 + 8 × 1 + 0.05 × 0 | 59.0 mA | Per rail, counting parked channels. Control current and output loads separate |
| Positive rail | Analog + 1 per comparator package + regulator + lamps + REF load + 1.2 + 8 | 79.418 mA | 8 mA for EC, tail, signal networks and nominal loads, verify at extremes |
| Negative rail | Analog + 10 | 69.0 mA | 10 mA for inversion, signed tracks, tail and signal currents |
| Hot hold margin | 96 − max(rail estimates) | 16.582 mA | Negative means fail at the 80% screen. Even positive margins need hot-load qualification |
| Rack heat allocation | 12 × (I+ + &#124;I−&#124;)/1000 | 1.781 W | Rail input including protection. Excludes shorts and inrush |

## Rejection test

**Risk to rule out.** The friction slope never overcomes loss, or the body sticks against a limit.

At low LOSS sweep speed and pressure in 0.1 V steps with a 2 ms seed. Remove EXC, then PRESS and P-CV.

**Pass condition.** Find a bounded periodic trace for ≥1 s with <10% cycle variation. Dropping pressure reduces BODY by ≥40 dB in 1 s.

## Package allocation

| Package | MPN | Channel and function | Bypass |
|---|---|---|---|
| reference.ic | REF5050AIDGKR | 1 reference | reference.ic.VCC |
| pool.engine.amp.1 | OPA4197IPWR | 1/2/3 rack/reference invert +REF to −REF, plus grounded<br/>7/6/5 parked unity feedback to minus, plus at ground, output isolated<br/>8/9/10 parked unity feedback to minus, plus at ground, output isolated<br/>14/13/12 parked unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | OPA4197IPWR | 1/2/3 hands/iP-CV sense follower, local feedback<br/>7/6/5 hands/iS-CV sense follower, local feedback<br/>8/9/10 hands/iEXC sense follower, local feedback<br/>14/13/12 send/oBODY plus audio, unity feedback before limit | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | OPA4197IPWR | 1/2/3 send/oSLIP plus audio, unity feedback before limit<br/>7/6/5 hands/sPRESS plus wiper, minus E, drive B<br/>8/9/10 hands/sSPEED plus wiper, minus E, drive B<br/>14/13/12 hands/sLOSS plus wiper, minus E, drive B | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | OPA4197IPWR | 1/2/3 hands/kFREQ unity wiper buffer<br/>7/6/5 hands/bTUNE unity wiper buffer<br/>8/9/10 parked unity feedback to minus, plus at ground, output isolated<br/>14/13/12 parked unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| handsquad1 | OPA4991IPWR | 1/2/3 PRESS from + PRESS lamp cathode E and − PRESS feedback<br/>7/6/5 SPEED from + SPEED lamp cathode E and − SPEED feedback<br/>8/9/10 LOSS from + LOSS lamp cathode E and − LOSS feedback<br/>14/13/12 parked + ground, unity feedback, output isolated | handsquad1VCC, handsquad1VEE |
| excitequad1 | OPA4991IPWR | 1/2/3 speed from + speed junction and − speed feedback<br/>7/6/5 pressure from + pressure junction and − pressure feedback<br/>8/9/10 negative from + GND and − negative virtual earth<br/>14/13/12 SLIP from + GND and − SLIP virtual earth | excitequad1VCC, excitequad1VEE |
| excitequad2 | OPA4991IPWR | 1/2/3 buffer1 from + C1 and − buffer1 feedback<br/>7/6/5 buffer2 from + C2 and − buffer2 feedback<br/>8/9/10 half from + half junction and − half feedback<br/>14/13/12 sliding from + sliding node and − sliding feedback | excitequad2VCC, excitequad2VEE |
| excitequad3 | OPA4991IPWR | 1/2/3 shape from + GND and − shape virtual earth<br/>7/6/5 force from + GND and − force virtual earth<br/>8/9/10 ec from + GND and − ec virtual earth<br/>14/13/12 parked + ground, unity feedback, output isolated | excitequad3VCC, excitequad3VEE |
| exciteC20573271 | OPA4197IPWR | 1/2/3 relative from + GND and − relative virtual earth<br/>7/6/5 grip from + half and − difference minus<br/>8/9/10 parked + ground, unity feedback, output isolated<br/>14/13/12 parked + ground, unity feedback, output isolated | exciteC20573271VCC, exciteC20573271VEE |
| bodycell1 | SSI2164S-TU | 2/3/4 bowV Iin via pitch to bowV virtual earth<br/>7/6/5 bowX Iin via pitch to bowX virtual earth<br/>10/11/12 pull Iin via ec to pull virtual earth<br/>15/14/13 bowD Iin via loss to bowD virtual earth | bodycell1VCC, bodycell1VEE |
| bodyquad1 | OPA4991IPWR | 1/2/3 pull from + GND and − pull virtual earth<br/>7/6/5 traction from + GND and − traction virtual earth<br/>8/9/10 pitch from + GND and − pitch virtual earth<br/>14/13/12 loss from + GND and − loss virtual earth | bodyquad1VCC, bodyquad1VEE |
| bodyquad2 | OPA4991IPWR | 1/2/3 bowD from + GND and − bowD virtual earth<br/>7/6/5 bowH from + GND and − bowH virtual earth<br/>8/9/10 bowV from + GND and − bowV virtual earth<br/>14/13/12 bowX from + GND and − bowX virtual earth | bodyquad2VCC, bodyquad2VEE |
| bodyquad3 | OPA4991IPWR | 1/2/3 BODY from + GND and − BODY virtual earth<br/>7/6/5 parked + ground, unity feedback, output isolated<br/>8/9/10 parked + ground, unity feedback, output isolated<br/>14/13/12 parked + ground, unity feedback, output isolated | bodyquad3VCC, bodyquad3VEE |

## Sourcing limits

Each route needs process review except the separately counted post-check insertion where listed. Gaps below exclude general assembly. Full source and stress fields accompany every CSV instance.

| Part | Open field | Risk | Next check |
|---|---|---|---|
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| BCM847BS,115 | matching | SOT363 listing differs from SOT363-3 revision, matching at chosen tail unknown | Check new package drawing, 115 packing and ΔVBE at 0.2 mA per side |
| HX PZ2.54-1x3P TP-YQ | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B |
| HYCW-PJ301CM-146B | model | Drawing lacks listing cross-reference | Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | key | Shifted or reversed cable | Confirm pin 1 and shroud with keyed cable |
| IDC2.54-01-05PZS | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
| SSI2164S-TU | suffix | Shop SKU omits tube suffix | Match SSI2164S-TU packing and trace label before consignment |
