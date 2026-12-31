# Digital Processes

**Proposals only. Physical hold. Hardware, bench and listening NOT RUN.** Read one row per instrument. Both variations start from Core. Open counts identities with gaps beyond assembly. Route counts instances missing process approval. Rails are estimates in mA.

| Key | Study | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P251-Core](P251-Core.md) | Cell Garden | 7 | 150 | 10 | 17 | 9 | 7 | 14 | 150 | 49.04 | 14 |
| [P251-A](P251-A.md) | Cell Garden | 9 | 165 | 11 | 20 | 10 | 7 | 14 | 165 | 50.04 | 15 |
| [P251-B](P251-B.md) | Cell Garden | 9 | 158 | 10 | 18 | 8 | 7 | 15 | 158 | 49.1 | 14 |
| [P252-Core](P252-Core.md) | Walk Ledger | 7 | 150 | 10 | 16 | 10 | 7 | 14 | 150 | 49.04 | 14 |
| [P252-A](P252-A.md) | Walk Ledger | 9 | 164 | 11 | 19 | 9 | 7 | 14 | 164 | 50.04 | 15 |
| [P252-B](P252-B.md) | Walk Ledger | 9 | 158 | 10 | 17 | 9 | 7 | 15 | 158 | 49.1 | 14 |
| [P253-Core](P253-Core.md) | Slope Alphabet | 8 | 156 | 10 | 18 | 8 | 7 | 14 | 156 | 49.04 | 14 |
| [P253-A](P253-A.md) | Slope Alphabet | 10 | 177 | 12 | 23 | 9 | 7 | 14 | 177 | 51.04 | 16 |
| [P253-B](P253-B.md) | Slope Alphabet | 10 | 164 | 10 | 19 | 7 | 7 | 15 | 164 | 49.1 | 14 |
| [P254-Core](P254-Core.md) | Pendulum Vote | 9 | 162 | 11 | 20 | 10 | 7 | 13 | 162 | 50.1 | 15 |
| [P254-A](P254-A.md) | Pendulum Vote | 11 | 178 | 11 | 23 | 7 | 8 | 14 | 178 | 50.1 | 15 |
| [P254-B](P254-B.md) | Pendulum Vote | 11 | 170 | 11 | 21 | 9 | 7 | 14 | 170 | 50.17 | 15 |
| [P255-Core](P255-Core.md) | Elastic Plot | 8 | 156 | 10 | 18 | 8 | 7 | 14 | 156 | 49.04 | 14 |
| [P255-A](P255-A.md) | Elastic Plot | 10 | 177 | 12 | 23 | 9 | 7 | 14 | 177 | 51.04 | 16 |
| [P255-B](P255-B.md) | Elastic Plot | 10 | 164 | 10 | 19 | 7 | 7 | 15 | 164 | 49.1 | 14 |

[Application receipts](receipts.json) · [Actions and sources](traces.md) · [Calculations](engineering.md) · [Contracts](interfaces.json) · [Digest map](digests.json) · [Records](records.json) · [Recipes](recipes.json) · [Numerical checks](test.py)

Run from root with the pinned interpreter. Use build without the flag only to regenerate.

```sh
python3 -B -m prototype.C51.build --check
python3 -B -m prototype.C51.test
python3 prototype/shared/check.py --circuit C51
```
