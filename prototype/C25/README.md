# Companion lines

**Physical hold. Hardware tests NOT RUN.** Select an instrument below for its playing states, constraint, bench rejection test and visible parts table. Each proposal is one complete instrument with either Compact or Play. A and B are independent options.

| Version | Front | Fitted | Lines | Assembly open | Pairs | IC / used / parked / bypass | Identity and pin questions | Positive / negative magnitude / hot margin mA | Witness |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P121-Core](P121-Core.md) | 13 | 186 | 155 | 153 | 7 | 27/71/23/35 | C151161, C155248, C41417360, C47546, C541850, C56407603, C7501626 | 63.288/34.1/24.631 | Comparator bias |
| [P121-A](P121-A.md) | 14 | 190 | 155 | 153 | 7 | 27/72/22/35 | C151161, C155248, C41417360, C47546, C541850, C56407603, C7501626 | 63.288/34.1/24.631 | Signed limit |
| [P121-B](P121-B.md) | 18 | 199 | 168 | 166 | 7 | 28/77/21/36 | C151161, C155248, C41417360, C47546, C541850, C56407603, C7501626, C908280 | 63.288/34.1/24.631 | MASK discharge |
| [P122-Core](P122-Core.md) | 18 | 221 | 137 | 137 | 14 | 15/29/14/44 | C151161, C167874, C167879, C318884, C41417360, C47546, C541850, C56407603, C7501626, C908280 | 83.888/34.2/4.031 | Meet count |
| [P122-A](P122-A.md) | 19 | 224 | 138 | 138 | 14 | 15/30/13/44 | C151161, C167874, C167879, C318884, C41417360, C47546, C541850, C56407603, C7501626, C908280 | 83.888/34.2/4.031 | Independent reverse events |
| [P122-B](P122-B.md) | 19 | 233 | 141 | 141 | 14 | 16/30/15/45 | C151161, C167874, C167879, C318884, C41417360, C47546, C541850, C56407603, C7501626, C908280 | 84.888/34.2/3.031 | Extra reverse index |
| [P123-Core](P123-Core.md) | 15 | 202 | 169 | 160 | 5 | 25/77/15/36 | C151161, C155248, C2500, C41417360, C47546, C541850, C56407603, C7501626 | 83.7/55.1/4.219 | Worst bus pull |
| [P123-A](P123-A.md) | 16 | 220 | 179 | 170 | 5 | 27/81/17/39 | C151161, C155248, C2500, C41417360, C47546, C541850, C56407603, C7501626 | 84.75/55.15/3.169 | Mirror transfer |
| [P123-B](P123-B.md) | 16 | 210 | 173 | 164 | 5 | 25/79/13/36 | C151161, C155248, C2500, C41417360, C47546, C541850, C56407603, C7501626 | 83.7/55.1/4.219 | Gap after reversal |
| [P124-Core](P124-Core.md) | 14 | 191 | 160 | 158 | 6 | 27/75/18/37 | C151161, C155248, C41417360, C47546, C541850, C56407603, C7501626 | 74.7/46.1/13.219 | Trade error scenario |
| [P124-A](P124-A.md) | 15 | 198 | 163 | 161 | 6 | 27/77/16/37 | C151161, C155248, C41417360, C47546, C541850, C56407603, C7501626 | 74.7/46.1/13.219 | Mean mismatch |
| [P124-B](P124-B.md) | 15 | 208 | 169 | 167 | 6 | 30/83/20/41 | C151161, C155248, C41417360, C47546, C541850, C56407603, C7501626 | 75.75/46.15/12.169 | Hold drift |
| [P125-Core](P125-Core.md) | 18 | 180 | 146 | 144 | 7 | 26/76/18/34 | C151161, C41417360, C47546, C541850, C56407603, C7501626, C908280 | 60.425/34.1/27.494 | Minimum 0.1% acquisition |
| [P125-A](P125-A.md) | 19 | 201 | 163 | 161 | 7 | 28/82/18/37 | C151161, C41417360, C47546, C541850, C56407603, C7501626, C908280 | 60.475/34.15/27.444 | End of write |
| [P125-B](P125-B.md) | 19 | 188 | 146 | 144 | 7 | 27/78/18/35 | C151161, C41417360, C47546, C541850, C56407603, C7501626, C908280 | 61.425/34.1/26.494 | Recovery interval |

[Panel manifest](interfaces.csv) gives stable keys and editable legends. Use the up and down captions in order. At 0° use terminal 3 high on the faders, swapping ends at 180° to preserve upward action. The lamps are integral. The SUM legend denotes the average. Preserve every source key if the print changes.

[Candidate evidence and limits](evidence.md) · [Requirements and rollups](records.json) · [Independent recipe plans](recipes.json). Each version CSV expands to one row per instance. Never multiply by the repeated group quantity. Only the proposed installed items count. No sockets, DNP, alternates or light rods. Hardware, finishing and leads are separate. No part or process reservation.

Regenerate with `python3 prototype/C25/build.py`. Use `--check` to compare, then run `python3 prototype/C25/test.py` and `python3 prototype/shared/check.py --circuit C25`. The calculations exercise ideal behavior and bounded scenarios. They do not qualify hardware.
