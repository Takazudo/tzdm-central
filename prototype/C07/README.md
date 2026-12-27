# Tone sources · five ways to move a note

Hold a top note and draw lower voices beneath it, turn a sine around a circle, separate bursts of noise, play the difference between two pitches or stop and reverse a triangle. Each link follows one gesture through its own circuit, controls, experiment and quantity-one parts list. A and B independently change Core. Compact and Play share the same electrical population.

**Physical hold. Hardware tests NOT RUN.** Read the [engineering limits, sources and open decisions](engineering.md) before comparing counts. Fitted means proposed installed instances including sockets and installed devices. Pairs count plug/socket interconnects. Open counts distinct MPNs with missing manufacturer or suffix evidence, including unresolved device and supplier suffixes. Every group still needs assembly confirmation. Rail estimates in mA exclude faults and inrush.

| Version | Instrument | Front | Fitted | ICs | Used | Parked | Pairs | Groups | Open | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P031-Core](P031-Core.md) | Undertone Organ | 11 | 179 | 23 | 47 | 17 | 11 | 133 | 16 | 98.488 | 77.1 |
| [P031-A](P031-A.md) | Undertone Organ | 12 | 185 | 23 | 49 | 15 | 11 | 133 | 16 | 98.488 | 77.1 |
| [P031-B](P031-B.md) | Undertone Organ | 13 | 195 | 24 | 54 | 11 | 11 | 142 | 16 | 107.423 | 83.1 |
| [P032-Core](P032-Core.md) | Rotating Sine Pair | 9 | 155 | 18 | 40 | 12 | 7 | 122 | 8 | 109.633 | 90.05 |
| [P032-A](P032-A.md) | Rotating Sine Pair | 10 | 173 | 20 | 48 | 12 | 8 | 138 | 9 | 116.223 | 96.1 |
| [P032-B](P032-B.md) | Rotating Sine Pair | 11 | 166 | 19 | 43 | 10 | 8 | 125 | 8 | 115.633 | 96.05 |
| [P033-Core](P033-Core.md) | Crackle Field | 8 | 181 | 25 | 58 | 18 | 8 | 148 | 11 | 100.568 | 72.1 |
| [P033-A](P033-A.md) | Crackle Field | 9 | 193 | 26 | 59 | 21 | 10 | 149 | 11 | 106.568 | 78.1 |
| [P033-B](P033-B.md) | Crackle Field | 9 | 213 | 31 | 74 | 20 | 8 | 176 | 11 | 108.831 | 78.1 |
| [P034-Core](P034-Core.md) | Difference Tone | 9 | 196 | 17 | 42 | 10 | 7 | 165 | 8 | 118.526 | 111.08 |
| [P034-A](P034-A.md) | Difference Tone | 10 | 205 | 17 | 44 | 8 | 9 | 166 | 8 | 118.526 | 111.08 |
| [P034-B](P034-B.md) | Difference Tone | 10 | 204 | 17 | 45 | 7 | 8 | 169 | 8 | 118.526 | 111.08 |
| [P035-Core](P035-Core.md) | Reversing FM Voice | 12 | 181 | 19 | 46 | 13 | 10 | 137 | 12 | 110.423 | 89.05 |
| [P035-A](P035-A.md) | Reversing FM Voice | 13 | 185 | 20 | 48 | 12 | 10 | 140 | 12 | 117.673 | 95.05 |
| [P035-B](P035-B.md) | Reversing FM Voice | 13 | 204 | 22 | 53 | 16 | 12 | 154 | 13 | 112.673 | 89.1 |

See the [sensitivity calculations and regression results](review.md) for clock fan-out, low-pitch distortion, event density, carrier offsets and reverse gain.

The [panel manifest](interfaces.json) retains each editable label, control key, role, order code and physical instance. See [records](records.json) for complete standalone populations and [plans](recipes.json) for their logical inputs. The CSV repeats group counts on each physical instance. Count rows once.

Edit the source tables in `front.py`, `studies.py` and `engines.py`. Run these checks from the root, omitting `--check` to rebuild the local projections.

```sh
python3 -B -m prototype.C07.build --check
python3 -B -m prototype.C07.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C07
```
