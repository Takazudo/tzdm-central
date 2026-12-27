# Harmonic Lock · P029-Core

Send a steady 110 Hz sine into AUDIO. Start near centre with full RANGE. Change X3 while extending GLIDE, then step the input to 165 Hz.

**Physical hold · tests NOT RUN.** [Design and component evidence](engineering.md#p029) · [Grouped population](P029-Core-bom.md) · [Expanded CSV](P029-Core.csv)

## Playing states

| Condition | Response |
| --- | --- |
| Timing | AUDIO and divided positive edges command the three-state filter. Compare over 55…165 Hz first. |
| Startup | 100 kΩ and 1 µF feed Schmitt power-on logic. Ignore incomplete first period. Allow 0.5 s after both rails stabilize. |
| Reset | STOP inhibits VCO, presets the filter near middle and clears divider 00. First clock goes to 01. |
| Simultaneous | X3 changes the successor of 01. State 10 or 11 always returns to 00. Summed GLIDE and G-CV select three filter regions. Chatter and capture are unqualified. |
| Clipping | Loop authority saturates at the selected range. Excess dry level can overload the blend. |
| Inactive | Without AUDIO edges and with feedback still running, comparator II pulls LoopReturn down and ERROR toward +2.5 V. At full RANGE with live tuning, tracking can stop. |
| Failure | Extra rising edges can lock to a partial. The slow filter may hunt. Disregard output on undervoltage, missing rail or short. |
| Recovery | Remove fault and power down to discharge. Restore both rails, wait for startup and repeat the experiment with the stated patch. |
| Impedance | High impedance wipers stay on front. Engine keeps timing capacitors and current nodes local. Cross buffered signals, protected supplies and filtered switch contacts only. |
| Depth with cable | Two boards, 10 mm shoulder, 12 mm posts. Allow 53 mm including plug and bend plus provisional 5 mm reserve. Check cable and engagement. |

## Signal flow

```mermaid
flowchart LR
  rack["rack · power · engine"]
  hands["hands · mixed · front"]
  time["time · mixed · engine"]
  path["path · mixed · engine"]
  send["send · analog · front"]
  rack -->|"5V and GND · supply"| time
  rack -->|"VCC, VEE, 5V, GND · supply"| path
  rack -->|"VCC, VEE, GND, 5V · supply"| hands
  hands -->|"+REF, -REF · reference"| path
  hands -->|"VCC, VEE, GND · supply"| send
  hands -->|"X3Filter · logic or RC sense"| time
  hands -->|"GLIDE, BLEND, RANGE, AUDIO, G-CV · buffered CV and audio"| path
  path -->|"LoopReturn · buffered internal source"| hands
  path -->|"TRACK, ERROR, MIX · audio and monitor"| send
  path -->|"Squared · 5 V input edges"| time
  time -->|"PCII, TrackLogic, STOP · three-state phase, square and reset"| path
  path -->|"VcoIn · attenuated and clamped VCO command"| time
```

| Block | Purpose | Operation | Topology | Instances |
| --- | --- | --- | --- | --- |
| rack | Protect and derive rails | Shroud and protect each polarity, regulate local logic | Series Schottky and PTC, 5 V linear regulator | 13 |
| hands | Read GLIDE, BLEND, CENTER, RANGE, X3, AUDIO, G-CV | Buffer jacks and tracks. Meter physical travel separately. | REF5050 and inverter, switched jacks, clamp pairs, followers and local filters | 44 |
| time | Compare rising edges | Return the divided clock to comparator II | VCO with synchronous modulo counter | 15 |
| path | Translate phase into pitch | Filter sourcing and sinking pulses. Return a variable proportion of correction through the front interpolator. | Active lead-lag loop and tracking mixer | 77 |
| send | Drive TRACK, ERROR, MIX | Drive one cable per jack | Audio followers with 1.5 kΩ out of loop | 10 |

| Pair | Mates | Contacts in order |
| --- | --- | --- |
| mate2 | mate2.plug ↔ mate2.socket | VCC, VEE, GND |
| mate5 | mate5.plug ↔ mate5.socket | 5V, NC, NC |
| mate6 | mate6.plug ↔ mate6.socket | +REF, -REF, NC |
| mate9 | mate9.plug ↔ mate9.socket | X3Filter, NC, NC |
| mate10 | mate10.plug ↔ mate10.socket | GLIDE, BLEND, RANGE |
| mate13 | mate13.plug ↔ mate13.socket | AUDIO, G-CV, NC |
| mate15 | mate15.plug ↔ mate15.socket | LoopReturn, NC, NC |
| mate16 | mate16.plug ↔ mate16.socket | TRACK, ERROR, MIX |

## Interface

ID retains the physical role and original legend. Toggle meanings run from open to grounded sense. Verify lever direction before print.

| ID | Print | Role | Action | Priority | Range | Default or normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sGLIDE | GLIDE | unipolar fader | Slow the chase as GLIDE plus G-CV increases | live | three regions below 1 V, 1…4 V, above 4 V | Up increases | Wiper follower | Integral red follows physical travel, dark at bottom. External CV excluded | sGLIDE.panel |
| sBLEND | BLEND | unipolar fader | Fade from dry to tracking voice | live | 0…100% travel | Up increases | Wiper follower | Integral red follows physical travel, dark at bottom. External CV excluded | sBLEND.panel |
| kCENTER | CENTER | continuous | Raise free centre voltage | live | 0…5 V command | Clockwise increases | Wiper follower | — | kCENTER.panel |
| kRANGE | RANGE | continuous | Widen loop authority around CENTER | live | 0…100% tracking | Clockwise increases | Buffered 100 kΩ interpolator | — | partkRANGE |
| tX3 | X3 | two-state toggle | Use two or three tracking cycles per audio period | live | First open, second grounded | Maintained position | 10 kΩ to 5 V | ×2 → ×3 | parttX3 |
| iAUDIO | AUDIO | input | Supply both phase reference and dry voice | patch | ±5 V, clean bipolar edges | 0 V | 1 MΩ nominal | — | iAUDIO.panel |
| iG-CV | G-CV | input | Add to GLIDE before the two region thresholds | patch | ±1 V | 0 V | 1 MΩ nominal | — | iG-CV.panel |
| oTRACK | TRACK | output | Square before shaping or blend | patch | 2.5 V minus logic output | CENTER free at zero RANGE, can stop at full RANGE | ≥100 kΩ, ≤2 nF | — | oTRACK.panel |
| oERROR | ERROR | output | Live 2.5 V minus LoopReturn | patch | ±2.5 V nominal | Filter stays live, tends toward +2.5 V with no AUDIO edges and continuing feedback | ≥100 kΩ, ≤2 nF | — | oERROR.panel |
| oMIX | MIX | output | Dry and tracking crossfade | patch | up to ±5 V | Dry silent, tracking component follows TRACK | ≥100 kΩ, ≤2 nF | — | oMIX.panel |

## Calculated checks

Within the 96 mA arithmetic screen only. Check actual hot current and inrush.

| Quantity | Calculation | Result | Assumption |
| --- | --- | --- | --- |
| Fastest target | 3 × 165 | 495 Hz | One clean rising edge per input period |
| Shared analog per rail | 30 + 8 + 0 + 0.05 | 38.05 mA | Quad amplifiers, gain cells, OTAs and switch allowance, including unused channels |
| Reference | 2 × 0.625 + 0 × 1.25 + 2 × 0.063 + 0 × 0.67 + 1 | 2.376 mA | Minimum track resistances and 1 mA for networks. Count even rheostats as reference loads |
| Lamps | 2 × 2.31 | 4.62 mA | Every integral LED at full travel |
| Logic feed | 7 + 0 × 1.13 + 4 × 0.54 + 2 | 11.16 mA | Regulator, gate and local pull-ups, switching and threshold allowance |
| Protected positive | 38.05 + 1.60 + 0 × 6.5 + 11.16 + 2.376 + 1.2 + 4.62 + 6 | 65.006 mA | Analog, comparators, oscillators, logic, reference and IQ, lamps and other loads |
| Protected negative | 38.05 + 0 + 8 | 46.05 mA | Analog, oscillator regulator including bias, return reserve |
| Rack dissipation envelope | 12 × (65.006 + 46.050) | 1332.672 mW | All input power as heat. Excludes shorts, inrush and external faults |

## First rejection test

Extra rising edges can lock to a partial. The slow filter may hunt.

Log comparator edges, ERROR and TRACK. Repeat 110 to 165 Hz in both settings, then add a second harmonic and remove AUDIO at zero and full RANGE. Sweep GLIDE and G-CV across both thresholds.

Proposed pass condition — Reach 220/330 Hz then 330/495 Hz within 1% in 2 s on clean notes. Log overshoot and first failed amplitude ratio. With continuing feedback in silence ERROR heads positive toward +2.5 V. Check free tuning at zero RANGE and reacquisition at full RANGE.

## Allocation

159 proposed fitted parts. All 126 groups have an open assembly route. Additional open fields affect 1206L016WR, 2MS1T1B1M2QES-5, BAT54S,215, BAV199-7-F, BAV99,215, CGA5L2C0G1H104J160AA, HX PZ2.54-1x3P TP-YQ, HYCW-PJ301CM-146B, IDC2.54-01-05PZS, PM254V-11-03-H85, PTL30-10R0-103B2, SSI2164S-TU. See the expanded CSV for their consequences and resolution.

| Package | Active sections | Parked sections | Bypass |
| --- | --- | --- | --- |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| reference.ic | 1 reference | — | reference.ic.VCC |
| pool.front.amp.1 | 1/2/3 hands/reference invert +REF to −REF, plus grounded · 7/6/5 hands/sGLIDE plus wiper, minus E, drive B · 8/9/10 hands/sBLEND plus wiper, minus E, drive B · 14/13/12 hands/kCENTER unity wiper buffer | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/iAUDIO sense follower, local feedback · 7/6/5 hands/iG-CV sense follower, local feedback · 8/9/10 send/oTRACK plus audio, unity feedback before limit · 14/13/12 send/oERROR plus audio, unity feedback before limit | — | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.amp.3 | 1/2/3 send/oMIX plus audio, unity feedback before limit | 7/6/5 unity feedback to minus, plus at ground, output isolated · 8/9/10 unity feedback to minus, plus at ground, output isolated · 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.3.VCC, pool.front.amp.3.VEE |
| Phase | VCO Tune from filtered control · PCII Compare tracking period with AUDIO | PCI Unused XOR output 2 open | Phase5V |
| gain1 | 2/3/4 cell1 from AUDIO, VC FadeL, current to MIXBus · 7/6/5 cell2 from TRACK, VC FadeR, current to MIXBus | 10/11/12 Ground input, control and output · 15/14/13 Ground input, control and output | gain1VCC, gain1VEE |
| handsamp1 | 1/2/3 GLIDE from + GLIDE raw wiper and − GLIDE unity feedback · 7/6/5 BLEND from + BLEND raw wiper and − BLEND unity feedback · 8/9/10 RANGE from + RANGE wiper and − RANGE unity feedback | 14/13/12 Ground plus, feedback minus, output isolated | handsamp1VCC, handsamp1VEE |
| timenand1 | 1/2/3 X3 = NAND(X3Filter, X3Filter) · 4/5/6 notPOR = NAND(POR, POR) · 9/10/8 STOP = NAND(POR, 5V) · 12/13/11 RUN = NAND(STOP, STOP) | — | timenand15V |
| timenand2 | 1/2/3 N5 = NAND(notQ0, notQ1) · 4/5/6 notN5 = NAND(N5, N5) · 9/10/8 N7 = NAND(X3, notQ1) · 12/13/11 notN7 = NAND(N7, N7) | — | timenand25V |
| timenand3 | 1/2/3 N9 = NAND(Q0, notN7) · 4/5/6 notN9 = NAND(N9, N9) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand35V |
| pathamp1 | 1/2/3 Middle from + CentreTap and − Middle unity feedback · 7/6/5 LoopReturn from + Servo and − LoopReturn unity feedback · 8/9/10 ERROR from + GND and − ERROR virtual ground · 14/13/12 TRACK from + GND and − TRACK virtual ground | — | pathamp1VCC, pathamp1VEE |
| pathamp2 | 1/2/3 Balance from + GND and − Balance virtual ground · 7/6/5 Opposite from + GND and − Opposite virtual ground · 8/9/10 FadeLDriver from + Opposite and − FadeL · 14/13/12 FadeRDriver from + Balance and − FadeR | — | pathamp2VCC, pathamp2VEE |
| pathamp3 | 1/2/3 MIX from + GND and − MIXBus | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathamp3VCC, pathamp3VEE |
| pathcmp1 | 1/2/3 Squared open collector, + Sense and − Middle · 7/6/5 Fast1 open collector, + T2 and − GlideSum | — | pathcmp1VCC |
| pathcmp2 | 1/2/3 Fast2 open collector, + T3 and − GlideSum | 7/6/5 plus ground, minus +REF, output isolated | pathcmp2VCC |
| timeff1 | 1/2/3/4/5/6 Q0 samples notN5 on TrackLogic rise. /CLR RUN, /PRE high, complement notQ0 · 13/12/11/10/9/8 Q1 samples notN9 on TrackLogic rise. /CLR RUN, /PRE high, complement notQ1 | — | timeff15V |
| pathmux1 | 3/1/2 PCII through switch high on Fast1 to Joint · 14/16/15 Joint through switch high on Fast2 to Loop · 11/9/10 reset switch through switch high on STOP to Servo | 6/8/7 S, SEL and D grounded | pathmux1VCC, pathmux1VEE |
