# PCB tiles, P151 to P155

**Physical hold. Hardware tests NOT RUN.** These are small routed tiles for a part of each circuit, not finished PCBs.

A chord quantizer measures a voltage, thinks in whole notes and gives exact voltages back. The tiles follow
that way: `in` is the path from the jack to the ADC pin, `out` is the path from the DAC pin to the jack, and `own` is
what the version adds. The gain of four at each output is one resistor array. The generator has no array, so its pins
are test points and the most important ratio of the module is not visible as copper.

| Version | Tiles, mm | Resistors | Capacitors | All fitted parts | Test points |
| --- | --- | --- | --- | --- | --- |
| [P151-Core](P151-Core/map.json) | in 22 × 25.5 · out 19 × 29.5 · own 27 × 31 | 18 / 62 | 5 / 69 | 23 / 194 | 33 |
| [P151-A](P151-A/map.json) | in 22 × 25.5 · out 19 × 29.5 · own 19 × 29.5 | 13 / 66 | 7 / 72 | 20 / 205 | 31 |
| [P151-B](P151-B/map.json) | in 22 × 25.5 · out 19 × 29.5 · own 22 × 25.5 | 16 / 69 | 5 / 70 | 21 / 205 | 31 |
| [P152-Core](P152-Core/map.json) | in 22 × 25.5 · out 19 × 29.5 · own 19 × 29 | 14 / 56 | 5 / 63 | 19 / 177 | 28 |
| [P152-A](P152-A/map.json) | in 22 × 25.5 · out 19 × 29.5 · own 27 × 17 | 15 / 65 | 4 / 67 | 19 / 198 | 27 |
| [P152-B](P152-B/map.json) | in 22 × 25.5 · out 19 × 29.5 · own 19 × 29.5 | 13 / 60 | 7 / 66 | 20 / 186 | 31 |
| [P153-Core](P153-Core/map.json) | in 22 × 25.5 · out 19 × 29.5 · own 19 × 29 | 14 / 67 | 5 / 70 | 19 / 203 | 28 |
| [P153-A](P153-A/map.json) | in 22 × 25.5 · out 19 × 29.5 · own 27 × 17 | 15 / 73 | 4 / 70 | 19 / 211 | 27 |
| [P153-B](P153-B/map.json) | in 22 × 25.5 · out 19 × 29.5 · own 22 × 8.5 | 11 / 69 | 5 / 71 | 16 / 208 | 24 |
| [P154-Core](P154-Core/map.json) | in 22 × 25.5 · out 19 × 29.5 · own 22 × 25.5 | 15 / 60 | 7 / 71 | 22 / 198 | 29 |
| [P154-A](P154-A/map.json) | in 22 × 25.5 · out 19 × 29.5 · own 27 × 17 | 15 / 69 | 4 / 75 | 19 / 219 | 27 |
| [P154-B](P154-B/map.json) | in 22 × 25.5 · out 19 × 29.5 · own 22 × 25.5 · own2 19 × 29.5 | 20 / 69 | 8 / 75 | 28 / 216 | 42 |
| [P155-Core](P155-Core/map.json) | in 22 × 51 · out 19 × 29.5 · own 19 × 29 | 19 / 56 | 6 / 63 | 25 / 177 | 37 |
| [P155-A](P155-A/map.json) | in 22 × 51 · out 19 × 29.5 · own 21 × 7 | 16 / 58 | 5 / 63 | 21 / 180 | 32 |
| [P155-B](P155-B/map.json) | in 22 × 51 · out 19 × 29.5 · own 22 × 25.5 | 21 / 63 | 6 / 64 | 27 / 188 | 40 |

Numbers are drawn / fitted. A test point stands for one pin of a fitted part that the generator cannot draw. It is not a part of the module and is not counted.

## What the tiles show

### P151-Core

- **IN to the ADC** (in). A wrong semitone starts here: half a cent of error is 0.4 mV at the jack. Two equal 0.1% resistors halve IN.
- **THREE from the DAC to the jack** (out). THREE is the first voice that jumps when SPREAD rises. The step is an exact octave, 1.0000 V, or it beats.
- **TRIG and its plug sense** (own). With no cable the jack grounds a 1 MΩ line and the chord follows IN freely. With a cable it waits for TRIG.

### P151-A

- **IN to the ADC** (in). A wrong semitone starts here: half a cent of error is 0.4 mV at the jack. Two equal 0.1% resistors halve IN.
- **THREE from the DAC to the jack** (out). THREE is the first voice that jumps when SPREAD rises. The step is an exact octave, 1.0000 V, or it beats.
- **SEVEN as fourth voice** (own). The seventh has its own gain array and its own jack. DAC channel 3 was free in Core.

### P151-B

- **IN to the ADC** (in). A wrong semitone starts here: half a cent of error is 0.4 mV at the jack. Two equal 0.1% resistors halve IN.
- **THREE from the DAC to the jack** (out). THREE is the first voice that jumps when SPREAD rises. The step is an exact octave, 1.0000 V, or it beats.
- **S-CV input for SPREAD** (own). The 5 V reference lifts −5…+5 V above zero. The 100 kΩ resistor sets the end of the range.

### P152-Core

- **CHORD to the ADC** (in). CHORD must read as exactly as NOTE, because the weight of a note depends on both. NOTE has the same path.
- **OUT from the DAC to the jack** (out). OUT changes note at any time, so the 10 nF filter and the 22 pF set how clean the step sounds.
- **MOVE pulse** (own). 5 ms whenever OUT has changed to another note. A melody note that lands on the old pitch stays silent here.

### P152-A

- **CHORD to the ADC** (in). CHORD must read as exactly as NOTE, because the weight of a note depends on both. NOTE has the same path.
- **OUT from the DAC to the jack** (out). OUT changes note at any time, so the 10 nF filter and the 22 pF set how clean the step sounds.
- **LAND gate** (own). LAND brings the 5 V logic supply into this study. High means that only chord notes may win.

### P152-B

- **CHORD to the ADC** (in). CHORD must read as exactly as NOTE, because the weight of a note depends on both. NOTE has the same path.
- **OUT from the DAC to the jack** (out). OUT changes note at any time, so the 10 nF filter and the 22 pF set how clean the step sounds.
- **THIRD output** (own). The note between BASS and the fifth. It says if the chord is major or minor.

### P153-Core

- **CHORD to the ADC** (in). Only the chord root is measured. The three voices never feed back into this path.
- **V1 from the DAC to the jack** (out). V1 moves by REACH semitones at most, so its steps are small and offset is easier to hear than settling.
- **MOVED pulse** (own). 5 ms when at least one voice has changed. A trigger that repeats the chord gives no pulse.

### P153-A

- **CHORD to the ADC** (in). Only the chord root is measured. The three voices never feed back into this path.
- **V1 from the DAC to the jack** (out). V1 moves by REACH semitones at most, so its steps are small and offset is easier to hear than settling.
- **RESET gate** (own). RESET uses the second half of the comparator that TRIG already needs.

### P153-B

- **CHORD to the ADC** (in). Only the chord root is measured. The three voices never feed back into this path.
- **V1 from the DAC to the jack** (out). V1 moves by REACH semitones at most, so its steps are small and offset is easier to hear than settling.
- **CENTER dial to the ADC** (own). The dial gets a buffer and a divider. The whole turn moves the register through four octaves, 1…5 V.

### P154-Core

- **IN to the ADC** (in). One input drives four voices, so an error here moves the whole chord and stays inaudible inside it.
- **V1 from the DAC to the jack** (out). V1 to V3 leave on one LDAC edge in Core and A, on one register write in B. This is one of the equal rows.
- **Three ADD faders to the ADC** (own). Three equal rows for three fingers. Each zone is 0.5 V wide at the fader and half of that at the pin.

### P154-A

- **IN to the ADC** (in). One input drives four voices, so an error here moves the whole chord and stays inaudible inside it.
- **V1 from the DAC to the jack** (out). V1 to V3 leave on one LDAC edge in Core and A, on one register write in B. This is one of the equal rows.
- **LATCH gate** (own). While LATCH is high the outputs keep their voltage and the faders are free to move.

### P154-B

- **IN to the ADC** (in). One input drives four voices, so an error here moves the whole chord and stays inaudible inside it.
- **V1 from the DAC to the jack** (out). V1 to V3 leave on one LDAC edge in Core and A, on one register write in B. This is one of the equal rows.
- **SHIFT input** (own). SHIFT counts scale steps, seven per volt, so one step is 143 mV at the jack and 41 mV at the pin.
- **TOP output** (own2). The fifth output is why this version has an eight-channel DAC. TOP always repeats the highest voice.

### P155-Core

- **LEAD and MATE to the ADC** (in). Two melodies through two equal paths. Their difference decides, so equal errors cancel.
- **TWO from the DAC to the jack** (out). TWO is the corrected melody. It meets ONE at the ear, so both outputs need the same gain.
- **CLASH pulse** (own). High while TWO is more than a semitone away from MATE. 12.1 kΩ and 22 kΩ make 5.1 V from the 3.3 V pin.

### P155-A

- **LEAD and MATE to the ADC** (in). Two melodies through two equal paths. Their difference decides, so equal errors cancel.
- **TWO from the DAC to the jack** (out). TWO is the corrected melody. It meets ONE at the ear, so both outputs need the same gain.
- **BELOW switch** (own). The whole version is a switch, two resistors and one processor pin. The rest is a rule in the program.

### P155-B

- **LEAD and MATE to the ADC** (in). Two melodies through two equal paths. Their difference decides, so equal errors cancel.
- **TWO from the DAC to the jack** (out). TWO is the corrected melody. It meets ONE at the ear, so both outputs need the same gain.
- **S-CV input for SWEET** (own). The sum of S-CV and SWEET is made in the program, so the two never load each other.

## What is missing

Fitted parts that have no drawing at all, by kind. The remaining resistors and capacitors are listed in the [CSV files](../C31/README.md).

| Version | discrete | front | ic | inductor or special passive | mate | other | power |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P151-Core | 12 | 8 | 13 | 3 | 18 | 6 | 3 |
| P151-A | 12 | 9 | 13 | 3 | 20 | 7 | 3 |
| P151-B | 14 | 9 | 13 | 3 | 18 | 6 | 3 |
| P152-Core | 12 | 8 | 11 | 3 | 16 | 5 | 3 |
| P152-A | 13 | 9 | 13 | 3 | 20 | 5 | 3 |
| P152-B | 12 | 9 | 11 | 3 | 16 | 6 | 3 |
| P153-Core | 12 | 9 | 13 | 3 | 20 | 6 | 3 |
| P153-A | 13 | 10 | 13 | 3 | 20 | 6 | 3 |
| P153-B | 13 | 10 | 13 | 3 | 20 | 6 | 3 |
| P154-Core | 14 | 10 | 12 | 3 | 18 | 7 | 3 |
| P154-A | 15 | 11 | 14 | 3 | 22 | 7 | 3 |
| P154-B | 16 | 12 | 12 | 3 | 18 | 8 | 3 |
| P155-Core | 12 | 8 | 11 | 3 | 16 | 5 | 3 |
| P155-A | 12 | 9 | 11 | 3 | 16 | 5 | 3 |
| P155-B | 14 | 9 | 11 | 3 | 16 | 5 | 3 |

Land patterns are the generator's synthetic ones, not the package drawings. No solder mask, silkscreen, ground plane, thermal, DRC or fit check was made.

## Reproduce

```sh
python3 prototype/board-tools/build.py B31 --check
python3 prototype/board-tools/check.py B31
python3 prototype/board-tools/build.py B31 --check --zpg "$ZPG"
```

The first two need only Python. The last one replays every project twice with [zudo-pcb-gen](https://github.com/Takazudo/zudo-pcb-gen/tree/50c0b4ade712a6cbda04be6f52edb3fbbc8f4893) at `50c0b4ade712`. See the [tool guide](../board-tools/README.md).
