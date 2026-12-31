# Prototype PCB review

[W1](https://github.com/Takazudo/tzdm-central/issues/303) covers the 420-key join and three P001 **unrouted** candidates. The other 417 options await [W2](https://github.com/Takazudo/tzdm-central/issues/302). Front selection does not change electrical identity. Physical work remains on hold.

## Inputs and omissions

The canonical register, C/D records and original fitted CSVs drive the join. The collection digest covers the ordered keys, circuit and design digests, exact CSV bytes by digest and fitted counts. The separate original download receipts cover exported drawings and public projections. No private coverage file is used.

For each P001 variant read the output bank paragraph in C01/engineering.md, the send block, output controls and individual needs, then check the grouped parts and the CSV terminal fields. Each output has three independent nodes. A limiter runs from driver to tip, remote feedback from tip to minus, and local compensation from driver to minus. The B version adds DONE. The receipt maps every included instance and MPN to its own local component. Within the product, prefix these IDs with `send:`. The pins array lists the respective net suffixes of synthetic passive a (1) and b (2) in order. Prefix a net with `net:candidate:send:`. DRV and INV abbreviate driver and minus in short display names.

Only the three passive obligations per output have been translated. Unmodeled active drivers, connectors, controls, power and remaining circuitry are counted by category. The synthetic contacts, reference numbers and rectangular positions serve inspection only. No installed dimensions, routes, fit, continuity, native checks or physical results are claimed. Copper routing, model inspection and assembly stay outside the offered modes.

## Reproduce

1. Follow the [pinned pack procedure](../../ZUDO_DEPS_PINS.md). Replay verifies the source checkout, compares complete independent packs, compiles each virtual input twice and validates the serialized portable views. For an intentional reviewed regeneration only, append `--write` and inspect the changed JSON in this directory. Review thresholds and derived receipts before updating the exact manifest hash in the island. Never install this package from a branch.
2. Run `python3 -B -m prototype.pcb.check --all` offline. The standard site build also checks the separate inventory before writing only the manifest, shared browser files and immutable frame / view pairs. The frame directory is keyed by HTML digest, including the snapshot digest, full revision, allowed modes and pack pin. Each full-page link opens that same directory. No manual viewer or raw source goes into this tree.
3. Run `node prototype/pcb/browser.mjs --dist doc/dist`. Set CHROMIUM to a local executable if necessary. Set PCB_BASELINE to the original dist and PCB_CAPTURES to a new private directory outside Git for paired captures. Keep real proposal screenshots out of shared artifacts.
