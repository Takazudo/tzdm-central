---
name: component-hoauc-hycw-pj301cm-146b
description: "Central record of the shared 3.5 mm panel jack HOAUC HYCW-PJ301CM-146B (PJ-301CM, LCSC C56407603): identity, order code, pins, limits and open checks. Use whenever this jack, its footprint or a substitution is relevant in any tzdm module."
---

# HOAUC HYCW-PJ301CM-146B: central evidence owner

Run `pnpm circuit:check`, read every local JSON record, and cite fact and source IDs with their conditions and locators. Keep `SOURCE UNAVAILABLE`, `UNSOURCED` and `NEEDS BENCH` as they are; never replace evidence for the exact order code with memory, family data or a same-name part of another maker.

This is the master record for all tzdm modules. Its inventory line is not fitted (`dnp: true`, no placements), because central has no board. Each module keeps its own copy with its placements, nets and calculations, and pins this record in `circuit/central-parts.json`. After a change here, follow `catalog/README.md`.

## Human component reference

- [rec-hycw-pj301cm-146b](/docs/components/records/hycw-pj301cm-146b/): HOAUC HYCW-PJ301CM-146B (3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT))

See the [component catalog](/docs/components/catalog/) and [cross-component rules](/docs/components/integration/). The generated pages show only records selected in `circuit/publication/selection.json`; these JSON files remain the evidence source.

## Open review points

- The owner chose this jack on 2026-12-25 in place of the Qingpu WQP518MA, which JLCPCB could not supply. **The two do not share a footprint:** the terminals differ by 0.1 to 0.4 mm.
- The drawing is a copy on the distributor host and names the part PJ-301CM. Identity, pins and sizes stay open until one real jack has been measured.
- The master symbol and footprint are in `catalog/symbols/` and `catalog/footprints/`.
