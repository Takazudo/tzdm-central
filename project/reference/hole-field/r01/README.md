# tzdm · Hole Field archive R01

Takazudo Modular. A frozen record of the 11-family study made before the first individual circuit. **tzdm-ao is first**. The early build order and AO 6HP / 16HP widths inside these files are historical. Individual module repositories own current electrical and mechanical decisions. These models have no qualified component placements.

- Open [the interactive study](outputs/hole-field-3d.html) locally. [Same-scale lineup](outputs/hole-field-lineup.png).
- [Model guide](models/README.md) covers 22 separate GLBs and three rack scenes. The files in models/ are the expanded contents of hole-field-models.zip, SHA-256 2a037176d2fbb52e9aa00ecdd041fa6501e27ce08d9f392632cac3ce4e70142c.
- [Frozen R21 contracts](https://github.com/Takazudo/zudo-osc-hole-field/blob/d999b9294e7f78d4cff384ba3511597bba7894d7/project/osc-hole-field/block-contracts.json) and [restart notes](https://github.com/Takazudo/zudo-osc-hole-field/blob/f0d2a768dd39ee04a81b7d758b6b84bf25c6390f/doc/src/content/docs/project/restart.mdx). Separate candidate family IDs from original instance counts.
- Preserve the originals. For a new round, copy to an isolated directory. From the copied study/ directory with Node 26.13.1 run `npm ci`, `node bundle.mjs`, then `node verify.mjs`. This overwrites the copy's ../outputs/hole-field-3d.html. Keep licenses in the HTML and models/source/licenses. Browser/WebGL review is separate. The study bundles frozen WebP renders, so changes to the CAD or panel layout need new stills.
- Treat the archived npm project as independent of the documentation workspace. Serve only the intended preview files on demand. Preserve links to the live module and the current central catalog alongside the historical viewer.
