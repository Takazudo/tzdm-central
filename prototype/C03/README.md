# Five ways to play time

**Physical hold. All hardware tests NOT RUN.** Choose a version for its patch, timing, controls, signal flow, calculations and quantity-one population. A and B are separate variations. Compact and Play use exactly the same parts for that version. Power figures are continuous estimates in mA. Every group still needs assembly confirmation.

| Version | Instrument | Front | Fitted | Groups | Pairs | ICs | Used | Parked | Bypass | +12 | −12 | Source gaps and holds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P011-Core](P011-Core.md) | Elastic Offbeat | 9 | 187 | 155 | 8 | 31 | 91 | 11 | 40 | 65.78 | 44.1 | C151161, C155248, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626, warm insulation |
| [P011-A](P011-A.md) | Elastic Offbeat | 10 | 209 | 172 | 9 | 34 | 103 | 11 | 45 | 74.875 | 50.15 | C151161, C155248, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626, warm insulation |
| [P011-B](P011-B.md) | Elastic Offbeat | 10 | 265 | 225 | 9 | 45 | 139 | 10 | 60 | 95.22 | 68.25 | 584-AD734ANZ, C151161, C155248, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626, current supply route, divider accuracy, warm insulation, charging peaks |
| [P012-Core](P012-Core.md) | Clock Flywheel | 8 | 118 | 87 | 9 | 16 | 34 | 11 | 22 | 53.24 | 32.05 | C151161, C17590043, C2500, C2651240, C41417360, C47546, C541850, C56407603, C7501626, C908280, capture |
| [P012-A](P012-A.md) | Clock Flywheel | 9 | 128 | 95 | 10 | 18 | 42 | 11 | 24 | 53.78 | 32.05 | C151161, C17590043, C2500, C2651240, C41417360, C47546, C541850, C56407603, C7501626, C908280, capture |
| [P012-B](P012-B.md) | Clock Flywheel | 10 | 140 | 104 | 9 | 21 | 48 | 13 | 28 | 60.843 | 38.05 | C151161, C17590043, C2167479, C2500, C2651240, C41417360, C47546, C541850, C56407603, C7501626, C908280, capture, warm insulation |
| [P013-Core](P013-Core.md) | Trigger Fan | 12 | 207 | 161 | 7 | 37 | 104 | 12 | 45 | 74.553 | 44.05 | C151161, C17590043, C2500, C41417360, C47546, C541850, C56407603, C7501626 |
| [P013-A](P013-A.md) | Trigger Fan | 17 | 299 | 240 | 9 | 64 | 200 | 14 | 75 | 86.855 | 56.1 | C151161, C17590043, C2500, C41417360, C47546, C541850, C56407603, C7501626, near ties |
| [P013-B](P013-B.md) | Trigger Fan | 13 | 251 | 197 | 7 | 42 | 122 | 12 | 54 | 88.783 | 56.15 | C151161, C17590043, C2500, C41417360, C47546, C541850, C56407603, C7501626 |
| [P014-Core](P014-Core.md) | Gate Tailor | 8 | 186 | 156 | 7 | 33 | 95 | 13 | 43 | 66.483 | 44.15 | C151161, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626, warm insulation |
| [P014-A](P014-A.md) | Gate Tailor | 9 | 206 | 174 | 8 | 38 | 113 | 11 | 48 | 67.023 | 44.15 | C151161, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626, C908280, warm insulation |
| [P014-B](P014-B.md) | Gate Tailor | 9 | 212 | 178 | 7 | 37 | 111 | 11 | 48 | 72.483 | 50.15 | C151161, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626, warm insulation |
| [P015-Core](P015-Core.md) | Divider Chords | 10 | 173 | 109 | 7 | 13 | 27 | 6 | 39 | 81.853 | 38.05 | C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626, boot current |
| [P015-A](P015-A.md) | Divider Chords | 11 | 184 | 112 | 7 | 14 | 28 | 7 | 40 | 83.983 | 38.05 | C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626, boot current |
| [P015-B](P015-B.md) | Divider Chords | 12 | 185 | 115 | 7 | 14 | 30 | 7 | 41 | 87.916 | 44.05 | C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626, boot current |

[Engineering and component evidence](evidence.md) · [Full records](records.json) · [Physical obligations](recipes.json) · [Panel handoff](interfaces.json)

The local test includes [timing regressions](review.py) for phase normalization, damped capture, event priority and erase margins. It checks that the known physical counterexamples remain disclosed.

Edit legends and roles in `interface.py` and regenerate the handoff. Keep source keys and direction. Toggle order is open then grounded sense, proposed up then down. Reverse fader track ends on inverted parts. Keep all controls and their lamp functions in each arrangement. No supplemental front devices, socketed devices, alternate populations or DNP parts. Finishing items and leads appear below each parts table.

Run from the repository root. Omit `--check` to regenerate this group.

```sh
python3 -B -m prototype.C03.build --check
python3 -B -m prototype.C03.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C03
```
