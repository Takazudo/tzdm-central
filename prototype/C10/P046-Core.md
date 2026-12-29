# Strike Position Bar · P046-Core

Loop STRIKE with HARD up. Listen to TOP while sliding POS through the centre and opening SPREAD.

**Physical hold · hardware tests NOT RUN.** [Operating limits](engineering.md) · [Proposed parts](P046-Core-bom.md) · [Expanded CSV](P046-Core.csv) · [Index](README.md)

| Front | Fitted | IC | Used | Parked | Pairs | Gaps | Route open | Insert | mA + | mA − | Hot margin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 11 | 247 | 21 | 59 | 13 | 9 | 10 | 247 | 0 | 108.293 | 82.05 | -12.293 |

**Hot current screen fails.** Revisit protection and load before any physical evaluation.

## Playing surface

| Source | Legend | Role in the patch | Span | Default | Loading | Lamp or up / down |
|---|---|---|---|---|---|---|
| iSTRIKE | STRIKE | Fire a short mallet pulse | 0…5 V, ≥1 ms high and low | 0 V | 100 kΩ shunt, 100 kΩ series with 1 MΩ feedback | — |
| iEXC | EXC | Add excitation continuously before position weighting | ±5 V | 0 V | 1 MΩ, 4.7 kΩ series | — |
| iP-CV | P-CV | Shift the strike point | 0…5 V | 0 V | 1 MΩ, 4.7 kΩ series | — |
| oBODY | BODY | Read the weighted body | Audio, aim within ±5 V, clip on excess | Open load | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — |
| oTOP | TOP | Hear the upper mode separately | Audio, aim within ±5 V, clip on excess | Open load | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — |
| sPOS | POS | Cross the middle-mode node | 0…5 V continuous | As set, upward increases | 10 kΩ track, E follower isolates lamp sense | Red follows local travel, dark at bottom, independent of jack modulation |
| sHARD | HARD | Open the high-mode excitation | 0…5 V continuous | As set, upward increases | 10 kΩ track, E follower isolates lamp sense | Red follows local travel, dark at bottom, independent of jack modulation |
| sRING | RING | Reduce dissipation in all modes | 0…5 V continuous | As set, upward increases | 10 kΩ track, E follower isolates lamp sense | Red follows local travel, dark at bottom, independent of jack modulation |
| sSPREAD | SPREAD | Raise the uppermost ratio | 0…5 V continuous | As set, upward increases | 10 kΩ track, E follower isolates lamp sense | Red follows local travel, dark at bottom, independent of jack modulation |
| kFREQ | FREQ | Raise the common frequency | 0…5 V continuous | As set, clockwise increases | 100 kΩ across +REF and ground, buffered | — |
| bTUNE | TUNE | Trim all modes above or below centre | −5…+5 V with centre detent | Centre tick targets 0 V, verify offset | 10 kΩ across ±REF, buffered | — |

## Signal flow

```text
STRIKE → one-shot Q ─┐
EXC ────────────────┴→ hit → POS window → low / mid / HARD-weighted high
                        → three state pairs → pickup → BODY and TOP
```

```mermaid
flowchart LR
  rack["Protect the rack and derive references<br/>engine · power"]
  hands["Read gestures and external sources<br/>front · mixed"]
  send["Isolate the listening taps<br/>front · analog"]
  excite["Strike envelope and zone selection<br/>engine · mixed"]
  body["Three damped modes and listening taps<br/>engine · mixed"]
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
  hands -->|"STRIKE"| excite
  hands -->|"EXC"| excite
  hands -->|"P-CV"| excite
  hands -->|"POS"| excite
  hands -->|"HARD"| excite
  body -->|"BODY"| send
  body -->|"TOP"| send
  hands -->|"RING"| body
  hands -->|"SPREAD"| body
  hands -->|"FREQ"| body
  hands -->|"TUNE"| body
  excite -->|"hit, malletMiddle, topDrive, edge"| body
```

| Block | Purpose | Behavior | Implementation |
|---|---|---|---|
| rack | Protect the rack and derive references | ±12 V in, assume ±11.3 V after protection. Keep 5V logic apart from ±REF. | Keyed header, diode and resettable fuse per rail, local reservoirs, reference inverter and regulator |
| hands | Read gestures and external sources | Empty inputs return to zero. Up and clockwise increase. Preserve bipolar centre marks. | Protected tip followers or gate comparators. Light each slider from its wiper and buffer E separately. |
| send | Isolate the listening taps | Local unity feedback before 1.5 kΩ. Patch each output independently. | One driver per tip with grounded sleeve and free TN |
| excite | Strike envelope and zone selection | EXC sums with the pulse. A simultaneous movement can split the pulse between zones. | Pulse plus live EXC, two threshold arms and a hardness VCA |
| body | Three damped modes and listening taps | A new hit samples the active current paths for its duration. The ringing state then evolves independently of POS. | Three paired integrators, separate loss currents and two listening sums |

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
| hands.STRIKE | excite.STRIKE | 5 V logic | link10 |
| hands.EXC | excite.EXC | audio | link11 |
| hands.P-CV | excite.P-CV | buffered DC | link12 |
| hands.POS | excite.POS | buffered DC | link12 |
| hands.HARD | excite.HARD | buffered DC | link12 |
| body.BODY | send.BODY | audio | link15 |
| body.TOP | send.TOP | audio | link15 |
| hands.RING | body.RING | buffered DC | link17 |
| hands.SPREAD | body.SPREAD | buffered DC | link17 |
| hands.FREQ | body.FREQ | buffered DC | link17 |
| hands.TUNE | body.TUNE | buffered DC | link20 |
| excite.hit, malletMiddle, topDrive, edge | body.hit, malletMiddle, topDrive, edge | audio and gain commands | on board |

| Link | First | Second | In contact order |
|---|---|---|---|
| link0 | link0.plug | link0.socket | VCC, VEE, GND |
| link3 | link3.plug | link3.socket | +REF, -REF, 5V |
| link6 | link6.plug | link6.socket | CREF |
| link10 | link10.plug | link10.socket | STRIKE |
| link11 | link11.plug | link11.socket | EXC |
| link12 | link12.plug | link12.socket | P-CV, POS, HARD |
| link15 | link15.plug | link15.socket | BODY, TOP |
| link17 | link17.plug | link17.socket | RING, SPREAD, FREQ |
| link20 | link20.plug | link20.socket | TUNE |

## State and recovery

| Condition | Response |
|---|---|
| Timing | 262 µs estimated strike, allow ≥2 ms between rising edges. Weight changes remain live throughout the pulse. |
| Startup | Start with STRIKE low. Ignore any startup click and wait for all three states to decay. Wait ≥0.5 s after both rails settle. No automatic start mute. |
| Reset | Remove drive and allow passive leakage to clear both states of each mode. |
| Simultaneous | EXC sums with the pulse. A simultaneous movement can split the pulse between zones. |
| Clipping | Antiparallel diodes compress X and V around a junction drop. Sums can saturate before the output. Reduce drive. |
| Inactive | A new hit samples the active current paths for its duration. The ringing state then evolves independently of POS. Empty tips switch to ground. Outputs remain driven. |
| Failure | The middle node also silences the fundamental or gates a stored tail. Disregard output on lost rail, overload or invalid logic. |
| Recovery | Remove excess input and shorts. If stuck, power down through discharge, reapply both rails and repeat the start test. |
| Impedance | Keep wipers on front and virtual earths, timing and high impedance state nodes on engine. Only conditioned signals and supply references cross. |
| Depth with cable | Two board roles. 10 mm shoulder, 12 mm nominal stack, allow about 43 mm through mated power and 10 mm bend plus 5 mm uncertainty. Check connector engagement, populated space and cable. |

## Worked path

The mallet summer gives −0.1 × (Q + EXC). With a 5 V pulse and no EXC the result is −0.5 V. The two position thresholds are 5/3 and 10/3 V against (5 POS + P-CV)/6. At zero modulation the three zones span 0…2, 2…4 and 4…5 V of POS. Low, middle and high drive weights before the common ×0.51 acceleration input are respectively (1, 1, 0.2g), (1, 0, 0.2g) and (1, 1, 0.592g), g = G[10(5−HARD)/51]. The high path has two inversions. A switched-off 1 MΩ bleed has no drive. Neither window contains hysteresis, so reject chatter at an edge or audible switching with no EXC.

For R = 100, 51 and 22 kΩ, the first two cells use E and the third uses 50/61 − FREQ/10 − TUNE/100 − SPREAD/20 V. With dials at 2.5 V and TUNE centred, modal targets are 44.19, 86.65 and 153.34 Hz. Full SPREAD raises the last to 237.16 Hz. RING/3 drives the damping cells. TOP is −100/51 times the weighted high state. BODY sums low and middle with gain −100/22 each and TOP with −100/51. In-phase large states can clip the mixer before the tip. Keep only one mode near the diode knee when checking rejection.

Use [the state equations, rail limits and evidence](engineering.md) with the following calculations.

| Quantity | Calculation | Estimate | Assumption |
|---|---|---|---|
| First mode | G(50/81 − 0.25)/(2π R × 10 nF) | 44.190539 Hz | 100 kΩ, mid FREQ, signed control centred |
| Leak-only 60 dB decay | ln(1000) × 10 MΩ × 10 nF | 0.690776 s | Ideal undriven system with additional damping set to zero |
| Middle drive outside node | 5 × 0.1 × 0.51 | 0.255 V | Magnitude of a lone hit at the acceleration sum |
| Highest upper frequency | G(50/61−0.5−0.05−0.25)/(2π × 22 kΩ × 10 nF) | 675.446867 Hz | Nominal extreme controls, check adverse EC sign |
| LED bank | 4 × 2.31 | 9.24 mA | 5.01 V across 2.178 kΩ, rounded up |
| Reference source | 4 × 0.625 + signed and plain tracks + 1.1 | 4.913 mA | −20% tracks, inversion and 1 mA auxiliary reserve, verify source and sink |
| Regulator input | 6.5 + 3 × 1.13 + timed and socket loads | 10.89 mA | Includes 6.5 mA regulator and divider reserve. Noise 5, delay and clock group 6, monostables 1 each and switch 0.5 are allocations |
| Regulator rise ceiling | 12 × regulator input in A × 115 | 15.0282 °C | Overestimate using full rail input and provisional 115 °C/W |
| Regulator feed loss | (I/1000)² × 101 × 1000 | 11.9778 mW | 100 Ω +1%, screen against 80 mW |
| Analog IC allocation | 6 × 4 + 3 × 8 + 8 × 3 + 0.05 × 1 | 72.05 mA | Per rail, counting parked channels. Control current and output loads separate |
| Positive rail | Analog + 1 per comparator package + regulator + lamps + REF load + 1.2 + 8 | 108.293 mA | 8 mA for EC, tail, signal networks and nominal loads, verify at extremes |
| Negative rail | Analog + 10 | 82.05 mA | 10 mA for inversion, signed tracks, tail and signal currents |
| Hot hold margin | 96 − max(rail estimates) | -12.293 mA | Negative means fail at the 80% screen. Even positive margins need hot-load qualification |
| Rack heat allocation | 12 × (I+ + &#124;I−&#124;)/1000 | 2.2841 W | Rail input including protection. Excludes shorts and inrush |

## Rejection test

**Risk to rule out.** The middle node also silences the fundamental or gates a stored tail.

Use equal 5 V hits at POS 1, 2.5 and 4.8 V. Move POS after the first pulse. Repeat with SPREAD at both stops.

**Pass condition.** Middle component falls ≥20 dB in the centre. Fundamental changes <2 dB. No late cut. Upper frequency rises and every envelope loses 40 dB within 1 s.

## Package allocation

| Package | MPN | Channel and function | Bypass |
|---|---|---|---|
| reference.ic | REF5050AIDGKR | 1 reference | reference.ic.VCC |
| logic.ic | UA78L05ACDR | 1 logic | logic.ic.input, logic.ic.output |
| pool.engine.amp.1 | OPA4197IPWR | 1/2/3 rack/reference invert +REF to −REF, plus grounded<br/>7/6/5 parked unity feedback to minus, plus at ground, output isolated<br/>8/9/10 parked unity feedback to minus, plus at ground, output isolated<br/>14/13/12 parked unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.cmp.1 | LM393BIPWR | 1/2/3 hands/iSTRIKE plus conditioned tip, minus CREF, collector 5 V logic<br/>7/6/5 parked plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| pool.front.amp.1 | OPA4197IPWR | 1/2/3 hands/iEXC sense follower, local feedback<br/>7/6/5 hands/iP-CV sense follower, local feedback<br/>8/9/10 send/oBODY plus audio, unity feedback before limit<br/>14/13/12 send/oTOP plus audio, unity feedback before limit | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | OPA4197IPWR | 1/2/3 hands/sPOS plus wiper, minus E, drive B<br/>7/6/5 hands/sHARD plus wiper, minus E, drive B<br/>8/9/10 hands/sRING plus wiper, minus E, drive B<br/>14/13/12 hands/sSPREAD plus wiper, minus E, drive B | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | OPA4197IPWR | 1/2/3 hands/kFREQ unity wiper buffer<br/>7/6/5 hands/bTUNE unity wiper buffer<br/>8/9/10 parked unity feedback to minus, plus at ground, output isolated<br/>14/13/12 parked unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| pool.engine.pulse.1 | CD74HC221M96 | 13/1/2/3/14/15 excite/strikePulse A low, B rising, clear high, true Q<br/>5/9/10/11/6/7 parked A, B and clear low, Q and /Q open, timing terminals isolated | pool.engine.pulse.1.5V |
| handsquad1 | OPA4991IPWR | 1/2/3 POS from + POS lamp cathode E and − POS feedback<br/>7/6/5 HARD from + HARD lamp cathode E and − HARD feedback<br/>8/9/10 RING from + RING lamp cathode E and − RING feedback<br/>14/13/12 SPREAD from + SPREAD lamp cathode E and − SPREAD feedback | handsquad1VCC, handsquad1VEE |
| excitequad1 | OPA4991IPWR | 1/2/3 hit from + GND and − hit virtual earth<br/>7/6/5 lowMark from + lowMark tap and − lowMark feedback<br/>8/9/10 highMark from + highMark tap and − highMark feedback<br/>14/13/12 strikePoint from + strikePoint junction and − strikePoint feedback | excitequad1VCC, excitequad1VEE |
| excitequad2 | OPA4991IPWR | 1/2/3 malletSource from + hit and − malletSource feedback<br/>7/6/5 edge from + GND and − edge virtual earth<br/>8/9/10 topDrive from + GND and − topDrive virtual earth<br/>14/13/12 parked + ground, unity feedback, output isolated | excitequad2VCC, excitequad2VEE |
| exciteC28697771 | LM393BIPWR | 1/2/3 malletLow from + lowMark and − strikePoint<br/>7/6/5 malletHigh from + strikePoint and − highMark | exciteC28697771VCC |
| excitemux1 | TMUX6112PWR | 3/1/2 malletSource via malletLow high to malletMiddle<br/>14/16/15 malletSource via malletHigh high to malletMiddle<br/>11/9/10 malletSource via malletHigh high to malletBright<br/>6/8/7 parked Ground all three | excitemux1VCC, excitemux1VEE |
| bodycell1 | SSI2164S-TU | 2/3/4 loV Iin via pitch to loV virtual earth<br/>7/6/5 loX Iin via pitch to loX virtual earth<br/>10/11/12 midV Iin via pitch to midV virtual earth<br/>15/14/13 midX Iin via pitch to midX virtual earth | bodycell1VCC, bodycell1VEE |
| bodycell2 | SSI2164S-TU | 2/3/4 hiV Iin via upperPitch to hiV virtual earth<br/>7/6/5 hiX Iin via upperPitch to hiX virtual earth<br/>10/11/12 upperHit Iin via edge to upperHit virtual earth<br/>15/14/13 loD Iin via decay to loD virtual earth | bodycell2VCC, bodycell2VEE |
| bodycell3 | SSI2164S-TU | 2/3/4 midD Iin via decay to midD virtual earth<br/>7/6/5 hiD Iin via decay to hiD virtual earth<br/>10/11/12 parked All three grounded<br/>15/14/13 parked All three grounded | bodycell3VCC, bodycell3VEE |
| bodyquad1 | OPA4991IPWR | 1/2/3 upperHit from + GND and − upperHit virtual earth<br/>7/6/5 pitch from + GND and − pitch virtual earth<br/>8/9/10 upperPitch from + GND and − upperPitch virtual earth<br/>14/13/12 decay from + decay tap and − decay feedback | bodyquad1VCC, bodyquad1VEE |
| bodyquad2 | OPA4991IPWR | 1/2/3 loD from + GND and − loD virtual earth<br/>7/6/5 loH from + GND and − loH virtual earth<br/>8/9/10 loV from + GND and − loV virtual earth<br/>14/13/12 loX from + GND and − loX virtual earth | bodyquad2VCC, bodyquad2VEE |
| bodyquad3 | OPA4991IPWR | 1/2/3 midD from + GND and − midD virtual earth<br/>7/6/5 midH from + GND and − midH virtual earth<br/>8/9/10 midV from + GND and − midV virtual earth<br/>14/13/12 midX from + GND and − midX virtual earth | bodyquad3VCC, bodyquad3VEE |
| bodyquad4 | OPA4991IPWR | 1/2/3 hiD from + GND and − hiD virtual earth<br/>7/6/5 hiH from + GND and − hiH virtual earth<br/>8/9/10 hiV from + GND and − hiV virtual earth<br/>14/13/12 hiX from + GND and − hiX virtual earth | bodyquad4VCC, bodyquad4VEE |
| bodyquad5 | OPA4991IPWR | 1/2/3 TOP from + GND and − TOP virtual earth<br/>7/6/5 BODY from + GND and − BODY virtual earth<br/>8/9/10 parked + ground, unity feedback, output isolated<br/>14/13/12 parked + ground, unity feedback, output isolated | bodyquad5VCC, bodyquad5VEE |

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
