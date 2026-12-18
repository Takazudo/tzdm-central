---
name: component-xunpu-idc2-54-01-05pzs
description: Resolve exact XUNPU IDC2.54-01-05PZS (LCSC C7501626) Eurorack 10-pin shrouded THT alternate power header evidence - identity, bus pinout, body, land, limits and open checks. Use whenever IDC2.54-01-05PZS, C7501626, a Eurorack power header choice or a power-connector substitution is relevant.
---

# Exact component evidence owner

Run `pnpm circuit:check`, read every local JSON record, and cite fact/source IDs with conditions and exact locators. Keep the record aligned with its inventory line and direct-routing case. Preserve `SOURCE UNAVAILABLE`, `UNSOURCED` and `NEEDS BENCH`; never replace exact-orderable evidence with memory, family data or same-name vendor data. A drawing does not qualify procurement, physical fit or a circuit.

This is a central library record: its inventory line is not fitted (`dnp: true`, no placements) because central has no board. A design repository that fits it owns its own placement, nets and fit evidence.

## Human component reference

- [rec-idc2-54-01-05pzs](/docs/components/records/idc2-54-01-05pzs/): XUNPU IDC2.54-01-05PZS (Eurorack 10-pin power header, shrouded (keyed box header, THT, XUNPU second source))

See the [component catalog](/docs/components/catalog/) and [cross-component rules](/docs/components/integration/). The generated pages project only records selected in `circuit/publication/selection.json`; these JSON files remain the evidence source.

## Open review points

- Only the LCSC-hosted drawing was inspected (MANUFACTURER_MIRROR); no manufacturer-hosted copy is retained, so every dimensional and rating fact is NEEDS BENCH.
- Pinout follows the Doepfer A-100 bus figure: pins 1-2 -12V (red stripe), then GND, then +12V.
- MPN mismatch: the LCSC model IDC2.54-01-05PZS is not in the XunPu table, which names IDC2.54-01-10PZS for 10 pins (N counts total pins). Confirm with XunPu or LCSC before ordering under either code.
- LCSC stock was only 210 on 2026-12-18; treat it as a second source to C5665, not the primary choice.
