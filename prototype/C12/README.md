# Five studies in continuous motion

Flatten an orbit, bend a note, hand two waves back and forth, let vibrato bloom or reverse along a shoulder. Each link follows one gesture through its own circuit, controls, experiment and quantity-one parts list. A and B independently change Core. Compact and Play share the same electrical population.

**Physical hold. Hardware tests NOT RUN.** Read the [electrical design](engineering.md) and [candidate review](review.md) before comparing counts. Fitted means proposed installed instances including sockets and installed devices. Pairs count plug/socket interconnects. Open counts distinct MPNs with missing manufacturer or suffix evidence. The separate pin, warm leakage, fit and lamp gaps remain visible on each parts page. Every group still needs assembly confirmation. Rail estimates in mA exclude faults and inrush.

| Version | Instrument | Front | Fitted | ICs | Used | Parked | Pairs | Groups | Open | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P056-Core](P056-Core.md) | Rotating Ellipse | 9 | 184 | 21 | 47 | 12 | 9 | 158 | 8 | 91.824 | 70.15 |
| [P056-A](P056-A.md) | Rotating Ellipse | 10 | 199 | 22 | 55 | 8 | 9 | 167 | 8 | 93.004 | 70.2 |
| [P056-B](P056-B.md) | Rotating Ellipse | 10 | 192 | 21 | 49 | 10 | 10 | 160 | 8 | 91.824 | 70.15 |
| [P057-Core](P057-Core.md) | Spring Return | 9 | 182 | 20 | 49 | 10 | 9 | 156 | 8 | 79.774 | 58.1 |
| [P057-A](P057-A.md) | Spring Return | 10 | 190 | 21 | 54 | 9 | 9 | 158 | 8 | 80.904 | 58.1 |
| [P057-B](P057-B.md) | Spring Return | 11 | 240 | 25 | 68 | 9 | 10 | 210 | 8 | 86.844 | 60.15 |
| [P058-Core](P058-Core.md) | Crest Relay | 9 | 292 | 36 | 108 | 8 | 8 | 261 | 8 | 82.474 | 53.15 |
| [P058-A](P058-A.md) | Crest Relay | 10 | 304 | 39 | 114 | 14 | 9 | 271 | 9 | 83.014 | 53.15 |
| [P058-B](P058-B.md) | Crest Relay | 10 | 317 | 40 | 114 | 16 | 9 | 276 | 8 | 85.654 | 54.2 |
| [P059-Core](P059-Core.md) | Landing Vibrato | 10 | 269 | 29 | 80 | 16 | 9 | 243 | 9 | 87.924 | 59.15 |
| [P059-A](P059-A.md) | Landing Vibrato | 12 | 331 | 39 | 113 | 19 | 11 | 301 | 10 | 93.994 | 60.2 |
| [P059-B](P059-B.md) | Landing Vibrato | 11 | 307 | 33 | 92 | 18 | 10 | 279 | 9 | 93.454 | 60.2 |
| [P060-Core](P060-Core.md) | Reversible Contour | 10 | 247 | 25 | 70 | 7 | 10 | 217 | 7 | 82.964 | 55.05 |
| [P060-A](P060-A.md) | Reversible Contour | 11 | 259 | 28 | 79 | 10 | 10 | 229 | 7 | 84.078 | 56.1 |
| [P060-B](P060-B.md) | Reversible Contour | 11 | 282 | 32 | 94 | 11 | 11 | 250 | 8 | 84.604 | 56.15 |

See the [sensitivity calculations and regression results](review.md) for radius, damping, overlap, envelope timing and reversal.

All versions use the [reviewed recipe API](../circuit-tools/README.md), the [step-memory allocation helpers](../C01/parts.py) and the [analog channel helpers](../C07/parts.py). Local low-current choices, signal functions, gap handling and design checks are confined to this group.

The [panel manifest](interfaces.json) retains each editable label, control key, role, order code and physical instance. See [records](records.json) for complete standalone populations and [plans](recipes.json) for their logical inputs. The CSV repeats group counts on each physical instance. Count rows once.

Edit the source tables in `front.py`, `studies.py`, `cells.py` and `engines.py`. The interface test uses the [panel workflow dependencies](../panel-tools/README.md#first-run). Run these checks from the root, omitting `--check` to rebuild the local projections.

```sh
python3 -B -m prototype.C12.build --check
python3 -B -m prototype.C12.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C12
```
