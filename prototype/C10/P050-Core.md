# Overblown Pipe · P050-Core

Set AIR at 40% and VENT low. Ramp BREATH up and back while listening to PIPE and WIND.

**Physical hold · hardware tests NOT RUN.** [Operating limits](engineering.md) · [Proposed parts](P050-Core-bom.md) · [Expanded CSV](P050-Core.csv) · [Index](README.md)

| Front | Fitted | IC | Used | Parked | Pairs | Gaps | Route open | Insert | mA + | mA − | Hot margin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 9 | 230 | 23 | 57 | 22 | 6 | 11 | 229 | 1 | 112.408 | 85.1 | -16.408 |

**Hot current screen fails.** Revisit protection and load before any physical evaluation.

## Playing surface

| Source | Legend | Role in the patch | Span | Default | Loading | Lamp or up / down |
|---|---|---|---|---|---|---|
| sAIR | AIR | Raise drive and cross the register break | 0…5 V continuous | As set, upward increases | 10 kΩ track, E follower isolates lamp sense | Red follows local travel, dark at bottom, independent of jack modulation |
| sHISS | HISS | Blend in bright turbulence | 0…5 V continuous | As set, upward increases | 10 kΩ track, E follower isolates lamp sense | Red follows local travel, dark at bottom, independent of jack modulation |
| sVENT | VENT | Raise both transition thresholds | 0…5 V continuous | As set, upward increases | 10 kΩ track, E follower isolates lamp sense | Red follows local travel, dark at bottom, independent of jack modulation |
| kFREQ | FREQ | Raise the common frequency | 0…5 V continuous | As set, clockwise increases | 100 kΩ across +REF and ground, buffered | — |
| bTUNE | TUNE | Trim all modes above or below centre | −5…+5 V with centre detent | Centre tick targets 0 V, verify offset | 10 kΩ across ±REF, buffered | — |
| iBREATH | BREATH | Apply external wind pressure | 0…5 V | 0 V | 1 MΩ, 4.7 kΩ series | — |
| iV-CV | V-CV | Raise vent setting electrically | 0…5 V | 0 V | 1 MΩ, 4.7 kΩ series | — |
| oPIPE | PIPE | Combine lower and upper resonances | Audio, aim within ±5 V, clip on excess | Open load | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — |
| oWIND | WIND | Hear the gated jet independently | Audio, aim within ±5 V, clip on excess | Open load | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — |

## Signal flow

```text
AIR + BREATH → air ─┬→ hysteresis ← VENT + V-CV
                    │      └→ complementary jet switches and losses
NOISE2 → HISS → air gain → WIND → selected mode → PIPE
```

```mermaid
flowchart LR
  rack["Protect the rack and derive references<br/>engine · power"]
  hands["Read gestures and external sources<br/>front · mixed"]
  send["Isolate the listening taps<br/>front · analog"]
  excite["Air and register memory<br/>engine · mixed"]
  body["Cross-control the two registers<br/>engine · mixed"]
  rack -->|"VCC"| hands
  rack -->|"VEE"| hands
  rack -->|"GND"| hands
  rack -->|"+REF"| hands
  rack -->|"-REF"| hands
  hands -->|"VCC VEE GND"| send
  rack -->|"VCC VEE GND ±REF 5V CREF"| excite
  rack -->|"VCC VEE GND ±REF 5V CREF"| body
  hands -->|"AIR"| excite
  hands -->|"HISS"| excite
  hands -->|"VENT"| excite
  hands -->|"BREATH"| excite
  hands -->|"V-CV"| excite
  hands -->|"FREQ"| body
  hands -->|"TUNE"| body
  body -->|"PIPE"| send
  body -->|"WIND"| send
  excite -->|"WIND, high, low"| body
```

| Block | Purpose | Behavior | Implementation |
|---|---|---|---|
| rack | Protect the rack and derive references | ±12 V in, assume ±11.3 V after protection. Keep 5V logic apart from ±REF. | Keyed header, diode and resettable fuse per rail, local reservoirs, reference inverter and regulator |
| hands | Read gestures and external sources | Empty inputs return to zero. Up and clockwise increase. Preserve bipolar centre marks. | Protected tip followers or gate comparators. Light each slider from its wiper and buffer E separately. |
| send | Isolate the listening taps | Local unity feedback before 1.5 kΩ. Patch each output independently. | One driver per tip with grounded sleeve and free TN |
| excite | Air and register memory | Vent movement moves both thresholds. AIR and BREATH average even when one input is grounded. | Filtered noise and variable colour into a pressure cell, comparator and jet gate |
| body | Cross-control the two registers | The high comparator remembers the register inside its dead band. The selected mode receives the jet, while the opposite mode gains damping. | Complementary switches and two damped state pairs |

| From | To | Signal type | Connector |
|---|---|---|---|
| rack.VCC | hands.VCC | power | link0 |
| rack.VEE | hands.VEE | power | link0 |
| rack.GND | hands.GND | power | link0 |
| rack.+REF | hands.+REF | power | link3 |
| rack.-REF | hands.-REF | power | link3 |
| hands.VCC VEE GND | send.VCC VEE GND | power | on board |
| rack.VCC VEE GND ±REF 5V CREF | excite.VCC VEE GND ±REF 5V CREF | power | on board |
| rack.VCC VEE GND ±REF 5V CREF | body.VCC VEE GND ±REF 5V CREF | power | on board |
| hands.AIR | excite.AIR | buffered DC | link8 |
| hands.HISS | excite.HISS | buffered DC | link8 |
| hands.VENT | excite.VENT | buffered DC | link8 |
| hands.BREATH | excite.BREATH | buffered DC | link11 |
| hands.V-CV | excite.V-CV | buffered DC | link11 |
| hands.FREQ | body.FREQ | buffered DC | link13 |
| hands.TUNE | body.TUNE | buffered DC | link13 |
| body.PIPE | send.PIPE | audio | link15 |
| body.WIND | send.WIND | audio | link15 |
| excite.WIND, high, low | body.WIND, high, low | audio and gain commands | on board |

| Link | First | Second | In contact order |
|---|---|---|---|
| link0 | link0.plug | link0.socket | VCC, VEE, GND |
| link3 | link3.plug | link3.socket | +REF, -REF |
| link8 | link8.plug | link8.socket | AIR, HISS, VENT |
| link11 | link11.plug | link11.socket | BREATH, V-CV |
| link13 | link13.plug | link13.socket | FREQ, TUNE |
| link15 | link15.plug | link15.socket | PIPE, WIND |

## State and recovery

| Condition | Response |
|---|---|
| Timing | Comparator switching is asynchronous. Test ramps over ≥1 s and short gates down to 1 ms. |
| Startup | Ground BREATH, set AIR low and let the register fall before raising pressure. Wait ≥0.5 s after both rails settle. No automatic start mute. |
| Reset | Bring both pressure sources to zero. Drive ceases and the low register is selected. |
| Simultaneous | Vent movement moves both thresholds. AIR and BREATH average even when one input is grounded. |
| Clipping | Antiparallel diodes compress X and V around a junction drop. Sums can saturate before the output. Reduce drive. |
| Inactive | The high comparator remembers the register inside its dead band. The selected mode receives the jet, while the opposite mode gains damping. Empty tips switch to ground. Outputs remain driven. |
| Failure | The thresholds collapse or the two registers continue together. Disregard output on lost rail, overload or invalid logic. |
| Recovery | Remove excess input and shorts. If stuck, power down through discharge, reapply both rails and repeat the start test. |
| Impedance | Keep wipers on front and virtual earths, timing and high impedance state nodes on engine. Only conditioned signals and supply references cross. |
| Depth with cable | Two board roles. 10 mm shoulder, 12 mm nominal stack, allow about 43 mm through mated power and 10 mm bend plus 5 mm uncertainty. Check connector engagement, populated space and cable. |
| Processing | Factory NOISE2 stream near 100 kHz. No host clock, memory, update connector, user processor or ADC/DAC scheduling. Pin 7 internal pink output unused. Verify restart by cycling local 5 V. |

## Worked path

A = (AIR + BREATH)/2 and V = (VENT + V-CV)/2 in volts. White noise is filtered at 7.23 kHz. A 159 Hz branch and an inverted wideband term G[10(5−HISS)/51] are differenced at gain 0.22. The resulting colour can exhibit a notch. Gain G[20(5−A)/51] meters air. Below 5/101 V a switch stops the jet. WIND = −5 times the gated jet. Above the gate a selected mode receives 0.051 WIND. The other has no jet and its damping control drops toward zero through the complementary collector. This deliberate cross-control never feeds the pipe signal back to the air source.

Threshold D = (2/3)(100 V + 51 × 5)/151, where V denotes the vent command. A 100 kΩ sense leg and 1 MΩ feedback set rising A ≈ 1.1 D, falling A ≈ 1.1 D − 0.5 V. At V = 1 V and AIR = 2.5 V this gives BREATH about 0.95 V rising and −0.05 V falling, so a positive-only ramp could miss the return. Use AIR = 2 V for a complete sweep. At either extreme a grounded jack may intentionally prevent a transition. Check actual VOL and pull-up voltage.

The 100 kΩ lower pair and doubled upper feed target f and 2f. At mid FREQ, centred TUNE these are 44.19 and 88.38 Hz. The selected tail has EC near 0.98 V and the opposite tail near zero. PIPE sums displacements with −5 each. At the break both paths may briefly overlap. Separate input resistors and positive loss on each mode bound the transition. Test clicks at maximum HISS.

Use [the state equations, rail limits and evidence](engineering.md) with the following calculations.

| Quantity | Calculation | Estimate | Assumption |
|---|---|---|---|
| First mode | G(50/81 − 0.25)/(2π R × 10 nF) | 44.190539 Hz | 100 kΩ, mid FREQ, signed control centred |
| Leak-only 60 dB decay | ln(1000) × 10 MΩ × 10 nF | 0.690776 s | Ideal undriven system with additional damping set to zero |
| Rising breath | 2 × 1.1 × (2/3) × 355/151 − 2 | 1.448124 V | AIR 2 V, VENT 2 V, V-CV 0 V |
| Fall relative to rise | −2 × 5 × 100k/1M | -1 V | Ideal collector swing |
| LED bank | 3 × 2.31 | 6.93 mA | 5.01 V across 2.178 kΩ, rounded up |
| Reference source | 3 × 0.625 + signed and plain tracks + 1.1 | 4.288 mA | −20% tracks, inversion and 1 mA auxiliary reserve, verify source and sink |
| Regulator input | 6.5 + 3 × 1.13 + timed and socket loads | 14.89 mA | Includes 6.5 mA regulator and divider reserve. Noise 5, delay and clock group 6, monostables 1 each and switch 0.5 are allocations |
| Regulator rise ceiling | 12 × regulator input in A × 115 | 20.5482 °C | Overestimate using full rail input and provisional 115 °C/W |
| Regulator feed loss | (I/1000)² × 101 × 1000 | 22.3929 mW | 100 Ω +1%, screen against 80 mW |
| Analog IC allocation | 6 × 4 + 3 × 9 + 8 × 3 + 0.05 × 2 | 75.1 mA | Per rail, counting parked channels. Control current and output loads separate |
| Positive rail | Analog + 1 per comparator package + regulator + lamps + REF load + 1.2 + 8 | 112.408 mA | 8 mA for EC, tail, signal networks and nominal loads, verify at extremes |
| Negative rail | Analog + 10 | 85.1 mA | 10 mA for inversion, signed tracks, tail and signal currents |
| Hot hold margin | 96 − max(rail estimates) | -16.408 mA | Negative means fail at the 80% screen. Even positive margins need hot-load qualification |
| Rack heat allocation | 12 × (I+ + &#124;I−&#124;)/1000 | 2.3701 W | Rail input including protection. Excludes shorts and inrush |

## Rejection test

**Risk to rule out.** The thresholds collapse or the two registers continue together.

Sweep BREATH 0…5…0 V in 5 s with AIR 2 V and VENT 2 V, V-CV grounded. Then ground both wind commands.

**Pass condition.** Two distinct switch points separated by 0.8…1.2 V at BREATH. Dominant peaks approach 2:1 within 10%. No sustained output at zero.

## Package allocation

| Package | MPN | Channel and function | Bypass |
|---|---|---|---|
| reference.ic | REF5050AIDGKR | 1 reference | reference.ic.VCC |
| logic.ic | UA78L05ACDR | 1 logic | logic.ic.input, logic.ic.output |
| pool.engine.amp.1 | OPA4197IPWR | 1/2/3 rack/reference invert +REF to −REF, plus grounded<br/>7/6/5 parked unity feedback to minus, plus at ground, output isolated<br/>8/9/10 parked unity feedback to minus, plus at ground, output isolated<br/>14/13/12 parked unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | OPA4197IPWR | 1/2/3 hands/sAIR plus wiper, minus E, drive B<br/>7/6/5 hands/sHISS plus wiper, minus E, drive B<br/>8/9/10 hands/sVENT plus wiper, minus E, drive B<br/>14/13/12 hands/kFREQ unity wiper buffer | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | OPA4197IPWR | 1/2/3 hands/bTUNE unity wiper buffer<br/>7/6/5 hands/iBREATH sense follower, local feedback<br/>8/9/10 hands/iV-CV sense follower, local feedback<br/>14/13/12 send/oPIPE plus audio, unity feedback before limit | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | OPA4197IPWR | 1/2/3 send/oWIND plus audio, unity feedback before limit<br/>7/6/5 parked unity feedback to minus, plus at ground, output isolated<br/>8/9/10 parked unity feedback to minus, plus at ground, output isolated<br/>14/13/12 parked unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| windSource | NOISE2 | 1 Factory program, internal clock, white stream | windSource5V |
| handsquad1 | OPA4991IPWR | 1/2/3 AIR from + AIR lamp cathode E and − AIR feedback<br/>7/6/5 HISS from + HISS lamp cathode E and − HISS feedback<br/>8/9/10 VENT from + VENT lamp cathode E and − VENT feedback<br/>14/13/12 parked + ground, unity feedback, output isolated | handsquad1VCC, handsquad1VEE |
| excitequad1 | OPA4991IPWR | 1/2/3 noiseAC from + noiseAC filter and − noiseAC feedback<br/>7/6/5 air from + air junction and − air feedback<br/>8/9/10 vent from + vent junction and − vent feedback<br/>14/13/12 airEC from + GND and − airEC virtual earth | excitequad1VCC, excitequad1VEE |
| excitequad2 | OPA4991IPWR | 1/2/3 hissEC from + GND and − hissEC virtual earth<br/>7/6/5 breathy from + breathy filter and − breathy feedback<br/>8/9/10 hiss from + GND and − hiss virtual earth<br/>14/13/12 jet from + GND and − jet virtual earth | excitequad2VCC, excitequad2VEE |
| excitequad3 | OPA4991IPWR | 1/2/3 wind from + GND and − wind virtual earth<br/>7/6/5 minimum from + minimum tap and − minimum feedback<br/>8/9/10 WIND from + GND and − WIND virtual earth<br/>14/13/12 set from + set junction and − set feedback | excitequad3VCC, excitequad3VEE |
| excitequad4 | OPA4991IPWR | 1/2/3 breakpoint from + breakpoint tap and − breakpoint feedback<br/>7/6/5 parked + ground, unity feedback, output isolated<br/>8/9/10 parked + ground, unity feedback, output isolated<br/>14/13/12 parked + ground, unity feedback, output isolated | excitequad4VCC, excitequad4VEE |
| excitecell1 | SSI2164S-TU | 2/3/4 hiss Iin via hissEC to hiss virtual earth<br/>7/6/5 wind Iin via airEC to wind virtual earth<br/>10/11/12 parked All three grounded<br/>15/14/13 parked All three grounded | excitecell1VCC, excitecell1VEE |
| exciteC28697771 | LM393BIPWR | 1/2/3 breathing from + air and − minimum<br/>7/6/5 high from + register sense and − breakpoint | exciteC28697771VCC |
| exciteC28697772 | LM393BIPWR | 1/2/3 low from + CREF and − high<br/>7/6/5 parked Collector open, − +REF, + ground | exciteC28697772VCC |
| excitemux1 | TMUX6112PWR | 3/1/2 wind via breathing high to openAir<br/>14/16/15 parked Ground all three<br/>11/9/10 parked Ground all three<br/>6/8/7 parked Ground all three | excitemux1VCC, excitemux1VEE |
| bodyquad1 | OPA4991IPWR | 1/2/3 highDrive from + high and − highDrive feedback<br/>7/6/5 lowDrive from + low and − lowDrive feedback<br/>8/9/10 pitch from + GND and − pitch virtual earth<br/>14/13/12 baseTail from + GND and − baseTail virtual earth | bodyquad1VCC, bodyquad1VEE |
| bodyquad2 | OPA4991IPWR | 1/2/3 baseD from + GND and − baseD virtual earth<br/>7/6/5 baseH from + GND and − baseH virtual earth<br/>8/9/10 baseV from + GND and − baseV virtual earth<br/>14/13/12 baseX from + GND and − baseX virtual earth | bodyquad2VCC, bodyquad2VEE |
| bodyquad3 | OPA4991IPWR | 1/2/3 overTail from + GND and − overTail virtual earth<br/>7/6/5 overD from + GND and − overD virtual earth<br/>8/9/10 overH from + GND and − overH virtual earth<br/>14/13/12 overV from + GND and − overV virtual earth | bodyquad3VCC, bodyquad3VEE |
| bodyquad4 | OPA4991IPWR | 1/2/3 overX from + GND and − overX virtual earth<br/>7/6/5 PIPE from + GND and − PIPE virtual earth<br/>8/9/10 parked + ground, unity feedback, output isolated<br/>14/13/12 parked + ground, unity feedback, output isolated | bodyquad4VCC, bodyquad4VEE |
| bodymux1 | TMUX6112PWR | 3/1/2 WIND via low high to baseJet<br/>14/16/15 WIND via high high to overJet<br/>11/9/10 parked Ground all three<br/>6/8/7 parked Ground all three | bodymux1VCC, bodymux1VEE |
| bodycell1 | SSI2164S-TU | 2/3/4 baseV Iin via pitch to baseV virtual earth<br/>7/6/5 baseX Iin via pitch to baseX virtual earth<br/>10/11/12 overV Iin via pitch to overV virtual earth<br/>15/14/13 overX Iin via pitch to overX virtual earth | bodycell1VCC, bodycell1VEE |
| bodycell2 | SSI2164S-TU | 2/3/4 baseD Iin via baseTail to baseD virtual earth<br/>7/6/5 overD Iin via overTail to overD virtual earth<br/>10/11/12 parked All three grounded<br/>15/14/13 parked All three grounded | bodycell2VCC, bodycell2VEE |

## Sourcing limits

Each route needs process review except the separately counted post-check insertion where listed. Gaps below exclude general assembly. Full source and stress fields accompany every CSV instance.

| Part | Open field | Risk | Next check |
|---|---|---|---|
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| DS1001-01-08BT1NSF6X-JKB | contacts | Lead seating and retention unqualified | Get full drawing and check actual programmed DIP |
| HX PZ2.54-1x3P TP-YQ | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B |
| HYCW-PJ301CM-146B | model | Drawing lacks listing cross-reference | Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | key | Shifted or reversed cable | Confirm pin 1 and shroud with keyed cable |
| IDC2.54-01-05PZS | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| NOISE2 | current and restart | Unknown load and brownout state | Measure supply draw and repeat 5 V dip recovery before insertion approval |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
| SSI2164S-TU | suffix | Shop SKU omits tube suffix | Match SSI2164S-TU packing and trace label before consignment |
