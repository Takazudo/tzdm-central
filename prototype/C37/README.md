# String bodies

Physical hold. Hardware, bench and listening tests NOT RUN. Each option is independent. Front counts include jacks. Fitted quantities apply to one instrument with either layout. IC sections have explicit assignments. Pairs count inter-board mates. Open counts candidate identities with gaps beyond assembly. Route counts unresolved assembly instances. Rail columns are conditional mA magnitudes.

| Key | Study | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P181-Core](P181-Core.md) | Duplex Scale | 7 | 180 | 12 | 17 | 14 | 7 | 15 | 180 | 71.32 | 14.0 |
| [P181-A](P181-A.md) | Duplex Scale | 9 | 199 | 12 | 21 | 10 | 7 | 15 | 199 | 71.32 | 14.0 |
| [P181-B](P181-B.md) | Duplex Scale | 9 | 191 | 12 | 19 | 12 | 7 | 15 | 191 | 71.38 | 14.0 |
| [P182-Core](P182-Core.md) | Fret Shadow | 7 | 172 | 11 | 17 | 12 | 6 | 15 | 172 | 70.38 | 13.0 |
| [P182-A](P182-A.md) | Fret Shadow | 9 | 193 | 11 | 21 | 8 | 7 | 15 | 193 | 70.38 | 13.0 |
| [P182-B](P182-B.md) | Fret Shadow | 9 | 184 | 11 | 18 | 11 | 8 | 16 | 184 | 70.45 | 13.0 |
| [P183-Core](P183-Core.md) | Wound Bass | 7 | 180 | 12 | 17 | 14 | 7 | 15 | 180 | 71.32 | 14.0 |
| [P183-A](P183-A.md) | Wound Bass | 9 | 199 | 12 | 21 | 10 | 7 | 15 | 199 | 71.32 | 14.0 |
| [P183-B](P183-B.md) | Wound Bass | 9 | 197 | 12 | 19 | 12 | 8 | 15 | 197 | 71.38 | 14.0 |
| [P184-Core](P184-Core.md) | Pedal Harp | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.38 | 14.0 |
| [P184-A](P184-A.md) | Pedal Harp | 9 | 190 | 12 | 21 | 10 | 7 | 15 | 190 | 71.38 | 14.0 |
| [P184-B](P184-B.md) | Pedal Harp | 9 | 184 | 12 | 18 | 13 | 7 | 16 | 184 | 71.38 | 14.0 |
| [P185-Core](P185-Core.md) | Sitar Jaw | 7 | 172 | 11 | 17 | 12 | 6 | 15 | 172 | 70.38 | 13.0 |
| [P185-A](P185-A.md) | Sitar Jaw | 9 | 193 | 11 | 21 | 8 | 7 | 15 | 193 | 70.38 | 13.0 |
| [P185-B](P185-B.md) | Sitar Jaw | 9 | 192 | 12 | 19 | 14 | 7 | 15 | 192 | 71.45 | 14.0 |

[Source notes](traces.md) · [Design, contrasts and verdicts](engineering.md) · [Receipts](receipts.json) · [Interfaces](interfaces.json) · [Digests](digests.json) · [Proposals](records.json) · [Obligations](recipes.json)

Both layouts use identical upright controls, up first on switches and positive travel toward pin 3 on faders. Run `python3 -B -m prototype.C37.build --check` and `python3 -B -m prototype.C37.test` from root. Omit `--check` only to renew the artifacts. Recheck both layouts against every changed digest.
