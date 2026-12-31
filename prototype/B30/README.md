# PCB tiles, P146 to P150

**Physical hold. Hardware tests NOT RUN.** These are small routed tiles for a part of each circuit, not finished PCBs.

Every version shows one input, the whole pitch output from the converter to the plug, the pulse output and what makes it different. Look first at the tile Out: its four 0.1 % resistors decide how well the module is in tune. They meet at one summing point. Its copper is about 12 mm long here and should be shorter on a real board.

| Version | Tiles, mm | Resistors | Capacitors | All fitted parts | Test points |
| --- | --- | --- | --- | --- | --- |
| [P146-Core](P146-Core/map.json) | in 20 × 15.5 · out 25 × 30.5 · move 17 × 20.5 · own 22 × 20 · own2 18 × 6.5 | 22 / 48 | 5 / 59 | 27 / 153 | 33 |
| [P146-A](P146-A/map.json) | in 20 × 15.5 · out 25 × 30.5 · move 17 × 20.5 · own 25.5 × 17 | 20 / 54 | 4 / 61 | 24 / 168 | 30 |
| [P146-B](P146-B/map.json) | in 20 × 15.5 · out 25 × 30.5 · move 17 × 20.5 · own 17 × 20.5 | 17 / 51 | 3 / 59 | 20 / 157 | 29 |
| [P147-Core](P147-Core/map.json) | in 20 × 15.5 · out 25 × 30.5 · move 17 × 20.5 · own 16.5 × 16 · own2 21.5 × 30.5 | 23 / 62 | 5 / 58 | 28 / 170 | 41 |
| [P147-A](P147-A/map.json) | in 20 × 15.5 · out 25 × 30.5 · move 17 × 20.5 · own 25.5 × 17 | 20 / 66 | 4 / 59 | 24 / 178 | 31 |
| [P147-B](P147-B/map.json) | in 20 × 15.5 · out 25 × 30.5 · move 17 × 20.5 · own 18 × 6.8 | 15 / 63 | 4 / 59 | 19 / 175 | 26 |
| [P148-Core](P148-Core/map.json) | in 20 × 15.5 · out 25 × 30.5 · move 17 × 20.5 · own 20 × 26 | 23 / 47 | 6 / 58 | 29 / 153 | 31 |
| [P148-A](P148-A/map.json) | in 20 × 15.5 · out 25 × 30.5 · move 17 × 20.5 · own 22 × 20 | 20 / 53 | 4 / 59 | 24 / 163 | 31 |
| [P148-B](P148-B/map.json) | in 20 × 15.5 · out 25 × 30.5 · move 17 × 20.5 · own 24 × 11 | 18 / 51 | 3 / 58 | 21 / 166 | 29 |
| [P149-Core](P149-Core/map.json) | in 21 × 23.5 · adc 21.5 × 16 · out 25 × 30.5 · move 17 × 20.5 · own 20.5 × 27 | 27 / 59 | 12 / 64 | 39 / 179 | 37 |
| [P149-A](P149-A/map.json) | in 21 × 23.5 · out 25 × 30.5 · move 17 × 20.5 · own 20 × 15.5 | 20 / 63 | 4 / 65 | 24 / 187 | 33 |
| [P149-B](P149-B/map.json) | in 21 × 23.5 · out 25 × 30.5 · move 17 × 20.5 · own 18 × 6.8 · own2 21.5 × 30.5 | 22 / 65 | 6 / 67 | 28 / 190 | 37 |
| [P150-Core](P150-Core/map.json) | in 21 × 23.5 · adc 21.5 × 16 · out 25 × 30.5 · move 17 × 20.5 · own 20 × 12 · own2 26.5 × 30.5 | 28 / 60 | 11 / 61 | 39 / 169 | 44 |
| [P150-A](P150-A/map.json) | in 21 × 23.5 · out 25 × 30.5 · move 17 × 20.5 · own 22 × 20 | 22 / 66 | 4 / 64 | 26 / 182 | 34 |
| [P150-B](P150-B/map.json) | in 21 × 23.5 · out 25 × 30.5 · move 17 × 20.5 · own 16 × 8 | 18 / 62 | 3 / 61 | 21 / 172 | 29 |

Numbers are drawn / fitted. A test point stands for one pin of a fitted part that the generator cannot draw. It is not a part of the module and is not counted.

## What the tiles show

### P146-Core

- **Pitch input** (in). 1 MΩ load, 4.7 kΩ against wrong plugs, then half of the voltage for the processor.
- **Pitch output** (out). Converter, filter, scaling with 0.1 % resistors, and the driver that senses the plug.
- **MOVE output** (move). A pulse for every new note. The reference sets its height, not a logic pin.
- **B-CV input** (own). Load, protection and the four resistors that move ±5 V into the range of the processor.
- **BLEND fader** (own2). The lamp current of the fader makes the voltage that the processor reads.

### P146-A

- **Pitch input** (in). 1 MΩ load, 4.7 kΩ against wrong plugs, then half of the voltage for the processor.
- **Pitch output** (out). Converter, filter, scaling with 0.1 % resistors, and the driver that senses the plug.
- **MOVE output** (move). A pulse for every new note. The reference sets its height, not a logic pin.
- **SWAP clock input** (own). Each clock exchanges the two scales. 100 kΩ at the plug, about 0.3 V of hysteresis.

### P146-B

- **Pitch input** (in). 1 MΩ load, 4.7 kΩ against wrong plugs, then half of the voltage for the processor.
- **Pitch output** (out). Converter, filter, scaling with 0.1 % resistors, and the driver that senses the plug.
- **MOVE output** (move). A pulse for every new note. The reference sets its height, not a logic pin.
- **DIFFER output** (own). High while the two scales would give different notes. The same three resistors as MOVE, one switch further.

### P147-Core

- **HEAR input** (in). The voice that teaches. Its own path, so that IN can play something else.
- **Pitch output** (out). Converter, filter, scaling with 0.1 % resistors, and the driver that senses the plug. The switch at the left chooses this note or the untouched input.
- **MOVE output** (move). A pulse for every new note. The reference sets its height, not a logic pin.
- **Pass or note switch** (own). With an empty memory the input goes straight to OUT. The pull-ups and pull-downs select the note path while the processor starts.
- **COUNT output** (own2). The number of held notes as a voltage. Two equal 0.1 % resistors double the converter.

### P147-A

- **HEAR input** (in). The voice that teaches. Its own path, so that IN can play something else.
- **Pitch output** (out). Converter, filter, scaling with 0.1 % resistors, and the driver that senses the plug. The switch at the left chooses this note or the untouched input.
- **MOVE output** (move). A pulse for every new note. The reference sets its height, not a logic pin.
- **FREEZE gate input** (own). While FREEZE is high the memory learns nothing. Same threshold as MARK and CLEAR.

### P147-B

- **HEAR input** (in). The voice that teaches. Its own path, so that IN can play something else.
- **Pitch output** (out). Converter, filter, scaling with 0.1 % resistors, and the driver that senses the plug. The switch at the left chooses this note or the untouched input.
- **MOVE output** (move). A pulse for every new note. The reference sets its height, not a logic pin.
- **FADE dial** (own). Two parts are all that FADE adds to the board. The rest is the note memory.

### P148-Core

- **Pitch input** (in). 1 MΩ load, 4.7 kΩ against wrong plugs, then half of the voltage for the processor.
- **Pitch output** (out). Converter, filter, scaling with 0.1 % resistors, and the driver that senses the plug.
- **MOVE output** (move). A pulse for every new note. The reference sets its height, not a logic pin.
- **Reading five tuning dials** (own). The switches put one dial after the other on two amplifiers. AMOUNT has its own path, because the hand is on it.

### P148-A

- **Pitch input** (in). 1 MΩ load, 4.7 kΩ against wrong plugs, then half of the voltage for the processor.
- **Pitch output** (out). Converter, filter, scaling with 0.1 % resistors, and the driver that senses the plug.
- **MOVE output** (move). A pulse for every new note. The reference sets its height, not a logic pin.
- **A-CV input** (own). Load, protection and the four resistors that move ±5 V into the range of the processor.

### P148-B

- **Pitch input** (in). 1 MΩ load, 4.7 kΩ against wrong plugs, then half of the voltage for the processor.
- **Pitch output** (out). Converter, filter, scaling with 0.1 % resistors, and the driver that senses the plug.
- **MOVE output** (move). A pulse for every new note. The reference sets its height, not a logic pin.
- **SEVEN switch and two more dials** (own). The switch tells the processor how many notes the scale has. Two more pull-downs keep the added dials off at the start.

### P149-Core

- **Pitch input of the 16 bit converter** (in). 0.1 % resistors move the pitch into 0 to 5 V. The last pair keeps the converter from kicking the amplifier.
- **Reference and supply of the 16 bit converter** (adc). 10 Ω and two 22 µF at the reference pin. Every bit decision draws its charge from there.
- **Pitch output** (out). Converter, filter, scaling with 0.1 % resistors, and the driver that senses the plug.
- **MOVE output** (move). A pulse for every new note. The reference sets its height, not a logic pin.
- **Five weight faders** (own). Five equal rows, one for each fader. The lamp current makes the reading, so the light and the weight always agree.

### P149-A

- **Pitch input of the 16 bit converter** (in). 0.1 % resistors move the pitch into 0 to 5 V. The last pair keeps the converter from kicking the amplifier.
- **Pitch output** (out). Converter, filter, scaling with 0.1 % resistors, and the driver that senses the plug.
- **MOVE output** (move). A pulse for every new note. The reference sets its height, not a logic pin.
- **PULL input** (own). 0 to 5 V widens ONE by up to four full faders. Its neighbours give way.

### P149-B

- **Pitch input of the 16 bit converter** (in). 0.1 % resistors move the pitch into 0 to 5 V. The last pair keeps the converter from kicking the amplifier.
- **Pitch output** (out). Converter, filter, scaling with 0.1 % resistors, and the driver that senses the plug.
- **MOVE output** (move). A pulse for every new note. The reference sets its height, not a logic pin.
- **HYST dial** (own). How far the pitch must pass the border before the note changes.
- **NEAR output** (own2). How close the input is to the middle of its note, 0 to 5 V.

### P150-Core

- **Pitch input of the 16 bit converter** (in). 0.1 % resistors move the pitch into 0 to 5 V. The last pair keeps the converter from kicking the amplifier.
- **Reference and supply of the 16 bit converter** (adc). 10 Ω and two 22 µF at the reference pin. Every bit decision draws its charge from there.
- **Pitch output** (out). Converter, filter, scaling with 0.1 % resistors, and the driver that senses the plug.
- **MOVE output** (move). A pulse for every new note. The reference sets its height, not a logic pin.
- **SPLIT and KEEP faders** (own). SPLIT sets how slow counts as pitch, KEEP how much of the rest comes back.
- **WARP output** (own2). The vibrato alone, for a filter. The reference and four equal 0.1 % resistors give about ±5 V.

### P150-A

- **Pitch input of the 16 bit converter** (in). 0.1 % resistors move the pitch into 0 to 5 V. The last pair keeps the converter from kicking the amplifier.
- **Pitch output** (out). Converter, filter, scaling with 0.1 % resistors, and the driver that senses the plug.
- **MOVE output** (move). A pulse for every new note. The reference sets its height, not a logic pin.
- **K-CV input** (own). Load, protection and the four resistors that move ±5 V into the range of the processor.

### P150-B

- **Pitch input of the 16 bit converter** (in). 0.1 % resistors move the pitch into 0 to 5 V. The last pair keeps the converter from kicking the amplifier.
- **Pitch output** (out). Converter, filter, scaling with 0.1 % resistors, and the driver that senses the plug.
- **MOVE output** (move). A pulse for every new note. The reference sets its height, not a logic pin.
- **SLIDE switch** (own). One contact, two resistors. The switch changes how the slow part moves, SLIDE (up, open) or STEP.

## What is missing

Fitted parts that have no drawing at all, by kind. The remaining resistors and capacitors are listed in the [CSV files](../C30/README.md).

| Version | discrete | front | ic | inductor or special passive | mate | other | power |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P146-Core | 9 | 8 | 10 | 3 | 10 | 3 | 3 |
| P146-A | 10 | 9 | 11 | 3 | 14 | 3 | 3 |
| P146-B | 9 | 9 | 10 | 3 | 10 | 3 | 3 |
| P147-Core | 11 | 8 | 10 | 3 | 12 | 3 | 3 |
| P147-A | 12 | 9 | 11 | 3 | 12 | 3 | 3 |
| P147-B | 11 | 9 | 10 | 3 | 14 | 3 | 3 |
| P148-Core | 7 | 10 | 10 | 3 | 12 | 3 | 3 |
| P148-A | 9 | 11 | 10 | 3 | 12 | 3 | 3 |
| P148-B | 7 | 13 | 10 | 3 | 18 | 3 | 3 |
| P149-Core | 10 | 10 | 11 | 3 | 16 | 3 | 3 |
| P149-A | 12 | 11 | 11 | 3 | 16 | 3 | 3 |
| P149-B | 10 | 12 | 11 | 3 | 16 | 3 | 3 |
| P150-Core | 7 | 8 | 10 | 3 | 14 | 3 | 3 |
| P150-A | 9 | 9 | 11 | 3 | 14 | 3 | 3 |
| P150-B | 7 | 9 | 10 | 3 | 14 | 3 | 3 |

Land patterns are the generator's synthetic ones, not the package drawings. No solder mask, silkscreen, ground plane, thermal, DRC or fit check was made.

## Reproduce

```sh
python3 prototype/board-tools/build.py B30 --check
python3 prototype/board-tools/check.py B30
python3 prototype/board-tools/build.py B30 --check --zpg "$ZPG"
```

The first two need only Python. The last one replays every project twice with [zudo-pcb-gen](https://github.com/Takazudo/zudo-pcb-gen/tree/50c0b4ade712a6cbda04be6f52edb3fbbc8f4893) at `50c0b4ade712`. See the [tool guide](../board-tools/README.md).
