---
name: component-samsung-cl-mlcc
description: "Central record of the shared Samsung Electro-Mechanics CL capacitors: CL10A105KB8NNNC, CL10C102JB8NNNC, CL31A106KBHNNNE. Use whenever a Samsung CL capacitor, its pins, limits, footprint, order code or a substitution is relevant in any tzdm module."
---

# Samsung Electro-Mechanics CL capacitors: central evidence owner

Run `pnpm circuit:check`, read every local JSON record, and cite fact and source IDs with their conditions and locators. Keep `SOURCE UNAVAILABLE`, `UNSOURCED` and `NEEDS BENCH` as they are; never replace evidence for the exact order code with memory, family data or a same-name part of another maker.

This is the master record for all tzdm modules. Its inventory line is not fitted (`dnp: true`, no placements), because central has no board. Each module keeps its own copy with its placements, nets and calculations, and pins this record in `circuit/central-parts.json`. After a change here, follow `catalog/README.md`.

## Human component reference

- [rec-cl10a105kb8nnnc](/docs/components/records/cl10a105kb8nnnc/): Samsung Electro-Mechanics CL10A105KB8NNNC (0603)
- [rec-cl10c102jb8nnnc](/docs/components/records/cl10c102jb8nnnc/): Samsung Electro-Mechanics CL10C102JB8NNNC (0603)
- [rec-cl31a106kbhnnne](/docs/components/records/cl31a106kbhnnne/): Samsung Electro-Mechanics CL31A106KBHNNNE (1206)

See the [component catalog](/docs/components/catalog/) and [cross-component rules](/docs/components/integration/). The generated pages show only records selected in `circuit/publication/selection.json`; these JSON files remain the evidence source.

## Open review points

- CL10A105KB8NNNC: 6 facts are not confirmed by a manufacturer document or need a bench check. See its OPEN coverage entries.
- CL31A106KBHNNNE: 9 facts are not confirmed by a manufacturer document or need a bench check. See its OPEN coverage entries.
