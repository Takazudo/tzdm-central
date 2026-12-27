# Rhythmic responses · architecture and parts

Play a strike, hold back a drum, or answer a bar. Each link opens the playing states, signal path, panel assignments, package allocation, parts table and a proposed test for that instrument.

**Physical hold. Hardware tests NOT RUN.** One complete option per row, shared by Compact and Play. A and B separately modify Core. Every group has an unresolved assembly route. Additional gaps include primary evidence, pin qualification and operating limits. Rail magnitudes are calculated operating allowances in mA before fault and startup checks.

| Version | Instrument | Front | Fitted | Groups | Pairs | ICs | Used | Parked | Bypasses | Further gaps by code | + / − |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P016-Core](P016-Core.md) | Falling Echo | 9 | 178 | 120 | 7 | 14 | 27 | 10 | 41 | C151161, C167874, C167879, C17590043, C2167479, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626 | 78.731 / 38.1 |
| [P016-A](P016-A.md) | Falling Echo | 11 | 195 | 132 | 9 | 14 | 29 | 8 | 41 | C151161, C155248, C167874, C167879, C17590043, C2167479, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626, C908280 | 78.731 / 38.1 |
| [P016-B](P016-B.md) | Falling Echo | 11 | 188 | 124 | 9 | 14 | 28 | 9 | 41 | C151161, C167874, C167879, C17590043, C2167479, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626, C908280 | 78.731 / 38.1 |
| [P017-Core](P017-Core.md) | Rested Voices | 12 | 172 | 101 | 7 | 11 | 22 | 5 | 36 | C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626 | 80.567 / 38.0 |
| [P017-A](P017-A.md) | Rested Voices | 13 | 179 | 104 | 9 | 11 | 22 | 5 | 36 | C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626, C908280 | 80.567 / 38.0 |
| [P017-B](P017-B.md) | Rested Voices | 14 | 182 | 105 | 9 | 11 | 23 | 4 | 36 | C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626, C908280 | 80.567 / 38.0 |
| [P018-Core](P018-Core.md) | Charge Beats | 9 | 164 | 125 | 7 | 26 | 69 | 13 | 35 | C151161, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626 | 69.481 / 43.1 |
| [P018-A](P018-A.md) | Charge Beats | 10 | 180 | 139 | 8 | 30 | 84 | 12 | 39 | C151161, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626, C908280 | 71.561 / 43.1 |
| [P018-B](P018-B.md) | Charge Beats | 11 | 191 | 148 | 8 | 31 | 85 | 15 | 41 | C151161, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626 | 79.957 / 49.1 |
| [P019-Core](P019-Core.md) | Rest Punctuation | 8 | 166 | 142 | 5 | 29 | 77 | 15 | 39 | C105887, C151161, C155248, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626 | 70.762 / 49.1 |
| [P019-A](P019-A.md) | Rest Punctuation | 10 | 224 | 191 | 7 | 38 | 109 | 13 | 50 | C105887, C151161, C155248, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626 | 81.828 / 55.15 |
| [P019-B](P019-B.md) | Rest Punctuation | 10 | 208 | 178 | 7 | 35 | 103 | 9 | 46 | C105887, C151161, C155248, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626 | 72.955 / 49.15 |
| [P020-Core](P020-Core.md) | Reverse Reply | 9 | 158 | 92 | 7 | 11 | 16 | 9 | 35 | C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626, C908280 | 70.762 / 32.0 |
| [P020-A](P020-A.md) | Reverse Reply | 11 | 166 | 93 | 8 | 11 | 17 | 8 | 35 | C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626, C908280 | 70.762 / 32.0 |
| [P020-B](P020-B.md) | Reverse Reply | 11 | 173 | 104 | 8 | 11 | 18 | 7 | 35 | C151161, C155248, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626, C908280 | 70.825 / 32.0 |

[Engineering decisions and evidence](engineering.md) · [Editable control definitions](surface.py) · [Panel manifest](interfaces.json) · [Circuit records](records.json) · [Recipe plans](recipes.json)

Keep the source key when editing a legend. The manifest joins each function to its front instance, part and supplier code. Swapping a toggle caption also requires checking contact polarity. The two panels use identical populated roles. There are no additional discrete lamps, rods, socketed items, DNP parts or alternates.

Run from the repository root. Omit `--check` to rebuild this directory. The generator imports the reviewed package and finish helpers from the first circuit group and calls the shared expansion and reconciliation API.

```sh
python3 -B -m prototype.C04.build --check
python3 -B -m prototype.C04.test
python3 -B -m prototype.C04.boundaries
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C04
```
