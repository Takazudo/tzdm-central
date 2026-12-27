# How the five instruments move

**Proposal on physical hold. All hardware tests NOT RUN.** Choose one version in the [comparison](README.md). Each front entry maps a stable key to its own fitted instance. Follow the instance through the CSV for terminal functions, channel, grouped line, ratings and dated source references. Read the [numerical objections](review.md) before treating any value as a prediction.

## Common boundaries

* The front holds switched contacts, gate detectors, wiper followers, lamp servos and tip drivers. The engine holds supply entry, references, timing, storage and motion. Bare wipers, switch drains on memories, summing junctions and timing capacitors stay local. The UP contact is filtered on the front and sensed by a Schmitt gate across a returned contact pair. Check coupled noise with every lamp changing. Ground each jack sleeve, leave output normals open, and leave unused mate positions isolated. The control tables identify every exception to a grounded input normal.
* The two-board estimate uses a 10 mm shoulder and 12 mm posts. [3U dimension evidence](../../doc/src/content/docs/architecture/dimensions.mdx) gives about 43.3 mm through the plugged socket and about 53 mm with cable. Reserve 58 mm provisionally. The 3.20 + 8.50 mm mate pair has 0.30 mm nominal allowance, but tolerances can cost 0.48 mm. Reject inadequate engagement, socketed-source clearance, rear bend or service access. Board area and fit are unverified, particularly for the 305-instance accent option.
* Only signed B103 controls get a detent. Screen the click electrically, since mechanical centre can leave residual voltage. B104 knobs increase clockwise and B103 faders upward. Each PTL30 red meter senses its own cathode across 2.2 kΩ, with reverse protection and isolated dummy terminal. Full-scale current is approximately 5/2200 A. The extra wiper buffer prevents a control signal from sharing the lamp drive. No additional lamps, light rods, buttons, firmware or programming connector. Each plan separates nuts, washers, switch hardware, knobs, panel, stack parts, screws and power lead. No DNP or interchangeable alternatives.
* On the engine, shrouded dual-rail entry follows [vcf power](https://github.com/Takazudo/tzdm-vcf/blob/15f1b52fbbfab224eea35e2113ea3c004e3ee043/hardware/shared/gen/spec.py). The SS14, PTC and 10 µF on each side protect against reversal with a correctly aligned cable. Allow ±11.3 V for calculations. Use a filtered UA78L05 for logic, separate REF5050 and 51 kΩ inverter for ±5 V controls. See the [recipe limits](../circuit-tools/research.md) for rail qualification. On a single-rail fault disregard outputs, disconnect power and inspect clamp and reference currents before restarting.
* [sh control and signal](https://github.com/Takazudo/tzdm-sh/blob/cd80d5b71c517e49486c0c9917c98f1d19bfe731/hardware/shared/gen/spec.py) supplies the 1 MΩ input and 4.7 kΩ protection, gate threshold and pulse precedent. At 5 V with 100 Ω source the input load costs 0.50 mV. Verify BAV199 polarity. A gate sees 100 kΩ to ground and another 100 kΩ into the detector, with 1 MΩ feedback. The 20 kΩ/10 kΩ divider gives 1.667 V. Ideal rise/fall at the tip are 1.833/1.333 V. Use clean 0/5 V edges, low and high each ≥1 ms except where a longer reset is required. Keep edges clear of power release.
* [sel-v exact_output](https://github.com/Takazudo/tzdm-sel-v/blob/924f8f98da7cef77defb708403d6263d37a05cd1/hardware/shared/gen/spec.py) returns tip DC through 100 kΩ and driver AC through 1 nF. At 9 V into 100 kΩ allow 9.135 V at the driver, leaving 2.165 V to the working rail. A 10 nF cable gives 15 µs against 100 µs feedback. Require 0.1% settling within 2 ms, including recovery after removing a short. Logic uses unity drive before 1.5 kΩ, giving 4.926 V into 100 kΩ for a 5 V source. Demand ≤1 nF there.
* One 100 nF bypass per local package rail, with regulator and reference exceptions itemised separately. Logic operates from 5 V. A named gate drives the corresponding switch select high. An inverse named in a register or timer uses its complementary terminal. POR charges through 100 kΩ into 1 µF, so its nominal RC is 100 ms. RUN is qualified by reset when present. STOP in the ledger means internal clear, distinct from the external freeze command HALT. The POR circuit cannot guarantee brownout recovery. Discharge to below 0.2 V before a repeat start.
* The [NOISE2 sheet](https://electricdruid.net/datasheets/NOISE2Datasheet.pdf) gives approximately 100 kHz digital white pulses on pin 3. The [noise module](https://github.com/Takazudo/tzdm-noise/blob/f4365593945ff5dc57469019b675503bef7e31ef/hardware/shared/gen/spec.py) uses 5.6 kΩ and 1 nF before an AC block. Here 10 kΩ and 1 nF set 15.9 kHz, then a follower, 100 nF and 1 MΩ set 1.59 Hz. WHITE is centred statistically. Neither amplitude distribution nor independence is assured. Pink is unused. Check restart and current before inserting an installed chip into the counted socket. There is no user processor, sample converter, external code store or programming step.

### Tracking a target

KEPT, A, B and SHADE use the same compensated steering circuit. Follow the OTA current output through 22 kΩ into 1 µF. The output follower reads the capacitor. A separate unity follower reads the **OTA side** of the resistor, as motivated by the MOVE node of the [sh signal circuit](https://github.com/Takazudo/tzdm-sh/blob/cd80d5b71c517e49486c0c9917c98f1d19bfe731/hardware/shared/gen/spec.py#L171-L181). Its 10 kΩ return to the steering amplifier leaves the current path unloaded. The voltage across 22 kΩ supplies damping while the capacitor moves. The 10 nF compensation remains local to the amplifier. See [calculated settling](review.md#steering-response).

## P071

Follow ERROR before tuning PATH. With E the stored displacement, H = HOME/2 and B = BOUND/2, PATH = H + E. A adds TARGET/2 to H through a separate buffered divider. No term in the feedback sum uses H. The 1 µF feedback capacitor integrates the negative of the currents arriving at virtual ground.

| Event | Current paths | Observation |
| --- | --- | --- |
| Power clear | 1.5 kΩ discharge, OTA diverted, drive and leak off | E tends to zero |
| Run | AC product WHITE × WANDER / 10 V through 1.5 kΩ, E through 1 MΩ, plus OTA | A 100 mV drive alone gives about −61.7 V/s at 120 Ω switch resistance |
| MUTE high | Drive switch opens, feedback stays active | Both signs return toward H |
| E beyond either knee | E−B drives the upper diode or E+B sinks the lower one, common through 1.5 kΩ | At 0.1 V excess beyond forward drop the extra return is about 62 µA |
| B contact | Compare ±E−B to 5/11 V. An armed rising contact sets rest | Drive, leak and soft branch open, OTA diverted until timeout |

The WANDER product is AC coupled again to remove multiplier offset. The extra follower separates the 1 MΩ return and 1 µF coupling capacitor from the 1.5 kΩ summing feed. Their 1 s time constant remains active during MUTE. Check for a reconnect transient and inadequate low-frequency excursion. The soft return is continuous and its threshold depends on diode current and temperature. At large B the walk may never reach REST. After timeout the walk resumes immediately. The register samples active OR qualified on each contact edge. A second edge cannot truncate an active pause. Edges during recovery are discarded, including a contact held through rearm. Wait for a fresh crossing after the [time and voltage checks](review.md#discharge-permission).

## P072

The normal DRAW reaches SOURCE through 1.5 kΩ. A cable breaks that feed even at zero volts. Each sample and reset switch has its own limiting resistor. The three 100 nF memories use separate followers. The stored last voltage participates in the comparison even while KEPT is gliding.

| Phase | Enabled operation | Invariant |
| --- | --- | --- |
| Idle rising TRIG | Set busy, sample SOURCE | The current candidate can change, both destinations hold |
| Capture ends | Settle for 262 µs nominal | Compare trial minus last using four 100 kΩ 0.1% legs |
| Guard rises | Latch the window decision, wait another 262 µs | No destination yet conducts |
| Copy | Accept writes last, reject writes SPARE and raises MISS | Only one write aperture |
| End | A short done pulse clears busy | Held TRIG cannot start another draw |

Select the difference or its inverse by sign. Two positive comparisons against MIN and MAX feed XOR. In the ideal strict-comparator model this gives lower < magnitude ≤ upper in either order. Coincident endpoints reject everything. Boundaries are uncertain electrically. A adds an age comparator after XOR. Each accepted write discharges 1 µF through 1 kΩ plus the switch for nominally 7 ms, then the 1 MΩ recharge starts. The measured timeout includes that reset interval. B ANDs the decision with positive sign or BOTH. The maintained toggle pulls low through the closed contact and drives a 100 kΩ/100 nF debounce stage. HOME high for at least 10 ms holds all stores at zero, aborts every phase and leaves KEPT slewing to zero.

## P073

The internal comparator charges a buffered 100 nF node through 1 MΩ from its collector. Switch positive feedback between L = (PACE + 5)/6 and H = 5 − L. The 10 kΩ collector pull, jack load, switch and bleed shift those nominal thresholds and rates. LOCAL goes through 1.5 kΩ to the TRIG normal. A plugged static low halts draws without stopping the internal oscillator.

| Interval | Core and A | B |
| --- | --- | --- |
| First aperture | Sample WHITE or the WIND follower in A | Update A while B keeps its old destination |
| Second aperture | Sample private WHITE, independently of WIND | Form B after both draws |
| Save | Mix remains live as knobs move | Capture the new mixed and scaled target in a third cell |
| Lag ends | No deferred operation | Copy that frozen value into a fourth cell and start a recovery guard. Clear busy at guard end and require an empty lag capacitor for the next trigger |

Write l = LINK/5, s = SPAN/5. A aims at s × shared. A polarity switch selects the absolute LINK voltage. One product computes shared × LINK/10 and a second adds private × (5 − absolute)/10 through its Z terminal. Gain two restores the weighted range. Two more products followed by gain two apply SPAN. Thus B aims at s × (l × shared + (1−abs(l)) × private). The 1 MΩ bleed and 1.5 kΩ paths leave a small private residual at full link. The linear blend deliberately preserves bounded peaks. It has a predictable RMS dip. A common aperture replaced by WIND also changes A. At centre the second draw should still be independent. Select the three gain-two stages with 100 kΩ 0.1% legs. Link endpoints require the [loaded gain screen](review.md#p073), including the remaining private contribution.

## P074

Let X=x/2, Y=y/2 and Z=z/4. The rate cells feed inverting integrators. Set c = 2 × (5 × 24/124 + FLARE × 100/251) from the 24 kΩ and 151 kΩ divider branches. Set u = (PUSH + NUDGE)/10, so even simultaneous ±5 V drives contribute at most ±1 V. Each command equals minus one tenth of its normalized derivative.

| State | Electrical command in V | Mechanism |
| --- | --- | --- |
| X | 0.1 × (Y + 2Z − u) | Two equal negative Z legs, one negative Y leg and positive force |
| Y | −0.1 × (X + 24Y/124) | Buffered Y divider and X through 1 MΩ |
| Z | −2 × (Z × (X − c/2)/10 + zero) − 0.1 × 5/101 | Two product legs plus seed term |

Use equal-grade capacitors selected for ≤1% relative effective difference and select OTA channels for ≤2% measured rate spread. No extra fitted parts for sorting. Null each differential input with the counted bipolar trim at mid speed. Sweep temperature and bias again. A second trim path at the multiplier Z input offers about ±98 mV of product-offset correction. With all currents shunted the 1.5 kΩ feedback closures discharge Y and Z, and an equal branch from −5/11 V seeds positive X. Measure actual switch mismatch.

| Event | Response |
| --- | --- |
| Absolute coordinate exceeds 5 + LIMIT/2 or RESET rises | A fast diode path charges the reset reservoir, then a 100 ms RC tail stretches reseed |
| A upward crossing | Start PEAK once, suppress subsequent crossings during the pulse |
| B STOP high | Steer all three OTA outputs to ground while retaining feedback charge |
| B RESET during STOP | Reseed first, hold the new initial state until release |

A smaller LIMIT can deliberately cut off a flare. The range study in [review](review.md#p074) is for a neutral drive. It cannot establish chaos or safe component operation.

## P075

Set D = 0.5 × (PUSH + BIAS) + AC(WHITE × NOISE / 10) and T = WALL/2 + 5 × 20/1020 V. Use a state-selected pair of thresholds as a Schmitt decision. Request a transition only from low with D above T or from high with D below −T. The register samples its own complement. XOR with a copy delayed by 10 kΩ and 10 nF detects either transition. The 7 ms one-shot and the adjustable timer both inhibit the decision. A separate registered one-shot starts when dwell falls. Its nominal 16.8 ms guard overlaps discharge. Even after the guard, a high timing voltage keeps the decision inhibited. This adds recovery time to the minimum interval between flips. LOCK still changes dwell and GLIDE still changes only the output motion.

| State or event | Accepted action | SHADE |
| --- | --- | --- |
| Startup | Clear STATE low | Start tracking the low target |
| Unlocked and beyond the opposite threshold | Toggle and start both intervals | Approach the new target |
| Locked | Retain STATE, discard intermediate demands | Continue moving |
| Dwell expires | Open the charge feed, close the drain, start guard. Ignore further crossings | Continue toward the same target |
| Blanking, dwell and guard low, ramp below threshold | Re-evaluate the current demand once, including any remaining recoil. A vanished demand is lost | Change direction only if the state flips |

Core and B select ground or +REF through separate 1.5 kΩ paths. A substitutes LOW and HIGH live wipers after buffering. Their names refer to the logic state, so decreasing voltage on a rising gate is valid. B subtracts a 100 kΩ/1 µF high-pass copy of STATE multiplied by RECOIL/10. It favours the state just left. The voltage can remain sufficient to provoke an immediate reversal when lock ends. A held demand and self-oscillation are different tests.
