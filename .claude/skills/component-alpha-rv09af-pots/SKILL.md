---
name: component-alpha-rv09af-pots
description: "Central record of the shared small Alpha RV09AF-40-25K panel potentiometers without a knob: RV09AF-40-25K-B10K-0085, RV09AF-40-25K-B100K-0085, and RV09AF-40-25K-B100K-0C85 with a centre click. Use whenever a small Alpha RV09AF potentiometer (Thonk tall trimmer), its pins, limits, footprint, shop or a substitution is relevant in any tzdm module."
---

# Alpha RV09AF-40-25K small panel potentiometers: central evidence owner

Run `pnpm circuit:check`, read every local JSON record, and cite fact and source IDs with their conditions and locators. Keep `SOURCE UNAVAILABLE`, `UNSOURCED` and `NEEDS BENCH` as they are; never replace evidence for the exact order code with memory, family data or a same-name part of another maker.

This is the master record for all tzdm modules. Its inventory line is not fitted (`dnp: true`, no placements), because central has no board. Each module keeps its own copy with its placements, nets and calculations, and pins this record in `circuit/central-parts.json`. After a change here, follow `catalog/README.md`.

These pots are for controls that are set now and then. They have no knob: the white line is part of the shaft and points up in the middle only when the terminals point down on the panel. A control with its zero in the middle takes the version with a centre click ([rule](/docs/architecture/rules/#centre-click)). In the maker's names, 0085 is the plain pot; the shop leaves these four digits out.

Pots that are played keep the Bourns PTV09A with a knob.

## Human component reference

- [rec-rv09af-40-25k-b10k](/docs/components/records/rv09af-40-25k-b10k/): Alpha RV09AF-40-25K-B10K-0085 (9 mm potentiometer, rear mount, 25 mm knurled shaft with a white line (THT))
- [rec-rv09af-40-25k-b100k](/docs/components/records/rv09af-40-25k-b100k/): Alpha RV09AF-40-25K-B100K-0085 (9 mm potentiometer, rear mount, 25 mm knurled shaft with a white line (THT))
- [rec-rv09af-40-25k-b100k-0c85](/docs/components/records/rv09af-40-25k-b100k-0c85/): Alpha RV09AF-40-25K-B100K-0C85 (the same pot with a centre click)

See the [component catalog](/docs/components/catalog/) and [cross-component rules](/docs/components/integration/). The generated pages show only records selected in `circuit/publication/selection.json`; these JSON files remain the evidence source.

## Open review points

- The sheets are copies on the server of the shop, not of the maker, so their facts stay open.
- The click is at 140 ±2°, but the resistance there may be 40 to 60 %. Measure how far from zero the click stands.
- Nobody has held this pot against a board. Try one in the holes before boards are ordered.
