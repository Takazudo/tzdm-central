# Resonance · five ways to play a ringing body

Choose a patch to see its signal path, playing states, calculated limits, test and parts. Each row stands alone. A and B each change Core independently. Compact and Play use the same electrical population.

**Physical hold. Hardware tests NOT RUN.** These are proposals for one instrument. A negative hot margin fails the provisional current screen. All positive margins still depend on unqualified loads, supply protection and temperature.

| Option | Instrument | Front | Fitted | IC | Used | Parked | Pairs | Gaps | Route open | Insert | mA + | mA − | Hot margin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [P046-Core](P046-Core.md) | Strike Position Bar | 11 | 247 | 21 | 59 | 13 | 9 | 10 | 247 | 0 | 108.293 | 82.05 | -12.293 |
| [P046-A](P046-A.md) | Strike Position Bar | 12 | 273 | 24 | 71 | 13 | 9 | 10 | 273 | 0 | 110.023 | 82.15 | -14.023 |
| [P046-B](P046-B.md) | Strike Position Bar | 12 | 263 | 24 | 67 | 15 | 9 | 10 | 263 | 0 | 117.538 | 85.1 | -21.538 |
| [P047-Core](P047-Core.md) | Plucked Charge Line | 10 | 210 | 21 | 46 | 14 | 8 | 14 | 209 | 1 | 94.913 | 60.05 | 1.087 |
| [P047-A](P047-A.md) | Plucked Charge Line | 11 | 235 | 24 | 52 | 18 | 9 | 15 | 234 | 1 | 100.593 | 63.1 | -4.593 |
| [P047-B](P047-B.md) | Plucked Charge Line | 11 | 231 | 22 | 52 | 12 | 9 | 14 | 230 | 1 | 99.043 | 63.05 | -3.043 |
| [P048-Core](P048-Core.md) | Sympathetic Bridge | 12 | 242 | 20 | 56 | 12 | 8 | 10 | 242 | 0 | 99.228 | 77.05 | -3.228 |
| [P048-A](P048-A.md) | Sympathetic Bridge | 13 | 261 | 21 | 58 | 14 | 9 | 10 | 261 | 0 | 102.291 | 80.05 | -6.291 |
| [P048-B](P048-B.md) | Sympathetic Bridge | 13 | 251 | 20 | 60 | 8 | 9 | 10 | 251 | 0 | 101.488 | 77.05 | -5.488 |
| [P049-Core](P049-Core.md) | Bowed Mode | 10 | 179 | 14 | 41 | 12 | 7 | 10 | 179 | 0 | 79.418 | 69.0 | 16.582 |
| [P049-A](P049-A.md) | Bowed Mode | 11 | 202 | 17 | 46 | 14 | 8 | 11 | 202 | 0 | 88.598 | 69.05 | 7.402 |
| [P049-B](P049-B.md) | Bowed Mode | 11 | 209 | 18 | 49 | 14 | 7 | 12 | 208 | 1 | 104.853 | 80.0 | -8.853 |
| [P050-Core](P050-Core.md) | Overblown Pipe | 9 | 230 | 23 | 57 | 22 | 6 | 11 | 229 | 1 | 112.408 | 85.1 | -16.408 |
| [P050-A](P050-A.md) | Overblown Pipe | 10 | 238 | 23 | 59 | 20 | 7 | 12 | 237 | 1 | 112.908 | 85.1 | -16.908 |
| [P050-B](P050-B.md) | Overblown Pipe | 10 | 243 | 24 | 60 | 21 | 8 | 12 | 242 | 1 | 115.668 | 85.1 | -19.668 |

Front counts include all jacks. Used and parked count IC sections. Pairs count three-contact inter-board connections. Gaps count unique part numbers with evidence or role questions beyond assembly. Route open and Insert count individual parts. Rail figures are positive magnitudes in mA and hot margin is relative to 96 mA.

* [Engineering assumptions and candidate review](engineering.md) cover the recurring circuit, component decisions and next checks.
* [Interface manifest](interfaces.json) maps every source key to a proposed legend and part. Switch states are up then down. No extra controls, rods or programming interface.
* [Plans](recipes.json) list obligations before expansion. [Records](records.json) hold independent version objects including full proposed populations. Each version CSV has one row per physical item. Never multiply by the repeated group quantity.
* From the project root run `python3 -B -m prototype.C10.build` to regenerate and `python3 -B -m prototype.C10.test` to check locally. Run the shared circuit checks separately.
