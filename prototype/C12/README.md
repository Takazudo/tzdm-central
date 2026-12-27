# Five studies in continuous motion

Flatten an orbit, bend a note, hand two waves back and forth, let vibrato bloom or reverse along a shoulder. Each link follows one gesture through its own circuit, controls, experiment and quantity-one parts list. A and B independently change Core. Compact and Play share the same electrical population.

**Physical hold. Hardware tests NOT RUN.** Read the [engineering limits, sources and open decisions](engineering.md) before comparing counts. Fitted means proposed installed instances including sockets and installed devices. Pairs count plug/socket interconnects. Open counts distinct MPNs with missing manufacturer or suffix evidence, including unresolved device and supplier suffixes. Every group still needs assembly confirmation. Rail estimates in mA exclude faults and inrush.

| Version | Instrument | Front | Fitted | ICs | Used | Parked | Pairs | Groups | Open | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P056-Core](P056-Core.md) | Rotating Ellipse | 9 | 184 | 21 | 48 | 11 | 9 | 149 | 9 | 96.824 | 75.15 |
| [P056-A](P056-A.md) | Rotating Ellipse | 10 | 201 | 23 | 56 | 11 | 9 | 160 | 9 | 98.004 | 75.2 |
| [P056-B](P056-B.md) | Rotating Ellipse | 10 | 195 | 22 | 50 | 13 | 10 | 151 | 9 | 102.824 | 81.15 |
| [P057-Core](P057-Core.md) | Spring Return | 9 | 182 | 20 | 48 | 11 | 9 | 147 | 9 | 84.774 | 63.1 |
| [P057-A](P057-A.md) | Spring Return | 10 | 190 | 21 | 53 | 10 | 9 | 149 | 9 | 85.904 | 63.1 |
| [P057-B](P057-B.md) | Spring Return | 11 | 232 | 25 | 67 | 10 | 10 | 187 | 9 | 96.844 | 70.15 |
| [P058-Core](P058-Core.md) | Crest Relay | 9 | 268 | 41 | 128 | 10 | 8 | 228 | 9 | 85.934 | 58.15 |
| [P058-A](P058-A.md) | Crest Relay | 10 | 276 | 42 | 130 | 12 | 9 | 234 | 10 | 86.474 | 58.15 |
| [P058-B](P058-B.md) | Crest Relay | 10 | 291 | 44 | 134 | 14 | 9 | 241 | 9 | 89.114 | 59.2 |
| [P059-Core](P059-Core.md) | Landing Vibrato | 10 | 255 | 31 | 90 | 14 | 9 | 214 | 11 | 97.924 | 69.15 |
| [P059-A](P059-A.md) | Landing Vibrato | 12 | 317 | 43 | 120 | 25 | 11 | 269 | 12 | 110.994 | 77.2 |
| [P059-B](P059-B.md) | Landing Vibrato | 11 | 292 | 36 | 102 | 20 | 10 | 246 | 11 | 104.454 | 71.2 |
| [P060-Core](P060-Core.md) | Reversible Contour | 10 | 229 | 26 | 71 | 10 | 10 | 187 | 7 | 93.424 | 66.05 |
| [P060-A](P060-A.md) | Reversible Contour | 11 | 240 | 29 | 81 | 12 | 10 | 197 | 7 | 93.538 | 66.1 |
| [P060-B](P060-B.md) | Reversible Contour | 11 | 272 | 37 | 108 | 17 | 11 | 228 | 8 | 95.064 | 67.15 |

See the [sensitivity calculations and regression results](review.md) for radius, damping, overlap, envelope timing and reversal.

The [panel manifest](interfaces.json) retains each editable label, control key, role, order code and physical instance. See [records](records.json) for complete standalone populations and [plans](recipes.json) for their logical inputs. The CSV repeats group counts on each physical instance. Count rows once.

Edit the source tables in `front.py`, `studies.py`, `cells.py` and `engines.py`. Run these checks from the root, omitting `--check` to rebuild the local projections.

```sh
python3 -B -m prototype.C12.build --check
python3 -B -m prototype.C12.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C12
```
