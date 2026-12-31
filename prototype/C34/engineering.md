# How the five instruments work

Written on 31 December 2026. **Everything here is calculated or simulated on a desk. Physical work is on hold and hardware tests are NOT RUN.** The numbers of each version are in its own page. `rules.py` holds the decision rules, `test.py` runs them.

## What all five share

**Supply.** Shrouded 10-pin bus header, a Schottky diode and a PTC per rail, then 10 µF. All sums assume 11.3 V behind the diode. The limit per rail is 96 mA, which is 80% of the PTC hold current at 50 °C. The worst version is P170-B with 95.6 mA on +12 V. That is within the limit with nothing to spare, so it must be measured first. Start-up current is not covered.

**Reference.** REF5050 gives 5 V for all tracks, for the bias of the converters and for the comparator lines.

**Inputs.** Voltage inputs have 1 MΩ to ground, 4.7 kΩ in series, a BAV199 to both rails and a follower. ±12 V at the tip stays inside the rails. Gate inputs switch at about 1.83 V up and 1.33 V down.

**Empty or silent?** TRIG and CLK behave differently without a cable, and a cable at 0 V must not count as empty. The switched contact of the jack carries a pattern of random bits, one per millisecond. If the input repeats the pattern the jack is empty. One mismatch means a cable, seen after 2 ms on average and 12 ms in the tests. After 32 matches in a row the jack counts as empty again. A real signal repeats 32 random bits by accident once in 4 thousand million tries. Edges of the pattern itself are never taken for a trigger. While a cable is being pushed in, one edge may be lost.

**Outputs.** Pitch and stairs sense the tip behind 1.5 kΩ, so a load of 10 kΩ does not change them. Audio and gate outputs do not sense: into 10 kΩ they lose 13%, into 100 kΩ 1.5%.

**Settings.** The RP2354B reads dials and levers with its own 12 bit converter. The data sheet gives 9 effective bits at least and no figure for linearity in the variant used here. That is a gap. It moves the point where something is decided, never a pitch. The rule for every dial with zones: an edge belongs to the zone above, and the present zone holds on for 10% of a zone on both sides. Levers are read every 1 ms and accepted after 8 equal reads.

**Start-up.** The DAC80502 is wired to start at code zero. Its reference must be divided by two before it gives any output at 3.2 V supply, so nothing comes out until the processor has set it up. Event outputs stay low because 10 kΩ holds the pins down. The RP2350 can leak 120 µA into a pin (its erratum E9). That is 1.2 V on 10 kΩ and stays below the 1.67 V line. On the output switch of P166 a 4.7 kΩ resistor keeps it at 0.56 V, below the 0.8 V limit.

**A stopped processor** leaves the last voltage at the outputs. There is no watchdog in hardware.

## P166

**Idea.** You see a landscape and take away its slopes. STEPS chooses how many levels are left, ROUND gives some of the slope back.

```text
every 1 ms:
  n = 2 + zone(STEPS + S-CV)            # 15 zones
  x = IN + OFFSET, limited to −5…+5
  k = nearest stair of x                # exact tie: the upper one
  if same n and x is less than 20 mV beyond the edge of the old stair: keep k
  if level(k, n) differs from the last target:
     store (now, ROUND, level)          # ROUND counts from here, later moves do not change it
     1 ms later: EDGE for 2 ms
every 100 µs:
  OUT = first target + sum of the stored moves, each times an S curve that ends after its ROUND
```

A move that started earlier can never be behind a later one, so OUT stays between the stairs in play. That was tested with 1200 random targets.

**Top speed.** ROUND ends before the next stair as long as stairs are further apart than ROUND. At 250 ms that is 4 stairs per second. With 16 stairs it is a ramp of 2.67 V/s, or a full triangle LFO of 0.13 Hz. In the desk test every tread is reached exactly at 4 stairs per second and none at 8.

**OFFSET moves the input, not the output.** If it moved the output the stairs would no longer be the same 2…16 levels, and OFFSET would do nothing without a cable. This way OUT is always one of the stairs, and the knob plays them by hand.

**Processor.** 64 readings of IN average the converter noise from about 7 mV to 1 mV. That is well inside the 20 mV band. 256 stored moves need 4 KB, more than the 250 that fit into 250 ms.

**Boot.** OUT = 4 DA − 5 V would rest at −5 V. A TMUX6112 section keeps it at 0 V until the converters have been read back.

**A** waits for CLK. A new number of stairs waits too, because it would otherwise step between two beats. **B** subtracts OUT from IN in an analog stage, so OUT + REST gives IN back while a corner bends as well. The four 0.1% arms can add 10 mV.

| Considered | Rejected because |
| --- | --- |
| RC filter for ROUND | It never ends. After one time constant 37% of the step is still missing, so there is no flat part |
| Slew limiter | Bends only one end of the corner, and the time depends on the height of the stair |
| Diode or comparator ladder | The number of stairs would change through switches, and 2…16 with a voltage input needs 15 lanes |

**Biggest risk.** The processor's converter has no stated linearity. A bad code near a stair edge would shift that edge. The tread itself stays right.

## P167

**Idea.** A pitch between two notes is a question. FUZZ says how firm the answer is.

```text
lower, upper = notes of the scale around IN       # on a note: that note and the next
p = (IN − lower) / (upper − lower)                # 0…1
w = FUZZ + F-CV, limited to 0…1
chance = (p − (1 − w)/2) / w, limited to 0…1      # w = 0: 1 if p ≥ 0.5, else 0
RANDOM: up = random number < chance
FAIR:   debt += chance; up = debt ≥ 1; if up: debt −= 1
write the note, wait 1 ms, UPPER or LOWER for 2 ms
```

With a cable in TRIG this runs once per rising edge. Without a cable it runs when the held note is no longer one of the two neighbours, and every 125 ms while the chance is neither 0 nor 1. Outside the random zone 10 cents of hysteresis protect the held note.

**Halfway.** 1000 draws at the middle give 500 ± 50 UPPER. That bound is 3.2 standard deviations, so one honest run in 700 leaves it. On the desk 200 seeds were tried. FAIR gives 500 ± 1.

**FAIR keeps its debt when the notes change.** If the debt were cleared for each new pair, a melody that never visits the same pair twice would always get the same answer. The test plays 200 different pairs at 30% and gets 60 ± 1 upper notes.

**Pitch.** OUT = 2.0861 × DA − 0.135 V. The small pedestal exists because a DAC cannot be trusted near code zero: its zero error is up to 1.5 mV, which would be 3.7 cents at 0 V and could not be calibrated away. Two-point calibration at the tip removes offset, gain and resistor tolerance. What remains at 5 V and 10 K from the calibration temperature:

| Term | Limit | Cents |
| --- | --- | --- |
| DAC linearity | ±1 code | 0.10 |
| Rounding | half a code | 0.05 |
| DAC reference | 5 ppm/K | 0.31 |
| DAC gain | 1 ppm/K, typical only | 0.06 |
| DAC offset | 2 µV/K, typical only | 0.05 |
| Two amplifiers | 2.5 µV/K each | 0.09 |
| Two gain resistors, 25 ppm/K against each other | 50 ppm/K | 1.60 |
| Pedestal through 1% parts, reference | 208 ppm/K of 135 mV | 0.34 |
| **Worst sum** | | **2.60** |
| Root sum square | | 1.67 |

The target of 3 cents is met on paper with 0.4 cents left for the meter used in calibration. Warm-up of more than 10 K breaks it.

**The input is less exact and may be.** The SAR reads (IN + 15 V)/8 against 4 V made from the same 5 V, so a drifting reference moves nothing at 0 V. One code is 0.59 cents. The arms can shift the decision line by about 7 cents at 5 V before calibration. OUT is always a true note.

**Timing.** The tip settles with 100 µs. Six thousand cents down to one take 0.87 ms, so 1 ms is the wait before UPPER or LOWER.

| Considered | Rejected because |
| --- | --- |
| Adding noise to IN before a normal quantizer | The odds then depend on the shape of the noise, and far notes can win |
| Internal converter for IN | 9 bits over the range are 20 cents, a fifth of a semitone |
| An UPPER output that stays high | A repeated upper note could not trigger an envelope |

**Biggest risk.** Noise between dial, processor and SAR that is correlated with the trigger would bias the halfway point. It needs the 1000-trigger count.

## P168

**Idea.** An envelope is a height, and six gates show how high it stands. No processor is needed for that, so there is none.

```text
line[k] = BOTTOM + (k − 1)/5 × (TOP − BOTTOM)     k = 1…6
gate[k] lights at IN ≥ line[k], goes out at IN < line[k] − band
DOT:    show gate[k] only if one of its neighbours is dark
        beyond G1 counts as lit and beyond G6 as dark while TOP is above BOTTOM, the other way round otherwise
```

**Why the bar has no holes.** All lines come from one chain of equal resistors, so they are always in order. Only comparator offsets can disturb it. Two lines closer than 18 mV may swap, which means a span below 0.1 V.

**The band acts on one side.** A comparator with its output high adds a little of the HYST voltage to its own input. It lights exactly at the line and goes out 16…229 mV lower. The first comparator switches the band, the second one reads the first, so gate and band cannot disagree. The 1 MΩ feedback also loads the input by 5%. TOP and BOTTOM get the same load, so the error cancels to 2.4 mV.

**BOTTOM above TOP.** The chain does not care about direction. G6 then has the lowest line and the bar grows from G6 to G1. At the crossing all six lines are the same and all gates change together.

**A.** The dot rule needs to know what lies beyond the ends. A comparator between TOP and BOTTOM supplies it. **B.** The gates pass a transparent latch.

| Considered | Rejected because |
| --- | --- |
| Holding IN on a capacitor for LATCH | The held voltage sinks, and moving a lever would still change the gates |
| 3-input NAND SN74HC10 | One chip less, but no order code could be confirmed. AND plus NAND does the same |
| Window comparators per lane | Twelve lines and twelve offsets instead of six |

**The digital version on paper.**

| | Fitted here (Core) | With processor |
| --- | --- | --- |
| Parts | 121 | About 150. Six comparators with their bands go, about 65 parts for supply, crystal and service come |
| +12 V | 64 mA | About 75 mA |
| Delay | 5 µs, so audio-rate patterns work | 100 µs at 10 kHz sampling |
| Band and DOT | A knob, 13 more parts for DOT | Free |
| When it fails | One lane fails | Everything stops |

The analog version wins here. The digital one would win if the lines should be uneven.

**Biggest risk.** At small spans offsets and noise on the lever voltage decide the order. The smallest useful span is a measurement, not a promise.

## P169

**Idea.** Loudness on a staircase. Not the voltage steps, the decibels do, and every step on the way is heard.

```text
rungs = 0, −STEP, −2·STEP … down to −60 dB, then silence
wish  = −60 × (1 − GAIN) + 12 × G-CV
goal  = nearest rung, tie to the louder one, 0.2 dB band
if not there and the last rung is finished (at least 3 ms):
   A: wait for IN to cross 0 V, at most 25 ms        B: wait for CLK, if a cable is in
   go one rung towards the goal in FADE ms, linear in dB; MOVE for 2 ms
```

**One rung at a time.** A jump to the goal would be a sampled VCA. Walking makes the number of MOVE pulses equal to the number of rungs, and FADE is the time of each.

**Click against FADE.** Desk result for a 100 Hz sine at its peak, one step of 12 dB, highest value left above 2 kHz, relative to the sine:

| FADE | 0 | 2 ms | 5 ms | 20 ms | 0 with ZERO |
| --- | --- | --- | --- | --- | --- |
| Click | −5 dB | −33 dB | −39 dB | −47 dB | −38 dB |

**ZERO helps bass.** The step comes 22 µs after the crossing. At 1 kHz the wave is then at 14% of its peak, at 5 kHz at 65%. High notes should use FADE.

**DC input.** A constant voltage is stepped like audio. With ZERO it never crosses 0 V and moves after 25 ms.

**The control voltage** is 3.54 V − 1.43 × DA. Code zero is silence, so a processor that has not started, or a DAC without its reference, is silent. The top code allows 1.1 dB of gain and not more.

**Errors.** The gain cell follows −33 mV/dB in proportion to absolute temperature. 10 K shift the −60 dB rung by 2 dB and a 3 dB step by 0.1 dB. That was left uncorrected, because nobody hears it as a wrong step. The cell reaches −100 dB typically. Its output offset of 150 nA is 8 mV at full level and changes with the rungs.

| Considered | Rejected because |
| --- | --- |
| Multiplying in the processor | IN would pass two converters. The cell keeps it analog |
| Relay or switch attenuators | Exact steps, but FADE is impossible |
| Zero detection in the processor | 100 µs of delay instead of 22 |

**Biggest risk.** Control feedthrough of the cell clicks even without a signal. −60 dB is a typical value from another circuit.

## P170

**Idea.** Sweep a filter and it plays a scale. The note exists twice: exactly, as PITCH, and as a ringing filter that follows it.

```text
x = 12 × (SWEEP + F-CV), limited to 0…60
note = nearest note of the scale, tie upwards; the present note keeps 12 cents more
PITCH code = calibration of the output;  filter code = table[note], 61 entries
A: on HIT wait 2 ms, then hold the strike switch on for half a period of the note
B: slide both codes on one straight line in GLIDE ms; 1 ms after landing: MOVE for 2 ms
```

**The loop.** HP = −(LP + d × (IN − BP)), and BP and LP are integrals of it. At the note HP and LP cancel, so BP equals IN whatever d is. RING only changes d, so the ring gets longer and not louder.

**RING at maximum must not run away.** The loss d has a floor of 0.017 from three resistors that no control can remove. Delays in the loop eat into it: the summing stage has 1.1 µs, each gain cell about 0.3 µs. At 2093 Hz each microsecond costs 0.013. A 1 kΩ resistor in each integrator gives back 1 µs. The poles of the full loop:

| Note | Cell delay 0.32 µs | Cell delay 0.80 µs |
| --- | --- | --- |
| C2, 65 Hz | Q 47 | Q 48 |
| C5, 523 Hz | Q 46 | Q 53 |
| C7, 2093 Hz | Q 42 | Q 89, or 144 if the cell adds no loss |

Without the two 1 kΩ resistors the loop does run away at C7. The test proves that as well, so nobody saves them.

**Two numbers for the tuning.**

| | PITCH | Filter |
| --- | --- | --- |
| At calibration temperature | 0.1 cent | Table to 1 cent, measuring error on top |
| 10 K later, worst | 2.6 cents | 37 cents at C2, 11 cents at C7 |
| 10 K later, nominal parts | 1.7 cents (root sum square) | 9 cents at C2 |
| Without the temperature resistor | — | 221 cents at C2 |
| Level ±0.5 to ±5 V | none | Not known. No data sheet gives it |

The gain cell changes −3300 ppm/K. The TFPT resistor with 300 Ω gives +3161 ± 308 ppm/K. The rest is up to 3.0 cents per kelvin at C2, where the control voltage is highest, and four other resistors can add 0.7. PITCH itself has the same output stage and error table as OUT of [P167](#p167).

**Strike.** A pulse of half a period adds up from both edges, so the ring starts at 5.1 V at every note. A fixed pulse of 0.26 ms would be 24 dB quieter at C2 than near C7.

| Considered | Rejected because |
| --- | --- |
| Filter in the processor | PITCH and filter would agree exactly, but it would be a sound file player with a filter's name. The point is an analog ring |
| Switched resistors for the notes | Sixty-one steps, no GLIDE |
| Correcting the filter by measuring its ring | Needs a period meter and time at every note. A later version could do it at power-up |
| Diodes that limit the state | They bend the tuning at high level. The amplifiers clip at ±10.5 V instead |

**Biggest risk.** The tracking of the filter over temperature. If it fails, PITCH stays right and the unison with an oscillator beats.

## Parts that are new here

| Part | Order code | Source | Read |
| --- | --- | --- | --- |
| SN74HC08PWR, TSSOP-14, Texas Instruments | [C7642](https://www.lcsc.com/product-detail/C7642.html) | [SCLS081J](https://www.ti.com/lit/ds/symlink/sn74hc08.pdf), February 2025, p3 pins | 2026-12-31 |
| SN74HC573APWR, TSSOP-20, Texas Instruments | [C6759](https://www.lcsc.com/product-detail/C6759.html) | [SCLS147G](https://www.ti.com/lit/ds/symlink/sn74hc573a.pdf), April 2022, p3 pins | 2026-12-31 |
| TFPT0603L1001FV, 0603, Vishay | [C143724](https://jlcpcb.com/partdetail/C143724) | [33017](https://www.vishay.com/docs/33017/tfpt.pdf), 15 April 2026, p1…3. Already used by the filter module of the family | 2026-12-23 |
| RT0603BRD07300RL, 0603, YAGEO | [C705763](https://jlcpcb.com/partdetail/C705763) | Owner bundle of the filter module. The maker's sheet was not read again, which is recorded as a gap | 2026-12-23 |

Both converters, the gain cell and the switch are used with the evidence of earlier groups. The DigiKey page of the DAC80502DRXT refused automatic reading on 31 December 2026. Its order code stands on the record of 27 December 2026.

## What is not known

* Assembly is open for every line. No stock figure is claimed.
* Cable depth, thermal contact between the TFPT resistor and the gain cells, and start-up current are not measured.
* Every tuning and level figure needs a calibration that no firmware performs yet.
