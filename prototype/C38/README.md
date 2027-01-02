# Moving pickups

Physical hold. Hardware, bench and listening tests NOT RUN. Each option is independent. Front counts include jacks. Fitted quantities apply to one instrument with either layout. IC sections have explicit assignments. Pairs count inter-board mates. Open counts candidate identities with gaps beyond assembly. Route counts unresolved assembly instances. Rail columns are conditional mA magnitudes.

| Key | Study | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P186-Core](P186-Core.md) | Rim Walker | 8 | 184 | 12 | 20 | 11 | 7 | 15 | 184 | 71.38 | 14.0 |
| [P186-A](P186-A.md) | Rim Walker | 10 | 199 | 12 | 23 | 8 | 7 | 15 | 199 | 71.38 | 14.0 |
| [P186-B](P186-B.md) | Rim Walker | 10 | 193 | 12 | 21 | 10 | 7 | 16 | 193 | 71.38 | 14.0 |
| [P187-Core](P187-Core.md) | Polar Cross | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.38 | 14.0 |
| [P187-A](P187-A.md) | Polar Cross | 9 | 194 | 12 | 21 | 10 | 7 | 15 | 194 | 71.38 | 14.0 |
| [P187-B](P187-B.md) | Polar Cross | 9 | 186 | 12 | 19 | 12 | 7 | 15 | 186 | 71.45 | 14.0 |
| [P188-Core](P188-Core.md) | Shadow Mic | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.38 | 14.0 |
| [P188-A](P188-A.md) | Shadow Mic | 9 | 194 | 12 | 21 | 10 | 7 | 15 | 194 | 71.38 | 14.0 |
| [P188-B](P188-B.md) | Shadow Mic | 9 | 183 | 12 | 18 | 13 | 7 | 16 | 183 | 71.45 | 14.0 |
| [P189-Core](P189-Core.md) | Drum Spine | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.38 | 14.0 |
| [P189-A](P189-A.md) | Drum Spine | 9 | 194 | 12 | 21 | 10 | 7 | 15 | 194 | 71.38 | 14.0 |
| [P189-B](P189-B.md) | Drum Spine | 9 | 186 | 12 | 19 | 12 | 7 | 15 | 186 | 71.45 | 14.0 |
| [P190-Core](P190-Core.md) | Room Chalk | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.38 | 14.0 |
| [P190-A](P190-A.md) | Room Chalk | 9 | 194 | 12 | 21 | 10 | 7 | 15 | 194 | 71.38 | 14.0 |
| [P190-B](P190-B.md) | Room Chalk | 9 | 186 | 12 | 19 | 12 | 7 | 15 | 186 | 71.45 | 14.0 |

[Source notes](traces.md) · [Design, contrasts and verdicts](engineering.md) · [Receipts](receipts.json) · [Interfaces](interfaces.json) · [Digests](digests.json) · [Proposals](records.json) · [Obligations](recipes.json)

Both layouts use identical upright controls, up first on switches and positive travel toward pin 3 on faders. Run `python3 -B -m prototype.C38.build --check` and `python3 -B -m prototype.C38.test` from root. Omit `--check` only to renew the artifacts. Recheck both layouts against every changed digest.
