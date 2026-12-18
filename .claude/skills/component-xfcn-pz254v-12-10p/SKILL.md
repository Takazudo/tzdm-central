---
name: component-xfcn-pz254v-12-10p
description: Resolve exact XFCN PZ254V-12-10P (LCSC C492422) Eurorack 10-pin unshrouded power header evidence - identity, bus pinout, body, land, limits and open checks. Use whenever PZ254V-12-10P, C492422, a Eurorack power header choice or a power-connector substitution is relevant.
---

# Exact component evidence owner

Run `pnpm circuit:check`, read every local JSON record, and cite fact/source IDs with conditions and exact locators. Keep the record aligned with its inventory line and direct-routing case. Preserve `SOURCE UNAVAILABLE`, `UNSOURCED` and `NEEDS BENCH`; never replace exact-orderable evidence with memory, family data or same-name vendor data. A drawing does not qualify procurement, physical fit or a circuit.

This is a central library record: its inventory line is not fitted (`dnp: true`, no placements) because central has no board. A design repository that fits it owns its own placement, nets and fit evidence.

## Human component reference

- [rec-pz254v-12-10p](/docs/components/records/pz254v-12-10p/): XFCN PZ254V-12-10P (Eurorack 10-pin power header, unshrouded (bare 2x5 pins, no key))

See the [component catalog](/docs/components/catalog/) and [cross-component rules](/docs/components/integration/). The generated pages project only records selected in `circuit/publication/selection.json`; these JSON files remain the evidence source.

## Open review points

- Only the LCSC-hosted drawing was inspected (MANUFACTURER_MIRROR); no manufacturer-hosted copy is retained, so every dimensional and rating fact is NEEDS BENCH.
- Pinout follows the Doepfer A-100 bus figure: pins 1-2 -12V (red stripe), then GND, then +12V.
- Unshrouded and unkeyed, as Doepfer specifies for A-100 module and bus headers; a reversed ribbon is not prevented mechanically, so the module needs reverse-supply protection and a clear -12V / stripe marking.
- Smallest footprint of the set (12.7 x 5.0 mm); chosen for tzdm-ao J4 on both the 1U and 3U boards (tzdm-ao branch claude/project-thread-670sqd).
