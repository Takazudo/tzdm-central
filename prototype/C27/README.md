# Five drum circuits · C27

Strike one instrument at a time. Each proposal has an independent population for either front. A and B each start from Core. **Physical hold. Hardware and listening tests NOT RUN.**

[Machine traces](history.md) · [Electrical assumptions and shared tests](engineering.md) · [Provider receipts](access.csv) · [Interfaces](interfaces.json) · [Circuit digests by key](digests.json) · [Plans](recipes.json) · [Records](records.json)

Follow each key to a patch, gesture, two directed drawings, analysis, rejection experiment and both BOM formats. Count expanded CSV rows once. Open counts distinct MPNs with gaps beyond assembly. Route counts fitted proposals with unresolved assembly. Rail values are calculated mA magnitudes before faults and inrush.

| Version | Study | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P131-Core](P131-Core.md) | 808 Kick Bloom | 7 | 209 | 15 | 22 | 21 | 8 | 15 | 209 | 88.48 | 31.1 |
| [P131-A](P131-A.md) | 808 Kick Bloom | 9 | 225 | 15 | 24 | 19 | 9 | 15 | 225 | 88.55 | 31.1 |
| [P131-B](P131-B.md) | 808 Kick Bloom | 9 | 231 | 16 | 28 | 19 | 9 | 15 | 231 | 89.48 | 32.1 |
| [P132-Core](P132-Core.md) | 909 Kick Drop | 8 | 184 | 13 | 17 | 18 | 8 | 15 | 184 | 82.45 | 25.0 |
| [P132-A](P132-A.md) | 909 Kick Drop | 10 | 200 | 13 | 21 | 14 | 9 | 15 | 200 | 82.51 | 25.0 |
| [P132-B](P132-B.md) | 909 Kick Drop | 10 | 204 | 13 | 21 | 14 | 9 | 15 | 204 | 82.45 | 25.0 |
| [P133-Core](P133-Core.md) | 808 Snare Pair | 7 | 223 | 15 | 26 | 17 | 8 | 15 | 223 | 88.48 | 31.1 |
| [P133-A](P133-A.md) | 808 Snare Pair | 9 | 237 | 15 | 30 | 13 | 8 | 15 | 237 | 88.55 | 31.1 |
| [P133-B](P133-B.md) | 808 Snare Pair | 9 | 258 | 16 | 33 | 14 | 10 | 15 | 258 | 89.55 | 32.1 |
| [P134-Core](P134-Core.md) | 909 Snare Snap | 8 | 184 | 13 | 17 | 18 | 8 | 15 | 184 | 82.45 | 25.0 |
| [P134-A](P134-A.md) | 909 Snare Snap | 10 | 200 | 13 | 21 | 14 | 9 | 15 | 200 | 82.51 | 25.0 |
| [P134-B](P134-B.md) | 909 Snare Snap | 10 | 200 | 13 | 19 | 16 | 9 | 15 | 200 | 82.51 | 25.0 |
| [P135-Core](P135-Core.md) | 808 Cowbell | 7 | 179 | 13 | 16 | 19 | 8 | 15 | 179 | 82.38 | 25.0 |
| [P135-A](P135-A.md) | 808 Cowbell | 9 | 197 | 13 | 20 | 15 | 8 | 15 | 197 | 82.38 | 25.0 |
| [P135-B](P135-B.md) | 808 Cowbell | 9 | 192 | 13 | 18 | 17 | 9 | 15 | 192 | 82.45 | 25.0 |

## Handoff to D27

Print every ID without its prefix, unchanged. No aliases, supplemental controls, toggles or detents. Turn clockwise or push up to increase the indicated function. TAIL increases regeneration, FALL lengthens bend, TONE favours the upper shell, SNAP raises wires and RATIO raises the upper square. PTL30 upright high 3, low 1. At 180° high 1, low 3. Wiper 2, B anode, E cathode, L free throughout. The red lamp indicates manual travel only. Use the paired ID and instance in interfaces.json and the parsed-record digest in digests.json for either layout.

## Reproduction

From the repository root, omit --check to regenerate. The first four commands use the standard library. The separate interface check uses the pinned panel workflow dependencies.

```sh
python3 -B -m prototype.C27.build --check
python3 -B -m prototype.C27.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C27
python3 -B -m prototype.C27.profiles
```
