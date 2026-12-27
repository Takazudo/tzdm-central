# Mix and space · five listening tests

Cancel a shared voice, steer a stereo image by band, reverse a return, rotate between corners or arbitrate three live tracks. Each row is a separate circuit for either front. Compare A and B against Core independently.

**Physical hold. Hardware tests NOT RUN.** Read the [engineering limits, sources and open decisions](engineering.md) before comparing counts. Fitted means proposed installed instances including sockets and installed devices. Pairs count plug/socket interconnects. Open counts distinct MPNs with missing manufacturer or suffix evidence, including unresolved device and supplier suffixes. Every group still needs assembly confirmation. Rail estimates in mA exclude faults and inrush.

| Version | Instrument | Front | Fitted | ICs | Used | Parked | Pairs | Groups | Open | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P081-Core](P081-Core.md) | Common Ground | 12 | 158 | 12 | 36 | 9 | 10 | 108 | 8 | 71.96 | 59.0 |
| [P081-A](P081-A.md) | Common Ground | 13 | 163 | 12 | 37 | 8 | 10 | 109 | 8 | 71.96 | 59.0 |
| [P081-B](P081-B.md) | Common Ground | 13 | 173 | 15 | 40 | 14 | 11 | 120 | 9 | 81.55 | 59.05 |
| [P082-Core](P082-Core.md) | Hinge Stereo | 12 | 192 | 17 | 51 | 11 | 12 | 145 | 9 | 75.734 | 59.05 |
| [P082-A](P082-A.md) | Hinge Stereo | 13 | 199 | 17 | 52 | 10 | 13 | 146 | 9 | 75.734 | 59.05 |
| [P082-B](P082-B.md) | Hinge Stereo | 13 | 208 | 20 | 63 | 11 | 12 | 161 | 9 | 79.274 | 62.05 |
| [P083-Core](P083-Core.md) | Parallel Returns | 14 | 204 | 26 | 86 | 12 | 9 | 160 | 9 | 79.264 | 59.1 |
| [P083-A](P083-A.md) | Parallel Returns | 15 | 236 | 31 | 101 | 17 | 10 | 190 | 9 | 90.854 | 70.15 |
| [P083-B](P083-B.md) | Parallel Returns | 15 | 248 | 29 | 98 | 12 | 9 | 200 | 9 | 93.264 | 73.1 |
| [P084-Core](P084-Core.md) | Turntable Field | 10 | 227 | 17 | 55 | 10 | 8 | 197 | 8 | 88.08 | 81.0 |
| [P084-A](P084-A.md) | Turntable Field | 11 | 232 | 17 | 56 | 9 | 8 | 198 | 8 | 88.08 | 81.0 |
| [P084-B](P084-B.md) | Turntable Field | 13 | 249 | 19 | 63 | 10 | 10 | 211 | 9 | 91.13 | 84.05 |
| [P085-Core](P085-Core.md) | Queue Mixer | 15 | 261 | 32 | 103 | 11 | 12 | 211 | 10 | 92.708 | 61.15 |
| [P085-A](P085-A.md) | Queue Mixer | 16 | 299 | 45 | 141 | 9 | 13 | 241 | 10 | 93.838 | 61.15 |
| [P085-B](P085-B.md) | Queue Mixer | 16 | 277 | 33 | 106 | 12 | 12 | 227 | 10 | 95.708 | 64.15 |

See [calculation checks](test.py) for reference replacement, sum and difference, ducking, opposite gains and priority.

The [panel manifest](interfaces.json) retains each editable label, control key, role, order code and physical instance. See [records](records.json) for complete standalone populations and [plans](recipes.json) for their logical inputs. The CSV repeats group counts on each physical instance. Count rows once.

Edit the source tables in `front.py`, `studies.py` and `engines.py`. Run these checks from the root, omitting `--check` to rebuild the local projections.

```sh
python3 -B -m prototype.C17.build --check
python3 -B -m prototype.C17.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C17
```
