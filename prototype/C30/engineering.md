# Design notes

**Physical hold. Hardware, listening, assembly and timing tests NOT RUN.** There is no program and no board. [notes.py](notes.py) holds the decisions, [sums.py](sums.py) the arithmetic, and [test.py](test.py) checks both.

## The output decides the tuning, the input only decides the borders

A quantizer reads a voltage only to choose a note. If the reading is 20 cents wrong, a border lies 20 cents beside its place, but the note at OUT is as exact as before. So the money goes to OUT.

* **OUT** has a 16-bit converter with its own reference and four 0.1 % resistors.
* **IN of P146, P147 and P148** uses the converter inside the processor. 40 cents of error are needed before a wrong semitone sounds: 50 cents to the border minus 10 cents of hysteresis. ±25 cents are allowed to the converter.
* **IN of P149 and P150** uses a separate 16-bit converter. In P149 the borders are the instrument. In P150 the fast part of IN comes out again at OUT.

## Pitch error, all parts at their worst

After calibration at 0 V and 5 V, within ±10 K of the calibration temperature, at 5 V. Resistor limits come from the central record of the YAGEO RT series, the others from the sheets in [research.md](research.md).

| Cause | Cents |
| --- | --- |
| Four output resistors, 25 ppm/K each, in the worst directions | 1.87 |
| DAC reference, 5 ppm/K | 0.32 |
| REF5050 in the offset arm, 8 ppm/K | 0.03 |
| DAC offset drift, 2 µV/K, typical value only | 0.06 |
| DAC gain drift, 1 ppm/K, typical value only | 0.06 |
| Two OPA4197, 2.5 µV/K | 0.11 |
| DAC linearity, 1 LSB at the note and 1 LSB from the end points | 0.23 |
| Rounding | 0.06 |
| Calibration meter, 0.1 mV | 0.12 |
| **Sum** | **2.86** |

The target of ±3 cents fits with little room. At lower notes the resistor term shrinks with the voltage: 1.0 cent at 2.5 V. Not in the sum:

* Input current of the output amplifier through the 100 kΩ sense resistor. It is 20 pA at most at 25 °C, which is nothing. TI gives ±15 nA for −40…125 °C and this package, which would be 1.8 cents. There is no limit for 40 °C. It has to be measured.
* Aging. TI gives 20 ppm typical for the DAC output over 1900 hours, about 0.1 cent.
* Uneven warming of the four resistors. They must sit side by side, away from the regulator.

## Shared circuit

**Output stage.** OUT = D × 2.564 − 0.295 V with D from 0 to 2.5 V. The stage reaches below 0 V, so calibration can correct both ends and a bend of −50 cents under the lowest C is possible. The driver senses the jack tip behind its 1.5 kΩ, so a 100 kΩ load does not detune.

**DAC setting.** On 3.2 V the internal 2.5 V reference is only allowed with the reference divider on (REF-DIV 1) and the output gain at two (BUFF-GAIN 1). With the divider off, the limit is half of the supply minus 0.2 V, 1.5 V, and 2.5 V would break it. In that case the reference alarm of the DAC pulls both outputs to 0 V. The sheet sets REF-DIV 0 after power-up, so the DAC waits in this alarm until register 4 gets 0103h. That write comes before the first note.

**Tracks.** All faders and dials hang on TRACK, 3.0 V made from the 5 V reference. The processor converter reads TRACK as well, and every position is the ratio of two readings. The converter supply cancels. All converter pins have the same source resistance of about 2.2…2.4 kΩ for the same reason: a load of 100 kΩ at the pin, the worst case in the RP2350 sheet, then costs all channels the same 2 %.

**Faders.** The lamp amplifier holds the lamp foot on the wiper voltage. The converter reads the lamp foot. One amplifier does both jobs and the lamp shows the voltage that is really used. The parts lists describe an upright fader, terminal 1 at ground and 3 at TRACK. The compact fronts of P149 (TWO, FIVE) and P150 (KEEP) mount a fader turned by 180°. There terminal 3 goes to ground and 1 to TRACK, so that up stays more.

**MOVE.** A TMUX6112 switch puts the 5 V reference on the output driver for 2 ms. A 4.7 kΩ resistor keeps the switch line low while the processor is in reset. The RP2350 pin leakage of 120 µA (erratum E9) makes 0.56 V there, under the 0.8 V limit.

**Gates.** SWAP, MARK, CLEAR and FREEZE switch on at 1.81 V and off at 1.49 V. They accept ±12 V.

**Power-up.** TRACK rises before the 3.2 V supply. Each converter pin then gets at most 1.4 mA through its resistor. The order has to be checked on hardware, all eight pins together.

## Timing

One tick is 1 ms. The machine is the same in all five studies.

```text
every 1 ms:
  if waiting:                 count on, MOVE is high from 2 ms to 4 ms, idle again at 5 ms
  if idle:
    want = choose(present note)          study specific
    if want was also the last answer and want differs from the present note:
      write the DAC, start waiting       never before the first note has been set
```

* New pitch first, MOVE 2 ms later. The output filter (1 kΩ, 10 nF) and the cable settle in under 0.2 ms, so 2 ms leaves room for an oscillator that follows slowly.
* Two equal answers in a row are needed. A voltage that crosses a note in under 1 ms does not play it.
* At most 200 notes per second. Faster changes at IN are not queued. The machine takes what is there when it is idle again.
* A sample window of 1 ms and two decisions give 1.1…3.1 ms from IN to OUT, plus 2 ms to MOVE.

## Rules for notes

* **Hysteresis.** A sounding note is left 10 cents past the border, less where two notes are closer than 80 cents. Noise up to ±9 cents does not chatter. The test runs the same noisy line without hysteresis and gets a burst of triggers.
* **Exact tie.** The sounding note stays. If no note sounds yet, the lower one is taken.
* **Changed scale or root.** If the sounding note is still allowed, it stays, even if IN is now nearer to another one by less than the hysteresis. If it is no longer allowed, the nearest allowed note is played with one MOVE.
* **Limits.** Below 0 V the lowest allowed note plays, above 5 V the highest. OUT never leaves 0…5 V except by a bend or by vibrato.
* **ROOT** has twelve equal zones without clicks. A zone is left 1.2 % of the travel past its line.
* **MINOR** is the natural minor scale. The switch is up for MINOR, its contact is open and the pin reads high. SEVEN and SLIDE work the same way. The upper position is always the one with the name of the switch, open and high.

## Processor

48 MHz gives 48 000 cycles per tick. Counted by hand, not measured:

| Work | Cycles | Where |
| --- | --- | --- |
| Average 64 readings of IN and 16 of TRACK, moved by DMA | 700 | P146, P147, P148 |
| One reading and scaling of every dial and fader | 600 | all |
| Build the note list and search it | 1500 | all |
| Two DAC words at 4.5 MHz | 600 | all |
| Gates, switches, watchdog | 400 | all |
| Border division, five notes | 1400 | P149 |
| 10 passes of filter, jump gate, KEEP and both DAC words | 13 000 | P150 |

That is 8…11 % of one core, and about 31 % for P150. RAM is 12 kB with buffers and stack, 14 kB for P150. Calibration needs 64 bytes in flash.

## Calibration

1. Warm up for 20 minutes. Turn the unit to the calibration mode over the service header.
2. Write two DAC codes and measure OUT at 0 V and 5 V with a meter good to 0.1 mV and with 100 kΩ load. Store gain and offset.
3. Feed 0 V and 5 V to IN and store both readings. In P147 repeat for HEAR.
4. For signed inputs (B-CV, A-CV, K-CV) store the reading of the open jack as zero.
5. Check 1, 2, 3 and 4 V at OUT. More than 0.5 cents beside the straight line means a fault.

## P146

```text
list = notes that differ between A and B, in the order ♯4 ♭2 ♭6 ♭7 ♭3 7 6 2 4 3 5
step = zone of (BLEND + B-CV/5 V) out of len(list) + 1
scale = A with the first `step` notes of list exchanged
want  = nearest note of scale + ROOT
```

The order is a choice. Colour notes change first, the third and the fifth last, so the chord under the melody stays readable for as long as possible. Between ♭3 and 3 there can be a mixture with both thirds. This is wanted: it is the blue spot of the fader.

The eight scales run from dark to bright: Phrygian, natural minor, Dorian, minor pentatonic, major pentatonic, Mixolydian, major, Lydian. All of them hold the root, so a drone on ROOT is never wrong.

**Rejected.** (1) Choosing A or B at random with BLEND as chance: easy, but a held note would change under the hand, and equal positions would sound different. (2) Mixing the two output voltages: gives pitches between the notes. (3) Moving in the order of the notes from C upward: the third would flip before the colour notes and the fade would sound finished after its first quarter.

## P147

```text
MARK edge: wait 2 ms, note = nearest semitone of HEAR
           CLEAR edge in the same window? empty the memory first
           FREEZE high at the end of the window? do nothing
           else put note at the front, remove its older copy
scale = the first KEEP notes of the memory          B: drop notes older than FADE, never the newest
memory empty: switch IN to OUT, no MOVE
else:         want = nearest note of scale in any octave
```

With an empty memory OUT is **not** quantized. The other choice was a chromatic scale. The wire was chosen because one can hear at once that nothing has been learned yet, and because the first MARK then makes a clear difference. The direct path carries the offset of three amplifiers, at most 0.3 mV or 0.4 cents.

KEEP counts different notes, not MARK pulses. A repeated note only becomes young again. The memory always holds the last twelve, so KEEP can be pulled down and up again without loss.

**Rejected.** (1) Learning without MARK from any note that stays longer than 50 ms: a slow glide would fill the memory. (2) Counting how often a note was played: it takes long to change key, and the hand cannot predict which note leaves. (3) Writing the memory to flash: the module should start empty like a session.

## P148

```text
base = nearest equal-tempered note of the scale (+ ROOT)      only this can make a MOVE
bend = 50 cents × dial (dead zone ±5 % around the click)
depth = 0 below 3 % of AMOUNT, then 0…1
SEVENq high: seven notes. If two neighbours come closer than 30 cents, both give way equally
OUT = base + bend × depth, moving at most 1 cent per ms while a note is held
```

The bent notes are not used for the choice of the note. If they were, turning a dial could change the melody. A turned dial moves the pitch of the sounding note smoothly and is not a new event.

The five notes are 1, 2, 3, 5 and 6 of the major scale. With SEVENq high the scale also has 4 and 7, so the five dials keep their notes when the switch is thrown. The panel prints 1ST, 2ND, 3RD, 5TH, 6TH, 4TH, 7TH. A plain number DEG4 would sit beside the fifth and mislead.

The accuracy of a bend is lower than that of the note: ±2 cents at full bend, from the pot and the processor converter. Bends are set by ear against a second voice. In the click the bend is exactly zero.

**Rejected.** (1) A ratio table (just intonation) with a selector: exact, but it is a menu. (2) ±100 cents: neighbours could swap places. (3) Adding the bends in analog after a coarse DAC: seven more resistors with their own drift for no gain.

## P149

```text
weight = fader, 0 below 2 %, on again above 3 %               A: ONE += PULL × 0.8 per volt
between neighbours p and q (d cents apart): border = p + d × weight(p) / (weight(p) + weight(q))
inside its zone a note stays. It is left HYST past the border,
      but never more than a quarter of the narrower share there
all weights 0: keep the last note
NEAR = distance from IN to the nearest border, 1 V per semitone, up to 5 V
```

Each gap is shared by its two notes without rest. The gaps are the octave, so the zones add up to exactly 1200 cents for every position of the faders. The test proves this with fractions.

If one fader is at zero, its note leaves and its two neighbours meet. If only one fader is up, its zone is the whole octave and the module plays octaves. With all faders down there is nothing to choose, so the last note stays and MOVE is quiet.

A note at 3 % beside a note at 100 % is still 35 cents wide if both share the octave alone, and 6 cents at each border of a whole tone. That is thinner than the noise of many sources. It is meant for slow voltages.

**Rejected.** (1) Chance per note as in a probability sequencer: the same voltage would give different notes, so a line could not be repeated. (2) Zones in cents set by each fader: five numbers that must add up to 1200 make the last fader useless. (3) Widening the hysteresis with the fader: two borders for one place, and slow lines would sound late.

## P150

```text
10 000 times per second:
  if |IN − slow| > 75 cents: for 3 ms slow follows IN directly
  else slow = two equal low-pass poles at SPLIT
  fast = IN − slow
  OUT  = note + KEEP × fast          WARP = 1 V per semitone of fast
once per millisecond: want = nearest note for slow
```

**Delay.** With KEEP at 0 this is a plain quantizer with a delay. For steps above 75 cents the note sounds within 2.1 ms. A smaller drift goes through the filter and reaches half its size after 33 ms at SPLIT 8 Hz, 134 ms at 2 Hz and 534 ms at 0.5 Hz.

**Vibrato.** 6 Hz with ±30 cents leaves ±3 cents in the slow part at SPLIT 2 Hz and ±19 cents at 8 Hz. With 200 cents between two notes the border is far away. In the model no MOVE appears for centres from −40 to +40 cents beside the note, at 0.5, 2 and 8 Hz. The fast part comes back a little too large, by up to 15 % at 4 Hz SPLIT, because the filter also turns the phase.

**Why the jump gate.** Without it a melody step of an octave would pass through the slow filter. The fast part would be a big spike at OUT, and the note would arrive late. The gate is set at 75 cents, more than the vibrato and less than the 100 cents of a semitone.

**SLIDE.** It works while SLIDEq is high, lever up. The mean of IN over 160 ms, almost one vibrato period, is compared with the mean 80 and 160 ms earlier. 40 cents in one direction open the glide, a slope under 125 cents per second closes it. While it is open OUT follows IN. The first quarter second is always in steps.

**Limits to say aloud.** Vibrato wider than ±70 cents is taken for melody. Glides slower than 250 cents per second stay stepped with SLIDE on. A trill of a whole tone is melody, not vibrato.

**Rejected.** (1) An analog filter for SPLIT: two matched dual capacitors and a tracking circuit, and the jump gate would need a switch across them. (2) Taking the pitch at the start of a note only: needs a gate, and a voice has none. (3) A fixed 3 Hz split: too slow for a fast line, too fast for a slow glissando.

## What to test first

1. Pitch error at 13 notes, 15 °C and 35 °C, against the 2.86 cents. This can end all five studies.
2. The curve of the processor converter over 0…2.5 V against the ±25 cents. If it is worse, P146, P147 and P148 need the ADS8866 of the other two.
3. OUT with 0, 1 and 10 nF of cable for ringing at a step of 5 V.
4. The order of the supplies and the current into the unpowered converter pins.
5. The sum of the rails with all lamps lit. The estimate is 58…71 mA on +12 V and 25…32 mA on −12 V.
