# Panel generator

Draws the front panel of every tzdm module: print, screw slots and 3D mesh. The look, the material and the open points are in the [panel style guide](https://tzdm.zudolab.dev/docs/architecture/panels/) ([source](../doc/src/content/docs/architecture/panels.mdx)).

| File | Purpose |
| --- | --- |
| `panel_art.py` | The generator. One `Panel` with its parts and signal path in, polygons, SVG, KiCad print and 3D mesh out |
| `assets/` | Logo, and the typeface Jost under the SIL Open Font License |
| `sync.py` | Copies the generator into a module and checks the copy there |
| `test.py` | Checks the generator on sample panels of every width, and the numbers in the style guide |
| `overview.mjs` | Makes the picture of all panels in the style guide |

This folder is the master. Every module keeps an unchanged copy in `hardware/shared/panel/`, because a module must build without a second repository. Its own `panel.py` says which part has which name, and takes every position from the module's layout.

## A part moves or a name changes

Edit the layout or `panel.py` in the module and run its `build.py`. The lines, gaps and names follow. The build stops when a name touches a hole, a nut, a knob or another name.

## The look changes for all modules

1. Change `panel_art.py` here, run `/usr/bin/python3 panels/test.py`, commit and merge.
2. With all repositories side by side: `python3 panels/sync.py ../tzdm-*/hardware/shared/panel`. It writes the commit and the hashes to `SOURCE.json`. This folder must be committed first.
3. Rebuild each module, run its checks and look at the panel.
4. Refresh the picture: `node panels/overview.mjs ..`

`python3 hardware/shared/panel/sync.py --check` runs in the checks of every module and fails when somebody changed the copy.

Needs numpy 2.5.3, contourpy 1.4.0, shapely 2.2.0 and fonttools 4.69.1, for the mesh also trimesh 5.2.6. Other versions may move points in the last digit, and the modules require identical rebuilds.
