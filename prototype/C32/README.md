# Melody quantizers

**Five studies on physical hold. Hardware and listening tests NOT RUN.**

- **Slope Runner:** a slow voltage draws a run, every scale note is played in turn.
- **Degree Walk:** a clocked random step through the scale, on a leash to the root.
- **Phrase Stamp:** up to eight notes kept as degrees, so key and lift change afterwards.
- **Ornament:** mordents and trills around one note.
- **Stair Echo:** repeats that climb or fall through the scale.

A and B are separate instruments, each built from Core. Never add their part counts together.

| Key | Study | Pitch sum, cents | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 mA | −12 mA |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P156-Core](P156-Core.md) | Slope Runner | 2.52 | 8 | 127 | 6 | 11 | 2 | 6 | 17 | 127 | 49.62 | 15.0 |
| [P156-A](P156-A.md) | Slope Runner | 2.52 | 9 | 140 | 7 | 12 | 3 | 6 | 17 | 140 | 50.62 | 15.0 |
| [P156-B](P156-B.md) | Slope Runner | 2.52 | 10 | 138 | 6 | 12 | 1 | 7 | 17 | 138 | 49.62 | 15.0 |
| [P157-Core](P157-Core.md) | Degree Walk | 2.50 | 8 | 128 | 6 | 10 | 1 | 6 | 16 | 128 | 43.81 | 9.0 |
| [P157-A](P157-A.md) | Degree Walk | 2.50 | 9 | 143 | 7 | 11 | 4 | 7 | 17 | 143 | 49.81 | 15.0 |
| [P157-B](P157-B.md) | Degree Walk | 2.50 | 10 | 142 | 7 | 11 | 4 | 7 | 16 | 142 | 49.81 | 15.0 |
| [P158-Core](P158-Core.md) | Phrase Stamp | 2.64 | 10 | 151 | 7 | 11 | 2 | 9 | 17 | 151 | 43.35 | 9.0 |
| [P158-A](P158-A.md) | Phrase Stamp | 2.64 | 11 | 154 | 7 | 11 | 2 | 9 | 17 | 154 | 43.35 | 9.0 |
| [P158-B](P158-B.md) | Phrase Stamp | 2.76 | 12 | 169 | 8 | 13 | 4 | 9 | 17 | 169 | 49.35 | 15.0 |
| [P159-Core](P159-Core.md) | Ornament | 2.55 | 9 | 140 | 6 | 9 | 2 | 8 | 17 | 140 | 42.35 | 9.0 |
| [P159-A](P159-A.md) | Ornament | 2.55 | 10 | 152 | 7 | 10 | 5 | 8 | 17 | 152 | 48.35 | 15.0 |
| [P159-B](P159-B.md) | Ornament | 2.55 | 11 | 154 | 7 | 11 | 4 | 8 | 17 | 154 | 49.81 | 15.0 |
| [P160-Core](P160-Core.md) | Stair Echo | 2.75 | 9 | 145 | 7 | 10 | 5 | 8 | 17 | 145 | 49.81 | 15.0 |
| [P160-A](P160-A.md) | Stair Echo | 2.75 | 10 | 152 | 7 | 11 | 4 | 8 | 17 | 152 | 49.81 | 15.0 |
| [P160-B](P160-B.md) | Stair Echo | 2.75 | 11 | 157 | 7 | 12 | 3 | 8 | 17 | 157 | 49.81 | 15.0 |

Pitch sum: worst case within ±10 °C of a two-point calibration, before ageing. Open counts part numbers with gaps beyond assembly. Route counts parts that wait for an assembly route. Currents are calculated.

[Shared circuit, error budget and pseudocode](engineering.md) · [Real quantizers compared](research.md) · [Controls](interfaces.json) · [Circuit digests](digests.json) · [Records](records.json) · [Recipes](recipes.json)

## Checks need no network

Leave out `--check` to write the files again.

```sh
python3 -B -m prototype.C32.build --check
python3 -B -m prototype.C32.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C32
```
