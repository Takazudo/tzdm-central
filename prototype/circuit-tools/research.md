# Candidate research · interface and control blocks v1

**Decision under study, 27 December 2026.** Can a buffered pitch path and a clocked control share reusable supply, interface and assembly recipes without hiding the parts needed to make them work? The priority is predictable behavior on a ±12 V rack, then reproducible sourcing and assembly. A physical test or a different operating envelope can change any of these choices.

All examples are proposed electrical subassemblies. **Physical hold. Hardware tests NOT RUN.** Numerical results below are calculations under the stated assumptions. None of the pinned designs establishes the performance of a new combination.

## Evidence and admission

The [register](candidates.json) maps order codes to exact order strings, owner records and individual proposed BOM examples. For each module below, use its full commit under `pins`, the path `hardware/shared/gen/spec.py` and the named function. Each candidate's `bom` path and `example` row designate a reference part at the indicated module revision. A reference designator is only a way to find the source row. It never enters a proposed quantity. The offline check compares pinned module commits against [hub](../../catalog/hub.json) and [usage](../../catalog/usage.json), then manufacturer, code, MPN, package and applicable central owner records.

| Pinned source | Function or section inspected | Decision and limit |
| --- | --- | --- |
| [vcf](https://github.com/Takazudo/tzdm-vcf/blob/15f1b52fbbfab224eea35e2113ea3c004e3ee043/hardware/shared/gen/spec.py) | _power | Keep shroud, dual protection and REF5050 filter. The additional VEE clamp is specific to supply loss on the V2164. Add it with any such cell |
| [sh](https://github.com/Takazudo/tzdm-sh/blob/cd80d5b71c517e49486c0c9917c98f1d19bfe731/hardware/shared/gen/spec.py) | _signal, _supply, _control | Separate ground normal, pull-up, hysteresis, pulse timing and regulator. A button or pulse combiner needs its own parts |
| [b-mult](https://github.com/Takazudo/tzdm-b-mult/blob/855633fca7ed7482081aec8048e0c6250c60bbce/hardware/shared/gen/spec.py) | _buffer, _connectors | Park unused sections with closed feedback. Use the three-contact pair in the 3U BOM. Reconsider output resistor stress |
| [sel-v](https://github.com/Takazudo/tzdm-sel-v/blob/924f8f98da7cef77defb708403d6263d37a05cd1/hardware/shared/gen/spec.py) | exact_output, _channels | Two feedback paths for slow CV, separate simple audio driver for a known load. The proposed quad is PW, unlike the SOIC in sel-v |
| [fold](https://github.com/Takazudo/tzdm-fold/blob/b596fdf611a311e560cc1772e1f7b0b1bd314581/hardware/shared/gen/spec.py) | panel, lamp, _lamps | Track and LED share one slider. Meter the wiper here. Add a summer if the musician needs to see the CV contribution |
| [mix4](https://github.com/Takazudo/tzdm-mix4/blob/a24906b5b331c93e070d04627c90f950235e4f4f/hardware/shared/gen/spec.py) and [mix5](https://github.com/Takazudo/tzdm-mix5/blob/19e567d28450afa6962026db70c79662afecf62f/hardware/shared/gen/spec.py) | _mix and mixer window | Track each rail with its own divider. Both collectors sink the same LED. Separate the current return from the signal reference |
| [ar](https://github.com/Takazudo/tzdm-ar/blob/dd86868c7ba8e03e56fef7b8ef21479731575e82/hardware/shared/gen/spec.py) | _logic | A maintained gate and an edge pulse differ during retrigger and reset. The gate recipe excludes the button and power-on state machine |
| [osc](https://github.com/Takazudo/tzdm-osc/blob/2e0950b3a1c04dd80961a5caf01032ab18595d7f/hardware/shared/gen/spec.py) | _connectors, _panel, _power | Keep sensitive timing nodes together. The oscillator's 16- and 20-contact pairs and 11 mm spacers cannot substitute for the three-contact pair |
| [scopes](https://github.com/Takazudo/tzdm-scopes/blob/304419a3587ee3b50678c59cdf14b3cecc79dafb/hardware/shared/gen/spec.py) | _power, _processor, MCU_PINS | Retain the filtered converter, core, clock and reset. The fixture has only rack power, no displays or USB. Replace debug pads with a counted service connector |

Resolve `owner` as repository and bundle under `.claude/skills/`. Use central at [82f30f2](https://github.com/Takazudo/tzdm-central/tree/82f30f2e27c7657598e5ce6a47eefa01190f5d28) for shared records and the named module pin for module-only records. Follow the record ID to its facts, source locators, pin map and open coverage. The register preserves both package spellings for 0603 versus R0603 or C0603, 1206 versus 3216 metric and the centre-click PTV09A shaft description. MPN and manufacturer agree. The suffix column conservatively repeats the complete ordering string to avoid dropping reel, grade or package codes.

* **Sourced proposal.** Require primary support for the exact performance, operating conditions and terminals, plus separate dated supplier identity. The line must identify manufacturer, full MPN, package, suffix, supplier, order code and a justified route. Include the MPN in the conditions of both supporting sources and the order code in the supplier conditions. A stock observation grants no authority. A sourced role still needs independent physical qualification.
* **Open proposal.** Count every instance. Name each missing field with consequence and resolution, including assembly where unresolved. A mirror is a research lead. An owner record documenting a failed manufacturer lookup is marked UNSOURCED and links back to the record when no vendor URL exists. Preserve incompatible or incomplete evidence. Do not remove a gap to make a total look better.
* **Assembly.** The built-in calls leave service acceptance open for every line. Check the proposed part with JLCPCB first, including front parts. Next investigate Global Sourcing and then consignment. Hand assembly needs the actual impediment and service rationale. Before any route change, review suffix, terminals, rating, temperature, load, wash restrictions and supplier date. Sockets and their installed devices each consume an obligation. The stacked flash in RP2354B consumes no separate package.

## Power, references and common errors

The rack header is XUNPU IDC2.54-01-05PZS, C7501626. A shifted cable defeats simple diode protection. Confirm the shroud and stripe with the exact mating cable. Each rail gets SS14-E3/61T, 1206L016WR and 10 µF X5R. Use ±11.3 V as a signal headroom assumption and 12 V magnitude for component stress. Check startup inrush, one-rail loss, cap bias, ripple and hot PTC resistance separately. The 1206L mirror dated 2017-03-22 reports 160 mA hold at 20 °C and 120 mA at 50 °C in still air. The primary lookup failed with HTTP 403 in the owner receipt. The [manufacturer family guide](https://www.littelfuse.com/~/media/files/littelfuse/technical%20resources/documents/product%20catalogs/littelfuse_polyfuse_pptcs.pdf) does not close exact suffix review. At 50 °C keep each proposed continuous rail below 96 mA (80% screen), then verify inrush and local temperature.

The passive screen reserves 20% of rated voltage, continuous resistor power and both coil current limits. These are design margins at a proposed 25 °C ambient, with component temperatures to be checked at 50 °C. Use Rmin = R × (1 − tolerance/100), P = V²/Rmin. Also check the manufacturer's temperature curve, pulse load and effective capacitance. The printed voltage alone does not bound usable capacitance. For 1.2 Ω reference ESR, 100 Ω supply feed and converter filters, the code uses **steady-state** drops. A step or short needs separate pulse and thermal review.

* Logic uses UA78L05ACDR, SLVS010X, recommended input 7–20 V. At an assumed 20 mA **including** regulator overhead the 100 Ω feed drops about 2 V and dissipates 40 mW. From 11.3 V this leaves 9.3 V. An upper power screen using 12 V × 20 mA gives 240 mW and 27.6 °C rise at 115 °C/W. Verify actual current, dropout and transient behavior. Do not hang a processor or a bank of lamps on that allocation.
* [REF5050AIDGKR](https://www.ti.com/product/REF50/part-details/REF5050AIDGKR), SBOS410O, DGK, C194571, sets +5 V. Pins 2, 4, 5 and 6 are input, return, noise reduction and output. Check 10 µF input, 1 µF NR and 10 µF output with 1.2 Ω series. The output needs 1–50 µF effective and ≤1.5 Ω total ESR. With a +1% resistor, capacitor and path ESR have 0.288 Ω left. Initial 0.1% alone permits 5 mV error, or six cents at 1 V/octave. Recheck drift, warm-up and all simultaneous loads before assigning pitch accuracy.
* Inversion uses independent 51 kΩ, 0.1% resistors and 22 pF feedback. Worst ratio 1.001/0.999 gives about 10.01 mV additional error at 5 V. The ideal feedback corner is 1/(2π × 51 kΩ × 22 pF) ≈ 142 kHz. The resistors are not a matched network. One 10 kΩ slider at −20% tolerance can draw 0.625 mA at 5 V. A 10 kΩ signed knob across ±5 V can draw 1.25 mA. Sum both rail loads with the inverter current, 5 V/51 kΩ ≈ 98 µA, and reference quiescent current up to 1.2 mA. Verify sourcing, sinking and thermal margins before scaling.
* The stack reserves a ground return and counts each plug and socket. C41417360 and C541850 give 3.20 + 8.50 = 11.70 mm nominal against 12 mm posts. Worst stacked excess 0.20 + 0.15 + 0.13 − 0.30 = 0.18 mm can remove clearance. Hold on engagement, insulation, support and mating force. Allow about 43.3 mm to the plugged power socket and approximately 53 mm including bend by the [3U precedent](../../doc/src/content/docs/architecture/dimensions.mdx). Verify actual cable depth. These are estimates for planning only.

## Fixture 1 · a pitch sweep

Play a 0–5 V slow sweep into NOTE and patch CV to 100 kΩ with up to 10 nF cable. An empty NOTE grounds its tip through TN. The front carries the high-impedance path and the rear accepts power. Only protected rails and return cross. The path has no digital reset. On power-up or rail loss, disregard output until both rails settle. A short may saturate the driver. Remove it, then verify recovery before accepting another note.

```mermaid
flowchart LR
  P["Rear · protected ±12 V"] -->|"VCC, VEE, GND"| F["Front · quad supplies"]
  J["NOTE · T / TN ground"] -->|"slow CV"| I["1 MΩ load · 4.7 kΩ · BAV199"]
  I -->|"sense"| B["A · unity buffer"]
  B -->|"low impedance"| D["B · remote sense driver"]
  D -->|"1.5 kΩ"| O["CV · tip"]
  O -->|"100 kΩ DC feedback"| D
  F --> B
  F --> D
```

| Function | Logical obligations | Count |
| --- | --- | ---: |
| Entry | rack.bus and D, F, C for VCC and VEE | 7 |
| Sense | pitch.panel, load, series and clamp | 4 |
| Output | send.panel, limit, sense and fast | 4 |
| Quad | pool.front.amp.1 with one capacitor per rail | 3 |
| Stack | rails.plug and rails.socket | 2 |
| Proposed population | One channel, two unused followers parked at ground | 20 |

The [LCSC listing](https://www.lcsc.com/product-detail/C56407603.html) confirms the HOAUC HYCW-PJ301CM-146B identity. Its PJ-301CM drawing still needs a maker cross-reference. Confirm S, TN and T before trusting a normal. DS30232 Rev. 12-2 lacks numbered BAV199 leads. Check polarity before relying on either clamp. The 5 nA data point is at 75 V reverse, short pulse, 25 °C. At that illustrative current 4.7 kΩ adds 23.5 µV. This is not a leakage guarantee in this circuit.

Texas Instruments OPA4197IPWR, C2057327, SBOS737C pin table, uses supply pins 4 and 11. The two active slots use OUT/−/+ pins 1/2/3 and 7/6/5. Two 100 µV offsets add 0.20 mV under the ±18 V, 25 °C test conditions. For a 100 Ω source, 1 MΩ loading adds 0.50 mV at 5 V. A 1 kΩ source alone loses almost 5 mV. Require the low-impedance source for the proposed 1 mV test. Recheck actual offset, drift, noise, cable and ground return.

At 5 V into 100 kΩ, drive ≈ 5.075 V, leaving 6.225 V to the assumed rail before output swing allowance. The slow feedback time is 100 kΩ × 1 nF = 100 µs versus the cable's 1.5 kΩ × 10 nF = 15 µs. A first-order 0.1% settling estimate is 6.91 × 100 µs ≈ 691 µs. The true closed loop needs a cable sweep. The b-mult 10 kΩ and 1 kΩ combination gives 10 µs for **both** times. For simple audio the load gain is 100/101.5 ≈ 0.985. With 10 nF the pole is only about 10.8 kHz. Limit a wideband proposal to a specified lighter cable or choose another stage.

A 24 V opposed fault gives 24²/1485 = 0.388 W versus 0.4 W screened on RC1206FR-7W1K5L. A 1 kΩ, 1%, 0.5 W part would see 0.582 W. A ground short at 12 V draws at most 8.09 mA through 1485 Ω in this resistor model. Budget four sections × 1.5 mA = 6 mA per rail plus load, roughly 14.1 mA on the sourcing or sinking rail under a single ground fault. A conservative 24 V × 14.1 mA package power bound gives about 31.3 °C rise at 92.6 °C/W. This excludes thermal coupling and overload transients. Highest risk is recovery under capacitive load. Reject if a 0–5 V step from ≤100 Ω fails to settle to ±1 mV in 2 ms into 100 kΩ at 0, 1 or 10 nF, rings continuously, or fails to recover within 2 ms after short removal.

## Fixture 2 · a mode change during reset

Move MODE while resetting the controller. Closed to ground selects slow, open selects fast through 10 kΩ to 3V2. Treat the physical up/down mapping and low-current continuity of Dailywell 2MS1T1B1M2QES-5 as open. A 1 kΩ series resistor separates the contact from the GPIO. The front carries the switch and two resistors. The rear holds the clock, switch-mode supply, processor and service interface. Cross only 3V2, GND and MODE. No direct connection to a 5 V gate output is allowed.

```mermaid
flowchart LR
  P["Rack · protected VCC"] -->|"10 µH filter"| B["TPS562208 · 4.5 V target"]
  B -->|"Schottky"| L["AP7365 · 3.2 V target"]
  L -->|"digital and filtered ADC supply"| M["RP2354B · 1.1 V internal converter"]
  L -->|"3V2 / GND"| S["Front · MODE and pull-up"]
  S -->|"logic via 1 kΩ"| M
  X["12 MHz crystal"] --> M
  H["SWD, BOOT, RUN"] --> M
```

| Function | Count | Allocation |
| --- | ---: | --- |
| Dual rack entry | 7 | Common entry retained. VEE has no active load here |
| Input filter, buck and isolation | 14 | One converter, two coils, four divider resistors, six capacitors and one diode |
| LDO and analog filter | 8 | One regulator, three resistors and four capacitors |
| Processor and local converters | 21 | One package, fourteen 100 nF bypass, four 4.7 µF reservoirs, one coil and one resistor |
| Clock and service | 10 | Crystal, drive R, two load capacitors, RUN pull-up, two series resistors, two switches, one SWD header |
| MODE and link | 5 | Switch, pull-up, series resistor, plug and socket |
| Proposed population | 65 | SWD cable and mechanical items excluded |

Use the [RP2354B variant table](https://www.raspberrypi.com/documentation/microcontrollers/microcontroller-chips.html) and the RP2350 build of 19 November 2026, Figure 3 and the scopes owner sampling facts. RP2354B C39843328 has QFN-80, 2 MB stacked flash and 520 kB SRAM. A tentative control budget reserves 16 KiB RAM for state and a 64-event queue of 16 bytes each within it. Cap the image at 256 KiB for this exercise. At a proposed 48 MHz system clock, a 1 ms scan allows 48,000 cycles. Reserve at most 12,000 for scanning. Require eight consecutive equal observations. A settled change should take 7–8 ms before scheduling overhead. Discard queued changes on reset and hold slow until a stable observation. BOOT takes priority over normal selection. A bouncing contact holds the previous selection. On clock or brownout failure require reset and a fresh stable sample. Verify reset supervision before relying on it.

The fixture needs no analog conversion or DAC. Keep ADC inputs inactive. For extension, 48 MHz / 96 = 500 ksample/s ideal aggregate before switching or settling. Signal range is 0 to ADC_AVDD. At 3.2 V and 12 nominal bits, 3.2/4096 ≈ 0.781 mV per code. The 9-bit characterized minimum effective resolution is inadequate evidence for precision pitch. Add protected scaling, filtering and conversion parts separately for analog signals. Keep unused GPIO isolated with defined pulls after reset. SWD pins 33 and 34 flank ground on the proposed service connector in signal order SWCLK, GND, SWDIO. Qualify the cable and target voltage independently. No USB feed exists here. BOOT holds QSPI_SS low via 1 kΩ during reset for ROM recovery. RUN has a 10 kΩ pull-up and a 1 kΩ switched return. Confirm boot strap timing, RUN-low threshold and a verified image by readback. No image has been written.

TPS562208DDCR SLVSD91D uses 48.7 kΩ above 10 kΩ. Using 0.765 V as the assumed feedback target gives 4.49 V. AP7365-WG-7 DS32260 Rev. 11 uses 0.8 × (1 + 3.01/1) = 3.208 V. At ±2% reference and adverse 0.1% resistors the high estimate is 3.277 V before load regulation. Verify dropout behind the diode, cold start, compensation and effective capacitance. The 12 MHz ABM8-272-T3 needs 10 pF load. Two 15 pF capacitors give 7.5 pF in series, leaving 2.5 pF for strays. Verify startup, 50 Ω maximum ESR and 200 µW maximum drive. The 10 µH and 4.7 µH coil evidence is mirrored. Actual saturation at temperature is open.

**Buck coil current.** [Texas Instruments TPS562208, SLVSD91D, revision D, page 14 (PDF index 13), equations 4–6](https://www.ti.com/lit/ds/symlink/tps562208.pdf#page=14) use 580 kHz for the calculation. Assume forced PWM, triangular ripple about a 0.100 A DC load, a 4.5 V output and a protected input between 11.3 and 12 V. The inductor current can reverse at light load. Using the DC load alone understates heating.

* Peak-to-peak ripple ΔI = Vout × (1 − Vout/Vin) / (L × f).
* Peak current = Iload + ΔI/2.
* RMS current = √(Iload² + ΔI²/12).

| Vin | L | ΔI | Peak | RMS |
| ---: | ---: | ---: | ---: | ---: |
| 11.3 V | 4.70 µH nominal | 0.993 A | 0.597 A | 0.304 A |
| 11.3 V | 3.76 µH at −20% | 1.242 A | 0.721 A | 0.372 A |
| 12.0 V | 3.76 µH at −20% | 1.290 A | 0.745 A | 0.3855 A |

Screen FNR4030S4R7MT, C167874 at **0.39 A RMS** rounded upward, retaining a 1 A peak allowance. The earlier 0.25 A RMS assumption was too low. The mirrored values of 2 A RMS and 2.9 A saturation give 80% screening ceilings of 1.60 A and 2.32 A. Confirm the exact manufacturer limits, effective inductance under bias, actual switching range, hot saturation, soft start and transient load before relying on that margin. This calculation applies only to the buck output coil. It does not rate the 10 µH input filter or the processor's own converter.

A proposed 100 mA total post-converter budget includes the 0.32 mA closed switch and approximately 0.80 mA LDO divider. At assumed 80% buck efficiency, rack draw ≈ 4.5 × 0.1/(11.3 × 0.8) = 49.8 mA plus losses outside that model. Allow 10 mA additional margin. VEE ideal active draw is zero. For 4.2 V LDO input estimate (4.2 − 3.208) × 0.1 = 99 mW before quiescent current. Buck losses ≈ 113 mW give about 10.3 °C rise at 90.8 °C/W. Verify actual LDO thermal impedance, load steps, enable timing and hot PTC behavior. At reset, no 3.2 V signal may be driven from an unpowered domain. The principal risk is a stale or false mode change. Reject any selection before eight stable scans or a change taking over 10 ms after a settled edge, including simultaneous reset and switch changes. Condition this test on successful boot and stable power.

## Additional rejection cases

* **Gate.** A grounded TN, 100 kΩ load and 100 kΩ series path precede BAT54S,215 and LM393BIPWR. The 20 kΩ / 10 kΩ divider gives 1.667 V and a 100 nF filter sees 6.67 kΩ, τ ≈ 667 µs. With 1 MΩ feedback, ideal trip = 1.1 × 1.667 − 0.1 × Vcollector, or 1.83 V rising and 1.33 V falling. The 4.7 kΩ pull-up draws at most 5.25/4653 = 1.13 mA. Recompute with divider tolerances, VOL, leakage, reference startup and source resistance. [LM393B SLCS005AH](https://www.ti.com/lit/ds/symlink/lm393.pdf) gives a common-mode ceiling VCC − 2 V over temperature. A 12 V patch can exceed it. Check overdrive, negative clamp and recovery explicitly before using the edge. Reject extra pulses on slowly ramped or noisy edges. Qualify level translation before GPIO use.
* **Pulse.** CD74HC221M96 SCHS166F uses true Q pins 13 and 5. Pins 4 and 12 invert. A rising B with A low and clear high starts a non-retriggerable pulse. For 37.4 kΩ and 10 nF, a provisional 0.7 RC gives 262 µs. The owner width limits apply at 10 kΩ and 100 nF, so they cannot bound this pulse. Verify minimum separation and startup suppression, including the unused section's timing terminals.
* **Slider.** PTL30-10R0-103B2, PTL Rev. 10/19 page 4 Circuit, B positive and E negative. L is unused. The 2.2 kΩ return gives 1.14 mA at 2.5 V and 2.27 mA at 5 V. BAV99 carries reverse current. Check brightness, meter recovery, wiper noise and amplifier headroom. For discrete positions use dead bands. A signed pot's click is a mechanical cue, never a guaranteed zero.
* **Clip.** The bipolar window needs its own comparator package and bypass on **both** rails. The 100 kΩ pair halves the signal and 10/(12.1+10) of each rail sets the window. Ideal thresholds are ±10.23 V at ±11.3 V. With assumed LED drop 2 V and collector drop 0.2 V, current ≈ (22.6 − 2 − 0.2)/8200 = 2.49 mA. Check visible contrast through the rod, clipping polarity, supply imbalance and ground disturbance. Do not pool this package with the single-supply gate.
* **Stack and assembly.** Never count a SWD header as a stack mate. The user-facing jack set, lamp rods, toggle rings, separate leads and mechanical hardware need their own ledger. Check samples for ground contact, switch direction and shroud keying, then measure cable protrusion, component temperature and loaded behavior. All remain separate from any authorization to build.

## Open source review · 27 December 2026

All 59 order codes have a dated identity record. Eleven lack a qualifying primary claim in the pinned evidence. The following follow-ups are leads for an owner refresh. They do not promote an existing verdict.

| Open identity | What the lookup established | Remaining check |
| --- | --- | --- |
| PM254V-11-03-H85 | [XFCN model page](https://www.xfconn.com/index.php?a=index&aid=1956&c=View&m=home), description and dimensions, names the three-position 8.5 mm body | Retain a revisioned drawing, verify engagement against the hanxia plug at worst tolerance |
| BAV99,215 | [Nexperia ordering table](https://www.nexperia.com/products/diodes/switching-diodes/serie/bav99-series/) includes the exact reel suffix | Reconcile the current device sheet, current limits and lead diagram with the mirrored owner source |
| FNR4030S100MT and FNR4030S4R7MT | Search surfaced both model rows in the [Changjiang NR table](https://www.cjiang.com.cn/En_Pr_de_gci_9.html) | Retain the actual specification and check the saturation definition, permitted rise and DC bias for the switching waveforms |
| HYCW-PJ301CM-146B, IDC2.54-01-05PZS, HX PZ2.54-1x3P TP-YQ and SMTSO30120CTJ-B | [Jack](https://www.lcsc.com/product-detail/C56407603.html), [header](https://www.lcsc.com/product-detail/C7501626.html), [plug](https://www.lcsc.com/product-detail/C41417360.html) and [spacer](https://jlcpcb.com/partdetail/Sinhoo-SMTSO30120CTJB/C5138292) listings establish supplier leads | Obtain exact manufacturer drawings, compare contact order, mating depth, load and trim hardware |
| 1206L016WR, TS-1187A-B-A-B and 2MS1T1B1M2QES-5 | Exact primary electrical evidence remains unresolved after family and part-number searches | Obtain the PTC temperature chart, button contact diagram and toggle throw direction. Check actual service current and contact behavior |

For every role, follow the supplier link and locator in the register before considering a new source. Never use the count on a catalog page as assembly evidence. Retain source updates through the [circuit workflow](../../circuit/WORKFLOW.md) with the appropriate owner.
