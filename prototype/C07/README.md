# Tone sources · five ways to move a note

Hold a top note and draw lower voices beneath it, turn a sine around a circle, separate bursts of noise, play the difference between two pitches or stop and reverse a triangle. Each link follows one gesture through its own circuit, controls, experiment and quantity-one parts list. A and B independently change Core. Compact and Play share the same electrical population.

**Physical hold. Hardware tests NOT RUN.** Read the [engineering limits, sources and open decisions](engineering.md) before comparing counts. Fitted means proposed installed instances including sockets and installed devices. Pairs count plug/socket interconnects. Open counts distinct MPNs with missing manufacturer or supplier suffix evidence. Every group still needs assembly confirmation. Rail estimates in mA exclude faults and inrush.

| Version | Instrument | Front | Fitted | ICs | Used | Parked | Pairs | Groups | Open | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P031-Core](P031-Core.md) | Undertone Organ | 11 | 177 | 22 | 45 | 15 | 11 | 131 | 16 | 98.488 | 77.1 |
| [P031-A](P031-A.md) | Undertone Organ | 12 | 185 | 23 | 47 | 17 | 11 | 133 | 16 | 98.488 | 77.1 |
| [P031-B](P031-B.md) | Undertone Organ | 13 | 193 | 23 | 52 | 9 | 11 | 140 | 16 | 107.423 | 83.1 |
| [P032-Core](P032-Core.md) | Rotating Sine Pair | 9 | 149 | 18 | 40 | 12 | 7 | 116 | 9 | 109.633 | 90.05 |
| [P032-A](P032-A.md) | Rotating Sine Pair | 10 | 167 | 20 | 48 | 12 | 8 | 132 | 10 | 116.223 | 96.1 |
| [P032-B](P032-B.md) | Rotating Sine Pair | 11 | 160 | 19 | 43 | 10 | 8 | 119 | 9 | 115.633 | 96.05 |
| [P033-Core](P033-Core.md) | Crackle Field | 8 | 174 | 24 | 54 | 18 | 8 | 141 | 12 | 100.518 | 72.05 |
| [P033-A](P033-A.md) | Crackle Field | 9 | 186 | 25 | 55 | 21 | 10 | 142 | 12 | 106.518 | 78.05 |
| [P033-B](P033-B.md) | Crackle Field | 9 | 204 | 29 | 70 | 16 | 8 | 167 | 12 | 108.781 | 78.05 |
| [P034-Core](P034-Core.md) | Difference Tone | 9 | 180 | 17 | 42 | 10 | 7 | 149 | 7 | 111.446 | 104.0 |
| [P034-A](P034-A.md) | Difference Tone | 10 | 189 | 17 | 43 | 9 | 9 | 150 | 7 | 111.446 | 104.0 |
| [P034-B](P034-B.md) | Difference Tone | 10 | 188 | 17 | 45 | 7 | 8 | 153 | 7 | 111.446 | 104.0 |
| [P035-Core](P035-Core.md) | Reversing FM Voice | 12 | 181 | 19 | 44 | 15 | 10 | 137 | 14 | 110.423 | 89.05 |
| [P035-A](P035-A.md) | Reversing FM Voice | 13 | 185 | 20 | 46 | 14 | 10 | 140 | 14 | 117.673 | 95.05 |
| [P035-B](P035-B.md) | Reversing FM Voice | 13 | 201 | 21 | 51 | 14 | 12 | 151 | 14 | 112.623 | 89.05 |

The [panel manifest](interfaces.json) retains each editable label, control key, role, order code and physical instance. See [records](records.json) for complete standalone populations and [plans](recipes.json) for their logical inputs. The CSV repeats group counts on each physical instance. Count rows once.

Edit the source tables in `front.py`, `studies.py` and `engines.py`. Run these checks from the root, omitting `--check` to rebuild the local projections.

```sh
python3 -B -m prototype.C07.build --check
python3 -B -m prototype.C07.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C07
```
