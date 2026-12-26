# Panel generator

Draws the front panel of every tzdm module: print, screw holes and 3D mesh. The look, the material and the open points are in the [panel style guide](https://tzdm.zudolab.dev/docs/architecture/panels/) ([source](../doc/src/content/docs/architecture/panels.mdx)).

| File | Purpose |
| --- | --- |
| `panel_art.py` | The generator. One `Panel` with its parts and signal path in, polygons, SVG, KiCad print and 3D mesh out |
| `redraw_logo.py` | Draws the logo for the small sizes on a panel, with [no line below 0.15 mm](https://tzdm.zudolab.dev/docs/architecture/panels/#thinnest-printed-line). Run it only when the logo or its sizes change |
| `assets/` | The logo for panels, and the typeface Jost under the SIL Open Font License |
| `sync.py` | Copies the generator into a module and checks the copy there |
| `test.py` | Checks the generator on sample panels of every width, and the numbers in the style guide |
| `holes.py` | Draws the pictures of the screw hole rule in the style guide from the numbers in `panel_art.py` |
| `export.py` | Copies the drawings and part positions of all panels into the [panel viewer](https://tzdm.zudolab.dev/docs/panels/) |
| `overview.mjs` | Makes the picture of all panels in the style guide |

This folder is the master. Every module keeps an unchanged copy in `hardware/shared/panel/`, because a module must build without a second repository. Its own `panel.py` says which part has which name, and takes every position from the module's layout.

## A part moves or a name changes

Edit the layout or `panel.py` in the module and run its `build.py`. The lines, gaps and names follow. The build stops when a name touches a hole, a nut, a knob or another name.

## Which screw hole a panel gets

`screws(panel)` decides by the width: the wide slot from 6HP, the short slot below. When the build says that something is in the way of a screw head, set `screw='fit'` in the module's `panel.py` for the round hole. `screws_on(board, panel)` puts the holes on the board file. [The rule](https://tzdm.zudolab.dev/docs/architecture/panels/#screw-holes)

## The strip beside the module name

It stays bare. `foot_line=True` in the module's `panel.py` brings one line back where that looks empty. [The rule](https://tzdm.zudolab.dev/docs/architecture/panels/#module-name)

On 2HP the name has two lines. `one_line_name=True` prints only the short name, for a panel whose jack names stand below the jacks. [Where it is used](https://tzdm.zudolab.dev/docs/architecture/panels/#module-name)

## The look changes for all modules

1. Change `panel_art.py` here, run `/usr/bin/python3 panels/test.py`, commit and merge.
2. With all repositories side by side: `python3 panels/sync.py ../tzdm-*/hardware/shared/panel`. It writes the commit and the hashes to `SOURCE.json`. This folder must be committed first.
3. Rebuild each module, run its checks and look at the panel.
4. Set the new commits in `catalog/hub.json` and refresh the viewer: `python3 panels/export.py ..`
5. Refresh the picture: `node panels/overview.mjs ..`

`python3 hardware/shared/panel/sync.py --check` runs in the checks of every module and fails when somebody changed the copy.

## The panel viewer

`python3 panels/export.py <folder with the module checkouts>` reads every module at its commit in `catalog/hub.json` and writes `doc/public/panels/*.svg` and `doc/src/components/panels.json`. Do not edit those by hand. `--check` runs in `scripts/verify.sh` and fails when `hub.json` has moved on. The page itself is `doc/src/components/panel-viewer.tsx`. A new kind of part needs a picture and a layer there, and a new module needs a line per drawing in `circuit/publication/assets.json`.

Needs numpy 2.5.3, contourpy 1.4.0, shapely 2.2.0 and fonttools 4.69.1, for the mesh also trimesh 5.2.6, for `redraw_logo.py` also scipy and scikit-image. Other versions may move points in the last digit, and the modules require identical rebuilds.
