---
name: component-boomele-2-54-2x8p
description: Resolve exact BOOMELE(Boom Precision Elec) 2.54-2*8P (LCSC C3406) Eurorack 16-pin shrouded THT 16-pin power header evidence - identity, bus pinout, body, land, limits and open checks. Use whenever 2.54-2*8P, C3406, a Eurorack power header choice or a power-connector substitution is relevant.
---

# Exact component evidence owner

Run `pnpm circuit:check`, read every local JSON record, and cite fact/source IDs with conditions and exact locators. Keep the record aligned with its inventory line and direct-routing case. Preserve `SOURCE UNAVAILABLE`, `UNSOURCED` and `NEEDS BENCH`; never replace exact-orderable evidence with memory, family data or same-name vendor data. A drawing does not qualify procurement, physical fit or a circuit.

This is a central library record: its inventory line is not fitted (`dnp: true`, no placements) because central has no board. A design repository that fits it owns its own placement, nets and fit evidence.

## Human component reference

- [rec-boomele-2-54-2x8p](/docs/components/records/boomele-2-54-2x8p/): BOOMELE(Boom Precision Elec) 2.54-2*8P (Eurorack 16-pin power header, shrouded (keyed box header, THT; adds +5V, CV and Gate rows))

See the [component catalog](/docs/components/catalog/) and [cross-component rules](/docs/components/integration/). The generated pages project only records selected in `circuit/publication/selection.json`; these JSON files remain the evidence source.

## Open review points

- Only the LCSC-hosted drawing was inspected (MANUFACTURER_MIRROR); no manufacturer-hosted copy is retained, so every dimensional and rating fact is NEEDS BENCH.
- Pinout follows the Doepfer A-100 bus figure: pins 1-2 -12V (red stripe), then GND, then +12V, +5V, CV, Gate.
- 16-pin bus header: pins 11-12 +5V, 13-14 CV, 15-16 Gate by the Doepfer figure. Many modules leave 11-16 unconnected; a module that uses them must not assume every case supplies them.
- The drawing is a parametric family sheet with no manufacturer name; dimensions are evaluated at n = 8.
