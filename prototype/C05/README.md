# Event logic · proposed circuits

Patch a pair of drummers, hold a request, choke a voice, recognize a rhythm or count a chorus. Each row opens the playing states, electrical paths, limiting calculation, proposed experiment, channels and parts for **one** instrument. Compact and Play use the same components. All hardware tests are **NOT RUN**. Physical development remains on hold.

| Option | Front | Fitted | Lines | ICs | Used | Parked | Mate pairs | Route open × parts | Further evidence gaps by code | Test focus |
|---|---|---|---|---|---|---|---|---|---|---|
| [P021-Core](P021-Core.md) | 8 | 151 | 90 | 10 | 16 | 5 | 5 | 151 | C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626 | A second strike could consume an already matched event. |
| [P021-A](P021-A.md) | 10 | 159 | 92 | 10 | 18 | 3 | 6 | 159 | C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626 | A simultaneous pair can reverse the indicated leader. |
| [P021-B](P021-B.md) | 9 | 160 | 94 | 10 | 18 | 3 | 6 | 160 | C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626 | A changed deadline can strand a newer entry behind a long wait. |
| [P022-Core](P022-Core.md) | 9 | 132 | 93 | 22 | 52 | 14 | 1 | 132 | C151161, C17590043, C2500, C41417360, C47546, C541850, C56407603, C7501626, C908280 | Setup or reset time at a beat may admit two fills. |
| [P022-A](P022-A.md) | 10 | 140 | 101 | 23 | 58 | 12 | 1 | 140 | C151161, C17590043, C2500, C41417360, C47546, C541850, C56407603, C7501626, C908280 | The count might release PEND before the second beat. |
| [P022-B](P022-B.md) | 11 | 156 | 114 | 24 | 58 | 16 | 1 | 156 | C151161, C155248, C17590043, C2500, C41417360, C47546, C541850, C56407603, C7501626, C908280, Ecomp_Chip_SSI_2164_Red | The closing edge can leak a click through VC. |
| [P023-Core](P023-Core.md) | 10 | 165 | 97 | 10 | 18 | 3 | 7 | 165 | C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626, C908280 | An obsolete winner could open for one tick. |
| [P023-A](P023-A.md) | 13 | 192 | 115 | 12 | 23 | 6 | 8 | 192 | C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626, C908280 | A fading tail might follow the wrong retrigger. |
| [P023-B](P023-B.md) | 12 | 173 | 98 | 10 | 19 | 2 | 8 | 173 | C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626, C908280 | A denied attack might emerge after timeout. |
| [P024-Core](P024-Core.md) | 11 | 164 | 93 | 10 | 16 | 5 | 7 | 164 | C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626, C908280 | An edit might reinterpret partial progress. |
| [P024-A](P024-A.md) | 13 | 179 | 97 | 10 | 17 | 4 | 8 | 179 | C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626, C908280 | Accent setup could qualify an early accent. |
| [P024-B](P024-B.md) | 13 | 179 | 102 | 11 | 19 | 6 | 8 | 179 | C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626, C908280 | CLEAR may be confused with any miss. |
| [P025-Core](P025-Core.md) | 14 | 154 | 117 | 21 | 54 | 12 | 1 | 154 | C151161, C17590043, C2500, C41417360, C47546, C541850, C56407603, C7501626, C908280 | Residual charge could shorten the second dwell. |
| [P025-A](P025-A.md) | 15 | 174 | 137 | 23 | 58 | 14 | 1 | 174 | C151161, C17590043, C2500, C41417360, C47546, C541850, C56407603, C7501626, C908280 | An excess vote could start a new dwell. |
| [P025-B](P025-B.md) | 15 | 166 | 121 | 24 | 61 | 11 | 1 | 166 | C151161, C17590043, C2500, C41417360, C47546, C541850, C56407603, C7501626, C908280 | POLL skew might latch a mixed vote. |

**Design hold** · P021, P023 and P024 now prepare the next tick’s choices ahead of the input sample. The 140 µs conditional calculation leaves 10 µs against the unchanged 150 µs requirement. Receiver propagation, execution ceilings and fixed write phase are unverified. A3/A4 silicon and pull-free gate input levels also need verification. See [electrical review](engineering.md#command-deadline).

[Engineering and sourcing](engineering.md) explains the scope of each gap. All routes await assembly review. No combination is a purchase list. Socketed parts, external lamp rods, trimmers, DNP items and substitutes are absent. Each report separates its finishing sets, supports and leads.

[Editable front mapping](interfaces.csv) has one row per stable version and control. Keep source keys when changing legends. The [JSON](records.json) contains fifteen independent populations and their directed diagrams. [Recipe requests](recipes.json) preserve the pre-rollup obligations. CSV group quantities repeat on each instance, so count rows once.

Run from the repository root with Python 3.10 or later.

```sh
python3 prototype/C05/build.py --check
python3 prototype/C05/test.py
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C05
```

To rebuild after reviewing a source change, run the first command without the flag. These checks exercise the proposal and arithmetic only.
