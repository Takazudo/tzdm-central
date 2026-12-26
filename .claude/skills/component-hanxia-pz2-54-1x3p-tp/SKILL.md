---
name: component-hanxia-pz2-54-1x3p-tp
description: "Central record of the shared part hanxia HX PZ2.54-1x3P TP-YQ: identity, order code, pins, limits and open checks. Use whenever HX PZ2.54-1x3P TP-YQ, its footprint or a substitution is relevant in any tzdm module."
---

# hanxia HX PZ2.54-1x3P TP-YQ: central evidence owner

Run `pnpm circuit:check`, read every local JSON record, and cite fact and source IDs with their conditions and locators. Keep `SOURCE UNAVAILABLE`, `UNSOURCED` and `NEEDS BENCH` as they are; never replace evidence for the exact order code with memory, family data or a same-name part of another maker.

This is the master record for all tzdm modules. Its inventory line is not fitted (`dnp: true`, no placements), because central has no board. Each module keeps its own copy with its placements, nets and calculations, and pins this record in `circuit/central-parts.json`. After a change here, follow `catalog/README.md`.

## Human component reference

- [rec-hx-pz2-54-1x3p-tp-yq](/docs/components/records/hx-pz2-54-1x3p-tp-yq/): hanxia HX PZ2.54-1x3P TP-YQ (1x3 pin header, 2.54 mm, staggered SMD feet, vertical)

See the [component catalog](/docs/components/catalog/) and [cross-component rules](/docs/components/integration/). The generated pages show only records selected in `circuit/publication/selection.json`; these JSON files remain the evidence source.

## Open review points

- Plug and socket come from different makers. Measure the first mated pair: the insulators must not touch before the spacers are tight.
