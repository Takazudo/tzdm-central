---
name: component-boomele-2-54-2x5p
description: Resolve exact BOOMELE(Boom Precision Elec) 2.54-2*5P (LCSC C5665) Eurorack 10-pin shrouded THT power header evidence - identity, bus pinout, body, land, limits and open checks. Use whenever 2.54-2*5P, C5665, a Eurorack power header choice or a power-connector substitution is relevant.
---

# Exact component evidence owner

Run `pnpm circuit:check`, read every local JSON record, and cite fact/source IDs with conditions and exact locators. Keep the record aligned with its inventory line and direct-routing case. Preserve `SOURCE UNAVAILABLE`, `UNSOURCED` and `NEEDS BENCH`; never replace exact-orderable evidence with memory, family data or same-name vendor data. A drawing does not qualify procurement, physical fit or a circuit.

This is a central library record: its inventory line is not fitted (`dnp: true`, no placements) because central has no board. A design repository that fits it owns its own placement, nets and fit evidence.

## Human component reference

- [rec-boomele-2-54-2x5p](/docs/components/records/boomele-2-54-2x5p/): BOOMELE(Boom Precision Elec) 2.54-2*5P (Eurorack 10-pin power header, shrouded (keyed box header, THT))

See the [component catalog](/docs/components/catalog/) and [cross-component rules](/docs/components/integration/). The generated pages project only records selected in `circuit/publication/selection.json`; these JSON files remain the evidence source.

## Open review points

- Only the LCSC-hosted drawing was inspected (MANUFACTURER_MIRROR); no manufacturer-hosted copy is retained, so every dimensional and rating fact is NEEDS BENCH.
- Pinout follows the Doepfer A-100 bus figure: pins 1-2 -12V (red stripe), then GND, then +12V.
- The LCSC-served drawing is an unbranded family drawing (BX2.54-2xNA); it does not name BOOMELE or 2.54-2*5P, and its 3 A rating conflicts with the listing's 1 A.
- Through-hole keyed box header: 20.32 x 8.9 mm body plus 3.0 mm tails on the far side.
