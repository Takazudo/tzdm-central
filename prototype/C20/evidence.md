# Interfaces and tests · candidate decisions

**27 December 2026 · design study, physical hold.** Can the five instruments preserve a quiet pickup, calibrated send, audible null, trustworthy witness and single latency result on a common ±12 V supply? Require stable signal polarity, controlled overload and independent cable normals first. Prefer standard assembly and reuse the supported operating envelope where possible. The [calculations](engineering.md) and individual rejection tests define the next decision. Every proposed group has a process gap. Neither a supplier listing nor a catalogue precedent qualifies a build.

## Additional identities

Manufacturer documents below were inspected on 27 December 2026. Index means zero-based PDF page, followed by printed label. Suffixes, order codes and locators also travel with the proposed CSV rows. Distinguish the manufacturer's numerical conditions from the proposed rack conditions.

| Application and choice | Evidence and comparison | Remaining decision |
| --- | --- | --- |
| P096 pickup, Texas Instruments OPA1652AIDR, SOIC-8 D, [LCSC C30025](https://www.lcsc.com/product-detail/C30025.html) | [SBOS477B](https://www.ti.com/lit/ds/symlink/opa1652.pdf), indices 2 / 3, 6 / 7 and 28 / Addendum-Page 1. OUT, −, + at 1/2/3 and 7/6/5. Pin 8 positive, 4 negative. ±2.25…18 V operation. At zero common mode, 100 pA bias ceiling at 25 °C. | Compare directly to the existing OPA4197IPWR at equal source capacitance. Low voltage noise alone cannot overcome leakage. Reject added identity if recovery or integrated noise disappoints. |
| P098 bridge, Analog Devices LT5400ACMS8E-1#PBF, 8-MSOP-EP, [DigiKey 505-LT5400ACMS8E-1#PBF-ND](https://www.digikey.com/en/products/detail/analog-devices-inc/LT5400ACMS8E-1-PBF/2752784) | [5400fc](https://www.analog.com/media/en/technical-documentation/data-sheets/5400fc.pdf), indices 1 / 2 and 3 / 4, ordering and note 6. Four isolated 10 kΩ elements, ±7.5% absolute, ±0.01% relative. Use the specified ratio pairs and quiet exposed pad. | Four independent 0.1% resistors could dominate the null. Measure the complete subtraction floor over frequency before relying on the array's 0.005% common-mode term. Confirm tube supply and assembly process. |
| P098 receiver, Texas Instruments OPA2197IDR, SOIC-8 D, [JLCPCB C139363](https://jlcpcb.com/partdetail/C139363), listing read 23 December 2026. The [identity fact](../../.claude/skills/component-ti-opa2197idr/facts.json) for the C139363 part detail confirms the manufacturer, model and SOIC-8 package only. | [SBOS737C](https://www.ti.com/lit/ds/symlink/opa197.pdf), indices 2 / 3 and 33 / Addendum-Page 1, dual package. Same terminal order as the FET dual above. Owner facts for bias, offset and thermal resistance apply at their specified conditions. | Compare the dual against pooling in the front quad. Retain the dual on the engine to keep bridge inputs local. |
| P097 and P099, Sound Semiconductor SSI2164S-TU, SOP-16, [Electrokit 41019303](https://www.electrokit.com/en/ssi2164-sop-16-quad-voltage-controlled-amplifier) | [Rev 3.4](https://www.soundsemiconductor.com/downloads/ssi2164datasheet.pdf), indices 1–4 / 2–5. Class AB, MODE open, pins 16/9 supply, 8 ground. Current follows input sign, hence the output restoration. The gain constant is typical after warm-up with ±15 V test rails. | This is direct attenuation, not the shared linear servo. Check drift and bleed on the protected rails. Prefer Global Sourcing or consignment if standard assembly cannot take the tube. No V2164D substitution. |
| SSI input stability, YAGEO RC0603FR-07499RL and CC0603JRNPO9BN561 | [499 Ω record](../../.claude/skills/component-yageo-rc-l-resistors/sources.json) V.14, index 4 / 5 and [560 pF record](../../.claude/skills/component-yageo-cc0603-capacitors/sources.json) index 0 / first unnumbered page. JLCPCB C137714 and C107054, 23 December. SSI permits this series branch above 20 kΩ input resistance. | Verify phase margin with both cells summed. Do not use this pair as precedent below that resistance. |
| P100, Raspberry Pi RP2354B QFN-80 C39843328 and TI SN74HC132PWR TSSOP-14 C132995 | [RP2350 build f6dffdf503a8](https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf), index 16 / Figure 3, indices 1343–1344 / pp 1343–1344. Typical example currents, including the ADC workload, do not establish a maximum for this controller. [SCLS034H](https://www.ti.com/lit/ds/symlink/sn74hc132.pdf), function table, supply range and index 17 / package addendum. | Use 3.2 V for the Schmitt stage and both sides of logic pulls. Verify reset, HOLD and CLEAR behavior over brownouts. Reject if continuous load or capture latency exceeds allocation. |

### Timing and charge-loop evidence

* P096-B uses [TI SN74HC74PWR SCLS094F](https://www.ti.com/lit/ds/symlink/sn74hc74.pdf), §10, index 14 / 15. The single positive supply gets 0.1 µF. The 5 V pin and ground are distinct from the protected analog supply pair.
* P098-B memory and all three P099 tone integrators use [TDK CGA5L2C0G1H104J160AA](https://product.tdk.com/en/search/capacitor/ceramic/mlcc/info?part_no=CGA5L2C0G1H104J160AA), electrical characteristics, 100 nF ±5%, C0G, 50 V, [LCSC C2167479](https://www.lcsc.com/product-detail/C2167479.html), 1206. Retain the pilot's dated identity. The 5 GΩ insulation figure would parallel the 1 MΩ bleed with a 0.02% change at the stated limit. Confirm effective insulation under bias and at temperature. Incoming value and package checks are essential, particularly against the detector’s separate 10 nF parts.
* P098-B charge amplifier uses [TI OPA4197IPWR SBOS737C](https://www.ti.com/lit/ds/symlink/opa197.pdf), index 7 / 8, frequency response. The 10 MHz typical unity bandwidth and 20 V/µs typical step slew are characterized under data-sheet conditions including ±18 V and unity gain for slew. The model's 10 V/µs limit, 6…12 MHz test range, effective parasitic allowance and ±1 mV input errors are trial assumptions. Validate on protected rails before assigning accuracy.
* The [BAV199-7-F owner facts](../../.claude/skills/component-diodes-bav199-7-f/facts.json) at index 1 / 2 give 0.9 V maximum at 1 mA pulsed, 5 nA at 75 V reverse and 25 °C, and 3 µs recovery under 10 mA switching conditions. These are stress references for the model. Sub-milliamp forward drops, standby BAV99 behavior, surface leakage and actual transient recovery here remain open. Sweep 0.2…0.9 V by assumption and test both diodes before trusting the floor.

### Source fingerprints

SHA-256 of the manufacturer bytes inspected for the additional claims. These are evidence references, with no redistribution of the documents.

| Document | SHA-256 |
| --- | --- |
| SCLS094F | `2969fe023cfb9a9bc56f7e23e0a0a2de0be14ba8ef301c5cb0ce7dd61d36db89` |
| SBOS477B | `625d22f836a95a741b9df8e03bd05cd6cf1605f00c75ed7ab4df9dedadcd3c01` |
| 5400fc | `3bd808eb2c603ce009456913cfacdd9339f645dec08a8bfa8437a6dd5ea71028` |
| SBOS737C | `27653a7d5e965cbb2d23f7998919ebd774efd5cd3e126b8f0881469ae91166fd` |
| SSI2164 3.4 | `85b8cc337c0e5dec022bcb64bbd64af2cc461fad3fdb2466ffc209c1d580af2c` |
| RP2350 | `b048edd5bed92643912697e04c70f3e482c9b7db88375863d21faf1cae09c537` |
| SCLS034H | `e3dcb01697eb333417051aaa49cf7de4f186eb023482333c510a343137ab2387` |

## Pinned circuit comparisons

The [usage catalogue](../../catalog/usage.json) fixes the comparison revisions. Each link below points at the reviewed generator. Placement and production counts remain separate. The [shared research](../circuit-tools/research.md) gives source checks for the underlying power, port, front and processor recipes.

| Existing circuit | Operating difference and consequence |
| --- | --- |
| [mix4](https://github.com/Takazudo/tzdm-mix4/blob/a24906b5b331c93e070d04627c90f950235e4f4f/hardware/shared/gen/spec.py) lamp, cell_input and amplifier | Retain lamp reverse feedback and 51 kΩ with series 499 Ω / 560 pF stability network. Its reference-cell servo would consume additional sections. The two controls here drive the four P097 gain cells directly. |
| [vcf](https://github.com/Takazudo/tzdm-vcf/blob/15f1b52fbbfab224eea35e2113ea3c004e3ee043/hardware/shared/gen/spec.py) power | Same filtered reference. The extra negative rail shunt protects a possible V2164. The present SSI selection has asymmetric supply protection. Still test interrupted rails. |
| [sel-v](https://github.com/Takazudo/tzdm-sel-v/blob/924f8f98da7cef77defb708403d6263d37a05cd1/hardware/shared/gen/spec.py) exact_output | Use remote DC correction for PEAK and delay CV only. Keep cable capacitance outside the audio feedback path. |
| [minmax](https://github.com/Takazudo/tzdm-minmax/blob/e4cbd41417194f55783ba00cd7ca932cfe52af89/hardware/shared/gen/spec.py) winning and standby diodes | An idle rectifier must retain a feedback path. Use a separate follower before returning the peak state so the standby resistor cannot empty the hold. |
| [ar](https://github.com/Takazudo/tzdm-ar/blob/dd86868c7ba8e03e56fef7b8ef21479731575e82/hardware/shared/gen/spec.py) logic and [sh](https://github.com/Takazudo/tzdm-sh/blob/cd80d5b71c517e49486c0c9917c98f1d19bfe731/hardware/shared/gen/spec.py) control | Reuse the 5 V trigger principles, change lockout and explicitly time admission. The latched mask avoids reopening a partial hit. |
| [scopes](https://github.com/Takazudo/tzdm-scopes/blob/304419a3587ee3b50678c59cdf14b3cecc79dafb/hardware/shared/gen/spec.py) MCU_PINS, power and processor | Retain filtered rails and crystal. Use three direct ADC channels, SWD and rack-only power. The display and USB contracts do not transfer. |

## Shared gaps and next checks

1. The common manufacturer or suffix review covers XUNPU IDC2.54-01-05PZS, Littelfuse 1206L016WR, HANXIA HX PZ2.54-1x3P TP-YQ, XFCN PM254V-11-03-H85, HOAUC HYCW-PJ301CM-146B and Nexperia BAV99,215. Confirm the exact drawings, key and pin 1, full hot fuse curve, mate engagement, contact switching and diode pinout. The maintained Dailywell 2MS1T1B1M2QES-5 adds throw direction and low-current contact checks where present.
2. Verify BAT54S,215 suffix and reverse leakage in P096-B and P100. For P100 also confirm FNR4030S100MT and FNR4030S4R7MT under hot pulse load and TS-1187A-B-A-B service switch terminals. P100-A additionally uses the maintained toggle. For BAV199-7-F check pin 1 anode, 2 cathode and 3 junction against the actual package before relying on the clamp or peak circuit.
3. Check JLCPCB Standard eligibility for through-hole controls and the PTL30-10R0-103B2 no-wash restriction, then Global Sourcing and consignment. No hand-fit exception assumed. No alternate, socket, DNP, extra indicator rod or unlisted processor programmer is included. The separately counted service cable needs a target-compatible external debugger. The integral lamps need no separate rod.
4. Never let the SEEN hysteresis path charge its own hold. Confirm the buffer and test long quiet releases. Likewise record host-side capture tolerance separately from voltage threshold, cable slew and ADC window uncertainty. These are reusable checks for other detector and timing studies.
