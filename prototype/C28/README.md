# Metallic voices and clocked rumble

**Physical hold. Hardware and listening tests NOT RUN.** Each link is one proposed instrument for either front. A and B each start from Core. Quantities must never be combined. Rails are conditional continuous mA estimates. Open counts MPNs with gaps beyond assembly. Route counts instances awaiting assembly evidence.

| Key | Study | Front | Fitted | IC | Used | Parked | Pairs | Open | Route | +12 | −12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [P136-Core](P136-Core.md) | 808 Hats | 9 | 186 | 12 | 18 | 13 | 7 | 15 | 186 | 71.45 | 14.0 |
| [P136-A](P136-A.md) | 808 Hats | 11 | 206 | 12 | 22 | 9 | 8 | 15 | 206 | 71.45 | 14.0 |
| [P136-B](P136-B.md) | 808 Hats | 11 | 201 | 13 | 20 | 13 | 8 | 15 | 201 | 72.51 | 15.0 |
| [P137-Core](P137-Core.md) | 909 Hats | 9 | 186 | 12 | 18 | 13 | 7 | 15 | 186 | 71.45 | 14.0 |
| [P137-A](P137-A.md) | 909 Hats | 11 | 207 | 12 | 23 | 8 | 8 | 15 | 207 | 71.45 | 14.0 |
| [P137-B](P137-B.md) | 909 Hats | 11 | 201 | 13 | 20 | 13 | 8 | 15 | 201 | 72.51 | 15.0 |
| [P138-Core](P138-Core.md) | 909 Ride | 7 | 175 | 12 | 16 | 15 | 7 | 15 | 175 | 71.38 | 14.0 |
| [P138-A](P138-A.md) | 909 Ride | 9 | 190 | 12 | 20 | 11 | 7 | 15 | 190 | 71.38 | 14.0 |
| [P138-B](P138-B.md) | 909 Ride | 9 | 187 | 12 | 17 | 14 | 7 | 16 | 187 | 71.38 | 14.0 |
| [P139-Core](P139-Core.md) | Rumble Grid | 16 | 256 | 16 | 38 | 9 | 10 | 16 | 256 | 73.84 | 16.2 |
| [P139-A](P139-A.md) | Rumble Grid | 18 | 276 | 18 | 42 | 13 | 10 | 16 | 276 | 75.9 | 18.2 |
| [P139-B](P139-B.md) | Rumble Grid | 18 | 274 | 17 | 41 | 10 | 11 | 16 | 274 | 74.9 | 17.2 |
| [P140-Core](P140-Core.md) | Rumble Press | 16 | 341 | 23 | 61 | 11 | 10 | 18 | 341 | 92.84 | 35.2 |
| [P140-A](P140-A.md) | Rumble Press | 18 | 366 | 25 | 66 | 14 | 10 | 18 | 366 | 94.84 | 37.2 |
| [P140-B](P140-B.md) | Rumble Press | 19 | 360 | 25 | 68 | 12 | 10 | 18 | 360 | 94.9 | 37.2 |

[Trace notes](traces.md) · [Engineering and bench plan](engineering.md) · [Part access receipts](receipts.json) · [Controls](interfaces.json) · [Circuit digests](digests.json) · [Records](records.json) · [Plans](recipes.json)

D28 should keep every ID and use the printed spelling verbatim. Switch positions are POS.1 then POS.3. Up increases every fader. At 0° connect pin 3 high, 1 low. At 180° swap ends. Pin 2 reads travel, B+ E− and L open. Review each parsed digest before binding. No layout or physical clearance is asserted here.

From the repository root, omit `--check` to regenerate. The checks require no network or original media. With the [panel dependencies](../panel-tools/README.md) installed, add `--panel Identity` to the group test to invoke the actual profile and track checks.

```sh
python3 -B -m prototype.C28.build --check
python3 -B -m prototype.C28.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C28
```
