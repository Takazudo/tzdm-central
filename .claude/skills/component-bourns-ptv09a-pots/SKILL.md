---
name: component-bourns-ptv09a-pots
description: "Central record of the shared Bourns PTV09A-4025F panel potentiometers: PTV09A-4025F-B103, PTV09A-4025F-B104, and PTV09A-4225F-B103 with a centre click. Use whenever a Bourns PTV09A potentiometer, its pins, limits, footprint, order code or a substitution is relevant in any tzdm module."
---

# Bourns PTV09A-4025F panel potentiometers: central evidence owner

Run `pnpm circuit:check`, read every local JSON record, and cite fact and source IDs with their conditions and locators. Keep `SOURCE UNAVAILABLE`, `UNSOURCED` and `NEEDS BENCH` as they are; never replace evidence for the exact order code with memory, family data or a same-name part of another maker.

This is the master record for all tzdm modules. Its inventory line is not fitted (`dnp: true`, no placements), because central has no board. Each module keeps its own copy with its placements, nets and calculations, and pins this record in `circuit/central-parts.json`. After a change here, follow `catalog/README.md`.

The third digit of the order code is the click: 0 none, 2 in the middle. A control with its zero in the middle takes the 2 ([rule](/docs/architecture/rules/#centre-click)). Body, pins and shaft are the same.

## Human component reference

- [rec-ptv09a-4025f-b103](/docs/components/records/ptv09a-4025f-b103/): Bourns PTV09A-4025F-B103 (9 mm potentiometer, rear mount, 25 mm flat shaft (THT))
- [rec-ptv09a-4025f-b104](/docs/components/records/ptv09a-4025f-b104/): Bourns PTV09A-4025F-B104 (9 mm potentiometer, rear mount, 25 mm flat shaft (THT))
- [rec-ptv09a-4225f-b103](/docs/components/records/ptv09a-4225f-b103/): Bourns PTV09A-4225F-B103 (the same pot as the first, with a centre click)

See the [component catalog](/docs/components/catalog/) and [cross-component rules](/docs/components/integration/). The generated pages show only records selected in `circuit/publication/selection.json`; these JSON files remain the evidence source.

## Open review points

- Nothing is ordered or allocated.
- The sheet does not say how far the click may be from the middle of the resistance. Measure it on loose samples.
