# How the five quantizers work

Dated 2026-12-31. **Physical hold. Hardware tests NOT RUN.** There is no firmware, no board and no measurement. The numbers here are calculated from data sheets, and the note choice was tried only as a [Python model](notes.py) with [offline tests](test.py). The [version pages](README.md) hold the patch, controls, connectors, currents and the rejecting test of each instrument.

## The shared hardware, from jack to jack

| Step | Circuit | Why |
| --- | --- | --- |
| Pitch input | 1 MΩ load, 4.7 kΩ, low-leakage clamp, follower on the front. 51 kΩ over 51 kΩ, follower, 1 kΩ and 10 nF at the ADC pin | 0…5 V becomes 0…2.5 V. The second follower drives the small ADC input impedance |
| Signed CV | 51 kΩ from the jack, 51 kΩ from +REF, 51 kΩ and 100 kΩ to ground | −5…+5 V becomes 0…2.85 V, zero lies at 1.42 V |
| Reference monitor | The same divider as a pitch input, fed from +REF | The reading is divided by this one, so a drift of the 3.2 V supply drops out |
| Dials and faders | Follower, 20 kΩ over 20 kΩ, 10 nF, Schottky clamp | The track runs on +REF, the same as the monitor |
| Gate input | Comparator with 1.83 V and 1.33 V thresholds, then 4.7 kΩ and 10 kΩ to the GPIO | 5 V collector becomes 2.58 V. The low source resistance also stays below the 8.2 kΩ that erratum RP2350-E9 asks for |
| TRIG plug sense | The switched contact of the jack gets 1 MΩ to 3V2. An empty jack ties it to the 100 kΩ load | 0.29 V empty, 3.2 V plugged. No extra switch on the panel |
| Processor | RP2354B at 48 MHz, 1 ms frames, 64 readings per pitch input and frame | A choice between notes does not need an external converter |
| Pitch output | 16 bit DAC with 0…2.5 V, 1 kΩ and 10 nF, gain of four in one resistor array, then the shared tip-sensed driver | All voices use one reference and change together |
| Pulse or level output | GPIO, 10 kΩ to ground, gain 1.55 | 4.97 V at the tip |

The array has four 10 kΩ elements. One goes from the summing node to ground, three in series form the feedback. All four sit on one ceramic, so they warm up together. This is the reason for the array: separate 0.1% resistors with 25 ppm/K can move by 7 cents at 8 V over 20 K.

### Setting the converter

The supply is 3.2 V. At this supply the data sheet limits the undivided internal reference to (VDD − 0.2) / 2 = 1.5 V. The 2.5 V reference must therefore be halved, and a buffer gain of two gives 2.5 V again at full scale. On the DAC80504 pins 8 (GAIN) and 10 (REFDIV) are tied to 3V2 for this. Pin 9 (RSTSEL) is tied to ground, so all outputs start at zero.

P154-B needs five pitch outputs and uses the DAC80508. This part has no GAIN, REFDIV or LDAC pin. The GAIN register sets both factors, the SYNC register puts all channels into synchronous mode, and one write to TRIGGER updates them together. Its Z variant also starts at zero.

Unused channels are powered down by register. After each write the registers are read back through SDO. A wrong value or a reference reading outside 2.4…2.6 V stops new choices, and the voices keep their voltage.

### GPIO

| Net | Pin | Net | Pin |
| --- | --- | --- | --- |
| SCLK, SDI, SDO | GP10, GP11, GP12 (SPI1) | MINOR | GP7 |
| CS | GP13 | BELOW | GP9 |
| LDAC | GP14, not on P154-B | TRIG | GP16 |
| ADC0…ADC6 | GP40…GP46, order on each version page | RESET, LAND or LATCH | GP17 |
| | | MOVE, MOVED or CLASH | GP18 |

Toggles are read every frame and must agree four times. A TRIG or RESET edge is stored by an interrupt, so a 0.1 ms pulse is enough.

## Reading and holding a note

```text
every 1 ms:
  for each pitch input: x = 60 × mean(64 readings) / reading of +REF × calibration      # semitones
  best = note with the smallest (distance to x + price)        # a tie takes the lower price, then the upper note
  if the held note is in the scale and its cost ≤ cost of best + 0.2: keep it
```

The credit of 0.2 semitone moves each border by 0.1 semitone, or 8.3 mV, to both sides. Zones of dials, faders and their CVs reach 12% of a zone past their borders. A held note that is not in a new key is dropped at once.

**Reading error.** The RP2350 data sheet gives 9.0 bit ENOB as a minimum, about 1.8 mV RMS at the pin or 3.6 mV at the jack. The mean of 64 readings lowers the random part. Its linearity table says "details to follow", so 5 mV at the jack is an allowance and not a limit from the maker. Together this is 21% of the way to a semitone border. A bad ADC code would move a border, never the pitch of the output.

**Changes that belong together.** A free-running choice must be the same in two frames before the converter gets it. NOTE and CHORD cables that step within 1 ms then cause one change. An input that never rests is taken after 5 ms. In trigger mode the wait of 1 ms after the edge does the same job.

**Pulses.** The tip driver has a time constant of 0.1 ms. After 2 ms even a 10 V step has settled to 0.2 mV. Only then MOVE and MOVED rise or CLASH changes. Pulses last 5 ms and fall at the next change, so each move has its own edge.

## Pitch error

Linear worst-case sum per output after a two-point calibration at operating temperature:

| Cause | Per kelvin | At 8 V and 10 K |
| --- | --- | --- |
| Left by the calibration and its meter | | 1.00 mV, assumed |
| Converter linearity and rounding | | 0.23 mV |
| Array, two elements against each other | 7.5 ppm | 0.60 mV |
| Reference | 5 ppm, maximum | 0.40 mV |
| Converter offset and gain | 14 µV, typical only | 0.14 mV |
| Amplifiers | 12.5 µV | 0.13 mV |
| **Sum** | | **2.5 mV, 3.0 cents** |

Each version page repeats the sum for its own highest note and gives the error between two outputs, where the reference drops out. The array may change its ratio by 0.05% in 1000 h at rated power. Here it carries less than 2% of that power, but its maker gives no smaller figure for this case. That is a reason to calibrate again after burn-in.

## Processor time and memory

| Study | Work per choice | Estimate at 48 MHz | State |
| --- | --- | --- | --- |
| P151 | 37 notes, four table reads | 0.13 ms | < 200 bytes |
| P152 | 37 roots and 38 priced notes | 0.19 ms | < 300 bytes |
| P153 | 37 roots and up to 32 voicings with seven numbers | 0.33 ms | < 400 bytes |
| P154 | 37 roots, three additions | 0.15 ms | < 200 bytes |
| P155 | 37 leads and up to 43 partners | 0.25 ms | < 300 bytes |

ADC time per frame is 2 µs × (64 × 4 + 16 × 5) = 0.67 ms at most, and the DMA writes it into a buffer of 1.4 kB beside the choice. These are counts by hand at about 200 cycles per candidate. They need a cycle count on silicon.

## P151

```text
root = nearest scale note to IN
chord = scale notes at root + 0, 2, 4 (and 6) degrees
for each border below SPREAD: raise the next voice in (THREE, FIVE, THREE, FIVE) by 12
    with SEVEN: (THREE, FIVE, SEVEN, THREE, FIVE, SEVEN)
```

ONE never moves, so SPREAD can be played during a note without losing the bass. Each border changes one voice, and the fader has the same effect on every chord.

* Rejected: true inversions with SPREAD. They change which note is lowest, and P153 already does that.
* Rejected: a continuous spread that crossfades voltages. Between two octaves the voice would be out of tune.
* Rejected: dropping every second voice at one border. Two jumps at the same place hide the single voice.

## P152

```text
root = nearest scale note to CHORD;  chord = root + 0, 2, 4 degrees;  ninth = root + 1 degree
other = 0 → 2.5 semitones over the lower half of STRICT;  second = 0 → 2.5 over the upper half
price = 0 for chord notes, second for the ninth, other for the rest;  a full price removes the note
OUT = cheapest note near NOTE;  BASS = root;  THIRD = root + 2 degrees
```

The fader is continuous because the borders wander with it. Over a C chord F is normally taken between 0.5 semitone below and 1 semitone above itself. At a price of 0.5 semitone this shrinks to 0.25 and 0.75, and at 1 it is gone, because E is only a semitone away. Notes with at least a whole tone on both sides last until a price of 2. So the scale thins out note by note. Three rests at 0, 50 and 100% give the pure cases.

LAND sets both prices to full while high. After its fall the landed note is kept until NOTE leaves the place where it was at the fall by half a semitone, or until the chord root changes. The comparison uses the last inputs *under* LAND, so a new note that arrives together with the fall is played.

* Rejected: weights that multiply the distance. A note at distance zero would then always win, and STRICT could never reach "chord only".
* Rejected: a random choice between chord and scale notes. The same phrase would sound different each time without the player asking for it.
* Rejected: MOVE on every change of the chord. A drum on MOVE should mark the melody.

## P153

```text
candidates = all V1 < V2 < V3 in 0…7 V with the three chord notes, V3 − V1 ≤ 16 semitones
choose the smallest of (distance of the mean outside centre ± 6,
                        sum of what each jump exceeds REACH,
                        0 if V1 is the root else 1,
                        total movement, largest jump, distance of the mean from the centre, notes)
RESET: close root position nearest to the centre
CENTER: before each choice the working centre moves up to 3 semitones towards the dial
```

**REACH needed one more rule.** The first idea was a limit for the jump of each voice, with the smallest total movement as the only aim. That limit does almost nothing. In C major the smallest total movement needs no jump over 3 semitones from a close chord and none over 4 in a walk of 400 chords. All settings from 4 upward then give the same chords. REACH now buys something: a longer reach allows V1 to look for the root. In a walk of 400 chords the root is in V1 for 32% of them at REACH 2, 80% at 5 and all at 10. The mean total movement grows from 3.6 to 6.9 and 8.8 semitones. The control and its name stay as they were.

**The register comes first.** With REACH before the register the chords drift. In the loop C, F, G, C at REACH 2 the mean climbed by 32 semitones in 8 rounds. With the register first it stays inside 3 V ±0.5 V. The price is that a jump may exceed a REACH of less than 7 semitones when the chord stands at the edge of the register. At REACH 2 this was 3.5% of 3000 random chords, and the largest jump was 4 semitones.

Voices never cross. For equal voices the sorted pairing also has the smallest total movement, so nothing is lost. A repeated chord keeps its voicing until the centre moves.

* Rejected: search with a memory of several chords ahead. The player has not given them yet.
* Rejected: four voices. The fourth note doubles one of the three and makes parallel octaves, which this study wants to avoid.

## P154

```text
d = degree of the nearest scale note to IN, plus SHIFT × 7 per volt
ROOTV = note(d);  Vn = note(d + ADDn);  TOP = highest of V1, V2, V3
while a note is above 8 V: subtract 7 degrees;  below 0 V: add 7 degrees
LATCH high: keep all outputs, ignore inputs and controls
```

All additions happen in scale degrees, so the result never needs a second quantizer. Changing MINOR recolours the whole chord while the fingers rest.

* Rejected: additions in semitones. Three parallel major chords are one fixed sound, and most of them leave the key.
* Rejected: LATCH as an analog hold of four voltages. It droops, and the voices would drift apart.
* Rejected: separate root for each voice. That is three small quantizers and not a chord.

## P155

```text
ONE = nearest scale note to LEAD
list = intervals of the present SWEET zone, measured from the lower to the upper note, without octaves
BELOW or ABOVE: move MATE by octaves to that side, then drop partners on the other side
TWO = nearest scale note to MATE whose interval is on the list
CLASH = |TWO − MATE| > 1 semitone
```

| Zone | Allowed distances in semitones |
| --- | --- |
| 1 | all twelve |
| 2 | 0, 2, 3, 4, 5, 7, 8, 9, 10: no semitone, tritone or major seventh |
| 3 | 0, 3, 4, 5, 7, 8, 9: thirds, fourth, fifth, sixths |
| 4 | 0, 3, 4, 7, 8, 9: without the fourth, as in strict two-voice writing |
| 5 | 0, 7: fifth and octave |

Each list is a part of the one before, so raising SWEET only takes partners away. Distances count from the lower note. C with F above it is a fourth and leaves in zone 4. C with F below it is a fifth and stays.

* Rejected: beating or roughness calculated from frequencies. It depends on the waveform, which the module does not know.
* Rejected: moving LEAD as well. One melody must be reliable, or the player cannot lead.
* Rejected: a "clash" that compares ONE with MATE. It would fire on every wide interval. The size of the correction says what the module changed.

## Parts that were compared

| Part | Decision |
| --- | --- |
| DAC80504RTET, DAC80508ZRTER | Taken. One reference for all voices, zero at reset, readback. The JLCPCB codes C2862796 and C2679499 were read on 2026-12-31 |
| ACASA1002U1002P1AT | Taken, JLCPCB C1731082. The listing showed no stock on that day. A discrete set needs 5 ppm/K parts for the same result |
| DAC80502, already used in C14 | Two outputs. Two chips would have two references that drift apart |
| ADS8866, already used in C14 | 16 bit input conversion. Here it only decides between notes 83 mV apart, so the internal ADC is enough |
| 5 V supply for the converter | The available UA78L05 has ±4% tolerance and shares the gate supply. Halving the reference makes the 3.2 V supply sufficient |
| OPA4191 for the output stages | Its lower current is used for tracks and plug sense. The pitch path keeps the OPA4197 that central already knows |

## What is still open

* The ADC linearity of the RP2350 has no published limit. Measure the note borders on hardware before the 0.1 semitone credit is final.
* Converter offset and gain drift are typical values.
* The assembly route is open for every part, as in the other prototype groups.
* A hung processor leaves the last voltages standing. The watchdog can restart it, and the tips then go to 0 V. This was not modelled.
* Nobody has heard these instruments. Whether REACH and STRICT feel right in the hand is a question for a first firmware.

## Sources

* [RP2350 data sheet](https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf), chapter 12.4, Tables 1683 and 1685, erratum RP2350-E9
* [DAC80504, SBAS871C](https://www.ti.com/lit/ds/symlink/dac80504.pdf) and [DAC80508, SLASEL1D](https://www.ti.com/lit/ds/symlink/dac80508.pdf), pin tables, electrical characteristics, reference and register chapters
* [Vishay ACAS AT, 28770](https://www.vishay.com/docs/28770/acasat.pdf), revision 15 June 2026, pages 1 to 3
* [OPA4197, SBOS737C](https://www.ti.com/lit/ds/symlink/opa4197.pdf), electrical characteristics
* REF5050AIDGKR: central's own [record](../../.claude/skills/component-ti-ref5050aidgkr/SKILL.md). The direct link `ref5050.pdf` at TI answered 404 on 2026-12-31
