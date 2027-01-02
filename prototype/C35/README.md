# Mode shapes

Physical hold. Hardware, bench and listening tests NOT RUN. Each option is independent. Front counts include jacks. Fitted quantities apply to one instrument with either layout. IC sections have explicit assignments. Pairs count inter-board mates. Open counts candidate identities with gaps beyond assembly. Route counts unresolved assembly instances. Rail columns are conditional mA magnitudes.

| Key | Study | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P171-Core](P171-Core.md) | Split Gong | 7 | 180 | 12 | 17 | 14 | 7 | 15 | 180 | 71.32 | 14.0 |
| [P171-A](P171-A.md) | Split Gong | 9 | 199 | 12 | 21 | 10 | 7 | 15 | 199 | 71.32 | 14.0 |
| [P171-B](P171-B.md) | Split Gong | 9 | 191 | 12 | 19 | 12 | 7 | 15 | 191 | 71.38 | 14.0 |
| [P172-Core](P172-Core.md) | Sand Plate | 6 | 170 | 12 | 16 | 15 | 7 | 15 | 170 | 71.32 | 14.0 |
| [P172-A](P172-A.md) | Sand Plate | 8 | 185 | 12 | 18 | 13 | 7 | 15 | 185 | 71.38 | 14.0 |
| [P172-B](P172-B.md) | Sand Plate | 8 | 185 | 12 | 20 | 11 | 7 | 15 | 185 | 71.32 | 14.0 |
| [P173-Core](P173-Core.md) | Bent Tine | 7 | 183 | 12 | 17 | 14 | 7 | 15 | 183 | 71.38 | 14.0 |
| [P173-A](P173-A.md) | Bent Tine | 9 | 194 | 12 | 20 | 11 | 7 | 15 | 194 | 71.38 | 14.0 |
| [P173-B](P173-B.md) | Bent Tine | 9 | 196 | 12 | 19 | 12 | 8 | 15 | 196 | 71.45 | 14.0 |
| [P174-Core](P174-Core.md) | Potter Bell | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.38 | 14.0 |
| [P174-A](P174-A.md) | Potter Bell | 9 | 192 | 12 | 19 | 12 | 8 | 15 | 192 | 71.45 | 14.0 |
| [P174-B](P174-B.md) | Potter Bell | 9 | 190 | 12 | 21 | 10 | 7 | 15 | 190 | 71.38 | 14.0 |
| [P175-Core](P175-Core.md) | Scored Disc | 6 | 170 | 12 | 16 | 15 | 7 | 15 | 170 | 71.32 | 14.0 |
| [P175-A](P175-A.md) | Scored Disc | 8 | 189 | 12 | 20 | 11 | 7 | 15 | 189 | 71.32 | 14.0 |
| [P175-B](P175-B.md) | Scored Disc | 8 | 181 | 12 | 18 | 13 | 7 | 15 | 181 | 71.38 | 14.0 |

[Source notes](traces.md) · [Design, contrasts and verdicts](engineering.md) · [Receipts](receipts.json) · [Interfaces](interfaces.json) · [Digests](digests.json) · [Proposals](records.json) · [Obligations](recipes.json)

Both layouts use identical upright controls, up first on switches and positive travel toward pin 3 on faders. Run `python3 -B -m prototype.C35.build --check` and `python3 -B -m prototype.C35.test` from root. Omit `--check` only to renew the artifacts. Recheck both layouts against every changed digest.
