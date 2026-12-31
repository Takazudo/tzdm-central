# PCB tiles, P156 to P160

**Physical hold. Hardware tests NOT RUN.** These are small routed tiles for a part of each circuit, not finished PCBs.

Fifteen generator projects, one for each version. Every version has the input that decides when or what it plays, the pitch output with its reference, its triggers, and a tile of its own. Core's own tile shows the controls that make the study what it is. The own tile of A and B shows only what that version adds, so their other Core controls are not drawn again.

* The pitch output is the same circuit in all fifteen. Compare the `in` and `own` tiles to see the difference between studies.
* All of `ratio` appears as eight test points, because the generator has no resistor array. Pins 1-8 are the feedback element, 2-7 and 3-6 go to ground, 4-5 goes to the reference.
* Pins of the DAC, amplifiers, comparators, arrays, faders, dials and three-pin diodes are numbers from their datasheets. A test point on the processor, a board connector or the BAV199 clamp has the net name in place of a number.
* The dividers and filters of the converter are on the engine board of the module. Here they sit next to the front parts that feed them, so the path can be read in one picture. The connector between the boards is left out.

| Version | Tiles, mm | Resistors | Capacitors | All fitted parts | Test points |
| --- | --- | --- | --- | --- | --- |
| [P156-Core](P156-Core/map.json) | in 34.9 × 8.5 · out 34.9 × 21.2 · hit 26.6 × 17 · own 34.9 × 17 | 23 / 40 | 7 / 43 | 30 / 127 | 49 |
| [P156-A](P156-A/map.json) | in 34.9 × 8.5 · out 34.9 × 21.2 · hit 26.6 × 17 · own 34.9 × 17 | 26 / 47 | 6 / 45 | 32 / 140 | 50 |
| [P156-B](P156-B/map.json) | in 34.9 × 8.5 · out 34.9 × 21.2 · hit 26.6 × 17 · own 34.9 × 17 | 25 / 46 | 6 / 44 | 31 / 138 | 48 |
| [P157-Core](P157-Core/map.json) | in 34.9 × 25.5 · out 34.9 × 21.2 · hit 26.6 × 8.5 · own 34.9 × 17 | 23 / 41 | 7 / 43 | 30 / 128 | 50 |
| [P157-A](P157-A/map.json) | in 34.9 × 25.5 · out 34.9 × 21.2 · hit 26.6 × 8.5 · own 34.9 × 14.2 | 24 / 46 | 6 / 46 | 30 / 143 | 49 |
| [P157-B](P157-B/map.json) | in 34.9 × 25.5 · out 34.9 × 21.2 · hit 26.6 × 8.5 · own 34.9 × 17 | 25 / 47 | 6 / 46 | 31 / 142 | 49 |
| [P158-Core](P158-Core/map.json) | in 34.9 × 17 · out 34.9 × 21.2 · hit 26.6 × 8.5 · own 34.9 × 17 · own2 34.9 × 17 | 24 / 50 | 9 / 46 | 33 / 151 | 54 |
| [P158-A](P158-A/map.json) | in 34.9 × 17 · out 34.9 × 21.2 · hit 26.6 × 8.5 · own 18.5 × 4 | 17 / 52 | 6 / 46 | 23 / 154 | 39 |
| [P158-B](P158-B/map.json) | in 34.9 × 17 · out 34.9 × 21.2 · hit 26.6 × 8.5 · own 34.9 × 17 | 25 / 60 | 7 / 49 | 32 / 169 | 49 |
| [P159-Core](P159-Core/map.json) | in 34.9 × 25.5 · out 34.9 × 21.2 · hit 26.6 × 8.5 · own 34.9 × 17 | 24 / 45 | 9 / 45 | 33 / 140 | 55 |
| [P159-A](P159-A/map.json) | in 34.9 × 25.5 · out 34.9 × 21.2 · hit 26.6 × 8.5 · own 34.9 × 8.5 | 25 / 50 | 7 / 48 | 32 / 152 | 52 |
| [P159-B](P159-B/map.json) | in 34.9 × 25.5 · out 34.9 × 21.2 · hit 26.6 × 8.5 · own 34.9 × 17 | 27 / 52 | 7 / 48 | 34 / 154 | 56 |
| [P160-Core](P160-Core/map.json) | in 34.9 × 25.5 · out 34.9 × 21.2 · hit 26.6 × 8.5 · own 34.9 × 25.5 | 26 / 45 | 10 / 48 | 36 / 145 | 60 |
| [P160-A](P160-A/map.json) | in 34.9 × 25.5 · out 34.9 × 21.2 · hit 26.6 × 8.5 · own 34.9 × 17 | 27 / 50 | 7 / 48 | 34 / 152 | 57 |
| [P160-B](P160-B/map.json) | in 34.9 × 25.5 · out 34.9 × 21.2 · hit 26.6 × 8.5 · own 34.9 × 17 | 29 / 54 | 6 / 48 | 35 / 157 | 57 |

Numbers are drawn / fitted. A test point stands for one pin of a fitted part that the generator cannot draw. It is not a part of the module and is not counted.

## What the tiles show

### P156-Core

- **IN through SPAN** (in). IN feeds the top of the SPAN fader. Three arms lift what SPAN lets through into 0…3.2 V, negative voltages too.
- **Pitch output** (out). The fastest run has 25 ms for each note. The 1 nF from driver to minus settles with 0.1 ms, so no note slides into the next.
- **HIT and TURN** (hit). Two equal drivers. HIT marks every note of the run, TURN only the first one after the run has changed direction.
- **SPEED and ROOT and the SPAN lamp** (own). SPEED sets how long each note lasts. The SPAN lamp works from IN itself and not from 3V2, so it shows the climb that the run follows.

### P156-A

- **IN through SPAN** (in). Same circuit and copper as P156-Core.
- **Pitch output** (out). Same circuit and copper as P156-Core.
- **HIT and TURN** (hit). Same circuit and copper as P156-Core.
- **CLK in place of SPEED time** (own). One waiting note for each clock. With no cable, the processor sees its own probe signal through 10 kΩ and the switch contact, and SPEED keeps the time.

### P156-B

- **IN through SPAN** (in). Same circuit and copper as P156-Core.
- **Pitch output** (out). Same circuit and copper as P156-Core.
- **HIT and TURN** (hit). Core's two drivers. HIT now stays high for the whole note, so GAP is heard as a rest.
- **GAP and IDLE** (own). GAP puts silence after each note and has no lamp. IDLE goes high when the run has landed and no note waits.

### P157-Core

- **CLK and RESET** (in). Nothing but time comes in. Both comparators switch at half of 3V2, and 1 MΩ keeps a slow edge from chattering.
- **Pitch output** (out). Every note is made here from a number, up to 4.92 V. No pitch input exists, so the reference stays on this board.
- **HIT** (hit). One pulse for each clock, also when the walk stays on its note.
- **LEAP and HOME** (own). Two equal faders pull against each other: the size of the leap, and the pull back to the root. Each lamp current follows its wiper.

### P157-A

- **CLK and RESET** (in). Same circuit and copper as P157-Core.
- **Pitch output** (out). Same circuit and copper as P157-Core.
- **HIT** (hit). Same circuit and copper as P157-Core.
- **SOURCE** (own). A voltage takes the place of chance: low steps far down, high far up. The two arms halve it. The lower strip is the probe that finds the cable.

### P157-B

- **CLK and RESET** (in). Same circuit and copper as P157-Core.
- **Pitch output** (out). Same circuit and copper as P157-Core.
- **HIT** (hit). Core's driver. A clock that keeps the note still fires HIT, and SAME on the next tile marks it.
- **REPEAT and SAME** (own). REPEAT sets the chance that the note stays. SAME fires together with HIT when it did.

### P158-Core

- **IN and the reference copy** (in). The converter reads IN and a copy of the reference. The note is their ratio, so 3V2 may drift.
- **Pitch output** (out). The stored phrase leaves here. 1 kΩ takes a copy of the reference to the converter that reads the line to stamp.
- **HIT** (hit). One pulse for each filled slot. An empty slot is a rest and leaves this output low.
- **WRITE and its level** (own). WRITE high stores IN in the slot that this clock reaches. All three event inputs share the level in the lower strip.
- **LENGTH and MOVE** (own2). MOVE lifts the phrase by scale degrees, LENGTH sets how many slots play. Neither changes what is stored.

### P158-A

- **IN and the reference copy** (in). Core's circuit. REV also turns the order in which stamped notes are stored.
- **Pitch output** (out). Same circuit and copper as P158-Core.
- **HIT** (hit). Same circuit and copper as P158-Core.
- **REV** (own). The only added parts: the pull-up and series resistor of the direction lever. Down connects the common pin to ground, up leaves it open.

### P158-B

- **IN and the reference copy** (in). Same circuit and copper as P158-Core.
- **Pitch output** (out). Core's circuit. M-CV widens the range at this jack to −1…+7.1 V.
- **HIT** (hit). Same circuit and copper as P158-Core.
- **M-CV and WRAP** (own). M-CV adds to MOVE and can be negative, so it gets the lifted divider. WRAP marks the first slot of each pass.

### P159-Core

- **IN and TRIG** (in). TRIG starts the ornament on the note that IN holds. The probe on the switch contact tells if TRIG has a cable. Without one, a new note at IN starts it.
- **Pitch output** (out). Main note and neighbour alternate on this one output. The reference copy at top right serves the reading of IN.
- **HIT** (hit). The main note and every touch of the neighbour get a pulse, so an envelope can follow a trill.
- **RATE and TURNS and ROOT** (own). RATE is the speed inside the ornament, TURNS how often it touches the neighbour before the main note stays.

### P159-A

- **IN and TRIG** (in). Same circuit and copper as P159-Core.
- **Pitch output** (out). Same circuit and copper as P159-Core.
- **HIT** (hit). Same circuit and copper as P159-Core.
- **R-CV** (own). R-CV bends RATE both ways, so 0 V has to read as the middle of the converter range.

### P159-B

- **IN and TRIG** (in). Same circuit and copper as P159-Core.
- **Pitch output** (out). Same circuit and copper as P159-Core.
- **HIT** (hit). Same circuit and copper as P159-Core.
- **SWELL and END** (own). SWELL makes the ornament gather speed. END fires with the last note, which no clock could predict.

### P160-Core

- **IN and TRIG** (in). TRIG samples IN once, and every echo is counted in scale steps from that sample. The probe tells if TRIG has a cable.
- **Pitch output** (out). Repeats that climb with STEP reach 7 V, close to the 7.5 V at the top of the gain of four.
- **HIT** (hit). The dry note and its echoes share this output. Only their distance in time tells them apart.
- **DELAY and REPEAT and STEP** (own). Two faders set time and number of the repeats. STEP clicks in the middle, where they keep the pitch.

### P160-A

- **IN and TRIG** (in). Same circuit and copper as P160-Core.
- **Pitch output** (out). Same circuit and copper as P160-Core.
- **HIT** (hit). Same circuit and copper as P160-Core.
- **CLK for the echo time** (own). With a clock, DELAY becomes a ratio of the clock period. The probe on the switch contact decides which meaning the fader has.

### P160-B

- **IN and TRIG** (in). Same circuit and copper as P160-Core.
- **Pitch output** (out). Same circuit and copper as P160-Core.
- **HIT** (hit). Core's driver. KILL silences the echoes here, the dry note still comes through.
- **KILL and LAST** (own). KILL drops the repeats that still wait. LAST fires with the final one, and stays silent after a kill.

## What is missing

Fitted parts that have no drawing at all, by kind. The remaining resistors and capacitors are listed in the [CSV files](../C32/README.md).

| Version | discrete | front | ic | inductor or special passive | mate | other | power |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P156-Core | 8 | 8 | 6 | 3 | 12 | 4 | 3 |
| P156-A | 10 | 9 | 7 | 3 | 12 | 4 | 3 |
| P156-B | 8 | 10 | 6 | 3 | 14 | 4 | 3 |
| P157-Core | 8 | 8 | 6 | 3 | 12 | 4 | 3 |
| P157-A | 11 | 9 | 7 | 3 | 14 | 4 | 3 |
| P157-B | 8 | 10 | 7 | 3 | 14 | 4 | 3 |
| P158-Core | 10 | 10 | 7 | 3 | 18 | 4 | 3 |
| P158-A | 10 | 11 | 7 | 3 | 18 | 4 | 3 |
| P158-B | 12 | 12 | 8 | 3 | 18 | 4 | 3 |
| P159-Core | 9 | 9 | 6 | 3 | 16 | 4 | 3 |
| P159-A | 11 | 10 | 7 | 3 | 16 | 4 | 3 |
| P159-B | 10 | 11 | 7 | 3 | 16 | 4 | 3 |
| P160-Core | 10 | 9 | 7 | 3 | 16 | 4 | 3 |
| P160-A | 11 | 10 | 7 | 3 | 16 | 4 | 3 |
| P160-B | 11 | 11 | 7 | 3 | 16 | 4 | 3 |

Land patterns are the generator's synthetic ones, not the package drawings. No solder mask, silkscreen, ground plane, thermal, DRC or fit check was made.

## Reproduce

```sh
python3 prototype/board-tools/build.py B32 --check
python3 prototype/board-tools/check.py B32
python3 prototype/board-tools/build.py B32 --check --zpg "$ZPG"
```

The first two need only Python. The last one replays every project twice with [zudo-pcb-gen](https://github.com/Takazudo/zudo-pcb-gen/tree/50c0b4ade712a6cbda04be6f52edb3fbbc8f4893) at `50c0b4ade712`. See the [tool guide](../board-tools/README.md).
