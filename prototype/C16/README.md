# Percussion · five gestures from one strike

A release can be a second note, a crest can open a wire, and one edge can start a handful of collisions. Follow a key to the playing states, physical blocks, electrical calculation, experiment, grouped parts and individual CSV rows for one instrument. Core, A and B each stand alone. Compact and Play share the same proposed population.

**Physical hold. Hardware tests NOT RUN.** The last three columns are calculated mA, with negative rail shown as magnitude. Margin uses a provisional 96 mA continuous screen. Open counts distinct candidates with gaps beyond assembly, including qualification gaps. Route counts individual parts with unresolved assembly. Pairs count interconnects. The socket and its removable noise device each count once.

| Key | Instrument | Front | Parts | Groups | IC | Used | Parked | Pairs | Open | Route | +12 | −12 | Margin |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P076-Core](P076-Core.md) | Heel & Toe | 10 | 246 | 209 | 32 | 86 | 17 | 12 | 14 | 246 | 90.41 | 54.40 | 5.59 |
| [P076-A](P076-A.md) | Heel & Toe | 11 | 252 | 209 | 32 | 86 | 17 | 12 | 14 | 252 | 91.54 | 54.40 | 4.46 |
| [P076-B](P076-B.md) | Heel & Toe | 11 | 260 | 220 | 33 | 92 | 15 | 12 | 14 | 260 | 94.35 | 55.40 | 1.65 |
| [P077-Core](P077-Core.md) | Wire Drag | 10 | 224 | 189 | 22 | 60 | 11 | 11 | 14 | 224 | 85.21 | 49.20 | 10.79 |
| [P077-A](P077-A.md) | Wire Drag | 11 | 231 | 190 | 22 | 61 | 10 | 12 | 14 | 231 | 85.21 | 49.20 | 10.79 |
| [P077-B](P077-B.md) | Wire Drag | 11 | 247 | 210 | 24 | 67 | 12 | 12 | 14 | 247 | 86.37 | 50.30 | 9.63 |
| [P078-Core](P078-Core.md) | Grain Spill | 9 | 182 | 125 | 12 | 23 | 8 | 10 | 14 | 182 | 84.51 | 24.00 | 11.49 |
| [P078-A](P078-A.md) | Grain Spill | 10 | 189 | 128 | 12 | 23 | 8 | 12 | 15 | 189 | 84.51 | 24.00 | 11.49 |
| [P078-B](P078-B.md) | Grain Spill | 10 | 190 | 129 | 12 | 24 | 7 | 10 | 14 | 190 | 84.51 | 24.00 | 11.49 |
| [P079-Core](P079-Core.md) | Rim Distance | 9 | 244 | 211 | 26 | 69 | 17 | 10 | 11 | 244 | 73.68 | 48.20 | 22.32 |
| [P079-A](P079-A.md) | Rim Distance | 10 | 259 | 224 | 28 | 81 | 13 | 11 | 12 | 259 | 74.21 | 48.20 | 21.79 |
| [P079-B](P079-B.md) | Rim Distance | 10 | 286 | 247 | 30 | 85 | 15 | 11 | 11 | 286 | 84.01 | 57.20 | 11.99 |
| [P080-Core](P080-Core.md) | Clap Room | 11 | 266 | 225 | 30 | 86 | 8 | 10 | 12 | 266 | 83.91 | 44.30 | 12.09 |
| [P080-A](P080-A.md) | Clap Room | 12 | 282 | 238 | 31 | 89 | 9 | 11 | 13 | 282 | 84.91 | 45.30 | 11.09 |
| [P080-B](P080-B.md) | Clap Room | 13 | 285 | 240 | 31 | 92 | 6 | 11 | 12 | 285 | 84.97 | 45.30 | 11.03 |

[Engineering and sourcing decisions](engineering.md) · [Control manifest](interfaces.json) · [Complete version records](records.json) · [Population plans](recipes.json)

Use the control ID as the immutable join. Edit captions and states in `front.py` and compare regenerated roles before changing either front. The plans reuse pilot logic and package allocation, the analog voice helpers and low-current candidates on the reviewed integration branch. All local additions live here. The CSV repeats the group count for context. Count each row once.

From the repository root, omit `--check` on the first command to regenerate.

```sh
python3 -B -m prototype.C16.build --check
python3 -B -m prototype.C16.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C16
```
