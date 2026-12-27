# Contour circuits under review

These are quantity-one proposals for a ±12 V, 3U instrument at 25 °C, with a separate 50 °C current screen. Physical development remains on hold. Hardware, hot soak, panel fit, stability, commissioning and manufacturing tests are **NOT RUN**. Use either panel with the same parts. No CPU, converter, firmware, service bus, calibration trim or programming header is required. Initial observations use the patch tips. Internal nodes in the experiments require high-impedance probes in a future engineering evaluation. No dedicated test connector is assumed.

The [comparison](README.md) leads to the patch, diagram, controls, calculations and rejection test for each option. In each CSV the block and instance identify an obligation, the line identifies its group, and channels give package assignments in the terminal order printed on the package row. Read the repeated group quantity only once. The JSON also preserves separate needs, edges, sources and non-fitted items. All equations below are calculations or test proposals.

## Reuse decisions and limits

The comparison used [usage v1](../../catalog/usage.json), its exact module commits, the [owner inventory](../../.claude/skills/component-spec-audit/references/inventory.json), owner facts, pin maps and [integration rules](../../.claude/skills/circuit-spec-integration/references/rules.json). No cross-component rule in that list approves these combinations. Preserve the separation between design use, owner inventory and new candidates. Recipe evidence and dated supplier locators travel with each expanded line. The following conditions govern the new uses.

| Required function | Evidence and selection | What could reverse the choice |
| --- | --- | --- |
| Keep the contour independent of cable loading | [B-MULT, lines 78–95](https://github.com/Takazudo/tzdm-b-mult/blob/855633fca7ed7482081aec8048e0c6250c60bbce/hardware/shared/gen/spec.py#L78-L95) uses a 1 MΩ input, 4.7 kΩ series, 1 kΩ output and 10 kΩ remote sense with 1 nF. Use the [longer feedback time](../../doc/src/content/docs/architecture/design-practice.mdx) and [recipe](../circuit-tools/research.md) with 1.5 kΩ and 100 kΩ here. | Cable step response, opposed outputs or an amplifier that stays saturated after a short |
| Gate and endpoint behavior | [AR logic and ramp](https://github.com/Takazudo/tzdm-ar/blob/dd86868c7ba8e03e56fef7b8ef21479731575e82/hardware/shared/gen/spec.py#L222-L344) uses a 20/10 kΩ threshold, positive feedback and an OTA with gain-two output and third-scale feedback. Keep the input network. Replace its exponential converter and 8 V target with a linear current source and half-scale feedback for 5 V. | The new low bias current can change offset, speed and arrival detection. A shared clock needs its own edge qualification. |
| Store, bias, clamp | [SH, pin assignments and sample path](https://github.com/Takazudo/tzdm-sh/blob/cd80d5b71c517e49486c0c9917c98f1d19bfe731/hardware/shared/gen/spec.py#L135-L190) gives the four active-high switches and pair pin order. Here each PNP has its own emitter servo. [Nexperia BCM857BS](https://assets.nexperia.com/documents/data-sheet/BCM857BS.pdf), 12 August 2026, tables 1–3 and [suffix table](https://www.nexperia.com/chemical-content/BCM857BS.html) identify the pair. | The −2 mA match condition cannot establish low-current collector transfer. Check independent emitters, capacitance, surface leakage and source compliance. |
| Protected rails and reference | [VCF](https://github.com/Takazudo/tzdm-vcf/blob/15f1b52fbbfab224eea35e2113ea3c004e3ee043/hardware/shared/gen/spec.py) specifies the shrouded bus, SS14, PTC and REF5050. [Littelfuse 1206L sheet, p2](https://www.littelfuse.com/assetdocs/resettable-ptcs-1206l-datasheet?assetguid=2b6a1515-d4ee-4c83-8bd4-152b4901b8f5#page=2) gives 120 mA hold at 50 °C for 1206L016. [Guide p28](https://www.littelfuse.com/~/media/files/littelfuse/technical%20resources/documents/product%20catalogs/littelfuse_polyfuse_pptcs.pdf#page=28) maps 1206L016WR. | Retain exact source revision with the owner before changing the inherited evidence gap. Check still air, hot resistance, inrush and key orientation. |
| Preserve the available current margin | [TI OPA191 family](https://www.ti.com/lit/ds/symlink/opa191.pdf), SBOS701D, PW pin table, quiescent current and order addendum, [C5214822](https://www.lcsc.com/product-detail/Precision-Op-Amps_TI-OPA4191IPWR_C5214822.html). Use OPA4191IPWR for slow loops, including subtraction. Keep OPA4197IPWR for the output, reference, standard front loops and VCA servo. | A fast quad throughout adds 5 mA per replaced quiet quad. Verify the quiet part's loop margin at 2.5 MHz typical GBW and 5 V/µs typical slew. |
| Low leakage and signed modulation | [TDK CGA5L2C0G1H104J160AA](https://product.tdk.com/en/search/capacitor/ceramic/mlcc/info?part_no=CGA5L2C0G1H104J160AA) and [C2167479](https://www.lcsc.com/product-detail/C2167479.html) specify 100 nF C0G ±5%, 50 V, 1206. Keep the separate T0Y0N catalog suffix out. [AD633 Rev K](https://www.analog.com/media/en/technical-documentation/data-sheets/AD633.pdf), tables 1 and 5, figure 3, ordering guide, and [DigiKey 505-AD633ARZ-ND](https://www.digikey.com/en/products/detail/analog-devices-inc/AD633ARZ/617826) identify the multiplier used on BEND and the rest CVs. | Ten selected units in parallel give 1 µF ±5% at nominal conditions, with ten leakage paths. A 5 GΩ minimum per part becomes 500 MΩ under the same conditions. Verify at temperature. Check AD633 at ±11.3 V because the 2% full-scale total error figure at rated conditions cannot guarantee the click residual here. |

### Sourcing holds for reuse

Supplier lookups on 27 December 2026 include [C908280](https://jlcpcb.com/partdetail/Dailywell-2MS1T1B1M2QES5/C908280), [C7501626](https://www.lcsc.com/product-detail/C7501626.html) and the [HOAUC listing](https://www.lcsc.com/product-detail/C56407603.html). The SPDT entry cannot establish which contact closes under each lever position. Meter 2–1 and 2–3 and test dry switching. Verify exact maker drawings for the jack, header and both mates before relying on normal polarity, plug keying and insertion depth. The [BAT54S sheet](https://assets.nexperia.com/documents/data-sheet/BAT54S.pdf), 1 July 2022 §5, shows anode 1, cathode 2 and junction 3. Confirm the ordered reel suffix. Resolve BAV199 lead numbering against the package drawing and BAV99,215 against [Nexperia ordering](https://www.nexperia.com/products/diodes/switching-diodes/serie/bav99-series/) and the current data sheet. No family match closes a recorded exact-source gap.

Request JLCPCB standard assembly first, including the front, then investigate Global Sourcing and consignment. Every route is unresolved. No hand fitting or sockets are assumed. For SSI2164S-TU the [SOP supplier SKU](https://www.thonk.co.uk/shop/ssi2164/) does not prove tube packing. Require the exact TU label before consignment. Nothing is ordered. No alternates, DNP, LED rods or separate slider caps are required in these proposals. The track's lamp and lever are integral. Nut sets, washers, toggle spacers, knobs, panel, loose posts, fasteners and cable remain separate in each report.

## Interfaces and stress

* Ground the normal and sleeve of each input. CV tip load 1 MΩ and series 4.7 kΩ to a protected follower. A 100 Ω source loses about 0.5 mV at 5 V. A hypothetical 5 nA clamp leakage adds 23.5 µV. Operate within ±5 V. Larger patches can saturate internal time controls before rail clamping. Do not drive a powered-down module.
* Gate high and low are nominally 5 and 0 V. For the 100 kΩ sense and 1 MΩ feedback arms the trip is 1.1 × CREF − 0.1 × collector. At 1.667 V and 0.2/5 V this gives 1.81/1.33 V. Nominal gate source under 1 kΩ. Check thresholds and slow ramps with ±1% divider and 4.75…5.25 V logic variation. Internal ±5 V comparisons use two 51 kΩ paths per input for (signal + 5)/2. Normal comparison nodes here stay near 2.4…5.1 V, inside the LM393B common-mode window at 11.3 V. Two independent 0.1% divider errors at 5 V plus 2.5 mV comparator error and 25 nA × 25.5 kΩ per pin suggest a 20 mV input-referred decision allowance. Check actual extremes, transitions and the absence of chatter.
* PTL30 lamp current is wiper/2.2 kΩ. A second buffer reads the wiper, keeping the indicator outside the timing path. A bipolar control clicks at nominal zero. Measure the electrical error at the detent. Plain knobs have no click. Toggle pull-up 10 kΩ and 100 kΩ/100 nF conditioning give about 10–11 ms before Schmitt shaping. Change modes between notes. Verify contact bounce and actual throw direction.
* The 100 µs tip feedback time exceeds the 1.5 µs cable constant at 1 nF. A first-order 0.1% estimate is 0.69 ms. Test both ends of 0…1 nF into ≥100 kΩ. Reject sustained ringing or >2 ms recovery. A 12 V ground fault through 1485 Ω draws 8.08 mA. Opposed 12 V sources give 388 mW versus 500 mW nominal. A driver package at 24 V × (6 + 8.09) mA dissipates up to 338 mW in this model, about 31 °C rise at 92.6 °C/W. A fault can exceed the continuous rail margin, especially P051-B. Do not count on sustained multiple shorts.
* At ±11.3 V protected, allow 1 mA per OPA4191 quad, 6 per OPA4197, 1 per comparator package on positive, 0.05 per switch, 8 per Class AB VCA, 6 per multiplier and 5 per OTA package. These are screening allocations. LM13700 lists 2.6 mA typical for both sections with 500 µA bias, without an equivalent maximum. See each report for lamps, tracks, signal drive and sink margins. The logic reserve of 3 mA covers divider, switching and timing loads beyond separately counted pulls. With 20 mA through 101 Ω the input remains 9.28 V, above the UA78L05 minimum 7 V. Even 12 V × 20 mA gives 27.6 °C at 115 °C/W. Verify hot operation, the 10 mA reference limit, 1…50 µF effective reservoir and ≤1.5 Ω ESR including the 1.2 Ω arm. The ±5 V inverter's 0.1% independent 51 kΩ arms allow 10.01 mV ratio error. Recheck PTC temperatures at 80% of hot hold and allow space for nearly 2.3 W at symmetric 96 mA rail draw.
* All transfers between the two board roles are driven. Keep timing stores and their followers together, with guard potential following the buffered voltage, and check leakage including connectors and probe loading. Each three-contact link has two counted ends. At 3.2 + 8.5 mm the nominal pair leaves 0.3 mm against 12 mm posts. Tolerance can reverse that margin by 0.18 mm. Verify engagement and cable bend independently. No placement or depth fit is established.

## Timing primitives

A 100 kΩ / 1 µF Schmitt reset waits roughly 110 ms at a two-thirds threshold. The discharge diode aids power-down. Fully discharge between trials. No brownout supervision is claimed. A missing rail, fast restart, external signal while unpowered or slow asymmetric ramp can invalidate state and switch protection. Check STOP and all rails before enabling downstream gain. Require 20 ms external reset where fitted, with event inputs low on release. CLEAR on the accent requires 5 ms.

The Schmitt oscillator uses 37.4 kΩ and 10 nF and one isolating inverter. At trip fractions a and b, period = RC × ln(b(1−a)/(a(1−b))). The 1…5 kHz acceptance band gives 200…1000 µs per decision. Two D stages sample asynchronous statuses. Budget under 2 µs for registered combinational propagation and setup, and verify minimum hold and clock skew separately. At twenty clock pins × assumed 10 pF plus 50 pF stray, 5 V × 250 pF / 4 mA ≈ 313 ns. Check edge limits at the actual load before accepting one tree. A simultaneous event within the sample aperture may slip one tick. The ideal tests cannot detect metastability. The non-retriggerable HC221 uses 0.7RC as a nominal model only. Its published 10 kΩ, 100 nF timing spread cannot be transferred unchanged to 37.4 kΩ or ten parallel capacitors. Check all shot widths, clear recovery and power-on pulses.

For each slew, a feedback amplifier sets the PNP emitter to U = (10 × time + modulation)/12. R = 100 kΩ from +REF sets emitter current (5 − U)/R. The collector biases LM13700. Its positive and negative inputs see half the buffered target and half the output, keeping nominal differential within 2.5 V against the 5 V absolute limit. With 1 µF to ground, large-error slope ≈ I/C. At zero modulation the range is about 50…8.33 V/s. A nominal ±2.5 V modulation contribution gives 52.08…6.25 V/s at the extremes. Within the last 0.1 V the OTA rounds the endpoint. Test offsets and dynamic loop stability. The [LM13700 sheet](https://www.ti.com/lit/ds/symlink/lm13700.pdf) characterizes gain at ±15 V and 500 µA. Its typical 9.6 mS and 4 mV offset limit at that point cannot guarantee these low currents. At half feedback an illustrative 4 mV input offset becomes 8 mV at the output. At maximum 52.08 µA and 0.95 µF a 3 ms state delay represents 164 mV of possible movement, hence the need for target feedback through the interval.

Each target selection includes 1.5 kΩ isolation per leg and 1 MΩ park. At an assumed 350 Ω on-resistance, gain ≈ 0.99815. Overlap between two 5 V-separated commands is limited to about 1.69 mA through the two minimum resistors. Verify transition injection, skew and break intervals. A switch losing bias can expose the store. For a 100 nF hold, 1 pC / 95 nF ≈ 11 µV. At 2 nA total the error grows 21 mV/s. Measure contamination, bias and temperature. A 1 kΩ track feed and 350 Ω switch into 105 nF take about 0.98 ms to settle to 0.1%. Test startup and worst leakage separately.

## P051

Use SHAPE to position the handoff on the rise, with threshold 37.4/(10+37.4) × SHAPE or 0…3.95 V. Compare E to this level. A new key can interrupt a tail, so a still-high E can qualify at once. DEPTH interpolates between −MOVE and MOVE on the front. The 51 kΩ half divider gives a ±2.5 V maximum timing term. This avoids a second active product and preserves a zero at mid travel. Test the click with both input polarities.

| State | Next event | Actual path |
| --- | --- | --- |
| Key up | New synchronized key | E heads for 5 V at RISE. The steering stores track again. |
| Waiting | First threshold decision, also an accepted TAKE for A | START sticks through the held key. X rises at HAND. A remembers an early edge, ignores subsequent edges and forgets it when the key lifts. |
| Gap on B | Elapsed exceeds GAP/2 | Y starts its own HAND slew. The 1 s timer sees an ideal 0…693 ms threshold interval. Off-state pedestal and clocking set the shortest delay. |
| Key release anywhere | Next held key | Disconnect the split stores, drive E to ground at TAIL, clear X and Y. A tap before onset leaves almost all the tail on HIT. |

[SSI2164 linear example, p9](https://www.soundsemiconductor.com/downloads/ssi2164datasheet.pdf#page=9) motivates a paired-cell current null. The −5 V sense input and positive command use equal 51 kΩ arms. A 1 nF integrating error amplifier raises the control voltage when the sense magnitude is too large. The return diode isolates negative drive and 4.7 kΩ limits the positive path. The two opposite diodes limit excursion at the null. Confirm control-port release to zero and loop recovery. A gain of 0.5 corresponds to roughly 0.199 V at 33 mV/dB. Each live input has its own 499 Ω and 560 pF series damper. The 51 kΩ/22 pF current receiver inverts, followed by sign restoration. Peak 98 µA is well below the 1 mA typical input example. Verify residual DC and paired gain error at the actual rails before allowing a downstream gain control to open.

With x and y normalized to 5 V, HIT = E(1−x), BOW = Ey, BOTH = HIT+BOW. Core and A reuse the very same product for subtraction and BOW. B needs four cells in all. If y lags x, the sum dips by E(x−y). Measure BOTH against both individual tips even in the gap, including a 50 ms tap. Check the deepest gap at the slowest HAND for overlap. The tightest rail screen is B. A single hard short could take it beyond the continuous margin.

## P052

| State | Condition | Physical action |
| --- | --- | --- |
| Idle | No shot | Dump current to ground. With leak fraction l the bleed is ENV/1 MΩ plus (ENV + l ENV)/1 MΩ. |
| Add | Fresh TRIG below CAP | Gate the source for about 2.618 ms. The non-retriggerable timer prevents a long pulse from counting twice. |
| Subtract on A | Fresh SUB above 49.5 mV | Gate the opposite-polarity OTA. Simultaneous overlapping portions are suppressed. |
| Catch | ENV above CAP | Disable the positive packet, connect CAP through 1.5 kΩ and switch. B keeps computing HIGH. |
| Clear | CLEAR asserted | Abort shots, inhibit catch, dump the 200 nF bucket and suppress gate output. |

STEP sets the emitter command to 5 − STEP. Thus nominal saturated packet = STEP × 2.618 ms/(100 kΩ × 200 nF). At 2.5 V the theoretical 327 mV falls slightly during the pulse itself. Treat 0.7RC as a target. At an illustrative ±15% timing error and ±5% capacitor spread alone the increment spans 0.265…0.396 V. The no-pulse time constant is 0.2/(2+l) s. At zero LEAK a six-tap train at 10 Hz retains 36.8% between attacks versus 0.67% at 2 Hz.

KNEE interpolates between full CAP−ENV and 4.7/104.7 times that difference. After halving, the OTA slows near equality. Using tanh(Vdiff/52 mV) as a room-temperature model, a 100 mV error gives roughly 75% at minimum KNEE and 4.3% at maximum. Leak therefore prevents an exact approach at soft settings. LIMIT asks for ENV > 20 CAP/21 and ENV above the floor. At very low CAP, LIMIT can stay dark. On B a 51 kΩ subtractor and positive selector deliver max(0, ENV−MARK). Test near zero and crossing overshoot. An abrupt CAP reduction is limited by the catch RC, about 0.39 ms at the assumed high switch resistance. Check injection when the current dump and path change state.

## P053

| Event | Core and A | B |
| --- | --- | --- |
| Key rises | ZERO for nominal 14 ms | COPY for about 2.62 ms, then ZERO for 14 ms |
| Key held after zero | AGE charges through 1 MΩ | The prior value has already been isolated |
| Key falls | Retain AGE and read current command | LAST takes the isolated old store. NOW uses AGE. |
| Reset | Drain both timing stores | Drain old as well, so the first LAST release uses BASE alone |

For t after clearing, AGE ≈ 5(1−exp(−t/1 s)). During release use Utime = min(LIMIT, (BASE + e × selected)/2), where e is EXTRA travel. NORM selects AGE, INV selects 5−AGE. LIMIT caps the whole command. At BASE 2 V, e=1 and LIMIT 3 V the high plateau starts at AGE 4 V, about 1.61 s after clearing. The nominal full-travel slope duration changes from 120 ms for zero age to 200 ms at that ceiling. At 50 ms including the 14 ms blank the extra term is only 88 mV in Utime. Test the same crest by using the attack-only 20 kΩ feed in parallel with 100 kΩ. At RISE zero the estimated 300 µA charges 1 µF through 5 V in 16.7 ms before rounding. Bound 5/99.9 kΩ + 5/19.8 kΩ < 303 µA, below 2 mA absolute bias. Check added reference current, turn-off injection and attack settling.

At 1.865 kΩ × 1.05 µF the nominal 14 ms dump leaves about 4 mV from 5 V. At 11 ms the residue is already about 18 mV. In B the 100 nF store should settle well before COPY ends. Check the falling edge of COPY against the opening of its switch and the start of ZERO. Probe both cells across the longest intended gate. Ten seconds at a total 2 nA on 95 nF could lose 211 mV. The old duration is a short-term phrasing memory. Long pauses and hot leakage require characterization.

## P054

| MN | Key held | Transition |
| --- | --- | --- |
| 00 | RISE to buffered +REF | Crest above 4.892 V enters 01 |
| 01 | FALL to REST × (1−DIP fraction) | Below target +108 mV, register LOW and latch arrival. In WAIT remain until a fresh LIFT or AUTO |
| 11 | RETURN toward REST | Above REST−108 mV enter 10 |
| 10 | Follow REST | In LOOP only, return to 01 when the DIP contribution exceeds 108 mV |
| Any | Released | Clear the ring and LOW, target ground at TAIL |

DIP divides buffered REST before subtraction, so its lamp displays the amount removed. Zero depth or zero REST cannot demand a negative excursion just to leave the fall state. Wait two sampled phase histories before using a detector in fall or recovery. A repeated breath uses 10 → 01, a two-bit transition. Check decode hazards and switch overlap even when the final states are correct. The selected target remains connected during WAIT. Moving REST or DIP moves the held target. A delayed LIFT is considered on its synchronized sample. At exact coincidence with LOW entry it may be ignored. Test key release in every phase.

With AMT at +5 V and BEND at +5 V the AD633 contributes 2.5 V to the numerator of the timing command. At half travel the estimated emitter current changes from 29.17 to 27.08 µA. A 0.2 V multiplier error would shift this by another 0.167 µA. At the comparator window, test resistor tolerance and direction with REST near ground as well as near 5 V.

## P055

| MN | WAVE and FLAT | Next event |
| --- | --- | --- |
| 00 | Up slew, low | Above 4.892 V |
| 01 | Fixed positive reference, high | High RC crosses its threshold or eligible NEXT |
| 11 | Down slew, low | Below 108 mV |
| 10 | Fixed ground, high | Low RC crosses its threshold or eligible NEXT |

The internal follower continues converging under the fixed visible endpoint. The output selector isolates the visible rest from residual OTA drift. A very early NEXT may expose the last ≈108 mV of settling at the handoff. Check that jump. The other timer stays discharged. A samples FLAT with the same two delays as NEXT and also requires the rest still to be active. Holding NEXT through a slope cannot skip the following rest. An input at the aperture may fall on either sample.

With q the chosen TOP or FLOOR voltage, the seven equal conductance arms give threshold (3q + 5−SPEED + 5 + AMT × CV/10)/7 V. One PACE product feeds both thresholds except on B, where each CV has a dedicated product. Ideal delay = −1 s × ln(1 − threshold/5). Before errors it spans 74 ms to 1.54 s. At zero SPEED, AMT full, +5 V CV and TOP raised from 0 to 4.741 V, the predicted increase is approximately 1 s. At fixed UP and DOWN only the top rest and total period should grow. A 0.2 V product error adds 29 mV to the threshold, about 27 ms at the slow extreme. Verify timer ceiling, the contact map on B, the reset pedestal and both plateau widths with opposite CV extremes.
