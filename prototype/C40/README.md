# Contact resonance

Physical hold. Hardware, bench and listening tests NOT RUN. Each option is independent. Front counts include jacks. Fitted quantities apply to one instrument with either layout. IC sections have explicit assignments. Pairs count inter-board mates. Open counts candidate identities with gaps beyond assembly. Route counts unresolved assembly instances. Rail columns are conditional mA magnitudes.

| Key | Study | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P196-Core](P196-Core.md) | Marble Tray | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.38 | 14.0 |
| [P196-A](P196-A.md) | Marble Tray | 9 | 194 | 12 | 21 | 10 | 7 | 15 | 194 | 71.38 | 14.0 |
| [P196-B](P196-B.md) | Marble Tray | 9 | 186 | 12 | 19 | 12 | 7 | 15 | 186 | 71.45 | 14.0 |
| [P197-Core](P197-Core.md) | Finger Bowl | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.38 | 14.0 |
| [P197-A](P197-A.md) | Finger Bowl | 9 | 194 | 12 | 21 | 10 | 7 | 15 | 194 | 71.38 | 14.0 |
| [P197-B](P197-B.md) | Finger Bowl | 9 | 186 | 12 | 19 | 12 | 7 | 15 | 186 | 71.45 | 14.0 |
| [P198-Core](P198-Core.md) | Bead Curtain | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.38 | 14.0 |
| [P198-A](P198-A.md) | Bead Curtain | 9 | 194 | 12 | 21 | 10 | 7 | 15 | 194 | 71.38 | 14.0 |
| [P198-B](P198-B.md) | Bead Curtain | 9 | 186 | 12 | 19 | 12 | 7 | 15 | 186 | 71.45 | 14.0 |
| [P199-Core](P199-Core.md) | Paper Rattle | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.38 | 14.0 |
| [P199-A](P199-A.md) | Paper Rattle | 9 | 194 | 12 | 21 | 10 | 7 | 15 | 194 | 71.38 | 14.0 |
| [P199-B](P199-B.md) | Paper Rattle | 9 | 186 | 12 | 19 | 12 | 7 | 15 | 186 | 71.45 | 14.0 |
| [P200-Core](P200-Core.md) | Latch Chime | 7 | 176 | 12 | 17 | 14 | 7 | 15 | 176 | 71.32 | 14.0 |
| [P200-A](P200-A.md) | Latch Chime | 9 | 193 | 13 | 21 | 12 | 7 | 15 | 193 | 72.32 | 15.0 |
| [P200-B](P200-B.md) | Latch Chime | 9 | 189 | 13 | 19 | 14 | 7 | 15 | 189 | 72.38 | 15.0 |

[Source notes](traces.md) · [Design, contrasts and verdicts](engineering.md) · [Receipts](receipts.json) · [Interfaces](interfaces.json) · [Digests](digests.json) · [Proposals](records.json) · [Obligations](recipes.json)

Both layouts use identical upright controls, up first on switches and positive travel toward pin 3 on faders. Run `python3 -B -m prototype.C40.build --check` and `python3 -B -m prototype.C40.test` from root. Omit `--check` only to renew the artifacts. Recheck both layouts against every changed digest.
