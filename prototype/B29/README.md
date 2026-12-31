# PCB tiles, P141 to P145

**Physical hold. Hardware tests NOT RUN.** These are small routed tiles for a part of each circuit, not finished PCBs.

Each version shows one input from the jack to the converter or the processor, its outputs, and the part that makes it this
instrument. P142 and P145 show the control voltage input, because it moves the scale itself. The other studies show the pitch input.

Look at three things. The two lever tiles of P141 are one 10 kΩ and one 1 kΩ resistor per note and nothing else. The signed inputs
need two more resistors to +5 V to reach the range of the processor. In P145-B two small filters make a voltage from pulses.

GP40 to GP43 are the pins 49, 52, 53 and 54 of the processor. GP15 is pin 14.

The converters, the amplifiers and the matched resistor arrays decide the pitch error. The generator cannot draw them, so these
tiles say nothing about tuning.

| Version | Tiles, mm | Resistors | Capacitors | All fitted parts | Test points |
| --- | --- | --- | --- | --- | --- |
| [P141-Core](P141-Core/map.json) | in 21 × 20 · out 20 × 19.5 · ownw 20 × 22.6 · ownb 20 × 17.4 | 33 / 58 | 3 / 50 | 36 / 167 | 43 |
| [P141-A](P141-A/map.json) | in 21 × 20 · out 20 × 19.5 · own 27 × 16.5 | 15 / 64 | 4 / 52 | 19 / 180 | 26 |
| [P141-B](P141-B/map.json) | in 21 × 20 · out 20 × 19.5 · own 20 × 20.5 · ownshift 20 × 18 | 21 / 70 | 6 / 57 | 27 / 195 | 35 |
| [P142-Core](P142-Core/map.json) | in 20 × 20.5 · out 20 × 19.5 · own 20 × 15.4 | 17 / 45 | 4 / 55 | 21 / 148 | 25 |
| [P142-A](P142-A/map.json) | in 20 × 20.5 · out 20 × 19.5 · own 20 × 7 | 14 / 47 | 2 / 55 | 16 / 155 | 20 |
| [P142-B](P142-B/map.json) | in 20 × 20.5 · out 20 × 19.5 · own 20 × 13 · ownfine 20 × 18 | 20 / 53 | 6 / 61 | 26 / 169 | 32 |
| [P143-Core](P143-Core/map.json) | in 21 × 20 · out 20 × 9.5 · own 20 × 20 · ownlean 20 × 15.4 | 18 / 47 | 5 / 55 | 23 / 155 | 30 |
| [P143-A](P143-A/map.json) | in 21 × 20 · out 20 × 9.5 · own 20 × 20.5 | 11 / 53 | 4 / 56 | 15 / 167 | 21 |
| [P143-B](P143-B/map.json) | in 21 × 20 · out 20 × 9.5 · own 20 × 7.4 | 7 / 49 | 4 / 56 | 11 / 162 | 16 |
| [P144-Core](P144-Core/map.json) | in 21 × 20 · out 20 × 19.5 · own 20 × 15.4 | 15 / 44 | 5 / 55 | 20 / 152 | 25 |
| [P144-A](P144-A/map.json) | in 21 × 20 · out 20 × 19.5 · own 27 × 16.5 · ownwait 20 × 10.5 | 19 / 54 | 4 / 57 | 23 / 168 | 31 |
| [P144-B](P144-B/map.json) | in 21 × 20 · out 20 × 19.5 · own 20 × 20.5 | 15 / 50 | 4 / 56 | 19 / 164 | 26 |
| [P145-Core](P145-Core/map.json) | in 20 × 20.5 · out 20 × 19.5 · own 20 × 15.4 · ownfine 20 × 18 | 23 / 51 | 6 / 59 | 29 / 163 | 34 |
| [P145-A](P145-A/map.json) | in 20 × 20.5 · out 20 × 19.5 · own 20 × 7 | 14 / 53 | 2 / 59 | 16 / 170 | 20 |
| [P145-B](P145-B/map.json) | in 20 × 20.5 · out 20 × 19.5 · own 20 × 21.5 | 18 / 57 | 5 / 62 | 23 / 173 | 25 |

Numbers are drawn / fitted. A test point stands for one pin of a fitted part that the generator cannot draw. It is not a part of the module and is not counted.

## What the tiles show

### P141-Core

- **IN from the jack to the pitch converter** (in). The load, the series resistor and the clamp stand in front of the follower. A matched array, which is not drawn, makes the mean of IN and the reference. The last resistor and 1 nF feed the converter.
- **OUT and MOVE** (out). OUT senses the tip behind the 1.5 kΩ limit, so the limit costs no pitch. 1 nF goes straight across the amplifier. MOVE gains 3.2 V up to 5 V. Its 4.7 kΩ resistor keeps the pulse low while the processor starts.
- **Seven levers for the white keys** (ownw). One pull-up and one series resistor per lever. Up is the open contact and reads high, which means ON.
- **Five levers for the black keys** (ownb). One pull-up and one series resistor per lever. Up is the open contact and reads high, which means ON.

### P141-A

- **IN from the jack to the pitch converter** (in). The load, the series resistor and the clamp stand in front of the follower. A matched array, which is not drawn, makes the mean of IN and the reference. The last resistor and 1 nF feed the converter.
- **OUT and MOVE** (out). OUT senses the tip behind the 1.5 kΩ limit, so the limit costs no pitch. 1 nF goes straight across the amplifier. MOVE gains 3.2 V up to 5 V. Its 4.7 kΩ resistor keeps the pulse low while the processor starts.
- **HOLD gate input** (own). 100 kΩ in series and a clamp protect the comparator. The 1 MΩ resistor separates the two switching levels of HOLD. 20 kΩ and 10 kΩ set the middle at 1.67 V.

### P141-B

- **IN from the jack to the pitch converter** (in). The load, the series resistor and the clamp stand in front of the follower. A matched array, which is not drawn, makes the mean of IN and the reference. The last resistor and 1 nF feed the converter.
- **OUT and MOVE** (out). OUT senses the tip behind the 1.5 kΩ limit, so the limit costs no pitch. 1 nF goes straight across the amplifier. MOVE gains 3.2 V up to 5 V. Its 4.7 kΩ resistor keeps the pulse low while the processor starts.
- **ROOT from the jack to the processor** (own). ROOT moves the chosen note in whole semitones. Two more resistors to +REF lift ±5 V into the 0 to 3.2 V of the processor.
- **SHIFT and its negative reference** (ownshift). Two equal resistors make −5 V, so the centre click of SHIFT is 0 V. Two more resistors to +REF lift ±5 V into the 0 to 3.2 V of the processor.

### P142-Core

- **S-CV from the jack to the processor** (in). S-CV is added to SPARSE by the program. Two more resistors to +REF lift ±5 V into the 0 to 3.2 V of the processor.
- **OUT and MOVE** (out). OUT senses the tip behind the 1.5 kΩ limit, so the limit costs no pitch. 1 nF goes straight across the amplifier. MOVE gains 3.2 V up to 5 V. Its 4.7 kΩ resistor keeps the pulse low while the processor starts.
- **SPARSE and ROOT to the processor** (own). SPARSE also feeds its lamp current through 2.2 kΩ, so the lamp gets brighter with the voltage. Each input has a divider, 10 nF and a clamp.

### P142-A

- **S-CV from the jack to the processor** (in). S-CV is added to SPARSE by the program. Two more resistors to +REF lift ±5 V into the 0 to 3.2 V of the processor.
- **OUT and MOVE** (out). OUT senses the tip behind the 1.5 kΩ limit, so the limit costs no pitch. 1 nF goes straight across the amplifier. MOVE gains 3.2 V up to 5 V. Its 4.7 kΩ resistor keeps the pulse low while the processor starts.
- **MINOR lever** (own). This version adds the MINOR lever and no other resistor. The rest is program.

### P142-B

- **S-CV from the jack to the processor** (in). S-CV is added to SPARSE by the program. Two more resistors to +REF lift ±5 V into the 0 to 3.2 V of the processor.
- **OUT and MOVE** (out). OUT senses the tip behind the 1.5 kΩ limit, so the limit costs no pitch. 1 nF goes straight across the amplifier. MOVE gains 3.2 V up to 5 V. Its 4.7 kΩ resistor keeps the pulse low while the processor starts.
- **ERROR from OUT and IN** (own). A matched array, which is not drawn, subtracts IN from OUT. 22 pF calms the difference stage. ERROR leaves through its own protected driver.
- **FINE and its negative reference** (ownfine). Two equal resistors make −5 V, so the centre click of FINE is 0 V. Two more resistors to +REF lift ±5 V into the 0 to 3.2 V of the processor.

### P143-Core

- **IN from the jack to the pitch converter** (in). The load, the series resistor and the clamp stand in front of the follower. A matched array, which is not drawn, makes the mean of IN and the reference. The last resistor and 1 nF feed the converter.
- **OUT** (out). OUT senses the tip behind the 1.5 kΩ limit, so the limit costs no pitch. 1 nF goes straight across the amplifier.
- **UP and DOWN outputs** (own). Two equal drivers, one pulse for each direction. A resistor keeps each pulse low while the processor starts.
- **LEAN and HYST to the processor** (ownlean). The two controls of the hand. LEAN moves the line, HYST widens the band around it.

### P143-A

- **IN from the jack to the pitch converter** (in). The load, the series resistor and the clamp stand in front of the follower. A matched array, which is not drawn, makes the mean of IN and the reference. The last resistor and 1 nF feed the converter.
- **OUT** (out). OUT senses the tip behind the 1.5 kΩ limit, so the limit costs no pitch. 1 nF goes straight across the amplifier.
- **L-CV from the jack to the processor** (own). L-CV is added to LEAN by the program. Two more resistors to +REF lift ±5 V into the 0 to 3.2 V of the processor.

### P143-B

- **IN from the jack to the pitch converter** (in). The load, the series resistor and the clamp stand in front of the follower. A matched array, which is not drawn, makes the mean of IN and the reference. The last resistor and 1 nF feed the converter.
- **OUT** (out). OUT senses the tip behind the 1.5 kΩ limit, so the limit costs no pitch. 1 nF goes straight across the amplifier.
- **GLIDE to the processor** (own). GLIDE is only a time for the program. The slide itself is made by the converter, step by step.

### P144-Core

- **IN from the jack to the pitch converter** (in). The load, the series resistor and the clamp stand in front of the follower. A matched array, which is not drawn, makes the mean of IN and the reference. The last resistor and 1 nF feed the converter.
- **OUT and NEW** (out). OUT senses the tip behind the 1.5 kΩ limit, so the limit costs no pitch. 1 nF goes straight across the amplifier. NEW gains 3.2 V up to 5 V. Its 4.7 kΩ resistor keeps the pulse low while the processor starts.
- **DWELL and WIDTH to the processor** (own). Two equal rows for the two faders of the pair, each with its lamp resistor.

### P144-A

- **IN from the jack to the pitch converter** (in). The load, the series resistor and the clamp stand in front of the follower. A matched array, which is not drawn, makes the mean of IN and the reference. The last resistor and 1 nF feed the converter.
- **OUT and NEW** (out). OUT senses the tip behind the 1.5 kΩ limit, so the limit costs no pitch. 1 nF goes straight across the amplifier. NEW gains 3.2 V up to 5 V. Its 4.7 kΩ resistor keeps the pulse low while the processor starts.
- **NOW gate input** (own). 100 kΩ in series and a clamp protect the comparator. The 1 MΩ resistor separates the two switching levels of NOW. 20 kΩ and 10 kΩ set the middle at 1.67 V.
- **WAIT output** (ownwait). WAIT is high while a note is waiting. It has the same driver as NEW.

### P144-B

- **IN from the jack to the pitch converter** (in). The load, the series resistor and the clamp stand in front of the follower. A matched array, which is not drawn, makes the mean of IN and the reference. The last resistor and 1 nF feed the converter.
- **OUT and NEW** (out). OUT senses the tip behind the 1.5 kΩ limit, so the limit costs no pitch. 1 nF goes straight across the amplifier. NEW gains 3.2 V up to 5 V. Its 4.7 kΩ resistor keeps the pulse low while the processor starts.
- **D-CV from the jack to the processor** (own). D-CV is added to DWELL by the program. Two more resistors to +REF lift ±5 V into the 0 to 3.2 V of the processor.

### P145-Core

- **D-CV from the jack to the processor** (in). D-CV is added to DIV by the program. Two more resistors to +REF lift ±5 V into the 0 to 3.2 V of the processor.
- **OUT and MOVE** (out). OUT senses the tip behind the 1.5 kΩ limit, so the limit costs no pitch. 1 nF goes straight across the amplifier. MOVE gains 3.2 V up to 5 V. Its 4.7 kΩ resistor keeps the pulse low while the processor starts.
- **DIV and STRETCH to the processor** (own). DIV sets the number of steps, STRETCH the size of the octave. STRETCH has its lamp resistor.
- **FINE and its negative reference** (ownfine). Two equal resistors make −5 V, so the centre click of FINE is 0 V. Two more resistors to +REF lift ±5 V into the 0 to 3.2 V of the processor.

### P145-A

- **D-CV from the jack to the processor** (in). D-CV is added to DIV by the program. Two more resistors to +REF lift ±5 V into the 0 to 3.2 V of the processor.
- **OUT and MOVE** (out). OUT senses the tip behind the 1.5 kΩ limit, so the limit costs no pitch. 1 nF goes straight across the amplifier. MOVE gains 3.2 V up to 5 V. Its 4.7 kΩ resistor keeps the pulse low while the processor starts.
- **SKIP lever** (own). This version adds the SKIP lever and no other resistor. The rest is program.

### P145-B

- **D-CV from the jack to the processor** (in). D-CV is added to DIV by the program. Two more resistors to +REF lift ±5 V into the 0 to 3.2 V of the processor.
- **OUT and MOVE** (out). OUT senses the tip behind the 1.5 kΩ limit, so the limit costs no pitch. 1 nF goes straight across the amplifier. MOVE gains 3.2 V up to 5 V. Its 4.7 kΩ resistor keeps the pulse low while the processor starts.
- **INDEX voltage from pulses** (own). Two filters of 4.7 kΩ and 10 nF turn the pulse width of GP15 into a voltage. The amplifier gains it by 1.53 to 0.2 V per step. The lower row protects the jack.

## What is missing

Fitted parts that have no drawing at all, by kind. The remaining resistors and capacitors are listed in the [CSV files](../C29/README.md).

| Version | discrete | front | ic | inductor or special passive | mate | other | power |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P141-Core | 5 | 15 | 8 | 5 | 20 | 3 | 3 |
| P141-A | 6 | 16 | 9 | 5 | 22 | 3 | 3 |
| P141-B | 8 | 17 | 10 | 5 | 22 | 3 | 3 |
| P142-Core | 10 | 6 | 9 | 5 | 12 | 3 | 3 |
| P142-A | 10 | 7 | 9 | 5 | 16 | 3 | 3 |
| P142-B | 11 | 8 | 10 | 6 | 14 | 3 | 3 |
| P143-Core | 9 | 8 | 9 | 5 | 16 | 3 | 3 |
| P143-A | 11 | 9 | 9 | 5 | 18 | 3 | 3 |
| P143-B | 10 | 9 | 9 | 5 | 18 | 3 | 3 |
| P144-Core | 10 | 7 | 9 | 5 | 16 | 3 | 3 |
| P144-A | 11 | 9 | 10 | 5 | 16 | 3 | 3 |
| P144-B | 12 | 8 | 9 | 5 | 18 | 3 | 3 |
| P145-Core | 11 | 7 | 10 | 5 | 14 | 3 | 3 |
| P145-A | 11 | 8 | 10 | 5 | 18 | 3 | 3 |
| P145-B | 11 | 8 | 10 | 5 | 14 | 3 | 3 |

Land patterns are the generator's synthetic ones, not the package drawings. No solder mask, silkscreen, ground plane, thermal, DRC or fit check was made.

## Reproduce

```sh
python3 prototype/board-tools/build.py B29 --check
python3 prototype/board-tools/check.py B29
python3 prototype/board-tools/build.py B29 --check --zpg "$ZPG"
```

The first two need only Python. The last one replays every project twice with [zudo-pcb-gen](https://github.com/Takazudo/zudo-pcb-gen/tree/50c0b4ade712a6cbda04be6f52edb3fbbc8f4893) at `50c0b4ade712`. See the [tool guide](../board-tools/README.md).
