---
name: component-dailywell-2ms-toggles
description: "Central record of the shared Dailywell 2MS panel toggles: 2MS1T1B1M2QES-5, 2MS3T1B1M2QES, 2MS3T1B1M1QES-5. Use whenever a Dailywell 2MS toggle, its pins, limits, footprint, order code or a substitution is relevant in any tzdm module."
---

# Dailywell 2MS panel toggles: central evidence owner

Run `pnpm circuit:check`, read every local JSON record, and cite fact and source IDs with their conditions and locators. Keep `SOURCE UNAVAILABLE`, `UNSOURCED` and `NEEDS BENCH` as they are; never replace evidence for the exact order code with memory, family data or a same-name part of another maker.

This is the master record for all tzdm modules. Its inventory line is not fitted (`dnp: true`, no placements), because central has no board. Each module keeps its own copy with its placements, nets and calculations, and pins this record in `circuit/central-parts.json`. After a change here, follow `catalog/README.md`.

## Human component reference

- [rec-toggle-2ms1t1b1m2qes-5](/docs/components/records/toggle-2ms1t1b1m2qes-5/): Dailywell 2MS1T1B1M2QES-5 (miniature toggle, SPDT ON-ON, 10-48 bushing (THT))
- [rec-toggle-2ms3t1b1m2qes](/docs/components/records/toggle-2ms3t1b1m2qes/): Dailywell 2MS3T1B1M2QES (miniature toggle, SPDT ON-OFF-ON, 10-48 bushing (THT))
- [rec-toggle-2ms3t1b1m1qes-5](/docs/components/records/toggle-2ms3t1b1m1qes-5/): Dailywell 2MS3T1B1M1QES-5 (miniature toggle, SPDT ON-OFF-ON, 10-48 bushing, solder lugs (THT))

See the [component catalog](/docs/components/catalog/) and [cross-component rules](/docs/components/integration/). The generated pages show only records selected in `circuit/publication/selection.json`; these JSON files remain the evidence source.

## Open review points

- 2MS1T1B1M2QES-5: 7 facts are not confirmed by a manufacturer document or need a bench check. See its OPEN coverage entries.
- 2MS3T1B1M2QES: 6 facts are not confirmed by a manufacturer document or need a bench check. See its OPEN coverage entries.
- 2MS3T1B1M1QES-5: the lever direction, the fit of the lugs in the slots and the contact at tiny currents need a bench check. See its OPEN coverage entries.
