# Tuned banks

Physical hold. Hardware, bench and listening tests NOT RUN. Each option is independent. Front counts include jacks. Fitted quantities apply to one instrument with either layout. IC sections have explicit assignments. Pairs count inter-board mates. Open counts candidate identities with gaps beyond assembly. Route counts unresolved assembly instances. Rail columns are conditional mA magnitudes.

| Key | Study | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P191-Core](P191-Core.md) | Rotating Damper | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.38 | 14.0 |
| [P191-A](P191-A.md) | Rotating Damper | 9 | 190 | 12 | 21 | 10 | 7 | 15 | 190 | 71.38 | 14.0 |
| [P191-B](P191-B.md) | Rotating Damper | 9 | 184 | 12 | 18 | 13 | 7 | 16 | 184 | 71.38 | 14.0 |
| [P192-Core](P192-Core.md) | Prime Choir | 6 | 170 | 12 | 16 | 15 | 7 | 15 | 170 | 71.32 | 14.0 |
| [P192-A](P192-A.md) | Prime Choir | 8 | 189 | 12 | 20 | 11 | 7 | 15 | 189 | 71.32 | 14.0 |
| [P192-B](P192-B.md) | Prime Choir | 8 | 178 | 12 | 17 | 14 | 7 | 16 | 178 | 71.38 | 14.0 |
| [P193-Core](P193-Core.md) | Rust Organ | 6 | 170 | 12 | 16 | 15 | 7 | 15 | 170 | 71.32 | 14.0 |
| [P193-A](P193-A.md) | Rust Organ | 8 | 189 | 12 | 20 | 11 | 7 | 15 | 189 | 71.32 | 14.0 |
| [P193-B](P193-B.md) | Rust Organ | 8 | 181 | 12 | 18 | 13 | 7 | 15 | 181 | 71.38 | 14.0 |
| [P194-Core](P194-Core.md) | Pass the Ring | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.38 | 14.0 |
| [P194-A](P194-A.md) | Pass the Ring | 9 | 190 | 12 | 21 | 10 | 7 | 15 | 190 | 71.38 | 14.0 |
| [P194-B](P194-B.md) | Pass the Ring | 9 | 183 | 12 | 18 | 13 | 7 | 16 | 183 | 71.45 | 14.0 |
| [P195-Core](P195-Core.md) | Held Islands | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.38 | 14.0 |
| [P195-A](P195-A.md) | Held Islands | 9 | 194 | 12 | 21 | 10 | 7 | 15 | 194 | 71.38 | 14.0 |
| [P195-B](P195-B.md) | Held Islands | 9 | 186 | 12 | 19 | 12 | 7 | 15 | 186 | 71.45 | 14.0 |

[Source notes](traces.md) · [Design, contrasts and verdicts](engineering.md) · [Receipts](receipts.json) · [Interfaces](interfaces.json) · [Digests](digests.json) · [Proposals](records.json) · [Obligations](recipes.json)

Both layouts use identical upright controls, up first on switches and positive travel toward pin 3 on faders. Run `python3 -B -m prototype.C39.build --check` and `python3 -B -m prototype.C39.test` from root. Omit `--check` only to renew the artifacts. Recheck both layouts against every changed digest.
