# Shared circuit, error budget and pseudocode

Physical hold. Hardware, listening, thermal and cable tests are NOT RUN, and no firmware exists. Everything below is arithmetic or offline Python in [theory.py](theory.py), checked by [test.py](test.py). The sheet of each version holds its own numbers, connectors and rejection test.

## One pitch path serves all five studies

Two boards, 12 mm apart. The front board clamps, buffers and compares next to the jacks and makes OUT and the triggers. The engine board holds rail protection, an RP2354B and the converter networks.

OUT comes from one [DAC80502DRXT](https://www.ti.com/lit/ds/symlink/dac80502.pdf) (SBAS793A) with its own 2.5 V reference. One OPA4197 section and a matched array of four 100 kΩ resistors make `OUT = 4 × DACA − VREF`, so −2.5…+7.5 V. The feedback resistor starts at the jack tip, behind the 1.5 kΩ short-circuit resistor. Loads therefore do not change the pitch as long as the amplifier has headroom: 7 V into 100 kΩ needs 7.1 V at the driver.

- **Pin 3 (RSTSEL) goes to ground.** The DAC then wakes at zero scale and OUT waits at −2.5 V, below every note, until the first note is known.
- **REF-DIV = 1 and BUFF-GAIN = 1 before the first code.** At VDD 3.2 V the sheet limits the reference to half of VDD − 0.2 V when it is not divided (p4). Without these bits the reference alarm holds the output at 0 V (p21, p31).
- **Channel B is parked** at zero code with its pin open.

## Pitch error stays under 3 cents within ±10 °C

Worst values add up directly. 1 mV is 1.2 cents. The example is the widest range, P160 at +7 V.

| Source | Limit used | At OUT, mV |
| --- | --- | --- |
| Converter INL | ±1 LSB of 38.1 µV, × 4 | 0.153 |
| Code rounding | ½ LSB, × 4 | 0.076 |
| Reference drift | 5 ppm/K, 10 K, 7 V | 0.350 |
| Array tracking | ±5 ppm/K per element | 0.475 |
| DAC gain and offset drift | three times the typical rows, no maximum is given | 0.540 |
| Amplifier offset drift | 2.5 µV/K, noise gain 4 | 0.100 |
| Bias current | 1 nA in 100 kΩ | 0.100 |
| Calibration meter | assumed | 0.500 |
| **Sum** | | **2.29 mV = 2.75 cents** |

This holds after a two-point calibration in software at room temperature: measure OUT at a low and a high note, store gain and offset. It leaves out reference ageing (20 ppm typical over 1900 h) and solder shift. Calibrate after assembly and once a year. At ±20 °C the sum passes 3 cents, and four separate 25 ppm/K resistors instead of the array fail at ±10 °C. Both cases are tests.

**OUT settles before the trigger.** The 1 nF capacitor across the feedback gives 100 µs, 105 µs at its limit. HIT waits 1.5 ms after the DAC write, which leaves 0.003 mV of a 5 V jump.

## Choosing the note has a looser budget

An error at the input can only move the border between two notes. It never detunes the note. The converter pins read IN through a follower and two equal 4.7 kΩ arms, 1.57 mV per code. The [RP2350 sheet](https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf) promises 9 effective bits (p1339). P158, P159 and P160 also read VREF, so a wrong 3.2 V supply cancels out.

The worst sum is 27 mV at 5 V. The border lies 41.7 mV away from an exact semitone and 83 mV from a whole tone, so a tuned 1 V/oct source always lands on its note. Of this, 9.4 mV assumes 2 µA clamp leakage: the maker's BAT54S page refused the download, so that limit is a gap to close.

- **Tie:** exactly halfway takes the upper note.
- **Noise:** without a trigger cable a new note must pass the border by 10 mV. On a 20 s ramp over one octave with ±9 mV of noise this gives 7 changes, one per scale note.
- **Dial zones:** ROOT has twelve zones. A zone is left only after another tenth of its width.

## Inputs survive ±12 V

| Input | Network | State at 0 V, open and ±12 V |
| --- | --- | --- |
| Pitch, 0…5 V | 1 MΩ load, 4.7 kΩ, BAV199 to both rails, follower, 4.7 k over 4.7 k, 10 nF, BAT54S | Below 0 V reads 0. Above 5 V reads the top note |
| M-CV, R-CV, IN of P156 | same front, then 20 kΩ against 10 kΩ to 3V2 and 10 kΩ to ground | −5, 0, +5 V give 0.28, 1.28, 2.28 V |
| Triggers | 100 kΩ load, 100 kΩ, 1 MΩ hysteresis, LM393 at 1.604 V | Rise 1.76 V, fall 1.45 V. Low is ≤0.8 V, high is ≥2.2 V |

**An empty jack is not 0 V.** Where the difference matters, the switched contact gets a pseudo-random bit pattern through 10 kΩ, one bit per 0.5 ms. If all 16 bits come back, the jack is empty. A cable that rests at 0 V returns none of them and is found within a few bits. This serves CLK of P156-A and P160-A, SOURCE of P157-A and TRIG of P159 and P160.

Triggers out: 3.2 V logic, a divider that also holds the line low during reset, then gain two. 5.06 V open, 4.99 V into 100 kΩ. The next pulse always finds at least 1 ms of low before it.

## The processor is mostly idle

48 MHz, one 4 kHz tick, 12000 cycles per tick. The longest tick is an estimated 4500 cycles (P156 rebuilding its path), the others stay under 1000. State is 120…420 bytes. These are estimates from counting operations, not measurements.

Each tick reads the triggers. Panel voltages are averaged over 32 readings. Switches are read every 1 ms and need 8 equal readings, so a lever is taken after 8 ms. On output pads the input buffer stays off, which avoids the RP2350-E9 leakage (p1350).

## Pseudocode

### Every study

```text
tick (250 µs):
  read trigger levels, note rising edges
  if a window is open and 1 ms has passed: act on all events in it
  if OUT was written 1.5 ms ago: raise HIT and the marks of this note
  lower marks 5 ms later, or 1 ms before the next one

nearest(x): largest scale note ≤ x, or the one above if x is halfway or higher
key change: the sounding note stays. The next note is looked up in the new key
```

A held note never jumps when ROOT or MINOR moves. P156 is the exception by design: the new key starts one run to the note under IN.

### P156

```text
IN × SPAN crosses into another note, with 10 mV memory:
  same direction as before: move the last turning point
  other direction: add a turning point
  more than 64 notes waiting: forget the turning points, keep only the goal
each slot of SPEED, or each CLK while a cable is in:
  step to the next scale note towards the first turning point
  TURN if the direction differs from the last step
```

The longest run is 49 notes, −2…+5 V. A fast jump up and back can fill 98. The limit of 64 then drops the detour and OUT turns round where it is.

### P157

```text
CLK: if RESET is armed or falls into the window: root
     else if random < REPEAT (B): stay, SAME
     else u = random, or SOURCE / 5 V (A)
       p(down) = ½ at the root, (1 + HOME) / 2 above it, (1 − HOME) / 2 below it
       u picks side and length 1…LEAP, evenly
       a step past the root is shortened by HOME
       mirror at −14 and +14 degrees
```

Random numbers come from the TRNG of the RP2350. The long-run share of the root at LEAP 3 is 3.6%, 16% and 42% for HOME 0, half and full. At HOME 0 every degree has the same share, the two end notes have half of it.

### P158

```text
CLK: slot + 1, or − 1 with REV (A), first slot after RESET or at the end of LENGTH
     WRITE high: slot = nearest(IN) as degree, without MOVE
     empty slot: rest
     OUT = note(slot + MOVE + M-CV (B)), WRAP on the first slot (B)
```

Degrees are stored, not voltages. This is why a stamped C D E G becomes A B C E in A minor, and E F G B with MOVE 2.

### P159

```text
TRIG, or a new note while the jack is empty: d = nearest(IN), restart
play d, then TURNS times: neighbour, d
gap = 1 / RATE, × 2^(−R-CV / 3 V) (A), closing evenly to a quarter with SWELL (B)
END with the last note (B)
```

The fastest gap is 8.3 ms, at RATE 30 and full SWELL. It holds 1.5 ms of settling, 5 ms of HIT and 1.8 ms of low.

### P160

```text
TRIG, or a new note while the jack is empty: d = nearest(IN), forget the old tail, play d
k-th repeat after DELAY: note(fold(d + k × STEP)), LAST on the final one (B)
DELAY = CLK period × ratio while a cable is in CLK (A)
KILL high: forget the tail, keep it empty (B)
```

Fold was chosen over stop, because a stopped staircase repeats its last note and sounds like STEP had failed.

## Rejected on paper

- **PWM and filter for OUT:** cheap, but the 3.2 V logic supply would sit directly in the pitch.
- **The processor's converter for OUT feedback:** 9 effective bits are 10 mV, 12 cents.
- **A separate 5 V reference and a serial converter for IN:** two more ICs to move note borders by a few millivolts.
- **An analog slew for P156:** it glides through the notes, which is the opposite of the idea.
- **Shifting a finished phrase by semitones in P158:** the notes leave the scale.
- **Two voices in P160:** needs a second pitch output and gives two answers to one gesture.

## Power

A +12 V rail carries 42…51 mA and a −12 V rail 9…15 mA, from sheet limits and an assumed 50 mA for the processor at 4.5 V. The limit is 96 mA, 80% of the fuse's 120 mA at 50 °C. Inrush, shorts and heat are not measured.

## Open before any order

- ACASA1003U1003P1AT had no stock when its listing was read on 2026-12-18.
- The DAC has no guaranteed gain drift. Three notes at 15, 25 and 35 °C decide whether the budget is real.
- DNL and INL of the RP2350 converter are "details to follow" in the sheet.
- BAT54S leakage needs an opened source.
- P158 forgets its phrase at power-off. Keeping it needs flash writes, not proposed here.
