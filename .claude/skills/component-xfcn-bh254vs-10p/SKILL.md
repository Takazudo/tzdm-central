---
name: component-xfcn-bh254vs-10p
description: Resolve exact XFCN BH254VS-10P (LCSC C492446) Eurorack 10-pin shrouded SMD power header evidence - identity, bus pinout, body, land, limits and open checks. Use whenever BH254VS-10P, C492446, a Eurorack power header choice or a power-connector substitution is relevant.
---

# Exact component evidence owner

Run `pnpm circuit:check`, read every local JSON record, and cite fact/source IDs with conditions and exact locators. Keep the record aligned with its inventory line and direct-routing case. Preserve `SOURCE UNAVAILABLE`, `UNSOURCED` and `NEEDS BENCH`; never replace exact-orderable evidence with memory, family data or same-name vendor data. A drawing does not qualify procurement, physical fit or a circuit.

This is a central library record: its inventory line is not fitted (`dnp: true`, no placements) because central has no board. A design repository that fits it owns its own placement, nets and fit evidence.

## Human component reference

- [rec-bh254vs-10p](/docs/components/records/bh254vs-10p/): XFCN BH254VS-10P (Eurorack 10-pin power header, shrouded (keyed box header, SMD))

See the [component catalog](/docs/components/catalog/) and [cross-component rules](/docs/components/integration/). The generated pages project only records selected in `circuit/publication/selection.json`; these JSON files remain the evidence source.

## Open review points

- Only the LCSC-hosted drawing was inspected (MANUFACTURER_MIRROR); no manufacturer-hosted copy is retained, so every dimensional and rating fact is NEEDS BENCH.
- Pinout follows the Doepfer A-100 bus figure: pins 1-2 -12V (red stripe), then GND, then +12V.
- Keyed box header in SMD form: no through-hole tails on the panel side, but the body needs a clear 20.4 x 10.5 mm patch.
- Rejected for tzdm-ao J4: neither card had a run that long free of pot and jack pins.
