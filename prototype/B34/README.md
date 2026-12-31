# PCB tiles, P166 to P170

**Physical hold. Hardware tests NOT RUN.** These are small routed tiles for a part of each circuit, not finished PCBs.

One input, the outputs and the part of the circuit that decides how each study feels: the stair level, the average in front of the note converter, the ladder, the decibel control and the filter's tuning. Chips and jacks appear as test points only.

| Version | Tiles, mm | Resistors | Capacitors | All fitted parts | Test points |
| --- | --- | --- | --- | --- | --- |
| [P166-Core](P166-Core/map.json) | in 19 × 9 · out 20 × 16.5 · own 27 × 29 | 12 / 61 | 2 / 61 | 14 / 176 | 18 |
| [P166-A](P166-A/map.json) | in 19 × 9 · out 20 × 16.5 · own1 28 × 9 · own2 23 × 15.5 | 14 / 70 | 1 / 62 | 15 / 195 | 19 |
| [P166-B](P166-B/map.json) | in 19 × 9 · out 20 × 16.5 · own1 20 × 15 · own2 20 × 12.5 | 11 / 67 | 2 / 62 | 13 / 186 | 18 |
| [P167-Core](P167-Core/map.json) | in 19 × 9 · out 20 × 20.5 · own1 27 × 29 · own2 27 × 18 | 26 / 78 | 2 / 62 | 28 / 204 | 24 |
| [P167-A](P167-A/map.json) | in 19 × 9 · out 20 × 20.5 · own1 19 × 9 · own2 21 × 12 | 12 / 84 | 2 / 63 | 14 / 214 | 19 |
| [P167-B](P167-B/map.json) | in 19 × 9 · out 20 × 20.5 · own 22 × 6 | 8 / 80 | 1 / 62 | 9 / 207 | 14 |
| [P168-Core](P168-Core/map.json) | in 19 × 9 · out 20 × 24.5 · own1 28 × 28.5 · own2 26 × 26.5 | 26 / 53 | 0 / 24 | 26 / 121 | 38 |
| [P168-A](P168-A/map.json) | in 19 × 9 · out 20 × 24.5 · own 25 × 19 | 13 / 58 | 1 / 31 | 14 / 144 | 23 |
| [P168-B](P168-B/map.json) | in 19 × 9 · out 20 × 24.5 · own 28 × 9 | 12 / 59 | 0 / 28 | 12 / 140 | 21 |
| [P169-Core](P169-Core/map.json) | in 19 × 9 · out 20 × 8.5 · own1 25 × 18 · own2 27 × 24 | 16 / 57 | 4 / 62 | 20 / 174 | 22 |
| [P169-A](P169-A/map.json) | in 19 × 9 · out 20 × 8.5 · own 26 × 21 | 12 / 67 | 0 / 63 | 12 / 192 | 16 |
| [P169-B](P169-B/map.json) | in 19 × 9 · out 20 × 8.5 · own1 28 × 9 · own2 23 × 15.5 | 13 / 66 | 0 / 63 | 13 / 193 | 18 |
| [P170-Core](P170-Core/map.json) | in 19 × 9 · out 20 × 16.5 · own1 28 × 18 · own2 28 × 27 · own3 27 × 18 | 27 / 74 | 5 / 67 | 32 / 198 | 29 |
| [P170-A](P170-A/map.json) | in 19 × 9 · out 20 × 16.5 · own1 28 × 9 · own2 23 × 16.5 | 15 / 87 | 1 / 73 | 16 / 226 | 21 |
| [P170-B](P170-B/map.json) | in 19 × 9 · out 20 × 16.5 · own 20 × 14.5 | 8 / 82 | 1 / 74 | 9 / 223 | 16 |

Numbers are drawn / fitted. A test point stands for one pin of a fitted part that the generator cannot draw. It is not a part of the module and is not counted.

## What the tiles show

### P166-Core

- **IN input** (in). 1 MΩ load and 4.7 kΩ in front of the clamp and the follower. ±12 V at the tip leaves 0.8 mA for the clamp.
- **OUT and EDGE outputs** (out). OUT senses the tip behind 1.5 kΩ. EDGE does not need to.
- **Stair level and its switch** (own). Four equal arms make OUT = 4 DA − 5 V. The switch lets it pass once ARM is high. Until then 1 MΩ holds 0 V.

### P166-A

- **IN input** (in). 1 MΩ load and 4.7 kΩ in front of the clamp and the follower. ±12 V at the tip leaves 0.8 mA for the clamp.
- **OUT and EDGE outputs** (out). OUT senses the tip behind 1.5 kΩ. EDGE does not need to.
- **CLK gate input** (own1). CLK rises at 1.83 V and falls at 1.33 V.
- **Cable test** (own2). GP14 sends a random pattern to the switched contact of CLK. If it comes back at GP8 the jack is empty.

### P166-B

- **IN input** (in). 1 MΩ load and 4.7 kΩ in front of the clamp and the follower. ±12 V at the tip leaves 0.8 mA for the clamp.
- **OUT and EDGE outputs** (out). OUT senses the tip behind 1.5 kΩ. EDGE does not need to.
- **IN minus OUT** (own1). Four equal arms subtract the stairs from the input. At opposite 0.1% limits they leave 10 mV.
- **REST output** (own2). Senses the tip behind its 1.5 kΩ, like OUT.

### P167-Core

- **IN input** (in). 1 MΩ load and 4.7 kΩ in front of the clamp and the follower. ±12 V at the tip leaves 0.8 mA for the clamp.
- **Note and winner outputs** (out). OUT must hold its cents into any load, so it senses the tip.
- **Average in front of the converter** (own1). Eight equal arms make (IN + 15 V)/8. Five equal parts make the 4 V reference from the same 5 V, so a drifting reference moves both.
- **Pitch output stage** (own2). 51 kΩ and 3.01 kΩ over 51 kΩ stretch 2.5 V to 5.2 V. Two 1 MΩ lift the lowest note away from DAC code zero. The 0.1% parts here carry most of the pitch drift.

### P167-A

- **IN input** (in). 1 MΩ load and 4.7 kΩ in front of the clamp and the follower. ±12 V at the tip leaves 0.8 mA for the clamp.
- **Note and winner outputs** (out). OUT must hold its cents into any load, so it senses the tip.
- **F-CV input** (own1). Same front end as IN.
- **F-CV on its way to the processor** (own2). Four arms fold ±5 V into 0.2…2.2 V. Without a cable GP42 rests in the middle.

### P167-B

- **IN input** (in). 1 MΩ load and 4.7 kΩ in front of the clamp and the follower. ±12 V at the tip leaves 0.8 mA for the clamp.
- **Note and winner outputs** (out). OUT must hold its cents into any load, so it senses the tip.
- **FAIR switch** (own). The switch pulls the line to ground, 10 kΩ pulls it up. These two resistors are all that B adds. The rest is a rule in the processor.

### P168-Core

- **IN input** (in). 1 MΩ load and 4.7 kΩ in front of the clamp and the follower. ±12 V at the tip leaves 0.8 mA for the clamp.
- **Six gate outputs** (out). Plain 1.5 kΩ behind each follower. A gate loses 13% into 10 kΩ.
- **Six lines between TOP and BOTTOM** (own1). One chain of five equal parts, so the lines cannot change places. The 1 MΩ pads load both levers like the feedback loads the input.
- **One lane and its band** (own2). The first comparator switches the band onto its own input. The second reads the first, so gate and band agree. Five more lanes look the same.

### P168-A

- **IN input** (in). 1 MΩ load and 4.7 kΩ in front of the clamp and the follower. ±12 V at the tip leaves 0.8 mA for the clamp.
- **Six gate outputs** (out). Plain 1.5 kΩ behind each follower. A gate loses 13% into 10 kΩ.
- **DOT switch and direction** (own). 10 ms keep the bouncing switch quiet. DIR tells the dot rule which end of the ladder is up.

### P168-B

- **IN input** (in). 1 MΩ load and 4.7 kΩ in front of the clamp and the follower. ±12 V at the tip leaves 0.8 mA for the clamp.
- **Six gate outputs** (out). Plain 1.5 kΩ behind each follower. A gate loses 13% into 10 kΩ.
- **LATCH gate input** (own). High holds the six gates. The same comparator as every gate input.

### P169-Core

- **IN input** (in). 1 MΩ load and 4.7 kΩ in front of the clamp and the follower. ±12 V at the tip leaves 0.8 mA for the clamp.
- **OUT and MOVE outputs** (out). Audio needs no sense line. 1.5 kΩ limit a short to ground.
- **Decibel control** (own1). VC = 3.54 V − 1.43 DA. With the converter at zero the cell is shut, whatever the processor does.
- **Gain cell and the way back to volts** (own2). The cell works on currents: 51 kΩ in, 51 kΩ back. 499 Ω and 560 pF keep its input quiet. 22 pF ends each loop.

### P169-A

- **IN input** (in). 1 MΩ load and 4.7 kΩ in front of the clamp and the follower. ±12 V at the tip leaves 0.8 mA for the clamp.
- **OUT and MOVE outputs** (out). Audio needs no sense line. 1.5 kΩ limit a short to ground.
- **Where IN crosses 0 V** (own). Both sides of the comparator sit at half of 5 V, so a single-supply part can see a crossing at 0 V. CROSS then steps down to 3 V logic.

### P169-B

- **IN input** (in). 1 MΩ load and 4.7 kΩ in front of the clamp and the follower. ±12 V at the tip leaves 0.8 mA for the clamp.
- **OUT and MOVE outputs** (out). Audio needs no sense line. 1.5 kΩ limit a short to ground.
- **CLK gate input** (own1). Every rising edge lets the ladder go one rung.
- **Cable test** (own2). GP14 sends a random pattern to the switched contact of CLK. If it comes back at GP8 the jack is empty.

### P170-Core

- **IN input** (in). 1 MΩ load and 4.7 kΩ in front of the clamp and the follower. ±12 V at the tip leaves 0.8 mA for the clamp.
- **PITCH and OUT outputs** (out). PITCH senses its tip, because an oscillator listens to every cent.
- **Tuning law of the filter** (own1). The 1 kΩ PTC in the feedback follows the temperature law of the gain cells. It must lie beside them. On this drawing it only shows its place in the loop.
- **What makes the ring die away** (own2). IN minus BP is the only thing that feeds the loop. Three 1 MΩ keep a rest of it that RING cannot turn off, so the filter never runs away.
- **Pitch output stage** (own3). 51 kΩ and 3.01 kΩ over 51 kΩ stretch 2.5 V to 5.2 V. Two 1 MΩ lift the lowest note away from DAC code zero. The 0.1% parts here carry most of the pitch drift.

### P170-A

- **IN input** (in). 1 MΩ load and 4.7 kΩ in front of the clamp and the follower. ±12 V at the tip leaves 0.8 mA for the clamp.
- **PITCH and OUT outputs** (out). PITCH senses its tip, because an oscillator listens to every cent.
- **HIT gate input** (own1). A strike begins when HIT passes 1.83 V.
- **HIT to the processor and back to the filter** (own2). PING closes a switch for half a period of the note. 100 kΩ from the reference then sets the strength.

### P170-B

- **IN input** (in). 1 MΩ load and 4.7 kΩ in front of the clamp and the follower. ±12 V at the tip leaves 0.8 mA for the clamp.
- **PITCH and OUT outputs** (out). PITCH senses its tip, because an oscillator listens to every cent.
- **MOVE gate** (own). 10 kΩ to ground keeps MOVE low until the processor drives GP12. The comparator turns 3 V logic into 5 V.

## What is missing

Fitted parts that have no drawing at all, by kind. The remaining resistors and capacitors are listed in the [CSV files](../C34/README.md).

| Version | discrete | front | ic | inductor or special passive | mate | other | power |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P166-Core | 14 | 7 | 12 | 3 | 12 | 3 | 3 |
| P166-A | 15 | 8 | 13 | 3 | 18 | 3 | 3 |
| P166-B | 14 | 8 | 12 | 3 | 14 | 3 | 3 |
| P167-Core | 10 | 8 | 13 | 3 | 24 | 3 | 3 |
| P167-A | 12 | 9 | 13 | 3 | 24 | 3 | 3 |
| P167-B | 10 | 9 | 13 | 3 | 24 | 3 | 3 |
| P168-Core | 6 | 10 | 13 | 0 | 12 | 0 | 3 |
| P168-A | 6 | 11 | 19 | 0 | 16 | 0 | 3 |
| P168-B | 7 | 11 | 16 | 0 | 16 | 0 | 3 |
| P169-Core | 13 | 7 | 12 | 3 | 14 | 3 | 3 |
| P169-A | 14 | 8 | 13 | 3 | 18 | 3 | 3 |
| P169-B | 14 | 8 | 13 | 3 | 20 | 3 | 3 |
| P170-Core | 13 | 8 | 11 | 3 | 16 | 3 | 3 |
| P170-A | 14 | 9 | 14 | 3 | 20 | 3 | 3 |
| P170-B | 14 | 10 | 14 | 3 | 20 | 3 | 3 |

Land patterns are the generator's synthetic ones, not the package drawings. No solder mask, silkscreen, ground plane, thermal, DRC or fit check was made.

## Reproduce

```sh
python3 prototype/board-tools/build.py B34 --check
python3 prototype/board-tools/check.py B34
python3 prototype/board-tools/build.py B34 --check --zpg "$ZPG"
```

The first two need only Python. The last one replays every project twice with [zudo-pcb-gen](https://github.com/Takazudo/zudo-pcb-gen/tree/50c0b4ade712a6cbda04be6f52edb3fbbc8f4893) at `50c0b4ade712`. See the [tool guide](../board-tools/README.md).
