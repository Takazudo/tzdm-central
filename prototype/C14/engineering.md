# Choosing a register, contour or modulation budget

**Candidate study · 27 December 2026 · physical hold.** Each [version](README.md) is a quantity-one proposal with two interchangeable front studies. The question for selection is whether a hand movement gives the intended signal at a loaded jack. First require the correct transfer and startup state, then repeatability, headroom and a supportable package. Every instrument experiment is **NOT RUN**. Equations below are nominal calculations unless a tolerance or limit is stated.

## Common electrical conditions

The two boards have separate responsibilities. The front carries contacts, local wiper followers, lamps and cable feedback. The engine carries the shrouded input, references, decision nodes and memory. In each signal diagram the named path expands left to right in the line above the arrows. The channel table identifies the input, feedback and destination of each active stage. The CSV gives the passives, terminal functions, limits and source records by logical instance. Use the connector schedules for every crossing, including current returns. No high impedance memory passes through a connector. Keep the rheostat, capacitor and follower together on the front.

* Supply ±12 V. Assume ±11.3 V after rectifiers and PTCs for signal headroom. Use 12 V for steady component stress. Each rail has a 10 µF reservoir. Check inrush, one missing rail and recovery separately. The [supply screen](../circuit-tools/research.md) uses 80% of a secondary 120 mA hot hold estimate at 50 °C, or 96 mA per rail. Require local temperature and voltage-drop tests before trusting that bound.
* Budget unloaded mA per rail by physical package. Allow 6 for OPA4197IPWR, 1 for OPA4191IPWR, 0.05 for TMUX6112PWR, 8 for SSI2164S-TU in Class AB, 6 for AD633ARZ and 1 on positive only per LM393BIPWR. Logic includes 7 mA regulator overhead, 2 mA switching allowance plus collector and switch currents. These are design allocations, with unverified dynamic load. At the 20 mA feed ceiling the 100 Ω resistor drops 2 V, leaving 9.3 V. The 240 mW upper estimate times 115 °C/W gives 27.6 °C rise. Measure with every lamp high. Reject if a rail exceeds the screen, the reference exceeds 10 mA or a package reaches its thermal limit.
* REF5050AIDGKR feeds the positive bus and an equal 51 kΩ inverter with 22 pF feedback. Independent 0.1% arms give 1.001/0.999 = 1.002002, up to 10.01 mV additional error at 5 V. No implicit matched network or trim. Check effective reference capacitance and ESR, including the 1.2 Ω series element. Independent ±20% track tolerance gives worst 5 V / 8 kΩ = 0.625 mA per fader and 10 V / 8 kΩ = 1.25 mA per signed knob. The lamp servo holds E at the positive wiper voltage, B is the drive and L stays isolated. BAV99 returns reverse current. At 5.01 V over 2178 Ω allow 2.31 mA. Check brightness, polarity and headroom to the diode forward voltage. At a 180° fader reversal exchange track ends to retain upward increase.
* Ground every empty tip through TN. CV inputs have 1 MΩ load, 4.7 kΩ limiting, rail steering and a local follower. A 1 kΩ source loses 0.10%, nearly 4.8 cents at 4 V. Use ≤100 Ω sources for precision tests and repeat at 1 kΩ. Gate inputs have 100 kΩ shunt and series, Schottky steering and 1 MΩ feedback. Ideal threshold is 1.1 × 5/3 − 0.1 × collector, approximately 1.83 V rising and 1.33 V falling. Test 0.8 V low and 2.2 V high. Outside 0…5 V verify clamp current and comparator common mode separately.
* Nonprocessor switches ground the contact at the second caption. A 10 kΩ pull-up and 100 kΩ into 100 nF feed Schmitt inputs. Allow 50 ms. Check bounce and actual throw. Multiplexer complementary drives can overlap briefly. Each dual-source selector has 10 kΩ per arm to limit 5 V contention to 0.25 mA. Do not expect glitchless switching. Single switched current branches instead terminate at a virtual ground.
* Each output has remote 100 kΩ sense, fast local 1 nF and a series 1.5 kΩ, 0.5 W limit. The transition frequency is roughly 1.59 kHz. At 12 V a ground fault draws ≤8.09 mA and dissipates ≤97 mW in the resistor. Opposing 12 V rails give 388 mW at 1485 Ω. For a sourcing quad, 24 V × (6 + 8.09) mA × 92.6 °C/W gives 31.3 °C unloaded-neighbour rise estimate. Test step and short release into 100 kΩ at 0, 1 and 10 nF. Require no sustained oscillation and recovery within 2 ms for a static driver input. Multiple shorts, thermal coupling and recovery of storage stages remain open.
* Budget 10 mm to the front board and 12 mm posts. A 3.20 + 8.50 mm pair has 0.30 mm nominal margin. Tolerances can consume it by 0.18 mm. The [depth precedent](../../doc/src/content/docs/architecture/dimensions.mdx) motivates a 53–58 mm allowance with bent ribbon. Engagement, cable, area, panel reach and cooling remain unverified. For finishing count knobs, nuts, washers, switch spacers, stack hardware, panel and leads separately. All proposed ICs are directly mounted. Zero sockets, separate light rods, DNP positions or alternates. Only P069 needs a programming lead. P070 accepts a temporary high-impedance probe at the service header.

## P066

Play 0…3 V at one volt per octave. Five 51 kΩ segments generate 1 V steps. Use buffered taps 1, 2 and 3 and an inverter for −1. Effective floor is FLOOR/5 + FINE/101. Thus relative pitch x spans −1.04951…3.04951 V. Thresholds −1, 0, 1, 2 and 3 are sufficient. Each lifted comparator sees an equal 51 kΩ input and +5 V arm on each side. A 1 MΩ plus 10 kΩ branch applies ±GUARD/11 against a matching grounded arm. At full GUARD the half band is 5 × 51/(11 × 1010) = 22.95 mV, about 27.5 cents. At zero GUARD expect susceptibility to noise. Check the full comparator input span against VCC − 2 V.

| Relative pitch, outside the band | Core and B SHIFT | A with WIDE at 2 |
| --- | --- | --- |
| below −1 | +2 | +2 |
| −1 to 0 | +1 | +2 |
| 0 to 1 | 0 | 0 |
| 1 to 2 | −1 | 0 |
| 2 to 3 | −2 | −2 |
| above 3 | −3 | −2 |

The 100 kΩ inverting sum starts with two −1 V legs. Each gated +1 V subtracts a volt. A recodes the five enables to q1, q1, q3, q3 and low in wide mode. Add SHIFT to PITCH with two inversions. The final intended maximum is about 3.073 V including guard. At 200 Ω assumed switch resistance a unit falls short by 1.996 mV. The ladder alone can produce 5 × 1.001/(1.001 + 4 × 0.999) = 1.00160 V before reference error. Even three such errors plus independent summer ratios threaten pitch accuracy. The experiment screens behavior, without guaranteeing cents. Reject the chain for precision pitch if the logged loaded residual is excessive. Revisit ratio tracking with the owner before changing parts.

B compares each bit against its delayed Schmitt copy. The 100 kΩ × 1 nF differences OR together at the positive-edge trigger. A 37.4 kΩ and 100 nF timing pair gives roughly 2.62 ms by the 0.7RC model. Ignore transitions during the active pulse. Test a direct three-octave leap as well as single crossings. A second trigger after the one-shot from an unsettled input is a real failure case.

## P067

Treat LEAD or its selected fifth as the anchor. With d = MATE − anchor, the two-diode inverting rectifier yields r = −max(d, 0). The next inverter computes −d − 2r = |d|. Both independent threshold legs use 10 kΩ over 100 kΩ. Their nominal 0.1 gain has a worst ratio of 10.1/99.9 = 0.10110. Threshold errors can approach 11 mV at full escape before comparator offset. Both sides are level shifted for the single-supply comparator.

| Request | New HELD | Selected source |
| --- | --- | --- |
| STOP or escape asserted | low | MATE |
| RUN and inside capture without escape | high | anchor |
| neither | unchanged | previous |
| B with PAUSE high | decision still live | store after glide isolated |

Cross-coupled Schmitt NANDs implement the release-dominant latch. Zero EXTRA eliminates intended separation. Do not infer a deterministic boundary inside offset uncertainty. A uses seven 1 kΩ legs from ground to tap and two more plus 51 kΩ to +REF. Buffer the nominal 583.33 mV fraction and select it or ground before the anchor sum. Worst +0.1% lower and −0.1% upper ratio gives 5 × 7.007/(7.007 + 52.947) ≈ 584.36 mV. Check reference and subtractor errors too. The 4.5833 V upper target leaves 6.72 V to nominal VCC.

SLIDE, SMOOTH and RELAX use a buffered wiper at the junction of travel resistance R and a 1.5 kΩ isolated capacitor C. Transfer (1 + s × 1500C)/(1 + s × (R + 1500)C) gives a direct bypass at zero and a small fast step at other settings. At 100 kΩ the step fraction is 1.48%. A +20% track and +10% effective 1 µF give a 133.65 ms pole. Check capacitor bias and monotonicity.

B uses a normally tracking TMUX switch, 1 kΩ and 100 nF C0G with a separate STOP discharge branch. Guard the high impedance point at follower potential. A 5 GΩ insulation assumption alone draws 1 nA at 5 V. The 1 nA calculation in the record is an optimistic total. Even 2 nA costs 2.11 mV in 100 ms at 95 nF. Check hot leakage, contamination, switch charge and feedthrough. A 50 pC injected step adds 0.53 mV. The same reservation applies to P068-B.

## P068

Use Rj = −max(CV − j, 0) for j = 0…3 with the same diode orientation as P067. Buffer each rectified output. Let a, b and c be the three successive differences R(j+1) − Rj. Each rises from 0 to 1 V over its own interval. The resulting basis is (1 − a, a − b, b − c, c). Each fader attenuates its basis before summation. Five equal input legs on the negative sum restore 5 V full scale and the signed knob contributes SHIFT/10. Even with SHIFT high, 5.5 V leaves 5.8 V to VCC. An independent 0.1% pair at 3 V can contribute 6.01 mV per unity ratio. Cancellation, repeated gain and rectifier crossover make the flat sweep decisive. Check the 0.455 mA peak tent lamps in ordinary light. On A, LOW and BACK both receive the same driven tent and both lamps show their own available contribution.

| Motion | Second height | Output and gate |
| --- | --- | --- |
| forward | LOW | SLOPE tests CURVE against its own recent value |
| A reverse above detection speed | BACK | allow branch change at a nonzero tent |
| A stationary | retain direction | approach first from below |
| B held | keep computing | store steady, SLOPE decays |

A uses a 100 ms lag and 51 kΩ/1 MΩ Schmitt feedback about half reference. The approximately ±127.5 mV lag threshold needs an asymptotic 1.275 V/s. On a 10 V/s reversal from a settled positive slope, solve 1 − 2 exp(−t/0.1) = 0.1275 for about 83 ms until changeover. Do not claim immediate reversal. SLOPE separately compares CURVE minus a 10 ms delay with 5/101 V. This indicates temporal rise, including a positive release from HOLD. It can miss a slowly rising segment. Reject false retriggers on stationary portions.

## P069

Use an external precision path for pitch and leave the on-chip converter for manual settings and monitoring. Proposed target T = origin + n × step. Origin = ROOT/5 + TRIM/120 in volts, step = 1/12 or 1/6 V. STICK = 0.002 × wiper volts. Choose the nearest integer n with ties upward on first acquisition. Hold an existing target within step/2 + STICK. Reinitialize on a committed grid or origin change, applying that rule on A only at SNAP. Reject jitter-driven origin changes by a two-code dead band on manual averages. With p the normalized pull selected by correction sign, ERROR = p(T − NOTE) and TUNED = NOTE + ERROR.

| Phase | Required action | Inhibit |
| --- | --- | --- |
| Power, reset or BOOT | GP6 ARM pulled down, both DAC paths isolated and tips biased to zero through followers | Ignore SNAP and discard old target |
| Setup | Select internal 2.5 V, divide by 1, gain 1, synchronized updates. Exercise midscale and two separated test codes at both raw monitors | No permission until verified |
| Running | Sample NOTE then accept a qualified edge. Stage both channels and commit together | On A wait for low then rising. Require 1 ms minimum high and low |
| Fault | Drop ARM on monitor disagreement, missed frame or watchdog reset | Recheck supplies, calibration and both outputs before returning |

* [ADS8866IDGSR](https://www.ti.com/lit/ds/symlink/ads8866.pdf), SBAS614C pin table and §7.6, VSSOP-10 DGS. AVDD and DVDD each have 1 µF at nominal 3.208 V. Five 51 kΩ segments and a follower derive 4 V from REF5050. Two 22 µF parts behind 10 Ω must retain at least 10 µF effective. Check startup charging, reference kickback and DC drop under actual load. For 100 µA the 1 mV drop changes scale by 250 ppm. The eight equal averaging arms place even ±12 V at 0.375…3.375 V nominal. The precision follower drives 100 Ω and 1 nF. Ideal 12RC ≈ 1.2 µs. Test driver stability, startup before REF4, transient input limits and settling under charge redistribution.
* [DAC80502DRXT](https://www.ti.com/lit/ds/symlink/dac80502.pdf), SBAS793A pin table and GAIN register, WSON-10 DRX. Power from 3V2, bypass locally and give VREFIO 1 µF. Reset selects midcode but GAIN resets to 0003h, both gains two. Configure before opening the switches. SPI has no status return here. Compare both raw monitor codes, including after a brownout. A stale or failed monitor can defeat this check. Mapping D to 4D − 5 V uses one feedback, two ground and one +REF leg of 51 kΩ. ±4.2 V needs 0.2…2.3 V at the DAC. The 1 kΩ and 10 nF pole settles to 0.01% in about 92 µs. With assumed 200 Ω on resistance the 1 MΩ mute bleed can lose 0.84 mV at 4.2 V. Calibrate input and both outputs at known loaded points and verify intermediate codes over temperature. Without calibration even 0.1% mismatch can overwhelm ideal rounding.
* [RP2354B](https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf), QFN-80, 2 MB stacked flash, 520 kB SRAM. Reserve 128 KiB image and 16 KiB RAM including calibration, a double sample buffer and a single edge flag. Crystal 12 MHz, 15 pF legs give 7.5 pF plus assumed 2.5 pF stray. Target 48 MHz processing and ADC clocks. Check initial oscillator startup and PLL lock. Use the counted RUN, BOOT and 3.2 V compatible SWD lead with board power present. Park unused GPIO as inputs with defined pulls. Confirm debug behavior and pad errata.
* GP0…2 drive CONVST, receive DOUT and drive SCLK respectively. DIN high selects three-wire mode. Wait 9 µs for 8.8 µs maximum conversion. A proposed synchronous peripheral at 24 MHz yields 41.67 ns period, half duty and about 7.4 ns from worst 13.4 ns data delay to the next rising edge before host setup and routing. Verify capture timing explicitly. GP3…5 are DAC SYNC, data and clock at 4 MHz with falling-edge data capture. Three 24-bit frames take 18 µs. At 10 kHz this leaves 42.33 µs after the listed allowances. Reserve 960 CPU cycles for the 20 µs computation. No backlog permitted.
* GP7 reads active-low GRID. A adds GP8 with 20 kΩ over 30 kΩ on the 4.7 kΩ pulled collector. Nominal high = 5 × 30/54.7 = 2.74 V. Verify VIH and sequencing. GPIO40…44 map ADC0…4 to ROOT, TRIM, STICK, PULL or UP, then DOWN when fitted. Ordinary tracks divide by two, TRIM uses (wiper + 5)/4. Disable digital pulls during sampling. ADC5 and ADC6 monitor raw DA and DB. At 500 kS/s nominal, even two conversions per used channel fit within 28 µs. Reserve that in the frame slack. With 10 kΩ effective and 10 nF allow 1 ms acquisition after a full manual step. Check crosstalk with the SAR.
* The [processor supply calculation](../circuit-tools/research.md) uses TPS562208DDCR, Schottky isolation and AP7365-WG-7. Limit the local budget to 30 mA CPU and core converter, 5 mA external conversion, 5 mA I/O and 5 mA auxiliary and divider loads. At 4.2 V LDO input the 45 mA allowance implies about 45 mW plus quiescent losses. Assumed 80% buck efficiency gives 51 mW loss or about 4.6 °C at 90.8 °C/W. Reject on excess ripple, dropout, boot failure, missing clock or current above allocation. No program or programming operation is part of this proposal.

## P070

Three independent positive rectifiers drive the weight tracks. Each positive wiper feeds a 51 kΩ input with 499 Ω and 560 pF series damping to ground. Each current receiver uses 51 kΩ and 22 pF. The negative intermediate is inverted again for the positive output. Ground the unused cell terminals, leave MODE open and retain a Schottky from ground to VEE for rail loss.

| Condition | Ideal demand allocation | Physical check |
| --- | --- | --- |
| Sum S below ceiling L | unity, FREE = L − S | verify saturation recovery |
| S above L | multiply all by L/S | compare ratios throughout the sweep |
| A priority | A gets min(A,L), others share max(0,L − OA) | test both sides of equality |
| B modulation | L tracks clipped LIMIT + CAP × DEPTH/5 | check both stops and centre |

The servo integrates (sum of outputs − L)/(51 kΩ × 100 nF). A positive drive passes through a diode and 4.7 kΩ. The 100 kΩ return permits unity, with a separate diode clamp to a buffered 2.5 V target. The service comparator reports instantaneous excess. Its status is observational. A separate 0.51× summer keeps even a 15 V demand inside 7.65 V, followed by rectification and inverse scaling for FREE. Check actual clamp voltage stays within 3.3 V. For gain 0.6 the nominal control is −0.033 × 20 log10(0.6) = 146 mV. Three parallel 10 kΩ ports plus the return require about 47 µA and add about 0.21 V across the isolation resistor. Use the actual loop, since control impedance changes effective gain.

A adds a second servo sensing A alone. Switch A between buffered common and dedicated control. B and C always see the common loop sensing all three outputs. Test wound-up states at the changeover. B uses the four-quadrant multiplier result CAP × DEPTH/10 twice, then differences of rectified excess for a clipped 0…5 V command. At +5 V on all controls the intermediate is 10 V, only 1.3 V from assumed VCC. At zero budget the controller can saturate and leakage matters. A typical 150 nA output offset through 51 kΩ is already 7.65 mV. DC matching, stability, recovery time and the multiplier swing at reduced rails are the first rejection tests.
