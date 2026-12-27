# Step memory · architecture and parts

Start with a playing action. Each row links to the state table, signal diagram, predicted limits, rejection test and quantity-one list for one instrument. A and B independently change the first design. Both panel studies use the same parts.

**Physical hold. Hardware tests NOT RUN.** The [engineering notes](engineering.md) give the assumptions and unresolved evidence. Each group still needs assembly confirmation. “Open” counts distinct part numbers missing exact primary evidence. Current figures are continuous design estimates in mA. Check shorts and start-up separately.

| Version | Instrument | Front | Fitted | ICs | Used | Parked | Pairs | Groups | Open | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P001-Core](P001-Core.md) | Dwell Steps | 13 | 172 | 10 | 23 | 0 | 9 | 97 | 9 | 68.602 | 26.05 |
| [P001-A](P001-A.md) | Dwell Steps | 17 | 188 | 10 | 23 | 0 | 11 | 100 | 10 | 68.602 | 26.05 |
| [P001-B](P001-B.md) | Dwell Steps | 16 | 196 | 12 | 25 | 4 | 10 | 104 | 10 | 76.732 | 32.05 |
| [P002-Core](P002-Core.md) | Split Sentence | 13 | 190 | 15 | 32 | 7 | 8 | 106 | 9 | 87.513 | 37.15 |
| [P002-A](P002-A.md) | Split Sentence | 15 | 202 | 15 | 34 | 5 | 9 | 112 | 9 | 87.576 | 37.15 |
| [P002-B](P002-B.md) | Split Sentence | 15 | 210 | 17 | 40 | 7 | 8 | 118 | 9 | 93.563 | 43.2 |
| [P003-Core](P003-Core.md) | Voltage Canon | 13 | 180 | 23 | 61 | 15 | 8 | 135 | 6 | 84.603 | 62.2 |
| [P003-A](P003-A.md) | Voltage Canon | 14 | 211 | 26 | 73 | 13 | 9 | 164 | 6 | 86.796 | 62.25 |
| [P003-B](P003-B.md) | Voltage Canon | 15 | 202 | 26 | 70 | 14 | 9 | 143 | 6 | 86.733 | 62.2 |
| [P004-Core](P004-Core.md) | Interval Stair | 10 | 173 | 25 | 61 | 16 | 8 | 134 | 6 | 71.2 | 50.15 |
| [P004-A](P004-A.md) | Interval Stair | 11 | 184 | 27 | 70 | 15 | 9 | 143 | 7 | 71.74 | 50.15 |
| [P004-B](P004-B.md) | Interval Stair | 12 | 184 | 25 | 64 | 13 | 9 | 142 | 6 | 71.2 | 50.15 |
| [P005-Core](P005-Core.md) | Voltage Landmarks | 11 | 209 | 34 | 110 | 8 | 8 | 167 | 6 | 74.188 | 44.2 |
| [P005-A](P005-A.md) | Voltage Landmarks | 12 | 236 | 44 | 152 | 6 | 9 | 192 | 7 | 74.778 | 44.25 |
| [P005-B](P005-B.md) | Voltage Landmarks | 12 | 223 | 37 | 115 | 9 | 9 | 177 | 6 | 76.318 | 44.2 |

[Editable interface assignments](interfaces.json) include the original IDs and proposed parts. Change the control definitions in `interface.py` and rebuild to preserve the join. The [fifteen independent circuit records](records.json) include expanded physical obligations and source locators. [Recipe plans](recipes.json) are evaluated separately. A CSV row represents one instance, even when its group quantity exceeds one.

Run from the project root. Omit `--check` to regenerate the local artifacts.

```sh
python3 -B -m prototype.C01.build --check
python3 -B -m prototype.C01.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C01
```
