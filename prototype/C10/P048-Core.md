# Sympathetic Bridge · P048-Core

Listen separately to A and B. Pulse HIT once with BRIDGE down, then repeat at full BRIDGE and long tails.

**Physical hold · hardware tests NOT RUN.** [Operating limits](engineering.md) · [Proposed parts](P048-Core-bom.md) · [Expanded CSV](P048-Core.csv) · [Index](README.md)

| Front | Fitted | IC | Used | Parked | Pairs | Gaps | Route open | Insert | mA + | mA − | Hot margin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 12 | 242 | 20 | 56 | 12 | 8 | 10 | 242 | 0 | 99.228 | 77.05 | -3.228 |

**Hot current screen fails.** Revisit protection and load before any physical evaluation.

## Playing surface

| Source | Legend | Role in the patch | Span | Default | Loading | Lamp or up / down |
|---|---|---|---|---|---|---|
| kFREQ | FREQ | Raise the common frequency | 0…5 V continuous | As set, clockwise increases | 100 kΩ across +REF and ground, buffered | — |
| bDETUNE | DETUNE | Trim only body B | −5…+5 V with centre detent | Centre tick targets 0 V, verify offset | 10 kΩ across ±REF, buffered | — |
| sBRIDGE | BRIDGE | Exchange displacement through a spring term | 0…5 V continuous | As set, upward increases | 10 kΩ track, E follower isolates lamp sense | Red follows local travel, dark at bottom, independent of jack modulation |
| sTAILA | TAILA | Lengthen A | 0…5 V continuous | As set, upward increases | 10 kΩ track, E follower isolates lamp sense | Red follows local travel, dark at bottom, independent of jack modulation |
| sTAILB | TAILB | Lengthen B | 0…5 V continuous | As set, upward increases | 10 kΩ track, E follower isolates lamp sense | Red follows local travel, dark at bottom, independent of jack modulation |
| iHIT | HIT | Pulse body A only | 0…5 V, ≥1 ms high and low | 0 V | 100 kΩ shunt, 100 kΩ series with 1 MΩ feedback | — |
| iA-IN | A-IN | Add a continuous force to A | ±5 V | 0 V | 1 MΩ, 4.7 kΩ series | — |
| iB-IN | B-IN | Add a continuous force to B | ±5 V | 0 V | 1 MΩ, 4.7 kΩ series | — |
| iLINK | LINK | Increase coupling electrically | 0…5 V | 0 V | 1 MΩ, 4.7 kΩ series | — |
| oA | A | Isolate body A | Audio, aim within ±5 V, clip on excess | Open load | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — |
| oB | B | Isolate body B | Audio, aim within ±5 V, clip on excess | Open load | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — |
| oMIX | MIX | Hear the signed sum of both displacements | Audio, aim within ±5 V, clip on excess | Open load | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — |

## Signal flow

```text
HIT + A-IN → state A → A ─┐
B-IN ──────→ state B → B ─┴→ MIX
XA − XB → gain A → force on A
XB − XA → gain B → force on B
```

```mermaid
flowchart LR
  rack["Protect the rack and derive references<br/>engine · power"]
  hands["Read gestures and external sources<br/>front · mixed"]
  send["Isolate the listening taps<br/>front · analog"]
  excite["Independent forces<br/>engine · mixed"]
  body["Exchange and two listening paths<br/>engine · mixed"]
  rack -->|"VCC"| hands
  rack -->|"VEE"| hands
  rack -->|"GND"| hands
  rack -->|"+REF"| hands
  rack -->|"-REF"| hands
  rack -->|"5V"| hands
  rack -->|"CREF"| hands
  hands -->|"VCC VEE GND"| send
  rack -->|"VCC VEE GND ±REF 5V CREF"| excite
  rack -->|"VCC VEE GND ±REF 5V CREF"| body
  hands -->|"FREQ"| body
  hands -->|"DETUNE"| body
  hands -->|"BRIDGE"| body
  hands -->|"TAILA"| body
  hands -->|"TAILB"| body
  hands -->|"LINK"| body
  hands -->|"HIT"| excite
  hands -->|"A-IN"| excite
  hands -->|"B-IN"| excite
  body -->|"A"| send
  body -->|"B"| send
  body -->|"MIX"| send
  excite -->|"attackA, attackB"| body
```

| Block | Purpose | Behavior | Implementation |
|---|---|---|---|
| rack | Protect the rack and derive references | ±12 V in, assume ±11.3 V after protection. Keep 5V logic apart from ±REF. | Keyed header, diode and resettable fuse per rail, local reservoirs, reference inverter and regulator |
| hands | Read gestures and external sources | Empty inputs return to zero. Up and clockwise increase. Preserve bipolar centre marks. | Protected tip followers or gate comparators. Light each slider from its wiper and buffer E separately. |
| send | Isolate the listening taps | Local unity feedback before 1.5 kΩ. Patch each output independently. | One driver per tip with grounded sleeve and free TN |
| excite | Independent forces | HIT adds only to A-IN. B-IN remains independent. Equal in-phase displacements give zero bridge force. | Pulse plus A input and a separate B inverter |
| body | Exchange and two listening paths | Contact opens near zero. With contact, two opposite spring forces act continuously. Detuning B changes the beat period. | Opposed displacement VCAs, paired states per body and isolated mix |

| From | To | Signal type | Connector |
|---|---|---|---|
| rack.VCC | hands.VCC | power | link0 |
| rack.VEE | hands.VEE | power | link0 |
| rack.GND | hands.GND | power | link0 |
| rack.+REF | hands.+REF | power | link3 |
| rack.-REF | hands.-REF | power | link3 |
| rack.5V | hands.5V | power | link3 |
| rack.CREF | hands.CREF | power | link6 |
| hands.VCC VEE GND | send.VCC VEE GND | power | on board |
| rack.VCC VEE GND ±REF 5V CREF | excite.VCC VEE GND ±REF 5V CREF | power | on board |
| rack.VCC VEE GND ±REF 5V CREF | body.VCC VEE GND ±REF 5V CREF | power | on board |
| hands.FREQ | body.FREQ | buffered DC | link10 |
| hands.DETUNE | body.DETUNE | buffered DC | link10 |
| hands.BRIDGE | body.BRIDGE | buffered DC | link10 |
| hands.TAILA | body.TAILA | buffered DC | link13 |
| hands.TAILB | body.TAILB | buffered DC | link13 |
| hands.LINK | body.LINK | buffered DC | link13 |
| hands.HIT | excite.HIT | 5 V logic | link16 |
| hands.A-IN | excite.A-IN | audio | link17 |
| hands.B-IN | excite.B-IN | audio | link17 |
| body.A | send.A | audio | link19 |
| body.B | send.B | audio | link19 |
| body.MIX | send.MIX | audio | link19 |
| excite.attackA, attackB | body.attackA, attackB | audio and gain commands | on board |

| Link | First | Second | In contact order |
|---|---|---|---|
| link0 | link0.plug | link0.socket | VCC, VEE, GND |
| link3 | link3.plug | link3.socket | +REF, -REF, 5V |
| link6 | link6.plug | link6.socket | CREF |
| link10 | link10.plug | link10.socket | FREQ, DETUNE, BRIDGE |
| link13 | link13.plug | link13.socket | TAILA, TAILB, LINK |
| link16 | link16.plug | link16.socket | HIT |
| link17 | link17.plug | link17.socket | A-IN, B-IN |
| link19 | link19.plug | link19.socket | A, B, MIX |

## State and recovery

| Condition | Response |
|---|---|
| Timing | HIT uses a 262 µs window. Allow ≥2 ms edge separation. LINK and both force jacks are continuous. |
| Startup | Start with LINK and BRIDGE down, HIT low, then check both quiet outputs. Wait ≥0.5 s after both rails settle. No automatic start mute. |
| Reset | Open contact and remove all drives. Both bodies retain their own decay constants. |
| Simultaneous | HIT adds only to A-IN. B-IN remains independent. Equal in-phase displacements give zero bridge force. |
| Clipping | Antiparallel diodes compress X and V around a junction drop. Sums can saturate before the output. Reduce drive. |
| Inactive | Contact opens near zero. With contact, two opposite spring forces act continuously. Detuning B changes the beat period. Empty tips switch to ground. Outputs remain driven. |
| Failure | Wrong difference polarity adds energy or synchronizes the bodies without exchange. Disregard output on lost rail, overload or invalid logic. |
| Recovery | Remove excess input and shorts. If stuck, power down through discharge, reapply both rails and repeat the start test. |
| Impedance | Keep wipers on front and virtual earths, timing and high impedance state nodes on engine. Only conditioned signals and supply references cross. |
| Depth with cable | Two board roles. 10 mm shoulder, 12 mm nominal stack, allow about 43 mm through mated power and 10 mm bend plus 5 mm uncertainty. Check connector engagement, populated space and cable. |

## Worked path

A receives −0.051(Q + A-IN) and B receives −0.051 B-IN as drive terms. The signed difference BA = xB − xA feeds an inverting cell for A. Its opposite drives B. Thus the extra acceleration terms are kA(xA−xB) and kB(xB−xA) in the v equation. Swapping these signs lowers the split instead of raising it. The two contact switches open below link = 5/101 V, with link = (5 BRIDGE + LINK)/6. Above contact the common voltage is 100/71 − 0.2 link V. Nominal k = (10/51) G(common). Both 51 kΩ pairs tune from FREQ. Only B subtracts DETUNE/100 V from E. TAILA/3 and TAILB/3 independently reduce loss.

For matched bodies and fixed gains the common mode remains at f. The other mode approaches f√(1+kA+kB). With both coupling commands at 5 V, k ≈ 0.0471. At 86.65 Hz the split is about 4 Hz. The first exchange peak lies near 125 ms before damping. For positive fixed coupling a weighted spring energy uses inverse k on each oscillator and a positive squared displacement difference. Active changes of the coupling can add energy. Each output scales its X by −5. MIX = −0.51(A+B), so an opposite displacement can disappear from MIX while both outputs remain strong.

Use [the state equations, rail limits and evidence](engineering.md) with the following calculations.

| Quantity | Calculation | Estimate | Assumption |
|---|---|---|---|
| First mode | G(50/81 − 0.25)/(2π R × 10 nF) | 86.648115 Hz | 51 kΩ, mid FREQ, signed control centred |
| Leak-only 60 dB decay | ln(1000) × 10 MΩ × 10 nF | 0.690776 s | Ideal undriven system with additional damping set to zero |
| Differential split | f(√(1+kA+kB)−1) | 3.994184 Hz | kA=0.04716, kB=0.04716, maximum controls before disengaging |
| LED bank | 3 × 2.31 | 6.93 mA | 5.01 V across 2.178 kΩ, rounded up |
| Reference source | 3 × 0.625 + signed and plain tracks + 1.1 | 4.288 mA | −20% tracks, inversion and 1 mA auxiliary reserve, verify source and sink |
| Regulator input | 6.5 + 2 × 1.13 + timed and socket loads | 9.76 mA | Includes 6.5 mA regulator and divider reserve. Noise 5, delay and clock group 6, monostables 1 each and switch 0.5 are allocations |
| Regulator rise ceiling | 12 × regulator input in A × 115 | 13.4688 °C | Overestimate using full rail input and provisional 115 °C/W |
| Regulator feed loss | (I/1000)² × 101 × 1000 | 9.621 mW | 100 Ω +1%, screen against 80 mW |
| Analog IC allocation | 6 × 5 + 3 × 7 + 8 × 2 + 0.05 × 1 | 67.05 mA | Per rail, counting parked channels. Control current and output loads separate |
| Positive rail | Analog + 1 per comparator package + regulator + lamps + REF load + 1.2 + 8 | 99.228 mA | 8 mA for EC, tail, signal networks and nominal loads, verify at extremes |
| Negative rail | Analog + 10 | 77.05 mA | 10 mA for inversion, signed tracks, tail and signal currents |
| Hot hold margin | 96 − max(rail estimates) | -3.228 mA | Negative means fail at the 80% screen. Even positive margins need hot-load qualification |
| Rack heat allocation | 12 × (I+ + &#124;I−&#124;)/1000 | 2.1153 W | Rail input including protection. Excludes shorts and inrush |

## Rejection test

**Risk to rule out.** Wrong difference polarity adds energy or synchronizes the bodies without exchange.

Ground B-IN, match pitch, record the two decays and MIX. Repeat with B detuned and with BRIDGE down.

**Pass condition.** Uncoupled B stays ≥40 dB below A. Coupled B peaks after A, above −20 dB relative to its peak. Total energy decays and detuning changes the exchange.

## Package allocation

| Package | MPN | Channel and function | Bypass |
|---|---|---|---|
| reference.ic | REF5050AIDGKR | 1 reference | reference.ic.VCC |
| logic.ic | UA78L05ACDR | 1 logic | logic.ic.input, logic.ic.output |
| pool.engine.amp.1 | OPA4197IPWR | 1/2/3 rack/reference invert +REF to −REF, plus grounded<br/>7/6/5 parked unity feedback to minus, plus at ground, output isolated<br/>8/9/10 parked unity feedback to minus, plus at ground, output isolated<br/>14/13/12 parked unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | OPA4197IPWR | 1/2/3 hands/kFREQ unity wiper buffer<br/>7/6/5 hands/bDETUNE unity wiper buffer<br/>8/9/10 hands/sBRIDGE plus wiper, minus E, drive B<br/>14/13/12 hands/sTAILA plus wiper, minus E, drive B | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | OPA4197IPWR | 1/2/3 hands/sTAILB plus wiper, minus E, drive B<br/>7/6/5 hands/iA-IN sense follower, local feedback<br/>8/9/10 hands/iB-IN sense follower, local feedback<br/>14/13/12 hands/iLINK sense follower, local feedback | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | OPA4197IPWR | 1/2/3 send/oA plus audio, unity feedback before limit<br/>7/6/5 send/oB plus audio, unity feedback before limit<br/>8/9/10 send/oMIX plus audio, unity feedback before limit<br/>14/13/12 parked unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| pool.front.cmp.1 | LM393BIPWR | 1/2/3 hands/iHIT plus conditioned tip, minus CREF, collector 5 V logic<br/>7/6/5 parked plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| pool.engine.pulse.1 | CD74HC221M96 | 13/1/2/3/14/15 excite/hitPulse A low, B rising, clear high, true Q<br/>5/9/10/11/6/7 parked A, B and clear low, Q and /Q open, timing terminals isolated | pool.engine.pulse.1.5V |
| handsquad1 | OPA4991IPWR | 1/2/3 BRIDGE from + BRIDGE lamp cathode E and − BRIDGE feedback<br/>7/6/5 TAILA from + TAILA lamp cathode E and − TAILA feedback<br/>8/9/10 TAILB from + TAILB lamp cathode E and − TAILB feedback<br/>14/13/12 parked + ground, unity feedback, output isolated | handsquad1VCC, handsquad1VEE |
| excitequad1 | OPA4991IPWR | 1/2/3 attackA from + GND and − attackA virtual earth<br/>7/6/5 attackB from + GND and − attackB virtual earth<br/>8/9/10 parked + ground, unity feedback, output isolated<br/>14/13/12 parked + ground, unity feedback, output isolated | excitequad1VCC, excitequad1VEE |
| bodyquad1 | OPA4991IPWR | 1/2/3 pitchA from + GND and − pitchA virtual earth<br/>7/6/5 pitchB from + GND and − pitchB virtual earth<br/>8/9/10 link from + link junction and − link feedback<br/>14/13/12 contact from + contact tap and − contact feedback | bodyquad1VCC, bodyquad1VEE |
| bodyquad2 | OPA4991IPWR | 1/2/3 minusB from + GND and − minusB virtual earth<br/>7/6/5 BA from + GND and − BA virtual earth<br/>8/9/10 AB from + GND and − AB virtual earth<br/>14/13/12 stiffA from + GND and − stiffA virtual earth | bodyquad2VCC, bodyquad2VEE |
| bodyquad3 | OPA4991IPWR | 1/2/3 forceA from + GND and − forceA virtual earth<br/>7/6/5 tailA from + tailA tap and − tailA feedback<br/>8/9/10 bridgeAD from + GND and − bridgeAD virtual earth<br/>14/13/12 bridgeAH from + GND and − bridgeAH virtual earth | bodyquad3VCC, bodyquad3VEE |
| bodyquad4 | OPA4991IPWR | 1/2/3 A from + GND and − A virtual earth<br/>7/6/5 stiffB from + GND and − stiffB virtual earth<br/>8/9/10 forceB from + GND and − forceB virtual earth<br/>14/13/12 tailB from + tailB tap and − tailB feedback | bodyquad4VCC, bodyquad4VEE |
| bodyquad5 | OPA4991IPWR | 1/2/3 bridgeBD from + GND and − bridgeBD virtual earth<br/>7/6/5 bridgeBH from + GND and − bridgeBH virtual earth<br/>8/9/10 B from + GND and − B virtual earth<br/>14/13/12 MIX from + GND and − MIX virtual earth | bodyquad5VCC, bodyquad5VEE |
| bodyC28697771 | LM393BIPWR | 1/2/3 linked from + link and − contact<br/>7/6/5 parked Collector open, − +REF, + ground | bodyC28697771VCC |
| bodymux1 | TMUX6112PWR | 3/1/2 BA via linked high to joinA<br/>14/16/15 AB via linked high to joinB<br/>11/9/10 parked Ground all three<br/>6/8/7 parked Ground all three | bodymux1VCC, bodymux1VEE |
| bodycell1 | SSI2164S-TU | 2/3/4 bridgeAV Iin via pitchA to bridgeAV virtual earth<br/>7/6/5 bridgeAX Iin via pitchA to bridgeAX virtual earth<br/>10/11/12 bridgeBV Iin via pitchB to bridgeBV virtual earth<br/>15/14/13 bridgeBX Iin via pitchB to bridgeBX virtual earth | bodycell1VCC, bodycell1VEE |
| bodycell2 | SSI2164S-TU | 2/3/4 forceA Iin via stiffA to forceA virtual earth<br/>7/6/5 bridgeAD Iin via tailA to bridgeAD virtual earth<br/>10/11/12 forceB Iin via stiffB to forceB virtual earth<br/>15/14/13 bridgeBD Iin via tailB to bridgeBD virtual earth | bodycell2VCC, bodycell2VEE |
| bodyC20573271 | OPA4197IPWR | 1/2/3 bridgeAV from + GND and − bridgeAV virtual earth<br/>7/6/5 bridgeAX from + GND and − bridgeAX virtual earth<br/>8/9/10 bridgeBV from + GND and − bridgeBV virtual earth<br/>14/13/12 bridgeBX from + GND and − bridgeBX virtual earth | bodyC20573271VCC, bodyC20573271VEE |

## Sourcing limits

Each route needs process review except the separately counted post-check insertion where listed. Gaps below exclude general assembly. Full source and stress fields accompany every CSV instance.

| Part | Open field | Risk | Next check |
|---|---|---|---|
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| BAT54S,215 | suffix | Packing variant only in listing | Check 12NC against manufacturer |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| HX PZ2.54-1x3P TP-YQ | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B |
| HYCW-PJ301CM-146B | model | Drawing lacks listing cross-reference | Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | key | Shifted or reversed cable | Confirm pin 1 and shroud with keyed cable |
| IDC2.54-01-05PZS | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
| SSI2164S-TU | suffix | Shop SKU omits tube suffix | Match SSI2164S-TU packing and trace label before consignment |
