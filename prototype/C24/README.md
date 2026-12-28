# Articulation · fifteen instruments

**Proposed only. Physical hold. Hardware tests NOT RUN.** Each option is one complete population for either front. Select a row for the playing states, diagram, analog or scheduling assumptions, pressure test, connector order, channel assignments and BOM. All grouped lines have an open assembly route. The final column flags other open fields including contact, programming, lamp and identity evidence. Each expanded CSV row is one proposed part. Never sum its repeated group quantity.

| Option | Front | Fitted | Pairs | IC/used/parked/bypass | Open lines | + / − mA | Other gaps by code |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [P116-Core](P116-Core.md) | 16 | 226 | 10 | 32/103/4/44 | 167 | 83.57 / 56.15 | C151161, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626 |
| [P116-A](P116-A.md) | 22 | 288 | 12 | 45/145/8/59 | 225 | 86.91 / 56.25 | C151161, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626, C908280 |
| [P116-B](P116-B.md) | 17 | 237 | 10 | 33/106/5/46 | 177 | 83.62 / 56.2 | C151161, C155248, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626 |
| [P117-Core](P117-Core.md) | 15 | 200 | 10 | 13/23/10/39 | 115 | 92.245 / 44.0 | C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626, C908280 |
| [P117-A](P117-A.md) | 16 | 205 | 10 | 13/24/9/39 | 120 | 92.308 / 44.0 | C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626, C908280 |
| [P117-B](P117-B.md) | 20 | 219 | 12 | 13/23/10/39 | 115 | 92.245 / 44.0 | C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626, C908280 |
| [P118-Core](P118-Core.md) | 13 | 195 | 9 | 31/91/8/42 | 146 | 76.79 / 49.15 | C151161, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626 |
| [P118-A](P118-A.md) | 14 | 217 | 9 | 35/106/7/46 | 160 | 79.02 / 49.15 | C151161, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626 |
| [P118-B](P118-B.md) | 14 | 200 | 9 | 32/92/11/44 | 147 | 82.853 / 55.15 | C151161, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626 |
| [P119-Core](P119-Core.md) | 11 | 177 | 6 | 12/22/7/37 | 104 | 88.375 / 38.0 | C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626 |
| [P119-A](P119-A.md) | 16 | 198 | 9 | 12/22/7/37 | 107 | 88.375 / 38.0 | C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626, C908280 |
| [P119-B](P119-B.md) | 12 | 188 | 7 | 12/23/6/37 | 107 | 89.505 / 38.0 | C151161, C167874, C167879, C17590043, C2500, C318884, C39843328, C41417360, C47546, C541850, C56407603, C7501626 |
| [P120-Core](P120-Core.md) | 14 | 195 | 8 | 34/103/6/44 | 143 | 69.71 / 44.15 | C151161, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626 |
| [P120-A](P120-A.md) | 18 | 225 | 10 | 39/123/6/49 | 169 | 71.87 / 44.15 | C151161, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626, C908280 |
| [P120-B](P120-B.md) | 15 | 270 | 9 | 50/154/9/63 | 215 | 77.99 / 50.25 | C151161, C155248, C17590043, C2167479, C2500, C41417360, C47546, C541850, C56407603, C7501626 |

**[C87360 minimum load HOLD](evidence.md#logic-regulator-minimum-load) applies to all fifteen options.** The current columns budget rack demand. The last column tracks grouped part evidence. The separate operating-condition hold is recorded in each study under C87360 static subtotal and in its failure conditions. No additional load has been selected.

[Engineering and sourcing](evidence.md) · [Circuit records](records.json) · [Independent recipe obligations](recipes.json) · [Panel handoff](interfaces.csv)

Both arrangements keep the full control set. Preserve the first letter of the source key as its role and use the label field separately. W1 through W5 shorten WIDTH to protect the digit. Switch captions read up then down. No centre clicks. Reverse the track terminals when rotating a slider to keep upward travel positive. Front parts include integral lamps. No separate lamp rods, DNP, sockets or alternates. Knobs, fasteners, nut and washer sets, spacers, panel and removable leads are counted separately in each report.

Run at repository root using Python 3.10 or later. Omit --check to regenerate this directory. The authoring helpers import the reviewed step-memory allocator and finishing schedule and call the common circuit recipe API. The shared validator only needs the emitted records and plans.

```sh
python3 -B -m prototype.C24.build --check
python3 -B -m prototype.C24.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C24
```
