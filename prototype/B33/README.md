# PCB tiles, P161 to P165

**Physical hold. Hardware tests NOT RUN.** These are small routed tiles for a part of each circuit, not finished PCBs.

Five timing quantizers. The rule itself is firmware, so the tiles show what stands around it: how an edge comes in, how a hand is read, and how a gate or a pitch leaves the module.

| Version | Tiles, mm | Resistors | Capacitors | All fitted parts | Test points |
| --- | --- | --- | --- | --- | --- |
| [P161-Core](P161-Core/map.json) | in 26.5 × 25 · out 29.2 × 22.5 · own 23.2 × 20 | 23 / 40 | 5 / 47 | 28 / 133 | 34 |
| [P161-A](P161-A/map.json) | in 26.5 × 25 · out 29.2 × 22.5 · own 23 × 4 | 20 / 42 | 3 / 47 | 23 / 138 | 29 |
| [P161-B](P161-B/map.json) | in 26.5 × 25 · out 20 × 11.5 · own 28 × 17 · owna 29 × 13 · ownb 29 × 19 | 32 / 70 | 7 / 61 | 39 / 188 | 38 |
| [P162-Core](P162-Core/map.json) | in 26.5 × 25 · out 29.2 × 22.5 · own 23.2 × 28 | 25 / 42 | 6 / 48 | 31 / 138 | 37 |
| [P162-A](P162-A/map.json) | in 26.5 × 25 · out 29.2 × 22.5 · own 26 × 15 | 24 / 48 | 4 / 49 | 28 / 150 | 34 |
| [P162-B](P162-B/map.json) | in 26.5 × 25 · out 29.2 × 22.5 · own 29.2 × 11.5 · owna 23 × 4 | 24 / 48 | 4 / 49 | 28 / 149 | 35 |
| [P163-Core](P163-Core/map.json) | in 26.5 × 25 · out 29.2 × 22.5 · own 23.2 × 20 | 23 / 44 | 5 / 47 | 28 / 141 | 34 |
| [P163-A](P163-A/map.json) | in 26.5 × 25 · out 29.2 × 22.5 · own 23 × 4 | 20 / 46 | 3 / 47 | 23 / 144 | 29 |
| [P163-B](P163-B/map.json) | in 26.5 × 25 · out 29.2 × 22.5 · own 23.2 × 12 · owna 29.2 × 11.5 | 25 / 51 | 5 / 49 | 30 / 154 | 37 |
| [P164-Core](P164-Core/map.json) | in 26.5 × 17 · out 29.2 × 22.5 · own 29.2 × 19.5 | 19 / 41 | 6 / 49 | 25 / 136 | 28 |
| [P164-A](P164-A/map.json) | in 26.5 × 17 · out 29.2 × 22.5 · own 26 × 15 | 20 / 47 | 4 / 50 | 24 / 146 | 29 |
| [P164-B](P164-B/map.json) | in 26.5 × 17 · out 29.2 × 22.5 · own 27 × 13 · owna 23 × 16 | 22 / 49 | 7 / 53 | 29 / 153 | 38 |
| [P165-Core](P165-Core/map.json) | in 26.5 × 25 · out 29.2 × 22.5 · own 23.2 × 28 | 25 / 38 | 6 / 47 | 31 / 130 | 37 |
| [P165-A](P165-A/map.json) | in 26.5 × 25 · out 29.2 × 22.5 · own 23 × 4 | 20 / 40 | 3 / 47 | 23 / 133 | 29 |
| [P165-B](P165-B/map.json) | in 26.5 × 25 · out 29.2 × 22.5 · own 26 × 15 · owna 29.2 × 11.5 | 28 / 48 | 5 / 49 | 33 / 148 | 40 |

Numbers are drawn / fitted. A test point stands for one pin of a fitted part that the generator cannot draw. It is not a part of the module and is not counted.

## What the tiles show

### P161-Core

- **GATE and CLK inputs with one threshold** (in). Both rows have the same delay and the same limit, so the wait that the module measures is the wait of the player.
- **OUT and WAIT gate outputs** (out). OUT and WAIT are 5 V gates behind 1.5 kΩ. The 4.7 kΩ at the command keeps both low while the processor starts.
- **Converter inputs (PULL DIV)** (own). PULL is read all the time. Its lamp current returns through 2.2 kΩ and not through the divider that reads the fader.

### P161-A

- **GATE and CLK inputs with one threshold** (in). Both rows have the same delay and the same limit, so the wait that the module measures is the wait of the player.
- **OUT and WAIT gate outputs** (out). OUT and WAIT are 5 V gates behind 1.5 kΩ. The 4.7 kΩ at the command keeps both low while the processor starts.
- **DROP switch** (own). DROP changes the rule of the queue. It is one switch, one pull-up and 1 kΩ in front of the processor pin.

### P161-B

- **GATE and CLK inputs with one threshold** (in). Both rows have the same delay and the same limit, so the wait that the module measures is the wait of the player.
- **HELD pitch output** (out). The loop closes at the jack, so the 1.5 kΩ that protects the output does not change the note.
- **One fourth of a pitch for the converter** (own). Four equal resistors make a quarter of the pitch plus a quarter of the reference. PITCH and HELD take the same way, so an error of these parts is in both readings and leaves the comparison.
- **4 V for the converter** (owna). Five equal resistors turn 5 V into 4 V. The 44 µF stand at the converter pin and the 33 Ω separate them from the amplifier.
- **From the DAC to HELD** (ownb). Every resistor of the gain is one 51 kΩ part or two in a row. HELD moves 1 V for 1 V while all of them warm up together. The SUM track is long in this drawing. On a real board it has to be the shortest one.

### P162-Core

- **HIT and CLK inputs with one threshold** (in). A hit on the line and the clock of that line often come together. Two equal rows keep their order.
- **OUT and GRID gate outputs** (out). OUT and GRID rise in the same instant for the same line. Equal parts keep them together at the jacks.
- **Converter inputs (SWING DIV WIDTH)** (own). SWING, DIV and WIDTH use one row each. The 10 nF stands at the end that the converter reads.

### P162-A

- **HIT and CLK inputs with one threshold** (in). A hit on the line and the clock of that line often come together. Two equal rows keep their order.
- **OUT and GRID gate outputs** (out). OUT and GRID rise in the same instant for the same line. Equal parts keep them together at the jacks.
- **S-CV input and its shift** (own). ±5 V at S-CV add ±25 points to SWING. The two bias resistors make 16.7 kΩ and place 0 V near the middle of the converter.

### P162-B

- **HIT and CLK inputs with one threshold** (in). A hit on the line and the clock of that line often come together. Two equal rows keep their order.
- **OUT and GRID gate outputs** (out). OUT and GRID rise in the same instant for the same line. Equal parts keep them together at the jacks.
- **MISS gate output** (own). MISS answers a hit that came too late. Core has no such output.
- **LATE switch** (owna). LATE sends a late hit to the next line or drops it. The switch is read before the next hit.

### P163-Core

- **HIT and CLEAR inputs with one threshold** (in). CLEAR deletes the loop, so its row has the same hysteresis as HIT. A slow edge gives one event and not two.
- **PLAY and DOWN gate outputs** (out). PLAY can fire before a recorded hit was played, DOWN marks the first line. Both start low, so power-up is no hit.
- **Converter inputs (TIGHT BARS)** (own). TIGHT decides how far every recorded hit moves. BARS is read once per pass.

### P163-A

- **HIT and CLEAR inputs with one threshold** (in). CLEAR deletes the loop, so its row has the same hysteresis as HIT. A slow edge gives one event and not two.
- **PLAY and DOWN gate outputs** (out). PLAY can fire before a recorded hit was played, DOWN marks the first line. Both start low, so power-up is no hit.
- **OVER switch** (own). OVER decides whether HIT writes into the running loop. A broken wire reads ADD, so look at the solder joints of this switch first when a loop collects hits by itself.

### P163-B

- **HIT and CLEAR inputs with one threshold** (in). CLEAR deletes the loop, so its row has the same hysteresis as HIT. A slow edge gives one event and not two.
- **PLAY and DOWN gate outputs** (out). PLAY can fire before a recorded hit was played, DOWN marks the first line. Both start low, so power-up is no hit.
- **THIN fader** (own). THIN is a second lit fader with its own lamp current and its own converter pin.
- **LOST gate output** (owna). LOST repeats every hit that THIN takes away.

### P164-Core

- **CLK inputs with one threshold** (in). Only the period of the clock counts here. The threshold is made from the reference and does not follow the supply.
- **BEAT and TRUE gate outputs** (out). BEAT is a short pulse and TRUE a long level. The 22 pF are there to keep both stages calm with a long cable. This was not measured.
- **RAMP filter and output** (own). RAMP starts as a fast pulse train. Two RC steps smooth it before the amplifier drives the cable.

### P164-A

- **CLK inputs with one threshold** (in). Only the period of the clock counts here. The threshold is made from the reference and does not follow the supply.
- **BEAT and TRUE gate outputs** (out). BEAT is a short pulse and TRUE a long level. The 22 pF are there to keep both stages calm with a long cable. This was not measured.
- **R-CV input and its shift** (own). 1 V at R-CV is one octave of speed. An error here only moves the search. The ratio stays exact after the catch.

### P164-B

- **CLK inputs with one threshold** (in). Only the period of the clock counts here. The threshold is made from the reference and does not follow the supply.
- **BEAT and TRUE gate outputs** (out). BEAT is a short pulse and TRUE a long level. The 22 pF are there to keep both stages calm with a long cable. This was not measured.
- **RATIO converter** (own). The converter is fed from the 5 V reference through 33 Ω and not from the logic supply. It gives half of RATIO, 0…2.5 V, because its own reference must stay under the limit of that supply.
- **RATIO output and TRIP switch** (owna). Two 51 kΩ resistors double the voltage of the converter, and the loop closes at the jack. TRIP only pulls one logic wire to ground.

### P165-Core

- **GATE and CLK inputs with one threshold** (in). The length of a note is the time between two edges of GATE. Rise and fall pass the same parts.
- **OUT and EXTRA gate outputs** (out). OUT carries the new length and EXTRA the added part. The falling edge matters as much as the rising edge.
- **Converter inputs (ROUND MIN MAX)** (own). ROUND, MIN and MAX decide together where a note ends, so their three rows are drawn as one group.

### P165-A

- **GATE and CLK inputs with one threshold** (in). The length of a note is the time between two edges of GATE. Rise and fall pass the same parts.
- **OUT and EXTRA gate outputs** (out). OUT carries the new length and EXTRA the added part. The falling edge matters as much as the rising edge.
- **TIE switch** (own). TIE joins a new gate with added time. It is flipped while notes sound, so the thumb must reach it without the fader.

### P165-B

- **GATE and CLK inputs with one threshold** (in). The length of a note is the time between two edges of GATE. Rise and fall pass the same parts.
- **OUT and EXTRA gate outputs** (out). OUT carries the new length and EXTRA the added part. The falling edge matters as much as the rising edge.
- **R-CV input and its shift** (own). R-CV moves ROUND over its full range. The clamp and 4.7 kΩ protect the follower from ±12 V at the jack.
- **SHORT gate output** (owna). SHORT fires when MAX ends a note that is still held.

## What is missing

Fitted parts that have no drawing at all, by kind. The remaining resistors and capacitors are listed in the [CSV files](../C33/README.md).

| Version | discrete | front | ic | inductor or special passive | mate | other | power |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P161-Core | 10 | 7 | 8 | 3 | 12 | 3 | 3 |
| P161-A | 10 | 8 | 8 | 3 | 14 | 3 | 3 |
| P161-B | 11 | 9 | 12 | 3 | 16 | 3 | 3 |
| P162-Core | 11 | 8 | 8 | 3 | 12 | 3 | 3 |
| P162-A | 13 | 9 | 8 | 3 | 14 | 3 | 3 |
| P162-B | 11 | 10 | 8 | 3 | 14 | 3 | 3 |
| P163-Core | 11 | 8 | 8 | 3 | 14 | 3 | 3 |
| P163-A | 11 | 9 | 8 | 3 | 14 | 3 | 3 |
| P163-B | 13 | 10 | 8 | 3 | 14 | 3 | 3 |
| P164-Core | 9 | 7 | 7 | 3 | 14 | 3 | 3 |
| P164-A | 11 | 8 | 7 | 3 | 14 | 3 | 3 |
| P164-B | 9 | 9 | 8 | 3 | 16 | 3 | 3 |
| P165-Core | 10 | 7 | 7 | 3 | 12 | 3 | 3 |
| P165-A | 10 | 8 | 7 | 3 | 12 | 3 | 3 |
| P165-B | 12 | 9 | 7 | 3 | 14 | 3 | 3 |

Land patterns are the generator's synthetic ones, not the package drawings. No solder mask, silkscreen, ground plane, thermal, DRC or fit check was made.

## Reproduce

```sh
python3 prototype/board-tools/build.py B33 --check
python3 prototype/board-tools/check.py B33
python3 prototype/board-tools/build.py B33 --check --zpg "$ZPG"
```

The first two need only Python. The last one replays every project twice with [zudo-pcb-gen](https://github.com/Takazudo/zudo-pcb-gen/tree/50c0b4ade712a6cbda04be6f52edb3fbbc8f4893) at `50c0b4ade712`. See the [tool guide](../board-tools/README.md).
