# Plucked Charge Line · P047-Core

Pluck with noise, leave LOSS low and shorten LENGTH while listening first to RAW and then STRING.

**Physical hold · hardware tests NOT RUN.** [Operating limits](engineering.md) · [Proposed parts](P047-Core-bom.md) · [Expanded CSV](P047-Core.csv) · [Index](README.md)

| Front | Fitted | IC | Used | Parked | Pairs | Gaps | Route open | Insert | mA + | mA − | Hot margin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 210 | 21 | 46 | 14 | 8 | 14 | 209 | 1 | 94.913 | 60.05 | 1.087 |

Current estimate passes the provisional continuous screen only. Verify surge, idle, full drive and temperature.

## Playing surface

| Source | Legend | Role in the patch | Span | Default | Loading | Lamp or up / down |
|---|---|---|---|---|---|---|
| sLENGTH | LENGTH | Lengthen the clock period and lower the return pitch | 0…5 V continuous | As set, upward increases | 10 kΩ track, E follower isolates lamp sense | Red follows local travel, dark at bottom, independent of jack modulation |
| sLOSS | LOSS | Increase loss | 0…5 V continuous | As set, upward increases | 10 kΩ track, E follower isolates lamp sense | Red follows local travel, dark at bottom, independent of jack modulation |
| sBRIGHT | BRIGHT | Admit more wideband return | 0…5 V continuous | As set, upward increases | 10 kΩ track, E follower isolates lamp sense | Red follows local travel, dark at bottom, independent of jack modulation |
| sPICK | PICK | Set burst gain independently of delay | 0…5 V continuous | As set, upward increases | 10 kΩ track, E follower isolates lamp sense | Red follows local travel, dark at bottom, independent of jack modulation |
| kBURST | BURST | Prolong excitation after the leading edge | 0…5 V continuous | As set, clockwise increases | 100 kΩ across +REF and ground, buffered | — |
| iPLUCK | PLUCK | Start a noise window | 0…5 V, ≥1 ms high and low | 0 V | 100 kΩ shunt, 100 kΩ series with 1 MΩ feedback | — |
| iEXC | EXC | Mix external excitation inside the pluck window | ±5 V | 0 V | 1 MΩ, 4.7 kΩ series | — |
| iL-CV | L-CV | Add or subtract electrical length | ±5 V | 0 V | 1 MΩ, 4.7 kΩ series | — |
| oSTRING | STRING | Hear the coloured return before LOSS | Audio, aim within ±5 V, clip on excess | Open load | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — |
| oRAW | RAW | Monitor the reconstructed delay tap before colour | Audio, aim within ±5 V, clip on excess | Open load | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — |

## Signal flow

```text
PLUCK → detector ← BURST
NOISE2 + EXC → window → PICK → send → two poles → delay → read → RAW
                               ↑                    ↑       └→ colour → STRING
                               └──── LOSS ← colour  CP1/2 ← clock ← LENGTH + L-CV
```

```mermaid
flowchart LR
  rack["Protect the rack and derive references<br/>engine · power"]
  hands["Read gestures and external sources<br/>front · mixed"]
  send["Isolate the listening taps<br/>front · analog"]
  excite["Window the pick<br/>engine · mixed"]
  body["Clock, delay and spectral return<br/>engine · mixed"]
  rack -->|"VCC"| hands
  rack -->|"VEE"| hands
  rack -->|"GND"| hands
  rack -->|"+REF"| hands
  rack -->|"5V"| hands
  rack -->|"CREF"| hands
  hands -->|"VCC VEE GND"| send
  rack -->|"VCC VEE GND ±REF 5V CREF"| excite
  rack -->|"VCC VEE GND ±REF 5V CREF"| body
  hands -->|"LENGTH"| body
  hands -->|"LOSS"| body
  hands -->|"BRIGHT"| body
  hands -->|"L-CV"| body
  hands -->|"PICK"| excite
  hands -->|"BURST"| excite
  hands -->|"PLUCK"| excite
  hands -->|"EXC"| excite
  body -->|"STRING"| send
  body -->|"RAW"| send
  excite -->|"burst, pickGain"| body
```

| Block | Purpose | Behavior | Implementation |
|---|---|---|---|
| rack | Protect the rack and derive references | ±12 V in, assume ±11.3 V after protection. Keep 5V logic apart from ±REF. | Keyed header, diode and resettable fuse per rail, local reservoirs, reference inverter and regulator |
| hands | Read gestures and external sources | Empty inputs return to zero. Up and clockwise increase. Preserve bipolar centre marks. | Protected tip followers or gate comparators. Light each slider from its wiper and buffer E separately. |
| send | Isolate the listening taps | Local unity feedback before 1.5 kΩ. Patch each output independently. | One driver per tip with grounded sleeve and free TN |
| excite | Window the pick | EXC and white noise mix only during the window. A new pulse refreshes the envelope after one-shot lockout. | Diode envelope, comparator and noise or EXC summer |
| body | Clock, delay and spectral return | PLUCK opens the finite burst. RAW precedes colour and STRING follows it. Feedback continues after excitation stops. | Controlled timer, two-phase driver, biased charge line, low passes and lossy VCA loop |

| From | To | Signal type | Connector |
|---|---|---|---|
| rack.VCC | hands.VCC | power | link0 |
| rack.VEE | hands.VEE | power | link0 |
| rack.GND | hands.GND | power | link0 |
| rack.+REF | hands.+REF | power | link3 |
| rack.5V | hands.5V | power | link3 |
| rack.CREF | hands.CREF | power | link3 |
| hands.VCC VEE GND | send.VCC VEE GND | power | on board |
| rack.VCC VEE GND ±REF 5V CREF | excite.VCC VEE GND ±REF 5V CREF | power | on board |
| rack.VCC VEE GND ±REF 5V CREF | body.VCC VEE GND ±REF 5V CREF | power | on board |
| hands.LENGTH | body.LENGTH | buffered DC | link9 |
| hands.LOSS | body.LOSS | buffered DC | link9 |
| hands.BRIGHT | body.BRIGHT | buffered DC | link9 |
| hands.L-CV | body.L-CV | buffered DC | link12 |
| hands.PICK | excite.PICK | buffered DC | link13 |
| hands.BURST | excite.BURST | buffered DC | link13 |
| hands.PLUCK | excite.PLUCK | 5 V logic | link15 |
| hands.EXC | excite.EXC | audio | link16 |
| body.STRING | send.STRING | audio | link17 |
| body.RAW | send.RAW | audio | link17 |
| excite.burst, pickGain | body.burst, pickGain | audio and gain commands | on board |

| Link | First | Second | In contact order |
|---|---|---|---|
| link0 | link0.plug | link0.socket | VCC, VEE, GND |
| link3 | link3.plug | link3.socket | +REF, 5V, CREF |
| link9 | link9.plug | link9.socket | LENGTH, LOSS, BRIGHT |
| link12 | link12.plug | link12.socket | L-CV |
| link13 | link13.plug | link13.socket | PICK, BURST |
| link15 | link15.plug | link15.socket | PLUCK |
| link16 | link16.plug | link16.socket | EXC |
| link17 | link17.plug | link17.socket | STRING, RAW |

## State and recovery

| Condition | Response |
|---|---|
| Timing | Allow 3 ms for LENGTH settling and ≥2 ms between trigger edges. Replucks refresh a decaying window. |
| Startup | Keep PLUCK low, LOSS high. Ignore at least ten round trips after stable clock and bias. Wait ≥0.5 s after both rails settle. No automatic start mute. |
| Reset | Ground excitation and raise LOSS. Wait for charge to flush and verify the clock after any interruption. |
| Simultaneous | EXC and white noise mix only during the window. A new pulse refreshes the envelope after one-shot lockout. |
| Clipping | Delay clips at the bias-dependent transfer limit. Reduce PICK and EXC first. |
| Inactive | PLUCK opens the finite burst. RAW precedes colour and STRING follows it. Feedback continues after excitation stops. Empty tips switch to ground. Outputs remain driven. |
| Failure | Phase loss or clock bleed hides the return and spoils pitch. Disregard output on lost rail, overload or invalid logic. |
| Recovery | Remove excess input and shorts. If stuck, power down through discharge, reapply both rails and repeat the start test. |
| Impedance | Keep wipers on front and virtual earths, timing and high impedance state nodes on engine. Only conditioned signals and supply references cross. |
| Depth with cable | Two board roles. 10 mm shoulder, 12 mm nominal stack, allow about 43 mm through mated power and 10 mm bend plus 5 mm uncertainty. Check connector engagement, populated space and cable. |
| Processing | Factory NOISE2 stream near 100 kHz. No host clock, memory, update connector, user processor or ADC/DAC scheduling. Pin 7 internal pink output unused. Verify restart by cycling local 5 V. |

## Worked path

The detector charges through 1 kΩ and a diode during the 262 µs pulse. With a 0.65 V diode model and 100 nF, the peak is about 4 V. It falls with τ = 10 ms. The threshold 2.55 − 0.425 BURST spans 2.55…0.425 V, giving about 4.5…22.4 ms after charging. PICK sets E = 20(5−PICK)/51 V. For open burst and an empty line, pluck = −(10/100)(noiseAC + EXC). The switched signal sees 51 kΩ in parallel with 1 MΩ. With 350 Ω assumed on, transfer L ≈ 0.99284. The picked cell produces −(51/51)G(E) times burst. The send summer uses 10 kΩ feedback and two independent 20 kΩ inputs. Injection is therefore **−0.05 L G(E)** per source. The return leg still contributes −0.5 times its signed signal. Closing the window leaves a 1 MΩ pull to ground.

With noiseAC alone at ±2.5 V and full PICK the prefilter target is 125 mV peak ideally, about 124 mV with that switch. Resistor corners alone scale the ideal result by 0.9675…1.0335 using 1% on 10 and 20 kΩ and 0.1% on 51 and 100 kΩ. Verify gain and EC error separately. A same-sign 5 V EXC gives 0.75 V at pluck, 14.7 µA into the cell and up to 375 mV nominal injection before return. The delay sheet gives 0.36 V at 2.5% THD, 40 kHz clock and 1 kHz input with unclear swing convention. Its 0.25 Vrms distortion example cannot establish a peak limit for this bias or waveform.

Use 200 mV peak as a provisional screening target at pin 3 around bias. Even white alone can request 330 mV with coherent repeats at the estimated loop maximum. Start coincident plucks at PICK = 3 V and high LOSS. Recheck with low LOSS. The coherent estimate then reaches 64 mV at maximum loop, before switching, gain spread, bias error and filter transients. Measure actual clipping and reduce PICK on distortion. Check the first packet separately with high LOSS and known noiseAC and EXC steps, one at a time. Require inverted gain within 10% of −0.05 at full PICK before the filters, including both INVERT states or TOUCH levels where present. Reject clipping at the reduced starting drive.

The timer demand H = (50 + 5 LENGTH + L-CV)/21 V settles through 4.76 kΩ and 100 nF. Assume thresholds H and H/2. In µs, T = 9.4 ln[(5−H/2)/(5−H)] + 4.7 ln 2. Predicted CP = 500/T kHz after division, 40.85…79.98 kHz. Delay is 512/CP ms with CP in kHz. This spans 6.40…12.53 ms. Clock range, duty, non-overlap and VGG remain gating questions. Check both phases at load before evaluating pitch.

Two buffered 51 kΩ/1 nF input poles and one return pole give 3.12 kHz each. Two 10 kΩ reads average into 10 nF near 3.18 kHz assuming stiff outputs. Together at 40.85 kHz the four ideal poles give roughly 89 dB rejection for a signal at the input, but clock leaking directly into the read sees only two poles. Bias input at 2.5 V through 51 kΩ each way. The 1 µF input coupling pole is 6.24 Hz and the 100 kΩ return about 1.6 Hz. Confirm DC bias and rejection at both stops.

RAW = −10r, where r is the reconstructed return. Colour = (20/51)(LP159(r) + G[10(5−BRIGHT)/51]r). STRING = −10 colour. Feedback magnitude is 0.5 G(LOSS/3) times colour. At +4 dB insertion, maximum ideal loop is 0.622 before tolerances. This uses a single 40 kHz characterization point, so measure the whole passband. Phase from the extra filters shifts pitch. Reject a loop reaching unity at any setting.

Use [the state equations, rail limits and evidence](engineering.md) with the following calculations.

| Quantity | Calculation | Estimate | Assumption |
|---|---|---|---|
| Open injection | (−10/100) × (−51/51) × (−10/20) | -0.05 V/V | Per input, G = 1, ideal switch, ignore compensation poles |
| Noise alone | 2500 × 0.05 | 125 mV peak | Full PICK, empty line, ideal switch |
| Loaded injection | 125 / (1 + 350 × (1/51000 + 1/1000000)) | 124.104863 mV peak | Full PICK, noise alone, assumed switch resistance |
| Coherent overlap | 375 / (1 − loop) | 990.822977 mV peak | Full pick plus EXC, ideal linear estimate exceeds screening target |
| Reduced overlap | 375 G(40/51) / (1 − loop) | 64.215806 mV peak | 3 V PICK, ideal switch, steady coherent stress scenario |
| First packet | 1024/(2 × 50000) | 0.01024 s | 50 kHz per phase before group delay |
| Worst nominal recirculation | 10^(4/20) × 20/51 | 0.621527 V/V | Both branches coherent, unity loss cell and +4 dB insertion |
| LED bank | 4 × 2.31 | 9.24 mA | 5.01 V across 2.178 kΩ, rounded up |
| Reference source | 4 × 0.625 + signed and plain tracks + 1.1 | 3.663 mA | −20% tracks, inversion and 1 mA auxiliary reserve, verify source and sink |
| Regulator feed drop | I/1000 × 101 | 2.0968 V | At +1% R. Separate instance stress uses this drop with 99 Ω for a conservative power check |
| Regulator input margin | 11.3 − I/1000 × 101 − 7 | 2.2032 V | Check remaining headroom against rail sag, hot protection and dropout |
| Regulator input | 6.5 + 2 × 1.13 + timed and socket loads | 20.76 mA | Includes 6.5 mA regulator and divider reserve. Noise 5, delay and clock group 6, monostables 1 each and switch 0.5 are allocations |
| Regulator rise ceiling | 12 × regulator input in A × 115 | 28.6488 °C | Overestimate using full rail input and provisional 115 °C/W |
| Regulator feed loss | (I/1000)² × 101 × 1000 | 43.5287 mW | 100 Ω +1%, screen against 80 mW |
| Analog IC allocation | 6 × 4 + 3 × 6 + 8 × 1 + 0.05 × 1 | 50.05 mA | Per rail, counting parked channels. Control current and output loads separate |
| Positive rail | Analog + 1 per comparator package + regulator + lamps + REF load + 1.2 + 8 | 94.913 mA | 8 mA for EC, tail, signal networks and nominal loads, verify at extremes |
| Negative rail | Analog + 10 | 60.05 mA | 10 mA for inversion, signed tracks, tail and signal currents |
| Hot hold margin | 96 − max(rail estimates) | 1.087 mA | Negative means fail at the 80% screen. Even positive margins need hot-load qualification |
| Rack heat allocation | 12 × (I+ + &#124;I−&#124;)/1000 | 1.8596 W | Rail input including protection. Excludes shorts and inrush |

## Rejection test

**Risk to rule out.** Phase loss or clock bleed hides the return and spoils pitch.

Set measured CP to 50 kHz, raise LOSS and correlate a short EXC burst to RAW. Sweep clock and lower LOSS. Compare spectra at the BRIGHT stops.

**Pass condition.** After de-embedding filters, first return is within 0.3 ms of 10.24 ms. Shortening raises pitch. Each successive peak decreases and treble falls faster at dark.

## Package allocation

| Package | MPN | Channel and function | Bypass |
|---|---|---|---|
| reference.ic | REF5050AIDGKR | 1 reference | reference.ic.VCC |
| pool.engine.amp.1 | OPA4197IPWR | 1/2/3 rack/reference invert +REF to −REF, plus grounded<br/>7/6/5 parked unity feedback to minus, plus at ground, output isolated<br/>8/9/10 parked unity feedback to minus, plus at ground, output isolated<br/>14/13/12 parked unity feedback to minus, plus at ground, output isolated | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE |
| pool.front.amp.1 | OPA4197IPWR | 1/2/3 hands/sLENGTH plus wiper, minus E, drive B<br/>7/6/5 hands/sLOSS plus wiper, minus E, drive B<br/>8/9/10 hands/sBRIGHT plus wiper, minus E, drive B<br/>14/13/12 hands/sPICK plus wiper, minus E, drive B | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | OPA4197IPWR | 1/2/3 hands/kBURST unity wiper buffer<br/>7/6/5 hands/iEXC sense follower, local feedback<br/>8/9/10 hands/iL-CV sense follower, local feedback<br/>14/13/12 send/oSTRING plus audio, unity feedback before limit | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | OPA4197IPWR | 1/2/3 send/oRAW plus audio, unity feedback before limit<br/>7/6/5 parked unity feedback to minus, plus at ground, output isolated<br/>8/9/10 parked unity feedback to minus, plus at ground, output isolated<br/>14/13/12 parked unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| lineReg | UA78L05ACDR | 1 Supply local 5V | regInput, regOutput |
| windSource | NOISE2 | 1 Factory program, internal clock, white stream | windSource5V |
| pluckPulse | CD74HC221M96 | 13/1/2/3/14/15 PLUCK rising to pluckPulse Q<br/>5/9/10/11/6/7 parked 9/10/11 low, 5/12 and 6/7 isolated | pluckPulse5V |
| timer | LMC555CMX/NOPB | 1 Voltage-controlled RC astable | timer5V |
| clock | V3102D | 1 Divide external clock and form two phases, verify dead time | clock5V |
| delay | V3207D | 1 Transfer alternating charge packets through 1024 stages | delay5V |
| handsquad1 | OPA4991IPWR | 1/2/3 LENGTH from + LENGTH lamp cathode E and − LENGTH feedback<br/>7/6/5 LOSS from + LOSS lamp cathode E and − LOSS feedback<br/>8/9/10 BRIGHT from + BRIGHT lamp cathode E and − BRIGHT feedback<br/>14/13/12 PICK from + PICK lamp cathode E and − PICK feedback | handsquad1VCC, handsquad1VEE |
| handsC28697771 | LM393BIPWR | 1/2/3 PLUCK from + PLUCK plus and − CREF<br/>7/6/5 parked Collector open, − +REF, + ground | handsC28697771VCC |
| excitequad1 | OPA4991IPWR | 1/2/3 noiseAC from + noiseAC filter and − noiseAC feedback<br/>7/6/5 width from + GND and − width virtual earth<br/>8/9/10 pluck from + GND and − pluck virtual earth<br/>14/13/12 pickGain from + GND and − pickGain virtual earth | excitequad1VCC, excitequad1VEE |
| exciteC28697771 | LM393BIPWR | 1/2/3 on from + envelope and − width<br/>7/6/5 parked Collector open, − +REF, + ground | exciteC28697771VCC |
| excitemux1 | TMUX6112PWR | 3/1/2 pluck via on high to burst<br/>14/16/15 parked Ground all three<br/>11/9/10 parked Ground all three<br/>6/8/7 parked Ground all three | excitemux1VCC, excitemux1VEE |
| bodycell1 | SSI2164S-TU | 2/3/4 picked Iin via pickGain to picked virtual earth<br/>7/6/5 brightTap Iin via treble to brightTap virtual earth<br/>10/11/12 feedback Iin via lossEC to feedback virtual earth<br/>15/14/13 parked All three grounded | bodycell1VCC, bodycell1VEE |
| bodyquad1 | OPA4991IPWR | 1/2/3 picked from + GND and − picked virtual earth<br/>7/6/5 timeCV from + clock demand and − timeCV feedback<br/>8/9/10 return from + return filter and − return feedback<br/>14/13/12 RAW from + GND and − RAW virtual earth | bodyquad1VCC, bodyquad1VEE |
| bodyquad2 | OPA4991IPWR | 1/2/3 dark from + dark filter and − dark feedback<br/>7/6/5 treble from + GND and − treble virtual earth<br/>8/9/10 brightTap from + GND and − brightTap virtual earth<br/>14/13/12 darkNeg from + GND and − darkNeg virtual earth | bodyquad2VCC, bodyquad2VEE |
| bodyquad3 | OPA4991IPWR | 1/2/3 colour from + GND and − colour virtual earth<br/>7/6/5 lossEC from + lossEC tap and − lossEC feedback<br/>8/9/10 feedback from + GND and − feedback virtual earth<br/>14/13/12 send from + GND and − send virtual earth | bodyquad3VCC, bodyquad3VEE |
| bodyquad4 | OPA4991IPWR | 1/2/3 aa1 from + aa1 filter and − aa1 feedback<br/>7/6/5 filteredSend from + filteredSend filter and − filteredSend feedback<br/>8/9/10 STRING from + GND and − STRING virtual earth<br/>14/13/12 parked + ground, unity feedback, output isolated | bodyquad4VCC, bodyquad4VEE |

## Sourcing limits

Each route needs process review except the separately counted post-check insertion where listed. Gaps below exclude general assembly. Full source and stress fields accompany every CSV instance.

| Part | Open field | Risk | Next check |
|---|---|---|---|
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| BAT54S,215 | suffix | Packing variant only in listing | Check 12NC against manufacturer |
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
| V3102D | external excitation | Rev 1.0 table header gives 20 V above 12 V absolute maximum | Obtain corrected table and pin 7 input, division and dead time confirmation |
| V3207D | clock and bias | Mirror delay table conflicts with stage count | Get maker limits for bias, clock overlap and insertion loss at 5 V |
