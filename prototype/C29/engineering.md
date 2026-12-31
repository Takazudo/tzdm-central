# Engineering notes, P141 to P145

**Proposals. Physical work is on hold, hardware tests are NOT RUN, and no firmware exists.** Numbers without a source are design choices or estimates and say so. The [version pages](README.md) hold the control tables, parts and tests.

## One pitch path, five decisions

All fifteen versions measure IN and make OUT in the same way. They differ in how they choose the note.

```mermaid
flowchart LR
  IN[IN jack] --> F[Follower] --> A["Matched array<br/>(IN + 10 V) / 4"] --> ADC[16 bit ADC]
  REF["+REF 5 V"] --> A
  REF --> ADC
  ADC --> D{{"Note decision<br/>8000 times per second"}} --> DAC["16 bit DAC<br/>0…2.5 V"]
  VR["2.5 V from the DAC"] --> B
  DAC --> B["Matched array<br/>4 × DAC − 2.5 V"] --> T[Tip sensed driver] --> OUT[OUT jack]
```

**IN.** 1 MΩ to ground, 4.7 kΩ and a BAV199 to both rails, then a follower. One matched array averages IN, +REF twice and ground. So −10…+10 V becomes 0…5 V. The converter uses the same +REF as its scale, so a change of +REF hardly moves the reading near 0 V and moves it by its own ratio at 5 V. The follower drives 2.2 kΩ and 1 nF. A mispatched ±12 V gives −0.5 or 5.5 V in front of the 2.2 kΩ, and the current into the converter stays below 0.3 mA. If the driver sticks at 11.3 V, it is 5.2 mA. The part allows 10 mA ([ADS8866, §7.1](https://www.ti.com/lit/ds/symlink/ads8866.pdf)). A Schottky clamp at this node would leak up to 2 µA and cost more than 8 mV at the jack, so there is none.

**OUT.** The DAC gives 0…2.5 V. Its own reference, buffered, makes the offset: OUT = 4 × DAC − 2.5 V. Zero and span come from one reference. The settings are REF-DIV = 1 and BUFF-GAIN = 1. With REF-DIV = 0 a 3.2 V supply would allow a reference of only 1.5 V ([DAC80501, §7.3](https://www.ti.com/lit/ds/symlink/dac80501.pdf)). The program writes both settings before the first note. The driver feels the tip through 100 kΩ, so the 1.5 kΩ limit costs no pitch into 100 kΩ.

**Triggers.** A port with 4.7 kΩ to ground drives an amplifier with gain 1 + 20/37.4. That gives 4.9 V without a 5 V regulator.

**Gate inputs.** 100 kΩ to ground, 100 kΩ in series, a comparator against 1.67 V with 1 MΩ of positive feedback and a pull-up to 3V2. It switches near 1.83 V upwards and 1.51 V downwards. A gate near +12 V leaves the common mode range of the LM393. Its output then still follows the other input, which stays in range, but this needs a bench test.

**Settings.** Faders, dials and slow voltages use the converter in the processor. The RP2350 data sheet leaves its linearity open ("Details to follow", §12.4.5), so it never reads a pitch that must be exact. Signed voltages use 20 kΩ, 20 kΩ and 100 kΩ to +REF and 10 kΩ to ground, so −5…+5 V arrives as 0.24…2.62 V. Both ends of each track are calibrated and the lowest and highest 2 % count as the end.

## Pitch error of OUT

Worst case sum after a two point calibration at −2 V and +6 V, for ±15 °C around the calibration temperature. The target is ±3 cents, which is 2.5 mV. It is met over the whole note range −2…+6 V. This range was chosen for that reason: at +7 V the sum would be 3.2 cents.

| Line | −2 V | 0 V | +5 V | +6 V |
| --- | --- | --- | --- | --- |
| Meter used for the calibration | 0.100 | 0.100 | 0.100 | 0.100 |
| DAC linearity, ±1 LSB at the point and at the fit | 0.305 | 0.305 | 0.305 | 0.305 |
| DAC rounding, half a code | 0.076 | 0.076 | 0.076 | 0.076 |
| DAC reference, 5 ppm/°C | 0.150 | 0.000 | 0.375 | 0.450 |
| DAC offset and gain drift, twice the typical figure | 0.255 | 0.315 | 0.465 | 0.495 |
| Array tracking, 5 ppm/K on each element | 0.356 | 0.281 | 0.563 | 0.638 |
| Amplifier drift, 2.5 µV/°C | 0.225 | 0.225 | 0.225 | 0.225 |
| Amplifier input current, 100 pA assumed in 100 kΩ | 0.020 | 0.020 | 0.020 | 0.020 |
| Ground step between the boards, allowance | 0.100 | 0.100 | 0.100 | 0.100 |
| Supply change, allowance | 0.050 | 0.050 | 0.050 | 0.050 |
| **Sum, mV** | **1.64** | **1.47** | **2.28** | **2.46** |
| **Sum, cents** | **1.97** | **1.77** | **2.73** | **2.95** |

Three lines are weaker than the others. The reference drift is characterised on another package of the same DAC. The offset and gain drift have only typical figures, so they count twice. The ground step and the supply change are allowances that the layout must keep. Ageing is not in the sum: the array may change by 0.05 % after 1000 hours at full rated load, and here it carries less than 1 % of that load. The calibration has to be repeated after the first 1000 hours to see it.

Four single 0.1 % resistors with 25 ppm/K in place of the array would add 2.8 mV alone. That is why the array is there. It costs one line in the parts list and saves every trimmer.

## Error of the decision

This error moves the place where the note changes. It never detunes the note. Worst case sum after a calibration at 0 V and +5 V, same temperatures.

| Line | 0 V | +5 V |
| --- | --- | --- |
| Meter used for the calibration | 0.100 | 0.100 |
| ADC linearity, ±2 LSB at the point and at the fit | 1.221 | 1.221 |
| ADC rounding and noise, one code | 0.305 | 0.305 |
| +REF, 8 ppm/°C | 0.000 | 0.600 |
| ADC offset drift, twice the typical figure | 0.180 | 0.180 |
| Array tracking, 5 ppm/K on each element | 0.750 | 0.563 |
| Amplifier drift, 2.5 µV/°C | 0.263 | 0.300 |
| **Sum, mV** | **2.82** | **3.27** |
| **Sum, cents** | **3.38** | **3.92** |

The common band of 8 cents and the 6 cents that P143 leaves at its ends are both larger. A source with 1 kΩ in its output loses 0.1 % in the 1 MΩ load. At 5 V that is 6 cents and not in this table. It is harmless in the middle of a zone and moves the line by 6 cents.

## Settling and triggers

The tip sensed driver has a slow part: 100 kΩ × 1 nF = 0.1 ms. After a jump of 8 V with 100 kΩ and 10 nF at the jack, an ideal amplifier leaves this error:

| Time after the DAC | 0.1 ms | 0.2 ms | 0.5 ms | 1.0 ms | 1.5 ms |
| --- | --- | --- | --- | --- | --- |
| Error, cents | 682 | 220 | 6.1 | 0.015 | below 0.001 |

The trigger waits 1.5 ms. The amplifier and the DAC add a few microseconds. A new change during the wait starts it again. So the rise of the trigger always marks a settled pitch. If the note has come back in the meantime, there is no pulse.

```text
every scan:
  if OUT changed: age = 0, else age = age + 1
  if pulse is high: count down 16 scans, then rest 8 scans
  else if resting: count down
  else if age >= 12 and OUT differs from the last announced OUT: start a pulse
```

## Rules for all five decisions

Pitch is a whole number of hundredths of a cent, so a tie is exact and the same on every machine. [decide.py](decide.py) is the reference, [test.py](test.py) the proof.

```text
nearest(x): closest allowed note, the upper one on an exact tie
settle(x, held):
  if nothing is allowed: keep held
  if held is empty or no longer allowed: take nearest(x) at once
  if |x − held| − |x − nearest| > 16 cents: take nearest(x), else keep held
```

- The 16 cents mean 8 cents past the middle, each way. A slow input with up to 7 cents of noise gives each note once. With 20 cents of noise it chatters. The test shows both.
- A scale or root change that still allows the present note keeps it, as long as no other note is nearer by the same rule. If the note is gone, OUT moves at once and the trigger fires once.
- `kROOT` has 12 zones. A zone is left only after 15 % of a zone more. Faders and the DIV dial use the same rule.
- Levers are read every 1 ms and count after two equal readings.
- One scan takes about 1500 of 6000 processor cycles, by estimate: 400 for the converters, 300 for the average and the calibration, 600 for the search, 200 for trigger and DAC. Under 4 kB of memory. The slow settings share the rest.

## P141

**Twelve Doors.** The hand opens a door on the downbeat, so the lever has to act within a beat and not within a bar. Two equal readings and one decision take 2.6 ms.

```text
mask = twelve lever bits in one register read
if HOLD is high: keep held                      (A)
note = settle(x, held) with the notes of mask
OUT = fold(note + ROOT + SHIFT)                 (B, whole semitones)
fold: add or take away octaves until OUT is in −2…+6 V
```

The twelve levers sit on twelve neighbouring ports, GP16 to GP27, and arrive in one register read. No door can be older than another. A shift register such as the 74HC165 would save nine ports that nobody needs and add a package and a serial read, so it was dropped. A resistor ladder into one converter pin was dropped too: twelve levers make 4096 levels.

On B, ROOT comes through the slow converter. An error of a few cents must not reach OUT, so ROOT passes only whole semitones with 15 cents of band. That leaves 25 cents for reading errors after calibration, 10 of them in reserve. A detuned bass is straightened by this, which is a difference to a plain adder.

**Rejected.** Doors for a full keyboard of 25 notes: the width would double and one octave already names every pitch class. A lamp per door: the lever position already shows the state.

## P142

**Thinning Scale.** Each set is inside the one before. That is the whole idea, so the order must be fixed.

| SPARSE zone | Notes | MAJOR | MINOR |
| --- | --- | --- | --- |
| 1, bottom | 12 | all | all |
| 2 | 7 | 0 2 4 5 7 9 11 | 0 2 3 5 7 8 10 |
| 3 | 5 | 0 2 4 7 9 | 0 3 5 7 10 |
| 4 | 3 | 0 4 7 | 0 3 7 |
| 5 | 2 | 0 7 | 0 7 |
| 6, top | 1 | 0 | 0 |

```text
zone = SPARSE + S-CV in six parts, with 15 % band
allowed = set[MINOR or MAJOR][zone] turned by ROOT
note = settle(x, held)
OUT = note + FINE, ERROR = OUT − IN      (B)
```

The usual rule for the five notes of minor keeps the fourth and the seventh and drops the second and the sixth. This keeps the sets nested. The common blues scale would not: its extra note is not in the seven.

On B, ERROR is an analog difference of the DAC voltage and the buffered IN, with a third array. The four elements can differ by 0.05 % each, so 6 V on both sides may leave 6 mV, and drift adds to it. ERROR is good for a filter or a detune, not as a second exact pitch. Calculating ERROR in the processor needs a second DAC and would show the average and not the live input, so it was rejected.

## P143

**Leaning Snap.** LEAN moves the line between two notes from 22 % to 78 % of the way up. HYST puts a band on both sides of it, from 8 cents to 16 % of the gap.

```text
line(a, b) = a + (b − a) × LEAN       LEAN 0.22 … 0.78
band(a, b) = the larger of 8 cents and (b − a) × HYST      HYST 0 … 0.16
keep held while line below − band <= x <= line above + band
else take the note that the bare line gives
OUT up: pulse on UP. OUT down: pulse on DOWN
```

The question is whether the regions can overlap or leave a gap when both controls stand at their ends. The band reaches from 22 − 16 = 6 % to 78 + 16 = 94 % of the gap. On a semitone, 6 cents remain between the band and the note itself. The input error is at most 3.9 cents. So a resting exact note always sounds, and between two notes there are one or two valid notes and never none. The test runs all scales, both ends and every start note. With the line at 95 % the same test fails, which shows the limit.

First the line was planned for 20…80 % and HYST for 0…12 %. On a semitone the common 8 cent band already uses most of that, so HYST did almost nothing there. The present split gives HYST a factor of two on semitones and four on whole tones.

On B, GLIDE moves OUT in a straight line of cents and always takes the same time, 0 to 800 ms. An analog RC would never arrive exactly. UP and DOWN fire when the decision falls, 1.5 ms after the start of the glide.

## P144

**Patient Note.** The clock runs only while IN is near the candidate.

```text
best = settle(x, held)
if best = held: forget the candidate
if best is new: candidate = best, clock = 0
if |x − candidate| <= WIDTH × half the gap on that side: clock = clock + 1, else clock = 0
if NOW rises or clock >= DWELL + D-CV: held = candidate, pulse on NEW
WAIT is high while there is a candidate      (A)
```

With DWELL at 0 the last line is always true, so the module equals the plain quantizer, also at a small WIDTH. No special case is needed. A glide over nine semitones in 400 ms with DWELL at 150 ms gives the first and the last note only.

DWELL follows a square law, so the lower half of the fader covers 0…125 ms. D-CV adds 100 ms per volt after that law and the sum stays in 0…500 ms.

**What it cannot do.** An input that rests between two catch zones keeps the old note for ever. That is the price of WIDTH. On A, NOW solves it by hand. The note always comes DWELL later than on a plain quantizer, so a played melody drags. Use DWELL near 20 ms for that.

## P145

**Octave Tiles.** Steps are counted from 0 V in both directions.

```text
size = 1.00 V + 0.10 V × STRETCH
tile n sits at n × size / DIV             n is a whole number, also negative
SKIP ODD: keep n if (n mod DIV) is 0, 2, 4 …      (A)
new DIV or first run: take the nearest tile to x
else: keep tile n unless another is nearer by more than 16 cents
OUT = tile + FINE, INDEX = 0.2 V × (n mod DIV)    (B)
```

**When DIV moves while a note sounds**, the tile nearest to the present IN in the new grid wins. The old step number is forgotten, because step 48 is 4.0 V with DIV at 12 and 9.6 V with DIV at 5. **When STRETCH moves**, the step number stays and its pitch slides without a pulse, until another tile is nearer. Both ends of STRETCH and the centre of FINE have a dead zone, so 1.00 V and 0 cents can be found by hand.

With DIV at 24 a tile is 50 cents wide. The line is 25 cents from the tile, the band ends at 17 cents from the next one, and the reading error is at most 3.9 cents. So the finest grid still works.

SKIP ODD with an odd DIV keeps the first and the last step of an interval, which are neighbours. Counting on over the seam would remove this and let the pattern move from octave to octave. The seam was chosen, so C stays C in every octave.

INDEX is pulse width on GP15 at 46.9 kHz, filtered twice with 4.7 kΩ and 10 nF, then gain 1.53. The ripple is about 16 mV by calculation, it settles in 0.4 ms and so before MOVE. A second DAC would be exact and cost as much as the first. Half a step is 100 mV and the error allowance is 60 mV, so it is not needed.

## Start and calibration

1. The DAC starts at code 0 and OUT rests near −2.5 V. The program checks the converters, writes the DAC settings and reads all controls for 50 ms.
2. OUT takes the first note without a pulse.
3. Calibration mode starts from the service header, not from the front. OUT gives −2 V and +6 V, a meter with at most 0.1 mV of error reads the jack with a 100 kΩ load, and two numbers go to flash.
4. IN gets 0 V and +5 V from the calibrated OUT through a cable. Two more numbers.
5. For P145-B the same meter reads INDEX at step 0 and step 23. For each dial and fader both ends are stored.

## Boards and power

The front board carries jacks, controls and their followers. The engine board carries the bus header, +REF, processor and both converters. The two matched arrays sit beside their amplifiers, away from the switching converter of the processor, and the ground of both arrays returns to the ground pin of the DAC. The connectors carry only buffered voltages and logic.

The largest version needs 46 mA from +12 V and 26 mA from −12 V by calculation. The fuse holds 120 mA at 50 °C, and 80 % of that is the limit here. Inrush, a shorted output and a hot case are not tested.

## Before anyone builds one

Hardware tests are NOT RUN. In this order:

1. Supply with a current limit, no processor program: all rails, −2.5 V at OUT, triggers low.
2. DAC settings, then OUT at −2, 0, +5 and +6 V at 17, 32 and 47 °C, with 0, 1 and 10 nF at the jack. Reject above 2.5 mV.
3. IN from −2 to +6 V in 1 mV steps through ten note borders, both directions. Reject if a border moves by more than 6 cents from its calculated place.
4. ±12 V on every input, then with the supply off. Repeat step 2.
5. The test on each version page.
