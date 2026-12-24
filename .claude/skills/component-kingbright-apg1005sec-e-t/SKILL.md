---
name: component-kingbright-apg1005sec-e-t
description: "Central record of the shared part Kingbright APG1005SEC/E-T: identity, order code, pins, limits and open checks. Use whenever APG1005SEC/E-T, its footprint or a substitution is relevant in any tzdm module."
---

# Kingbright APG1005SEC/E-T: central evidence owner

Run `pnpm circuit:check`, read every local JSON record, and cite fact and source IDs with their conditions and locators. Keep `SOURCE UNAVAILABLE`, `UNSOURCED` and `NEEDS BENCH` as they are; never replace evidence for the exact order code with memory, family data or a same-name part of another maker.

This is the master record for all tzdm modules. Its inventory line is not fitted (`dnp: true`, no placements), because central has no board. Each module keeps its own copy with its placements, nets and calculations, and pins this record in `circuit/central-parts.json`. After a change here, follow `catalog/README.md`.

## Human component reference

- [rec-apg1005sec-e-t](/docs/components/records/apg1005sec-e-t/): Kingbright APG1005SEC/E-T (0402 (1.0 x 0.5 mm) SMD LED)

See the [component catalog](/docs/components/catalog/) and [cross-component rules](/docs/components/integration/). The generated pages show only records selected in `circuit/publication/selection.json`; these JSON files remain the evidence source.

## Open review points

- The data sheet gives no value at 1 to 3 mA, where the modules run this LED. Look at the brightness on the bench, on mix4 and mix5 through the printed rod.
