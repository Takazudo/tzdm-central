# P076-Core · Heel & Toe

Hold GATE for half a second with LIFT on. Listen for a dry heel followed by a higher, softer answer at release.

**Physical hold · hardware NOT RUN**

[Signal calculations and evidence](engineering.md#p076) · [Grouped parts](P076-Core-bom.md) · [Individual parts and terminals](P076-Core.csv)

## Operating states

Fall samples elapsed time once. With LIFT off at entry there is no answer.

| Condition | Response |
| --- | --- |
| Timing | Use 20 ms…1.5 s gates, at least 20 ms apart after release. Initial 7 ms brake, 1.54 ms capture and nominal 262 µs excitation pulses. |
| Reset | GATE rise clears secondary and request, brakes the mode and clears the age ramp. LIFT is sampled on the rise. A reply disarms further requests. |
| Startup | Bring up both rails with gates low. Mute externally for one second and confirm idle levels and stable references before playing. |
| Simultaneous | Keep the second edge at least 20 ms from either rise. Rise inhibits a request during the brake. Exact coincident edges are outside setup time, discard that pair. Fall samples elapsed time once. With LIFT off at entry there is no answer. |
| Clipping | Beyond the ramp limit pitch stops increasing. Excess ACC or mix can clip. Keep THUMP and ACC within 5 V each. |
| Inactive | LIFT off leaves the release detector disarmed for sound. Noise runs behind closed switches. Both modes decay through their losses. |
| Failure | Residual charge from a long hold could flatten the next short interval. |
| Recovery | Remove the offending patch and lower levels. After a short or supply loss let both reservoirs discharge, check rails, restart and repeat the experiment. |
| Impedance | Wipers, jack clamps and lamp loops stay on front. Timing charge, resonant feedback and virtual grounds stay on engine. Only driven tracks, buffered returns, logic and contact sense cross. |
| Depth with cable | 10 mm shoulder + 3.2 mm boards + 12 mm gap + 18.1 mm plug allowance + 10…15 mm bend gives 53.3…58.3 mm. Check actual key, post and cable. |

## Signal flow

```mermaid
flowchart LR
  rack["rack · engine · power"]
  hands["hands · front · mixed"]
  time["time · engine · mixed"]
  path["path · engine · mixed"]
  send["send · front · analog"]
  rack -->|"supply · VCC, VEE, GND, 5V, CREF"| hands
  hands -->|"supply · VCC VEE GND"| send
  hands -->|"reference · +REF, -REF, GND"| path
  rack -->|"supply · VCC VEE GND 5V CREF"| path
  rack -->|"supply · VCC VEE GND 5V CREF"| time
  time -->|"5 V controls · heel, reply, STOP, secondary mode"| path
  path -->|"5 V comparator · full"| time
  hands -->|"buffered track · THUMP, CLICK, GND, FALL, BASE, SPAN"| path
  path -->|"driven track · stored, GND"| hands
  hands -->|"contact · LIFT sense, GND"| time
  hands -->|"5 V gate · GATE, GND"| time
  hands -->|"buffered input · ACC, GND"| path
  path -->|"audio · DRUM, GND"| send
  time -->|"pulse · UP, GND"| send
```

| Block | Purpose | Topology | Instances |
| --- | --- | --- | --- |
| rack | Protect both rails and establish local references | Keyed feed, separate fuses and diodes, reservoirs and filtered supplies | 19 |
| hands | Read the playing surface | Hysteretic gate receiver, protected followers, lamp feedback and wiper buffers | 55 |
| time | Arm one reply per rise | Schmitt qualification, fixed logic and timed windows | 36 |
| path | Turn elapsed gate time into a second pitch | Saturated OTA current, stopped memory, quadrature integrators, noise gate | 130 |
| send | Drive each cable independently | Unity feedback before each series limit | 6 |

| Link | Mates | Contacts |
| --- | --- | --- |
| mate0 | mate0.plug ↔ mate0.socket | VCC · VEE · GND |
| mate3 | mate3.plug ↔ mate3.socket | 5V · CREF · GND |
| mate7 | mate7.plug ↔ mate7.socket | +REF · -REF · GND |
| mate14 | mate14.plug ↔ mate14.socket | THUMP · CLICK · GND |
| mate17 | mate17.plug ↔ mate17.socket | FALL · BASE · GND |
| mate20 | mate20.plug ↔ mate20.socket | SPAN · GND · NC |
| mate22 | mate22.plug ↔ mate22.socket | stored · GND · NC |
| mate24 | mate24.plug ↔ mate24.socket | LIFT sense · GND · NC |
| mate26 | mate26.plug ↔ mate26.socket | GATE · GND · NC |
| mate28 | mate28.plug ↔ mate28.socket | ACC · GND · NC |
| mate30 | mate30.plug ↔ mate30.socket | DRUM · GND · NC |
| mate32 | mate32.plug ↔ mate32.socket | UP · GND · NC |

## Front roles

Switch order runs from open to grounded. Continuous knobs have no detent. Both fronts use this exact set.

| Key | Print | Priority | Function | Range | Normal | Load | States or lamp | Instance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sTHUMP | THUMP | live | Raise the initial energy in the low mode | 0…5 V continuous | As set, upward increases | High impedance wiper follower | Red tracks manual setting from dark to 2.3 mA, independent of patch offsets | sTHUMP.panel |
| sCLICK | CLICK | live | Open the short noise attack | 0…5 V continuous | As set, upward increases | High impedance wiper follower | Red tracks manual setting from dark to 2.3 mA, independent of patch offsets | sCLICK.panel |
| sFALL | FALL | live | Slow the decay of both strikes | 0…5 V continuous | As set, upward increases | High impedance wiper follower | Red tracks manual setting from dark to 2.3 mA, independent of patch offsets | sFALL.panel |
| kBASE | BASE | secondary | Raise the starting note | GND → +REF continuous | As set, clockwise increases, no detent | High impedance wiper follower | — | partkBASE |
| kSPAN | SPAN | live | Raise the pitch interval per second of hold | GND → stored continuous | As set, clockwise increases, no detent | High impedance wiper follower | — | partkSPAN |
| tLIFT | LIFT | setup | OFF suppresses secondary strikes. ON accepts one after arming | Maintained, two positions | As set, open then grounded | 10 kΩ pull to 5 V | OFF → ON | parttLIFT |
| iGATE | GATE | patch | Rise strikes and restarts elapsed time. Falling edge requests the second strike | 0/5 V, low ≤0.8 V, high ≥2.2 V | 0 V | 100 kΩ shunt plus 100 kΩ receiver arm | — | iGATE.panel |
| iACC | ACC | patch | Add a positive attack offset to THUMP | 0…5 V | 0 V | 1 MΩ nominal | — | iACC.panel |
| oDRUM | DRUM | patch | Sum the struck mode and noise | ±5 V peak design ceiling | Decay to silence, TN isolated | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — | oDRUM.panel |
| oUP | UP | patch | Mark a qualified second hit | 0/5 V nominal | Low between events | 1.5 kΩ source to ≥100 kΩ, ≤1 nF | — | oUP.panel |

## Calculated examples

| Quantity | Expression | Result | Conditions |
| --- | --- | --- | --- |
| Stored age | min(5,.00225 + 5 × (0.5 − .007)) | 2.46725 V | Nominal 5 µA and 1 µF at the sample edge. Allow 1.54 ms acquisition |
| Reply frequency | 159.155 × 10^(−(.47 − .047 × (2.5 + .982 × 2.46725))/ .66) | 69.225287 Hz | BASE halfway, SPAN full, 350 Ω on resistance estimate |
| Decay time | 100 / (1 + 10 × 10^(−0.83333/.66)) | 64.673527 ms | FALL full, DAMP full when fitted. 1 MΩ leakage parallel to variable conductance |
| Age reset residue | 2.25 + (5000 − 2.25) exp(−7/.45) | 2.250877 mV | Three separate 1 kΩ + 350 Ω dump paths. Includes the 5 µA bias during reset |
| Worst previous-note contribution | 5250 exp(−6/((1.001+.5) × 1.1/3)) | 0.096729 mV | Conditional bounds of 6 ms minimum, 1.1 µF maximum, 500 Ω per switch. Verify over temperature |
| Discharge branch peak | 5.25/.999 | 5.255255 mA | Zero switch resistance bound per branch. Local capacitor impulse, separate from continuous rack estimate |
| Dual supply packages | 6 × 3 + 7 + 8 × 2 + .1 × 4 + 5 × 1 | 46.4 mA | Per rail, wideband quads, low-current quads, VCA, switches and OTA respectively |
| Reference load | .625 × 3 + .063 × 2 + 1.2 | 3.201 mA | Include 20% track tolerance and reserve for bias and inverter |
| Red lamps | 3 × 2.31 | 6.93 mA | 5.01 V over 2.178 kΩ per fully raised lamp |
| Logic feed | 16.080 + 9 | 25.08 mA | 5 V loads plus regulator allowance, see engineering notes |
| Regulator minimum input | 11.3 − 25.080 × .0505 | 10.03346 V | Parallel 100 Ω arms at +1% |
| Regulator junction screen | 50 + 115 × .012 × 25.080 | 84.6104 °C | Assume full 12 V input dissipated locally. Verify assembly thermal impedance |
| Positive rail | 46.4 + 1.6 + 3.201 + 1.2 + 6.93 + 25.08 + 0.00000 + 6 | 90.411 mA | Packages, comparators, reference load and IQ, lamps, logic, processor and signal drive. Excludes inrush and faults |
| Negative rail | 46.4 + 8 | 54.4 mA | Dual packages and sink reserve |
| Hot margin | 96 − 90.41100 | 5.589 mA | Against provisional hot hold screen. Stop if measured current consumes this reserve |

## Rejection test

Residual charge from a long hold could flatten the next short interval.

Alternate 20, 100, 500 and 1000 ms gates, then 1.5 s. Set SPAN full and CLICK low. Repeat with LIFT off.

Proposed pass condition. One UP per enabled release, none disabled. Require increasing reply frequency through 500 ms, under 5% difference between 1.2 and 1.5 s and a smaller reply peak.

## Allocation

246 individual parts, 209 groups. All assembly routes await confirmation.

| Package | Active channels | Parked channels | Bypass |
| --- | --- | --- | --- |
| reference.ic | 1 reference | — | reference.ic.VCC |
| logic.ic | 1 logic | — | logic.ic.input, logic.ic.output |
| pool.front.amp.1 | 1/2/3 hands/reference invert +REF to −REF, plus grounded · 7/6/5 hands/sTHUMP plus wiper, minus E, drive B · 8/9/10 hands/sCLICK plus wiper, minus E, drive B · 14/13/12 hands/sFALL plus wiper, minus E, drive B | — | pool.front.amp.1.VCC, pool.front.amp.1.VEE |
| pool.front.amp.2 | 1/2/3 hands/iACC sense follower, local feedback · 7/6/5 send/oDRUM plus audio, unity feedback before limit · 8/9/10 send/oUP plus audio, unity feedback before limit | 14/13/12 unity feedback to minus, plus at ground, output isolated | pool.front.amp.2.VCC, pool.front.amp.2.VEE |
| pool.front.cmp.1 | 1/2/3 hands/iGATE plus conditioned tip, minus CREF, collector 5 V logic | 7/6/5 plus ground, minus CREF, collector open | pool.front.cmp.1.VCC |
| handsbuffer1 | 1/2/3 THUMP from + THUMP wiper and − THUMP unity feedback · 7/6/5 CLICK from + CLICK wiper and − CLICK unity feedback · 8/9/10 FALL from + FALL wiper and − FALL unity feedback · 14/13/12 BASE from + BASE wiper and − BASE unity feedback | — | handsbuffer1VCC, handsbuffer1VEE |
| handsbuffer2 | 1/2/3 SPAN from + SPAN wiper and − SPAN unity feedback | 7/6/5 Ground plus, feedback minus, output isolated · 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | handsbuffer2VCC, handsbuffer2VEE |
| pathbuffer1 | 1/2/3 age from + age node and − age unity feedback · 7/6/5 stored from + stored node and − stored unity feedback · 8/9/10 excursion from + excursion node and − excursion unity feedback · 14/13/12 tune from + GND and − tune virtual ground | — | pathbuffer1VCC, pathbuffer1VEE |
| pathbuffer2 | 1/2/3 fallCV from + fallCV tap and − fallCV unity feedback · 7/6/5 main from + main node and − main unity feedback · 8/9/10 accent from + accent node and − accent unity feedback · 14/13/12 soft from + soft node and − soft unity feedback | — | pathbuffer2VCC, pathbuffer2VEE |
| pathbuffer3 | 1/2/3 force from + GND and − force virtual ground · 7/6/5 body from + body tap and − body unity feedback · 8/9/10 raw from + raw tap and − raw unity feedback · 14/13/12 white from + white tap and − white unity feedback | — | pathbuffer3VCC, pathbuffer3VEE |
| pathbuffer4 | 1/2/3 tickNoise from + tickNoise tap and − tickNoise unity feedback · 7/6/5 clickCV from + clickCV positive tap and − clickCV negative tap · 8/9/10 edged from + GND and − edged sum · 14/13/12 knock from + knock node and − knock unity feedback | — | pathbuffer4VCC, pathbuffer4VEE |
| pathbuffer5 | 1/2/3 tap from + tap node and − tap unity feedback · 7/6/5 DRUM from + GND and − DRUM virtual ground | 8/9/10 Ground plus, feedback minus, output isolated · 14/13/12 Ground plus, feedback minus, output isolated | pathbuffer5VCC, pathbuffer5VEE |
| timenand1 | 1/2/3 STOP = NAND(POR, 5V) · 4/5/6 RUN = NAND(STOP, STOP) · 9/10/8 LIFTOn = NAND(LIFTRC, LIFTRC) · 12/13/11 N5 = NAND(RUN, notheel) | — | timenand15V |
| timenand2 | 1/2/3 notN5 = NAND(N5, N5) · 4/5/6 N7 = NAND(RUN, notreply) · 9/10/8 notN7 = NAND(N7, N7) · 12/13/11 notGATE = NAND(GATE, GATE) | — | timenand25V |
| timenand3 | 1/2/3 N10 = NAND(armed, enabled) · 4/5/6 notN10 = NAND(N10, N10) · 9/10/8 N12 = NAND(RUN, notheel) · 12/13/11 N13 = NAND(upRaw, secondary) | — | timenand35V |
| timenand4 | 1/2/3 UP = NAND(N13, N13) · 4/5/6 N15 = NAND(down, notsecondary) · 9/10/8 notN15 = NAND(N15, N15) · 12/13/11 N17 = NAND(notheel, notreply) | — | timenand45V |
| timenand5 | 1/2/3 notN17 = NAND(N17, N17) · 4/5/6 N19 = NAND(RUN, notN17) | 9/10/8 Both inputs grounded, Y open · 12/13/11 Both inputs grounded, Y open | timenand55V |
| timetime1 | 13/1/2/3/14/15 heel on GATE rise at B, A low, /CLR RUN, inverse notheel, Q open · 5/9/10/11/6/7 reply on request rising at B, A low, /CLR notN5, complement notreply | — | timetime15V |
| timetime2 | 13/1/2/3/14/15 down on notheel rise at B, A low, /CLR RUN, inverse notdown, /Q open · 5/9/10/11/6/7 upRaw on notreply rise at B, A low, /CLR RUN, inverse notupRaw, /Q open | — | timetime25V |
| timeff1 | 1/2/3/4/5/6 armed samples 5V on GATE rise. /CLR notN7, /PRE high, complement notarmed, /Q open · 13/12/11/10/9/8 enabled samples LIFTOn on GATE rise. /CLR RUN, /PRE high, complement notenabled, /Q open | — | timeff15V |
| timeff2 | 1/2/3/4/5/6 request samples notN10 on notGATE rise. /CLR notN5, /PRE high, complement notrequest, /Q open · 13/12/11/10/9/8 secondary samples 5V on reply rise. /CLR notN5, /PRE high, complement notsecondary | — | timeff25V |
| timeff3 | 1/2/3/4/5/6 stopped samples 5V on full rise. /CLR notN5, /PRE high, complement notstopped | 13/12/11/10/9/8 D and clock grounded, preset and clear high, outputs open | timeff35V |
| pathota1 | 1/2/3/4/5/7/8 age bias from age bias chain, diode open, + CREF, − GND, I to age source, buffer in GND out open | 16/15/14/13/12/10/9 Inputs at ground, bias, diode, buffers and output open | pathota1VCC, pathota1VEE |
| pathmux1 | 3/1/2 age source through switch high on notstopped to age node · 14/16/15 age source through switch high on stopped to GND · 11/9/10 age node through switch high on N12 to age clear A · 6/8/7 age node through switch high on N12 to age clear B | — | pathmux1VCC, pathmux1VEE |
| pathmux2 | 3/1/2 age node through switch high on N12 to age clear C · 14/16/15 stored charge through switch high on reply to stored node · 11/9/10 stored node through switch high on STOP to stored sink · 6/8/7 excursion switch feed through switch high on secondary to excursion node | — | pathmux2VCC, pathmux2VEE |
| pathmux3 | 3/1/2 main switch feed through switch high on notN15 to main node · 14/16/15 accent switch feed through switch high on notN15 to accent node · 11/9/10 soft switch feed through switch high on UP to soft node · 6/8/7 XbrakeTap through switch high on N19 to Xsum | — | pathmux3VCC, pathmux3VEE |
| pathmux4 | 3/1/2 YbrakeTap through switch high on N19 to Ysum · 14/16/15 knock switch feed through switch high on notN15 to knock node · 11/9/10 tap switch feed through switch high on UP to tap node | 6/8/7 S, SEL and D grounded | pathmux4VCC, pathmux4VEE |
| pathcmp1 | 1/2/3 full open collector, + age and − +REF | 7/6/5 plus ground, minus +REF, output isolated | pathcmp1VCC |
| pathquad1 | 2/3/4 Xrotate current input, VC tune, current into Xsum · 7/6/5 Xloss current input, VC fallCV, current into Xsum · 10/11/12 Yrotate current input, VC tune, current into Ysum · 15/14/13 Yloss current input, VC fallCV, current into Ysum | — | pathquad1VCC, pathquad1VEE |
| pathquad2 | 2/3/4 edge current input, VC clickCV, current into edgedsum | 7/6/5 All three pins grounded · 10/11/12 All three pins grounded · 15/14/13 All three pins grounded | pathquad2VCC, pathquad2VEE |
| pathnoise1 | source White pulse stream to anti-alias filter, pink isolated | — | pathnoise15V |
| pathamp1 | 1/2/3 minusY from + GND and − minusY virtual ground · 7/6/5 X from + GND and − Xsum · 8/9/10 Y from + GND and − Ysum | 14/13/12 Ground plus, feedback minus, output isolated | pathamp1VCC, pathamp1VEE |

## Open fields beyond assembly

| Candidate | Field | Consequence | Next test |
| --- | --- | --- | --- |
| 1206L016WR | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 1206L016WR |
| 2MS1T1B1M2QES-5 | contacts | State may be reversed | Measure each throw at logic current |
| 2MS1T1B1M2QES-5 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for 2MS1T1B1M2QES-5 |
| BAT54S,215 | suffix | Packing variant only in listing | Check 12NC against manufacturer |
| BAV199-7-F | pinout | Wrong clamp direction | Confirm numbered leads and diode polarity |
| BAV99,215 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for BAV99,215 |
| CGA5L2C0G1H104J160AA | warm insulation | Unqualified one-second hold | Verify ≥5 GΩ at operating voltage and hot soak, including surface leakage |
| DS1001-01-08BT1NSF6X-JKB | manufacturer evidence | Package or stress approval outstanding | Confirm DS1001-01-08BT1NSF6X-JKB drawing, ratings and limits at design temperature against manufacturer sheet |
| HX PZ2.54-1x3P TP-YQ | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HX PZ2.54-1x3P TP-YQ |
| HYCW-PJ301CM-146B | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for HYCW-PJ301CM-146B |
| HYCW-PJ301CM-146B | model | Drawing lacks listing cross-reference | Match PJ-301CM contacts to sample |
| IDC2.54-01-05PZS | key | Shifted or reversed cable | Confirm pin 1 and shroud with keyed cable |
| IDC2.54-01-05PZS | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for IDC2.54-01-05PZS |
| NOISE2 | programmed device identity | Product SKU is explicit but the shop brand differs from the generator author | Confirm programmed DIP-8 label, version and current with Electric Druid before insertion |
| OPA4191IPWR | loop stability | 2.5 MHz typical bandwidth changes loop phase | Measure settling and peaking at maximum pole frequency and cable capacitance |
| PM254V-11-03-H85 | manufacturer evidence | Mirror or family limits cannot qualify this role | Obtain exact manufacturer drawing and limits for PM254V-11-03-H85 |
| PTL30-10R0-103B2 | lamp | Low-current brightness unspecified | Check B positive and E negative at 1 mA |
