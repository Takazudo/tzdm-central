# Resonant air

Physical hold. Hardware, bench and listening tests NOT RUN. Each option is independent. Front counts include jacks. Fitted quantities apply to one instrument with either layout. IC sections have explicit assignments. Pairs count inter-board mates. Open counts candidate identities with gaps beyond assembly. Route counts unresolved assembly instances. Rail columns are conditional mA magnitudes.

| Key | Study | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P176-Core](P176-Core.md) | Bottle Row | 6 | 170 | 12 | 16 | 15 | 7 | 15 | 170 | 71.32 | 14.0 |
| [P176-A](P176-A.md) | Bottle Row | 8 | 185 | 12 | 20 | 11 | 7 | 15 | 185 | 71.32 | 14.0 |
| [P176-B](P176-B.md) | Bottle Row | 8 | 181 | 12 | 18 | 13 | 7 | 15 | 181 | 71.38 | 14.0 |
| [P177-Core](P177-Core.md) | Side Hole | 6 | 167 | 11 | 16 | 13 | 6 | 15 | 167 | 70.32 | 13.0 |
| [P177-A](P177-A.md) | Side Hole | 8 | 186 | 11 | 20 | 9 | 6 | 15 | 186 | 70.32 | 13.0 |
| [P177-B](P177-B.md) | Side Hole | 8 | 177 | 11 | 17 | 12 | 7 | 16 | 177 | 70.38 | 13.0 |
| [P178-Core](P178-Core.md) | Twin Jars | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.38 | 14.0 |
| [P178-A](P178-A.md) | Twin Jars | 9 | 194 | 12 | 21 | 10 | 7 | 15 | 194 | 71.38 | 14.0 |
| [P178-B](P178-B.md) | Twin Jars | 9 | 192 | 12 | 19 | 12 | 8 | 15 | 192 | 71.45 | 14.0 |
| [P179-Core](P179-Core.md) | Accordion Lung | 7 | 175 | 12 | 17 | 14 | 7 | 15 | 175 | 71.38 | 14.0 |
| [P179-A](P179-A.md) | Accordion Lung | 9 | 194 | 12 | 21 | 10 | 7 | 15 | 194 | 71.38 | 14.0 |
| [P179-B](P179-B.md) | Accordion Lung | 9 | 183 | 12 | 18 | 13 | 7 | 16 | 183 | 71.45 | 14.0 |
| [P180-Core](P180-Core.md) | Horn Return | 6 | 170 | 12 | 16 | 15 | 7 | 15 | 170 | 71.32 | 14.0 |
| [P180-A](P180-A.md) | Horn Return | 8 | 189 | 12 | 20 | 11 | 7 | 15 | 189 | 71.32 | 14.0 |
| [P180-B](P180-B.md) | Horn Return | 8 | 181 | 12 | 18 | 13 | 7 | 15 | 181 | 71.38 | 14.0 |

[Source notes](traces.md) · [Design, contrasts and verdicts](engineering.md) · [Receipts](receipts.json) · [Interfaces](interfaces.json) · [Digests](digests.json) · [Proposals](records.json) · [Obligations](recipes.json)

Both layouts use identical upright controls, up first on switches and positive travel toward pin 3 on faders. Run `python3 -B -m prototype.C36.build --check` and `python3 -B -m prototype.C36.test` from root. Omit `--check` only to renew the artifacts. Recheck both layouts against every changed digest.
