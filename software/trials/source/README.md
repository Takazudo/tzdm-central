# Private Web trial catalogue

Run `python3 -B -m software.trials.source.catalogue` at the repository root.
The JSON stream is a private build input. Keep it outside all site assets.
A proposal, drawing or passing check grants no playback or hardware approval.
Treat missing capabilities as unavailable.

The pin is main at [#270](https://github.com/Takazudo/tzdm-central/pull/270)
([validation](https://github.com/Takazudo/tzdm-central/actions/runs/52470604105)).
Each entry in pins.json is the shared canonical SHA-256 of the ordered receipt
in catalogue.py. It binds the register row, editorial row, both record digests,
authored playing and layout guides, both visual front hashes and set positions.
The circuit record contains the playing behavior. Follow the revision links by
instrument key. The register, circuit and placement orders can differ.

The accepted register may grow. Inspect drift.excludedStudies and
drift.excludedInstruments after the upstream catalog accepts a longer register.
No additional key enters the projection. Changes to pinned inputs stop the
build. Review the source diff and its main validation before changing pins,
bounds or tests in a separate expansion. Never regenerate pins from a draft.

Run `node --test software/contracts/test/trial-source.test.mjs` for changes
under `software/trials/source/`. After building the site, run
`node software/trials/source/check-viewer.mjs` from the repository root.
It checks the actual enlarged card for all 780 links using direct loads for
six studies and the viewer’s history navigation for the rest. Both filters
are explicit because the viewer defaults to Core and Recommended.
